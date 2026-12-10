"""Local preference learning and review queue for the AI research wiki."""
from __future__ import annotations

import json
import re
import shutil
import sqlite3
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
MIRROR_ROOT = Path("/home/rich/logseq-brain/pages/ai-research")
STATE_DIR = ROOT / ".curation"
DB_PATH = STATE_DIR / "review.sqlite3"
MIN_REVIEW_SCORE = 0.60
DEFAULT_PROFILE_REVIEW_FLOOR = 0.35
DEFAULT_PROFILE_REJECT_FLOOR = 0.20
DEFAULT_PROFILE_MINIMUM_QUEUE_FIT = 0.65
CURATION_CONFIG_PATH = ROOT / "curation_config.yaml"
DEFAULT_AUTO_KEEP_SCORE = 0.85

DEFAULT_DURABLE_PATTERNS = {
    "novel_method": r"architecture|method|training|pretrain|fine[- ]?tun|distill|scaling|reasoning|optimization|agent harness|harness design|orchestration",
    "benchmark_or_evaluation": r"benchmark|evaluation|leaderboard|test[- ]?time|red[- ]?team|capability assessment",
    "capability_or_failure_mode": r"capabilit|limitation|failure|robustness|hallucination|deception|misalign|sycophan|collusion|reliability",
    "deployment_or_runtime": r"deploy|runtime|serving|inference|on[- ]?device|edge|quantiz|gguf|ollama|llama\.cpp|vllm|self[- ]?host|function calling",
    "safety_or_governance": r"safety|security|alignment|oversight|governance|privacy|authorization|containment|risk",
    "historically_significant": r"turing|transformer|attention is all you need|reinforcement learning from human feedback|rlhf",
}

# Explicit scope takes precedence over the learned profile.  The profile is
# useful for ranking papers inside the user's interests, but it should not
# widen the scope merely because a broad AI paper was previously kept.
INTEREST_PATTERNS = {
    "agent_harness": (
        r"\bagent(?:s|ic)?\b|harness|tool[- ]?(?:use|calling)|computer[- ]use|"
        r"coding agent|agent workflow|agent orchestration|agent memory"
    ),
    "model_release": (
        r"model release|released model|new model|foundation model|large language model|"
        r"\bllm\b|language model|pretrain(?:ing|ed)?|instruction tuning|"
        r"llama|qwen|mistral|deepseek|gemma|olmo|phi[- ]?\d|kimi|glm"
    ),
    "open_model": r"open[- ](?:source|weight)|open model|weights released|model weights|hugging face|huggingface",
    "frontier_model": r"frontier model|state of the art|scaling law|scaling laws|mixture[- ]of[- ]experts|\bmoe\b|reasoning model",
    "benchmarking": r"benchmark(?:s|ing)?|evaluation|evaluating|leaderboard|test[- ]time|red[- ]team|capability assessment",
    "local_ai": (
        r"local(?:ly)? deploy|on[- ]device|edge model|quantiz(?:ation|ed)|gguf|lm studio|"
        r"ollama|llama\.cpp|vllm|local inference|inference serving|self[- ]host"
    ),
}

APPLICATION_PATTERNS = (
    r"clinical|medical|healthcare|disease|drug|molecular|biomedical|financial|finance|"
    r"banking|trading|retail|agricultur|traffic|autonomous driving|robotic|robotics|"
    r"recommendation|education|student|classroom|music|speech recognition|wireless|"
    r"hvac|energy systems|supply chain|industrial"
)


def _policy() -> dict[str, Any]:
    """Load the acceptance policy without making intake depend on YAML."""
    if not CURATION_CONFIG_PATH.is_file():
        return {}
    try:
        import yaml
        value = yaml.safe_load(CURATION_CONFIG_PATH.read_text())
        return value if isinstance(value, dict) else {}
    except Exception:
        return {}


def _durable_signals(title: str, text: str, tags: list[str] | None = None) -> list[str]:
    corpus = " ".join([title, " ".join(tags or []), text[:8000]])
    configured = _policy().get("durable_value", {}).get("signals", [])
    names = configured if isinstance(configured, list) else []
    patterns = {name: DEFAULT_DURABLE_PATTERNS[name] for name in names if name in DEFAULT_DURABLE_PATTERNS}
    if not patterns:
        patterns = DEFAULT_DURABLE_PATTERNS
    return sorted(name for name, pattern in patterns.items() if re.search(pattern, corpus, re.IGNORECASE))


def explicit_interest(title: str, text: str, tags: list[str] | None = None) -> dict[str, Any]:
    """Apply the explicit AI-interest and durable-value acceptance gates."""
    policy = _policy()
    title_hits = {
        name for name, pattern in INTEREST_PATTERNS.items()
        if re.search(pattern, title, re.IGNORECASE)
    }
    body = " ".join(tags or []) + " " + text[:8000]
    body_hits = {
        name for name, pattern in INTEREST_PATTERNS.items()
        if re.search(pattern, body, re.IGNORECASE)
    }
    application_hit = bool(re.search(APPLICATION_PATTERNS, title, re.IGNORECASE))
    if application_hit and title_hits <= {"model_release", "frontier_model"}:
        title_hits -= {"model_release", "frontier_model"}
    minimum_body_hits = int(
        policy.get("explicit_interest_gate", {}).get("body_only_minimum_independent_signals", 2)
    )
    relevant = bool(title_hits) or len(body_hits) >= minimum_body_hits
    application_minimum = int(
        policy.get("ambiguous_application", {}).get("require_independent_signals", 2)
    )
    if application_hit and not title_hits:
        relevant = len(body_hits) >= application_minimum
    durable_signals = _durable_signals(title, text, tags)
    durable_required = bool(policy.get("durable_value", {}).get("required", True))
    minimum_durable = int(policy.get("durable_value", {}).get("minimum_signals", 1))
    durable = len(durable_signals) >= minimum_durable if durable_required else True
    score = min(0.99, 0.55 + 0.18 * len(title_hits) + 0.10 * len(body_hits))
    if not relevant:
        score = min(score, 0.20)
    return {
        "score": round(score, 3),
        "relevant": relevant,
        "durable": durable,
        "accepted": relevant and durable,
        "title_hits": sorted(title_hits),
        "body_hits": sorted(body_hits),
        "durable_signals": durable_signals,
        "application_hit": application_hit,
    }


def _db() -> sqlite3.Connection:
    STATE_DIR.mkdir(exist_ok=True)
    db = sqlite3.connect(DB_PATH, timeout=30)
    db.row_factory = sqlite3.Row
    try:
        db.execute("PRAGMA busy_timeout = 30000")
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS decisions (
                path TEXT PRIMARY KEY,
                decision TEXT NOT NULL CHECK(decision IN ('keep', 'reject', 'skip')),
                note TEXT NOT NULL DEFAULT '',
                features TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                title TEXT NOT NULL DEFAULT '',
                source TEXT NOT NULL DEFAULT '',
                preview TEXT NOT NULL DEFAULT '',
                decision_source TEXT NOT NULL DEFAULT 'manual'
            )
            """
        )
        columns = {row[1] for row in db.execute("PRAGMA table_info(decisions)")}
        for name in ("title", "source", "preview", "decision_source"):
            if name not in columns:
                default = "'manual'" if name == "decision_source" else "''"
                db.execute(f"ALTER TABLE decisions ADD COLUMN {name} TEXT NOT NULL DEFAULT {default}")
        # Older automatic keeps were identified only by their audit note. Apply
        # this migration only while legacy rows exist; unconditional UPDATEs on
        # every read request caused lock contention between concurrent GETs.
        has_legacy_auto_keeps = db.execute(
            "SELECT 1 FROM decisions "
            "WHERE note LIKE 'automatic keep:%' AND decision_source != 'automatic' LIMIT 1"
        ).fetchone()
        if has_legacy_auto_keeps:
            db.execute(
                "UPDATE decisions SET decision_source = 'automatic' "
                "WHERE note LIKE 'automatic keep:%' AND decision_source != 'automatic'"
            )
        db.commit()
        return db
    except Exception:
        db.close()
        raise


def _frontmatter(text: str) -> dict[str, Any]:
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    try:
        import yaml
        value = yaml.safe_load(text[4:end])
        return value if isinstance(value, dict) else {}
    except Exception:
        value: dict[str, Any] = {}
        for line in text[4:end].splitlines():
            if not line.strip() or line.lstrip().startswith("#") or line[:1].isspace():
                continue
            key, separator, raw = line.partition(":")
            if not separator or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_-]*", key.strip()):
                continue
            raw = raw.strip()
            if raw.startswith("[") and raw.endswith("]"):
                value[key.strip()] = [
                    part.strip().strip("\\\"'")
                    for part in raw[1:-1].split(",")
                    if part.strip()
                ]
            elif len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in "\\\"'":
                value[key.strip()] = raw[1:-1]
            elif raw.lower() in {"null", "~"}:
                value[key.strip()] = None
            elif raw.lower() in {"true", "false"}:
                value[key.strip()] = raw.lower() == "true"
            else:
                value[key.strip()] = raw
        return value


def _body(text: str) -> str:
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            text = text[end + 4 :]
    return text


def _tokens(text: str) -> list[str]:
    words = re.findall(r"[a-z][a-z0-9][a-z0-9+.-]{2,}", text.lower())
    stop = {
        "this", "that", "with", "from", "into", "their", "which", "about",
        "these", "those", "using", "have", "more", "than", "will", "model",
        "models", "paper", "summary", "research", "article", "through", "also",
        "such", "based", "often", "first", "only", "each", "other", "where",
        "finding", "findings", "authors", "across", "while", "introduces",
        "without", "both", "when", "work", "study", "rather", "three", "they",
        "over", "single", "high", "show", "shows", "results", "using", "use",
        "used", "new", "can", "may", "does", "one", "two", "via", "well",
        "toward", "towards", "propose", "proposed", "demonstrates", "demonstrate",
        "achieves", "enables", "provides", "framework", "approach", "method",
        "methods", "performance", "level", "time", "state", "indicating",
    }
    return [
        word.strip(".-+")
        for word in words
        if word not in stop and len(word) <= 32
    ]


_DISPLAY_TOPIC_WORDS = {
    "agent", "agents", "alignment", "benchmark", "benchmarks", "coding",
    "compression", "deception", "diffusion", "embedding", "evaluation",
    "fine-tuning", "governance", "harness", "inference", "interpretability",
    "knowledge", "language", "llm", "memory", "model", "models", "multimodal",
    "moe", "open-source", "planning", "privacy", "quantization", "rag",
    "reasoning", "retrieval", "robotics", "safety", "security", "self-improvement",
    "sycophancy", "tool", "tool-use", "training", "transformer", "vision",
    "world-model",
}


def _candidate_paths(status: str = "pending") -> list[Path]:
    paths: set[Path] = set()
    directories = ("pending/papers",) if status == "pending" else (
        "pending/papers", "entities/paper", "concepts/papers", "papers"
    )
    for directory in directories:
        base = ROOT / directory
        if base.exists():
            paths.update(base.rglob("*_summary.md"))
    return sorted(path for path in paths if path.is_file())


def candidate(path: Path) -> dict[str, Any]:
    text = path.read_text(errors="replace")
    meta = _frontmatter(text)
    body = _body(text)
    title = str(meta.get("title") or "").strip()
    if title.startswith("Summary:"):
        title = title.removeprefix("Summary:").strip()
    reference_title = re.search(r"^-\s*Title:\s*(.+)$", body, re.MULTILINE)
    if reference_title:
        title = reference_title.group(1).strip()
    if not title or title.endswith(".md"):
        linked_title = re.findall(r"^\[\[([^]|]+)(?:\|[^]]+)?\]\]$", body, re.MULTILINE)
        if linked_title:
            title = linked_title[-1].strip()
    if not title or title.endswith(".md"):
        heading = re.search(r"^#\s+Summary:\s*(.+)$", body, re.MULTILINE)
        if not heading:
            heading = re.search(r"^#\s+(?!Summary:)\s*(.+)$", body, re.MULTILINE)
        title = heading.group(1).strip() if heading else path.stem
    source = meta.get("source_url") or meta.get("url") or meta.get("source") or ""
    source_reference = re.search(r"^Source:\s*(.+)$", body, re.MULTILINE)
    if not source and source_reference:
        source = source_reference.group(1).strip()
    if not source:
        source_link = re.search(r"\*\*Source\*\*:\s*\[[^]]+\]\(([^)]+)\)", body)
        source = source_link.group(1) if source_link else ""
    tags = meta.get("tags", [])
    if isinstance(tags, str):
        tags = [tags]
    summary_match = re.search(r"^##\s+Summary\s*$\n(.*?)(?=^##\s+|\Z)", body, re.MULTILINE | re.DOTALL)
    summary = summary_match.group(1) if summary_match else body[:2500]
    takeaways_match = re.search(r"^##\s+(?:Key Takeaways|Key Contributions)\s*$\n(.*?)(?=^##\s+|\Z)", body, re.MULTILINE | re.DOTALL)
    takeaways = takeaways_match.group(1) if takeaways_match else ""
    relative = path.relative_to(ROOT).as_posix()
    return {
        "path": relative,
        "title": title.removeprefix("Summary: ").strip(),
        "source": str(source),
        "tags": [str(tag) for tag in tags] if isinstance(tags, list) else [],
        "preview": re.sub(r"\s+", " ", summary + " " + takeaways).strip()[:900],
        "features": _tokens(title + " " + " ".join(map(str, tags)) + " " + summary + " " + takeaways),
        "identity": _identity(source or title),
    }


def _interest_evidence(item: dict[str, Any]) -> dict[str, Any]:
    """Evaluate scope using the raw paper when the summary title is synthetic."""
    title = item["title"]
    text = item["preview"]
    source_name = Path(str(item.get("source", ""))).name
    raw_path = ROOT / "raw/papers" / source_name
    if raw_path.is_file():
        raw_text = raw_path.read_text(errors="replace")
        raw_meta = _frontmatter(raw_text)
        raw_title = str(raw_meta.get("title") or "").strip()
        if raw_title:
            title = raw_title
        text = _body(raw_text)[:8000] + " " + text
    scope = explicit_interest(title, text, item.get("tags", []))
    return {"title": title, "text": text, **scope}


def _identity(value: str) -> str:
    """Return a stable identity for generated summaries of one source.

    The summarizer appends ``_YYYYMMDD_HHMM`` when it sees an existing output.
    That timestamp is an output-generation detail, not a new paper identity.
    """
    value = Path(str(value).strip()).name
    value = re.sub(r"_summary\.md$", "", value, flags=re.IGNORECASE)
    value = re.sub(r"\.md$", "", value, flags=re.IGNORECASE)
    value = re.sub(r"_\d{8}_\d{4}$", "", value)
    value = re.sub(r"[^a-z0-9]+", " ", value.lower())
    return re.sub(r"\s+", " ", value).strip()


def _dedupe_candidates(items: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Keep one review card per source, without deleting any files."""
    chosen: dict[str, dict[str, Any]] = {}
    decision_rank = {"keep": 0, "reject": 1, "skip": 2, "pending": 3}
    for item in items:
        key = item["identity"]
        current = chosen.get(key)
        if current is None:
            chosen[key] = item
            continue
        current_rank = (decision_rank.get(current["decision"], 3),
                        len(current["path"]), current["path"])
        item_rank = (decision_rank.get(item["decision"], 3),
                     len(item["path"]), item["path"])
        if item_rank < current_rank:
            chosen[key] = item
    return list(chosen.values())


def _decisions(db: sqlite3.Connection) -> dict[str, sqlite3.Row]:
    return {row["path"]: row for row in db.execute("SELECT * FROM decisions")}


def _profile(db: sqlite3.Connection) -> dict[str, Any]:
    # A single paper can have several generated summary paths.  Collapse those
    # records before learning, otherwise duplicate rejects overwhelm the real
    # keep/reject signal.
    grouped: dict[str, tuple[str, str, str]] = {}
    rank = {"keep": 0, "reject": 1, "skip": 2}
    for row in db.execute(
        "SELECT path, decision, features, updated_at, decision_source "
        "FROM decisions WHERE decision_source != 'automatic'"
    ):
        if row["decision"] == "skip":
            continue
        key = _identity(row["path"])
        current = grouped.get(key)
        candidate = (row["decision"], row["features"], row["updated_at"])
        if current is None or (rank[row["decision"]], row["updated_at"]) < (rank[current[0]], current[2]):
            grouped[key] = candidate
    rows = [{"decision": value[0], "features": value[1]} for value in grouped.values()]
    positive = Counter()
    negative = Counter()
    for row in rows:
        bucket = positive if row["decision"] == "keep" else negative
        bucket.update(_tokens(" ".join(json.loads(row["features"]))))
    kept = sum(row["decision"] == "keep" for row in rows)
    rejected = sum(row["decision"] == "reject" for row in rows)
    topics = set(positive) | set(negative)
    preferences = sorted(
        (word for word in topics if positive[word] + negative[word] >= 8),
        key=lambda word: _feature_signal(word, positive, negative, kept, rejected),
        reverse=True,
    )
    return {
        "reviewed": len(rows),
        "kept": kept,
        "rejected": rejected,
        "liked_topics": [word for word in preferences if word in _DISPLAY_TOPIC_WORDS and _feature_signal(word, positive, negative, kept, rejected) > 0][:12],
        "avoided_topics": [word for word in reversed(preferences) if word in _DISPLAY_TOPIC_WORDS and _feature_signal(word, positive, negative, kept, rejected) < 0][:12],
        "positive": positive,
        "negative": negative,
    }


def decision_stats(db: sqlite3.Connection) -> dict[str, int]:
    """Return manual and automatic decision counts separately."""
    rows = db.execute(
        "SELECT decision_source, decision, COUNT(*) AS n "
        "FROM decisions GROUP BY decision_source, decision"
    )
    stats = {
        "manual_reviewed": 0,
        "manual_kept": 0,
        "manual_rejected": 0,
        "automatic_kept": 0,
    }
    for row in rows:
        source = row["decision_source"]
        count = int(row["n"])
        if source == "automatic" and row["decision"] == "keep":
            stats["automatic_kept"] += count
        elif source != "automatic":
            stats["manual_reviewed"] += count
            if row["decision"] == "keep":
                stats["manual_kept"] += count
            elif row["decision"] == "reject":
                stats["manual_rejected"] += count
    return stats


def _feature_signal(feature: str, positive: Counter, negative: Counter, kept: int, rejected: int) -> float:
    """Compare a feature's prevalence in kept and rejected papers."""
    if positive[feature] + negative[feature] < 5:
        return 0.0
    keep_rate = (positive[feature] + 1) / (kept + 2)
    reject_rate = (negative[feature] + 1) / (rejected + 2)
    total = keep_rate + reject_rate
    return (keep_rate - reject_rate) / total if total else 0.0


def _score(features: list[str], profile: dict[str, Any]) -> float:
    if not profile["reviewed"]:
        return 0.5
    positive = profile["positive"]
    negative = profile["negative"]
    evidence = 0.0
    for feature in features:
        evidence += _feature_signal(feature, positive, negative, profile["kept"], profile["rejected"])
    if not features:
        return 0.5
    return round(max(0.02, min(0.98, 0.5 + evidence / min(len(features), 12))), 3)


def _score_with_title(title: str, text: str, tags: list[str], profile: dict[str, Any]) -> float:
    """Score a candidate with stronger weight on title/topic evidence."""
    title_features = _tokens(title)
    body_features = _tokens(" ".join(tags) + " " + text[:5000])
    features = title_features + body_features
    if not features:
        return 0.5
    positive = profile["positive"]
    negative = profile["negative"]
    evidence = 0.0
    weight_total = 0.0
    for feature in features:
        weight = 3.0 if feature in title_features else 1.0
        evidence += weight * _feature_signal(feature, positive, negative, profile["kept"], profile["rejected"])
        weight_total += weight
    return round(max(0.02, min(0.98, 0.5 + evidence / max(weight_total / 2, 1))), 3)


def score_text(title: str, text: str, tags: list[str] | None = None) -> float:
    """Score a new intake candidate against the learned profile."""
    db = _db()
    learned = _profile(db)
    db.close()
    return _score_with_title(title, text, tags or [], learned)


def learning_status() -> dict[str, Any]:
    """Return the minimum information an intake script needs before filtering."""
    value = profile()
    return {"reviewed": value["reviewed"], "active": value["reviewed"] >= 5}


def auto_keep_config() -> dict[str, Any]:
    """Load the score threshold for unattended, high-confidence keeps."""
    config: dict[str, Any] = {}
    if CURATION_CONFIG_PATH.is_file():
        try:
            import yaml

            loaded = yaml.safe_load(CURATION_CONFIG_PATH.read_text())
            if isinstance(loaded, dict):
                config = loaded
        except ImportError:
            # The headless dashboard/runtime can run without PyYAML. Parse the
            # two simple scalars needed here so auto-keep still honors policy.
            section: dict[str, Any] = {}
            in_auto_keep = False
            try:
                for line in CURATION_CONFIG_PATH.read_text().splitlines():
                    stripped = line.strip()
                    if not stripped or stripped.startswith("#"):
                        continue
                    if not line[:1].isspace():
                        in_auto_keep = stripped == "auto_keep:"
                        continue
                    if not in_auto_keep:
                        continue
                    match = re.match(r"\s+(enabled|score_threshold):\s*([^#\s]+)", line)
                    if not match:
                        continue
                    key, value = match.groups()
                    value = value.strip("\"'")
                    section[key] = (
                        value.lower() in {"true", "yes", "1", "on"}
                        if key == "enabled"
                        else value
                    )
                config = {"auto_keep": section}
            except OSError:
                config = {}
        except (OSError, TypeError, ValueError):
            config = {}
    section = config.get("auto_keep", {})
    if not isinstance(section, dict):
        section = {}
    try:
        threshold = float(section.get("score_threshold", DEFAULT_AUTO_KEEP_SCORE))
    except (TypeError, ValueError):
        threshold = DEFAULT_AUTO_KEEP_SCORE
    return {
        "enabled": bool(section.get("enabled", True)),
        "score_threshold": max(0.0, min(1.0, threshold)),
    }


def auto_keep_summary(path: str) -> dict[str, Any] | None:
    """Promote a pending summary when it clears the unattended keep gate."""
    config = auto_keep_config()
    if not config["enabled"] or not path.startswith("pending/papers/"):
        return None
    target = (ROOT / path).resolve()
    if not target.is_file() or ROOT not in target.parents:
        return None
    item = candidate(target)
    evidence = _interest_evidence(item)
    score = score_text(evidence["title"], evidence["text"], item["tags"])
    if not evidence["accepted"] or not item.get("source") or score < config["score_threshold"]:
        return None
    result = record_decision(
        path,
        "keep",
        f"automatic keep: score {score:.3f} >= threshold {config['score_threshold']:.3f}",
        source="automatic",
    )
    result.update({"score": score, "auto_kept": True, "interest": evidence})
    return result


def _profile_gate_config() -> dict[str, Any]:
    """Load learned-profile thresholds, including the pending-queue fit floor."""
    section = _policy().get("learned_profile", {})
    if not isinstance(section, dict):
        section = {}
    try:
        min_reviewed = max(0, int(section.get("minimum_reviewed", 50)))
    except (TypeError, ValueError):
        min_reviewed = 50
    try:
        review_floor = float(section.get("manual_review_floor", DEFAULT_PROFILE_REVIEW_FLOOR))
    except (TypeError, ValueError):
        review_floor = DEFAULT_PROFILE_REVIEW_FLOOR
    try:
        reject_floor = float(section.get("reject_floor", DEFAULT_PROFILE_REJECT_FLOOR))
    except (TypeError, ValueError):
        reject_floor = DEFAULT_PROFILE_REJECT_FLOOR

    raw_minimum_fit = section.get("minimum_queue_fit")
    if raw_minimum_fit is None:
        # The review app can run without PyYAML; still honor this simple scalar.
        try:
            in_learned_profile = False
            for line in CURATION_CONFIG_PATH.read_text().splitlines():
                if not line.strip() or line.lstrip().startswith("#"):
                    continue
                if not line[0].isspace():
                    in_learned_profile = line.strip() == "learned_profile:"
                    continue
                if in_learned_profile:
                    match = re.match(r"\s+minimum_queue_fit:\s*([^\s#]+)", line)
                    if match:
                        raw_minimum_fit = match.group(1)
                        break
        except OSError:
            pass
    try:
        minimum_queue_fit = float(
            raw_minimum_fit if raw_minimum_fit is not None else DEFAULT_PROFILE_MINIMUM_QUEUE_FIT
        )
    except (TypeError, ValueError):
        minimum_queue_fit = DEFAULT_PROFILE_MINIMUM_QUEUE_FIT

    return {
        "enabled": bool(section.get("enabled", True)),
        "minimum_reviewed": min_reviewed,
        "manual_review_floor": max(0.0, min(1.0, review_floor)),
        "reject_floor": max(0.0, min(1.0, reject_floor)),
        "minimum_queue_fit": max(0.0, min(1.0, minimum_queue_fit)),
    }


def list_candidates(status: str = "pending", limit: int = 50, offset: int = 0) -> list[dict[str, Any]]:
    db = _db()
    try:
        decisions = _decisions(db)
        profile = _profile(db)
        profile_gate = _profile_gate_config()
        result = []
        for path in _candidate_paths(status):
            item = candidate(path)
            decision = decisions.get(item["path"])
            if decision and decision["decision"] == "reject":
                continue
            item["decision"] = decision["decision"] if decision else "pending"
            item["note"] = decision["note"] if decision else ""
            item["updated_at"] = decision["updated_at"] if decision else ""
            if status == "pending":
                evidence = _interest_evidence(item)
                item["interest"] = {
                    "relevant": evidence["relevant"],
                    "durable": evidence["durable"],
                    "accepted": evidence["accepted"],
                    "title_hits": evidence["title_hits"],
                    "body_hits": evidence["body_hits"],
                    "durable_signals": evidence["durable_signals"],
                    "application_hit": evidence["application_hit"],
                }
                item["title"] = evidence["title"]
                item["score"] = _score_with_title(
                    evidence["title"], evidence["text"], item["tags"], profile
                )
                if not evidence["accepted"] or not item.get("source"):
                    continue
                profile_active = (
                    profile_gate["enabled"]
                    and profile["reviewed"] >= profile_gate["minimum_reviewed"]
                )
                if profile_active and item["score"] < profile_gate["reject_floor"]:
                    # High-confidence profile mismatches stay out of the queue.
                    continue
                if profile_active and item["score"] < profile_gate["minimum_queue_fit"]:
                    # Defer low-fit items without deleting their source summaries.
                    continue
                if profile_active and item["score"] < profile_gate["manual_review_floor"]:
                    # Borderline candidates remain visible for manual judgment.
                    item["review_band"] = "borderline"
                else:
                    item["review_band"] = "standard"
            else:
                item["score"] = _score_with_title(item["title"], item["preview"], item["tags"], profile)
            if status == "all" or item["decision"] == status:
                result.append(item)
    finally:
        db.close()
    result = _dedupe_candidates(result)
    result.sort(key=lambda item: (-item["score"], item["title"].lower()))
    return result[max(0, offset) : max(0, offset) + max(1, min(limit, 200))]


def record_decision(
    path: str,
    decision: str,
    note: str = "",
    source: str = "manual",
) -> dict[str, Any]:
    if decision not in {"keep", "reject", "skip"}:
        raise ValueError("decision must be keep, reject, or skip")
    if source not in {"manual", "automatic"}:
        raise ValueError("source must be manual or automatic")
    target = (ROOT / path).resolve()
    if not target.is_file() or ROOT not in target.parents or not target.name.endswith("_summary.md"):
        raise ValueError("unknown summary path")
    item = candidate(target)
    now = datetime.now(timezone.utc).isoformat()
    db = _db()
    db.execute(
        """
        INSERT INTO decisions(path, decision, note, features, updated_at, title, source, preview, decision_source)
 VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(path) DO UPDATE SET
            decision=excluded.decision,
            note=excluded.note,
            features=excluded.features,
            updated_at=excluded.updated_at,
            title=excluded.title,
            source=excluded.source,
            preview=excluded.preview
            ,decision_source=excluded.decision_source
        """ ,
        (
            item["path"], decision, note[:1000], json.dumps(item["features"]), now,
            item["title"][:500], item["source"][:1000], item["preview"][:5000], source,
        ),
    )
    db.commit()
    db.close()
    promoted_path = _promote_pending(path) if decision == "keep" else path
    return {"path": promoted_path, "decision": decision, "updated_at": now}


def _promote_pending(path: str) -> str:
    prefix = "pending/papers/"
    if not path.startswith(prefix):
        return path
    source = ROOT / path
    destination = ROOT / "concepts/papers" / source.name
    destination.parent.mkdir(parents=True, exist_ok=True)
    source.replace(destination)

    mirror_source = MIRROR_ROOT / path
    mirror_destination = MIRROR_ROOT / "concepts/papers" / source.name
    if mirror_source.is_file():
        mirror_destination.parent.mkdir(parents=True, exist_ok=True)
        mirror_source.replace(mirror_destination)
    elif destination.is_file():
        mirror_destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(destination, mirror_destination)
    return destination.relative_to(ROOT).as_posix()


def _validate_deletion(path: str) -> tuple[Path, dict[str, Any], Path]:
    target = (ROOT / path).resolve()
    if not target.is_file() or ROOT not in target.parents or not target.name.endswith("_summary.md"):
        raise ValueError(f"unknown summary path: {path}")
    if not any(parent.name in {"papers", "entities", "concepts"} for parent in target.parents):
        raise ValueError("only curated paper summaries can be deleted")
    return target, candidate(target), MIRROR_ROOT / Path(path)


def _raw_paths_for_summary(path: str) -> list[Path]:
    stem = Path(path).name.removesuffix("_summary.md")
    return [
        ROOT / "raw/papers" / f"{stem}.md",
        ROOT / "raw/summaries" / f"{stem}.md",
        ROOT / "raw/summaries" / f"SUMMARY_{stem}.md",
        MIRROR_ROOT / "papers" / f"{stem}.md",
        MIRROR_ROOT / "raw/papers" / f"{stem}.md",
    ]


def bulk_delete_rejected(paths: list[str], note: str = "") -> dict[str, Any]:
    """Keep selected paths, reject and delete the remaining paths in one operation."""
    unique_paths = list(dict.fromkeys(paths))
    validated = [_validate_deletion(path) for path in unique_paths]
    now = datetime.now(timezone.utc).isoformat()
    db = _db()
    for path, (_, item, _) in zip(unique_paths, validated):
        db.execute(
            """
            INSERT INTO decisions(path, decision, note, features, updated_at)
            VALUES (?, 'reject', ?, ?, ?)
            ON CONFLICT(path) DO UPDATE SET
                decision='reject', note=excluded.note,
                features=excluded.features, updated_at=excluded.updated_at
            """,
            (path, note[:1000], json.dumps(item["features"]), now),
        )
    db.commit()
    db.close()

    removed = []
    markers = []
    for target, item, mirror in validated:
        markers.append((target.name, f"[[{item['title']}]]"))
        for candidate_path in (target, mirror, *_raw_paths_for_summary(item["path"])):
            if candidate_path.is_file():
                candidate_path.unlink()
                removed.append(str(candidate_path))

    for tree in (ROOT, MIRROR_ROOT):
        if not tree.exists():
            continue
        for markdown_file in tree.rglob("*.md"):
            if ".git" in markdown_file.parts:
                continue
            original = markdown_file.read_text(errors="replace")
            filtered = "\n".join(
                line for line in original.splitlines()
                if not any(marker in line or title_marker in line for marker, title_marker in markers)
            )
            if original.endswith("\n") and filtered:
                filtered += "\n"
            if filtered != original:
                markdown_file.write_text(filtered)

    return {"decision": "reject", "deleted_paths": unique_paths, "removed": removed}


def delete_rejected(path: str, note: str = "") -> dict[str, Any]:
    """Record rejection, delete the curated wiki page and its Logseq mirror."""
    return bulk_delete_rejected([path], note)


def profile() -> dict[str, Any]:
    db = _db()
    try:
        value = _profile(db)
        value.update(decision_stats(db))
    finally:
        db.close()
    value.pop("positive", None)
    value.pop("negative", None)
    return value
