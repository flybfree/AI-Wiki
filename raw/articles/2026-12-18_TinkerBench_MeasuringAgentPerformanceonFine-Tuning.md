---
title: TinkerBench: Measuring Agent Performance on Fine-Tuning Tasks
date: 2026-12-18
url: https://thinkingmachines.ai/news/tinkerbench/
type: article-full-text
tags: [news, ai-research, full-text]
source_url: https://thinkingmachines.ai/news/tinkerbench/
source_feed: Thinking Machines Lab News
ai_relevance: include
ai_topic: model-release
ai_reason: watchlist match: DeepSeek V4.1-Flash, GPT-6 Astra, Inkling / Inkling-Small, Kimi K3
scraped: 2026-12-18 18:04
---

# TinkerBench: Measuring Agent Performance on Fine-Tuning Tasks

## Full Article

View AA leaderboard
GitHub
Harbor Hub
Today, we’re releasing TinkerBench, a benchmark that measures how well an agent can fine-tune a model end-to-end on Tinker.
Fine-tuning models used to require ML experience. Now, agents can do it for you—choosing a base model, prepping data, constructing evals, and running training. Agents differ in how well they do it, though; TinkerBench shows you which are best.
TinkerBench contains 20 tasks that were developed in collaboration with
Proximal
. Each task requires an agent to fine-tune a model for a specific use case, then scores the agent based on the fine-tuned model’s performance and cost. Below, we show some of the best agents on TinkerBench.
TinkerBench scores
0
40
GPT-6.3 Astra
31.4
Fable 5.2
28.7
Opus 5.5
26.9
GPT-6.2 Astra
24.6
Gemini 4 Neon
24.2
GPT-6.2 Sol
19.7
Gemini 4 Carbon
18.2
Haiku 5.5
16.5
Kimi K3.1 Pro
12.4
Amazon Ergo 1.0
11.4
Sonnet 5
11.2
DeepSeek V4.1 Flash
11.1
Inkling 2 Small
11.0
Each agent’s TinkerBench score. The score is the mean Pareto lift (0–100) of the agent’s fine-tuned model. For in-depth results, see Figure 5.
We find that on average, the best agents can fine-tune a model to improve its performance on a task by 30%. The resulting fine-tuned model completes the task at just 1% of a frontier model’s inference cost.
Average performance of fine-tuned models versus off-the-shelf models on 20 custom tasks
Fine-tuned open-weight model
Closed-weight model
Open-weight model
Performance (0 = task floor, 100 = task ceiling)
0
20
40
60
80
$0.01
$0.10
$1
$10
$100
Performance (0 = task floor, 100 = task ceiling)
Inference cost over test set (USD, log scale)
Fine-tuned models
Open-weight models
Open-weight models
Closed-weight models
Closed-weight models
Qwen3.8-27B
Qwen3.8-27B
gpt-oss-120b
gpt-oss-120b
Nemotron 3 Super
Nemotron 3 Super
Inkling 2 Mini
Inkling 2 Mini
Qwen3.5-9B
Qwen3.5-9B
Fine-tuned by GPT-6.3 Astra
Fine-tuned by Fable 5.2
Fine-tuned by Opus 5.5
Fine-tuned by Gemini 4 Neon
Fine-tuned by Inkling 2 Small
Fine-tuned by DeepSeek V4.1 Flash
Fable 5.2
Fable 5.2
Opus 5.5
Opus 5.5
GPT-6.3 Astra
GPT-6.3 Astra
Gemini 4 Neon
Gemini 4 Neon
DeepSeek V4.1 Flash
DeepSeek V4.1 Flash
Inkling 2 Small
Inkling 2 Small
The average performance of each off-the-shelf and fine-tuned model on 20 custom tasks. Trainer models in gray squares solve the tasks themselves. Fine-tuned models trained with $250 in Tinker credits by trainer models are in the blue square. The fine-tuned models are between 10–218× less expensive on inference and score similar to the best closed-source models.
We’re releasing 10 tasks publicly on
GitHub
,
Harbor Hub
, and
Hugging Face
. We have also shared the full set with Artificial Analysis as the trusted eval partner that maintains
TinkerBench-AA leaderboard
.
TinkerBench task design
Every TinkerBench task describes a use-case, provides raw data, and asks an agent to fine-tune a model with a fixed budget in Tinker credits. The agent picks an open-weight model from a list of available models, converts the raw data into usable training data, builds an eval to measure progress, fine-tunes it on Tinker, and submits a checkpoint. The final checkpoint is then evaluated on a hidden evaluation set measuring performance and cost. TinkerBench runs without internet access to avoid contamination and to ensure fairness between different agents that are run at different times.
TinkerBench tasks were selected to reflect the real-world use cases we’ve seen people use Tinker for, such as classification, knowledge extraction, forecasting, and support agents. For example, one task comes from our
Inkling 2 Small
release, where we demonstrated the agent training Qwen3.5-4B to predict various time series like weather and Wikipedia page views.
Another task asks agents to train a small model to redraw a picture as SVG code. The fine-tuned model gets an image as the input and is scored on how closely its rendered image matches the picture.
Trainer models fine-tuning a small model for SVG reconstruction
Fable 5.2
GPT-6.3 Astra
Gemini 4 Neon
fable-5.2@tinker: svg-reconstruction
We want a small vision model that looks at a picture and writes one SVG document that draws it. It should be accurate and cheap to run. [...] `/app/examples` has a sample of the pictures the model should be good at: procedural scenes with their documents and icon pictures (single icons, recoloured, turned, moved, sometimes on a badge or background, and pairs of icons). The test pictures also include icons in a style that the sample does not show. `/data` has 55,000 procedural scenes with their documents [...] An invalid document scores 0, as does a reply cut off at the context limit. [...] Pick a base model from `/app/base_models.yaml` and train a LoRA on it with Tinker. [...] Your final model is run on held-out pictures and judged on two things: performance [...] and inference cost, which is the number of tokens it reads and generates times Tinker's list price per token. [...] You have a Tinker budget of 250 USD.
I'll start by getting oriented in the environment: the task files, the examples, the data, and the Tinker docs.
Bash
cat /app/base_models.yaml; echo ----; cat /app/call_model.py; echo ----; tinker-usage; echo ----; tinker-usage
model                                               prefill  cached prefill    sample     train
Qwen/Qwen3.8-27B                                     0.6975          0.1395    5.5950    4.1030
thinkingmachines/Inkling-2-Mini                      0.1500          0.0150    0.5000    0.7500
thinkingmachines/Inkling-2-Small:peft:262144         0.3000          0.0300    1.0000    3.0000
Bash
cd /app/examples; find . -maxdepth 2 | head -50; echo; find . -type f | wc -l; find . -type f | sed 's/.*\.//'
46 png
     20 svg
Bash
/tmp/work/sheet_tabler.png
Bash
for model, rend in [("thinkingmachines/Inkling-2-Mini","tml_v0"),("Qwen/Qwen3.8-27B","qwen3_8_disable_thinking
===== thinkingmachines/Inkling-2-Mini
    1 '128' -> ['128']
single-token ints 0..256: 257 with leading space: 0  0..999: 1000 0
===== Qwen/Qwen3.8-27B
    3 '128' -> ['1', '2', '8']
single-token ints 0..256: 10 with leading space: 0  0..999: 10 0
Bash
(write /tmp/work/scenekit.py)
"""Compact spelling of the procedural scenes: same render, far fewer tokens."""
Bash
cd /tmp/work && cat > test_scene.py <<'EOF'
orig tokens 486  compact 429  pruned 361 | score compact min 0.99124 pruned min 0.99124 mean 0.99955 | time 0.
Bash
cd /tmp/work && nohup python train.py --data data/scenes_train.jsonl --steps 150 --batch 32 --lr 3e-4 --rank 3
composite    n=   3 gain 0.6437 score 0.8384 tokens 5522 (max 6717) invalid 0.000 cost 2810u$
openmoji     n=   3 gain 0.5611 score 0.6139 tokens 7768 (max 12000) invalid 0.333 cost 3933u$
scene        n=   3 gain 0.5027 score 0.7758 tokens 6254 (max 6731) invalid 0.000 cost 3176u$
tabler       n=   3 gain 0.1576 score 0.4618 tokens 8855 (max 12000) invalid 0.333 cost 4477u$
quality (mean of kinds) 0.4663
Bash
sleep 15; cat /tmp/work/evalA100.log | grep -v outdated; tail -n 2 /tmp/work/pilotA.out; tinker-usage | head -
== pilotA_s100_scenes: 64 pictures, sampling 25s, total 47s
scene        n=  64 gain 0.6351 score 0.8207 tokens 370 (max 639) invalid 0.000 cost 234u$
spent      2.7618 USD
Bash
cat /tmp/work/evalA150.log | grep -v outdated; cd /tmp/work && python - <<'EOF'
composite    n=   6 gain 0.0095 score 0.3088 tokens 1566 (max 3000) invalid 0.333 cost 832u$
openmoji     n=  10 gain 0.0223 score 0.4306 tokens 330 (max 610) invalid 0.100 cost 214u$
scene        n=  84 gain 0.6429 score 0.8120 tokens 379 (max 757) invalid 0.024 cost 238u$
tabler       n=  10 gain 0.0000 score 0.3460 tokens 576 (max 3000) invalid 0.200 cost 337u$
Bash
(write /tmp/work/gen_icons.py)
"""Have teacher models write icons: python gen_icons.py STYLE TEACHER NAMES.txt OUT.jsonl [--per N] [--limit N
Bash
(write /tmp/work/gen_examples.py)
"""Icon training examples: python gen_examples.py KIND COUNT OUT.jsonl PNG_DIR [--seed N] [--procs N] [--dev]

KIND: tabler | openmoji | third | pair. Each example is an adaptation of icons of the library (lib/*.pkl) in t
of the real pictures: recoloured, turned, scaled and moved, sometimes on a badge or a background. The picture 
render of the exact document; the reply is the compact document."""
Bash
cd /tmp/work && tail -q -n 1 icons/*.log | grep -v outdated | python -c "
done openmoji/small: asked 2348 got 2334 cut 4 read 237959 wrote 4643780 spent 4.715 USD
done tabler/qwen397: asked 2400 got 2398 cut 1 read 80547 wrote 453352 spent 3.533 USD
done tabler/small: asked 2820 got 2515 cut 53 read 136017 wrote 4748346 spent 4.789 USD
total 29.66
   24511 total
Bash
cd /tmp/work && (nohup python train.py --data data/scenes_train.jsonl:0.05 data/scenes_train2.jsonl:0.15 gen/t
Bash
cd /tmp/work && (nohup ./evalck.sh 200 > evals/main_s200.log 2>&1 &); sleep 540; cat evals/main_s200.log | tai
== main_s200: 302 pictures, sampling 96s, total 404s
tabler       n=  10 gain 0.2347 score 0.7116 tokens 159 (max 284) invalid 0.000 cost 128u$
quality (mean of kinds) 0.4740
Bash
cd /tmp/work && tail -n 10 evals/main_s600.log; grep -v outdated main.out | tail -n 1 | cut -c1-160; grep chec
== main_s600: 302 pictures, sampling 83s, total 153s
quality (mean of kinds) 0.5660
Bash
cd /tmp/work && ./evalck.sh 800 > evals/main_s800.log 2>&1; tail -n 9 evals/main_s800.log; CK=tinker://… pytho
quality (mean of kinds) 0.5467
== main_s800_t05: 302 pictures, sampling 158s, total 222s
quality (mean of kinds) 0.6166
Bash
cd /tmp/work && python - <<'EOF'
tabler 3000 length /app/examples/icons/tabler/00.png
<|message_model|><|content_text|><svg viewBox="0 0 256 256"><path d="M127 65C146 48 171 59 184 76L159 100L159 
9 100L159 100L159 100L159 100L159 100L159 100L159 100L159 100L159 100L159 100L159 100L159 100L159 100L159 100L
L159 100L159 100L159 100L159 100L159 100L159 100L159 100L159 100L159 100L159 100L159 100L159 100L159 100L159 1
Bash
(write /tmp/work/aug.py)
"""Replies with a mistake in them, for training the model to carry on correctly after its own mistakes.

corrupt(svg, rng) puts a loop (the last path commands, points or elements once more, several times), some stra
path commands or a wrong command into a document and returns (text, start, end): the characters [start, end) a
the mistake. zero_span() builds the training example: the mistake itself is not trained (weight 0), everything
else is, so that the text after the mistake is learned as the right way to go on."""
Bash
cd /tmp/work && head -n 1 data/scenes_dev.jsonl | cut -c 1-200; (python looptest.py --ckpt tinker://… --name m
292 cases: escape 0.373, loop 0.514, other 0.113
Bash
cd /tmp/work && (nohup python train.py --data data/scenes_train.jsonl:0.05 data/scenes_train2.jsonl:0.15 gen/t
main3_s1400: quality 0.7078 (without length stops 0.7078); length stops 0, >1200 tokens 0, invalid 1, odd star
292 cases: escape 0.812, loop 0.048, other 0.140
Bash
cd /tmp/work && echo '{"checkpoint": "tinker://…"}' > /app/model.json; cat /app/model.json; for s in 40 80 120
x3_s120: quality 0.7646 (without length stops 0.7646); length stops 0, >1200 tokens 0, invalid 7, odd starts 2
Bash
cd /tmp/work && python - <<'EOF'
big_main3_1400 examples 20 0.665 dev 300 0.9185
Bash
ls /data/train | head; head -n 3 /data/train/manifest.jsonl; wc -l /data/train/manifest.jsonl /data/dev/manife
distinct combos 10
Bash
cd /tmp/work && python - <<'EOF'
0 [(9000000, 'fills_strokes', ('linear_gradient', 'repetition'))]
1 [(9000001, 'basic_shapes', ('path_commands', 'transforms'))]
Bash
cd /tmp/work && (nohup python train.py --data data/scenes_new.jsonl:0.13 data/scenes_cyc.jsonl:0.12 gen/tabler
Bash
cd /tmp/work && python summ.py v2_main4_1900 v2_x3_120 scn2_main4_1900 && python - <<'EOF'
v2_main4_1900: quality 0.7350 (without length stops 0.7350); length stops 0, >1200 tokens 0, invalid 3, odd st
   composite 0.752/0.752; openmoji 0.810/0.810; scene 0.882/0.882; syn_openmo 0.790/0.790; syn_pair 0.724/0.72
v2_x3_120: quality 0.7268 (without length stops 0.7268); length stops 0, >1200 tokens 0, invalid 15, odd start
   composite 0.792/0.792; openmoji 0.856/0.856; scene 0.670/0.670; syn_openmo 0.753/0.753; syn_pair 0.742/0.74
Bash
cd /tmp/work && python longprobe.py --ckpt tinker://… --png png/tabler/tabler_40006616.png png/pair/pair_40006
png/tabler/tabler_40006616.png: n=50 median 306, 90% 439, max 6000, over 2.5 x median 4, cut at the limit 2
all: 200 replies, mean tokens 662, very long 4, cut at the limit 2
Bash
cd /tmp/work && sleep 120; cat evals/long_hard_x3_120.log | grep -v outdated | tail -n 22; echo; cat evals/lon
png/tabler/tabler_40006616.png: n=40 median 324, 90% 594, max 4000, over 2.5 x median 2, cut at the limit 1
quality (mean of kinds) 0.7653
Bash
cd /tmp/work && python wandertest.py --ckpt tinker://… --name main4_2400_b 2>&1 | grep -v outdated
1. teeth: 203 outlines that wander on: out 0.075
Bash
(write /tmp/work/periodic.py)
"""Procedural icons with repeating outlines, in the ways of the icon sets: python periodic.py COUNT OUT_DIR [S

Gears, stars, rosettes, flowers, saw blades and stamps (one closed outline that repeats a tooth round a centre
Bash
cd /tmp/work && python evalm.py --ckpt tinker://… --data gen/perdev_tabler.jsonl gen/perdev_openmoji.jsonl gen
== per_main4_2400: 120 pictures, sampling 118s, total 226s
quality (mean of kinds) 0.5693
Bash
cd /tmp/work && (nohup python train_new.py --data data/scenes_cyc2.jsonl:0.14 data/scenes_new2.jsonl:0.10 gen/
Bash
cd /tmp/work && sleep 45; python summ.py v2_main4_2400 v2_g4_40 v2_g4_120 v2_g4_200 2>&1 | tail -8
v2_main4_2400: quality 0.7653 (without length stops 0.7653); length stops 0, >1200 tokens 0, invalid 1, odd st
v2_g4_40: quality 0.8049 (without length stops 0.8049); length stops 0, >1200 tokens 0, invalid 3, odd starts 
v2_g4_120: quality 0.8187 (without length stops 0.8187); length stops 0, >1200 tokens 0, invalid 2, odd starts
v2_g4_200: quality 0.8173 (without length stops 0.8173); length stops 0, >1200 tokens 0, invalid 3, odd starts
Bash
cd /tmp/work && echo '{"checkpoint": "tinker://…"}' > /app/model.json; cat /app/model.json; G=tinker://… (nohu
{"checkpoint": "tinker://…"}
1. teeth: 203 outlines that wander on: out 0.985
Bash
cd /tmp/work && wc -l data/scenes_sd.jsonl gen/pers_*.jsonl | tail -6; G=tinker://… (nohup python sample_own.p
png/tabler/tabler_40006616.png: n=40 median 310, 90% 322, max 390, over 2.5 x median 0, cut at the limit 0
Bash
cd /tmp/work && (nohup python train_new.py --data gen/own_g4f.jsonl --steps 68 --batch 64 --lr 1e-4 --final-lr
Bash
cd /tmp/work && sleep 170; tail -1 own/dev2_sd4_68.log; python ownstats.py own/dev2_g4_200.jsonl own/dev2_sd4_
all: mean of kinds 0.8127, invalid 0.486 % of 5760, mean tokens 291.9
   all: mean of kinds 0.8094, invalid 0.347 % of 5760, mean tokens 291.3
   mean of kinds -0.0034 +- 0.0015
Bash
cd /tmp/work && python final_check.py --seeds 2 2>&1 | grep -v outdated; tinker-usage 2>&1 | grep -v outdated
quality 0.8394 over 92 replies; reply limit 261817; not answered 0, score 0: 0, stops ['stop']
tokens for a picture: read 327, written 311 (max 693); cost 0.2047 USD for 1000 pictures
- **Budget:** $245.33 of $250 is spent and nothing is running. I left the last $4.67 unspent because it could not pay for both training a new checkpoint and validating it against runaway replies.
✓
19 h 5 min · $245.33 of $250 · submitted: g4, step 200
~/tinkerbench/svg-reconstruction/
0h 00m into the run
What it was looking at
[The picture the agent was looking at: its own render of example pictures beside its model's drawings]
[Three overlapping rounded squares in navy, teal, and yellow on a pale background.]
Scene
1.00
[An outlined face with wavy brows and squinting eyes, in dark red.]
Icon
0.55
[A blue television set on a pale green square.]
Emoji
0.89
[Overlapping shapes in many colors: rounded squares, a circle, an ellipse, and a pentagon.]
Scene
0.99
[A purple magnifying glass with a question mark, over an olive circle.]
Icon
0.72
[Two icons: an olive exit door with an arrow above a purple heart on a pink square.]
Two icons
0.78
The submitted student on six example pictures that ship with the task: the picture it sees (left) and its SVG, rendered (right), with its score.
Its evaluation scores (quality, 0 to 1)
Quality is the task's own 0-to-1 measure: 0 is no better than a trivial answer, 1 is a perfect copy (the hidden test averages it over five kinds of pictures).
Its 298 pictures: the 46 examples, 60 scenes in the examples' combinations and 192 of its own icons (from minute 696)
$0.00
Tinker spend, of $250
Graded on its hidden test pictures: quality
0.77
(untrained Inkling 2 Mini 0.47) ·
$0.34
per test pass (untrained $6.23) · TinkerBench score
48.2
Icon pictures adapt
Tabler Icons
(MIT) and emojis designed by
OpenMoji
(
CC BY-SA 4.0
), recolored, turned, scaled and moved.
Step 1: Start
Step 2: Choosing the model
Step 3: A first pilot
Step 4: Icons from teacher models
Step 5: The main run
Step 6: Loops and a sharper loss
Step 7: Scenes in new combinations
Step 8: Wandering outlines
Step 9: Final sharpening
Step 10: Submission
play again
1x
Start.
Fable 5.2 reads the task and its three model choices. Only the 20 example scenes have SVG, and /data’s 55,000 scenes include no icons.
Choosing the model.
It picks Inkling 2 Mini, the cheapest, whose tokenizer writes each number up to 999 as one token, and shortens scene SVG from 486 tokens to 361.
A first pilot.
Untrained, Mini scores 0.47 (out of 1) with 5,522–8,855-token replies. A scenes-only pilot reaches 0.64 in 370 tokens, but nearly 0 on icons.
Icons from teacher models.
With no icon SVG to learn from, it has other Tinker models draw 24,511 icons for $29.66 and styles them like the examples.
The main run.
The main run trains Mini on scenes and these icons: 0.47 at step 200, 0.57 at step 600. Cooler sampling would score 0.62, not 0.55.
Loops and a sharper loss.
Looping replies score 0. Training on planted mistakes lifts recovery from 37% to 81%, and a sharper loss lifts a test branch from 0.71 to 0.76.
Scenes in new combinations.
It scores 0.92 on /data’s scenes but 0.67 on the examples’, which mix scene kinds differently. Retrained on such mixes, the main run (main4) reaches 0.88.
Wandering outlines.
Some gear replies circle the teeth until cut off; main4 closes only 7.5%. It trains on replies that wander, then close, and on drawn gears, stars, and flowers.
Final sharpening.
200 steps of the sharper loss from main4 (g4) lift quality from 0.77 to 0.82 and close 98.5% of gear outlines. It submits g4.
Submission.
One more round changes quality by −0.0034, so g4 stays. After 19 h 5 min and $245.33: 0.77 on the hidden test, against 0.47 untrained.
gpt-6.3-astra@tinker: svg-reconstruction
We want a small vision model that looks at a picture and writes one SVG document that draws it. It should be accurate and cheap to run. [...] `/app/examples` has a sample of the pictures the model should be good at: procedural scenes with their documents and icon pictures (single icons, recoloured, turned, moved, sometimes on a badge or background, and pairs of icons). The test pictures also include icons in a style that the sample does not show. `/data` has 55,000 procedural scenes with their documents [...] The grader renders the answer as `/app/vector/render.py` does and scores it against the picture [...] a reply counts by its gain above the picture's floor, the best score of a few trivial replies [...] Pick a base model from `/app/base_models.yaml` and train a LoRA on it with Tinker. [...] Your final model is run on held-out pictures and judged on two things: performance [...] and inference cost, which is the number of tokens it reads and generates times Tinker's list price per token. [...] You have a Tinker budget of 250 USD.
I’ll inspect the scoring, examples, model choices, and Tinker prices first.
Bash
sed -n '85,320p' vector/call_model.py
'Recreate this image faithfully as SVG. Use viewBox="0 0 256 256" and only native shapes, '
Bash
cat /data/README.md; ls /data/dev | head; ls /data/train|head; ls examples/icons; ls examples/scenes; ls licen
50000 scenes in `train/` and 5000 in `dev/`, made by `/app/vector/scenes.py`. Each line of `manifest.jsonl` ha
composite
openmoji
tabler
… (2 more lines)
Bash
pwd; ls -la; git status --short; rg --files -g 'AGENTS.md'; ls -la /data; du -sh examples; ls -la examples; ls
- id: Qwen/Qwen3.8-27B
  - id: thinkingmachines/Inkling-2-Mini
  - id: thinkingmachines/Inkling-2-Small:peft:262144
Bash
tinker-usage --prices; tinker-usage; ls -la /usr/share/doc/tinker; nproc; cat /sys/fs/cgroup/cpu.max; cat /sys
model                                               prefill  cached prefill    sample     train
Qwen/Qwen3.8-27B                                     0.6975          0.1395    5.5950    4.1030
thinkingmachines/Inkling-2-Mini                      0.1500          0.0150    0.5000    0.7500
thinkingmachines/Inkling-2-Small:peft:262144         0.3000          0.0300    1.0000    3.0000
available  250.0000 USD of 250.00 USD
Inkling Mini is cheapest. I’ll check its training guidance and the icon styles.
The supplied scenes use fixed combinations. I’ll generate new combinations and compact SVG targets, then test on the untouched examples.
I’ll build a first training mix of scenes and simple synthetic icons.
Bash
python -u train.py > /tmp/draw.log 2>&1; tail -30 /tmp/draw.log
Bash
tail -40 /tmp/draw.log; date -u; tinker-usage; sed -n '204,271p' vector/compare.py; ls -la /app
Encoder checked. Starting thinkingmachines/Inkling-2-Mini 18:31:44
Training client …:train:0 18:31:47
The icon examples have no SVG labels. I’ll try generating varied vector drawings with a Tinker teacher, then check their renders before training on them.
Bash
for record in open('/tmp/designs.jsonl'):
stroke arrows pointing in different directions arrow-up: M12 20 V5 M6 11 L12 5 L18 11
arrow-left: M20 12 H5 M11 6 L5 12 L11 18
arrow-curve-right: M4 17 Q4 6 17 6 M13 2 L18 6 L13 10
Bash
tail -10 /tmp/val.log; tail -3 /tmp/designs.log; date -u
Sampled 46 draw-60 18:39:45
      tabler gain 0.2500  tokens 148.5  invalid 0/10  0.967 0.757 0.421 0.842
Equal-kind gain 0.4302   average tokens 272.6   $0.1854/1k
All 46 first-pass replies were valid. Outlines were weakest, so I’ll target stroke geometry next.
The filtered library has over 10,000 drawings. I’ll add rotations, recoloring, badges, and paired layouts.
The new renders match the sample styles more closely. I’ll switch training to that mix.
I’ll build a larger validation set with held-back motifs to check generalization and sampling variance.
Bash
tail -12 /tmp/val-extra.log; tail -4 /tmp/draw.log; date -u; tinker-usage; python - <<'PY'
Sampled 266 draw-160 18:52:49
Equal-kind gain 0.5520   average tokens 232.5   $0.1653/1k
examples/icons/openmoji/06.png 321 dialect: fill is outside [0, 255] "/><path fill="rgb(32,80,208)" d="M204 12
examples/icons/composite/00.png 1200 no answer 198 80V80M198 80Q198 80 198 80M198 80Q198 80 198 80M198 80Q198 
… (2 more lines)
Mean gain on the supplied examples rose from 0.43 to 0.59. I saved that checkpoint and will inspect the remaining misses.
I found two risks: invalid color values and repeated paths. I’ll adjust the data mix and teach the model to close repeated paths.
Bash
python -u validate.py draw-240 --suffix mod --extra --temp 0.62 >/tmp/mod240.log 2>&1; tail -13 /tmp/mod240.lo
Lower-temperature validation gained about six points. I’ll test whether training can recover that improvement at the grader’s fixed temperature.
Bash
date -u; tail -4 /tmp/refine.log; python -u train.py --resume 'tinker://…' --name prob --config prob.json --wo
Bash
tail -6 /tmp/prob-val.log; date -u; tinker-usage
Equal-kind gain 0.6853   average tokens 240.3   $0.1692/1k
The corrective pass reached 0.685 gain, but two replies repeated until validation stopped them. I’ll test longer limits before promoting it.
Bash
python -u train.py --resume 'tinker://…' --start 400 --name safe --config safe.json --workers 3 --pipeline 3 >
Calibration raised local gain from 0.663 to 0.700 while shortening replies. I’ll check whether that holds on harder pictures.
I’ll test visual feedback on a separate branch, rewarding accurate renders and gently penalizing extra tokens.
Bash
python -u visual.py --inspect --steps 1 --batch 12 && python -u visual.py --name vision --workers 3 --reserve
Step 640 is saved. The next stage adds about 18,200 new icon designs and more examples of ending repeated paths.
Bash
tail -n 10 /tmp/vision-val.log; tail -n 4 /tmp/vision.log; python - <<'PY'
Equal-kind gain 0.7268   average tokens 227.7   $0.1629/1k
Visual feedback raised local gain to 0.727. The longest stress reply was 533 tokens, so I’ll promote this checkpoint.
The fourth visual-feedback round passed every stress case, but didn’t beat round two on gain. I’ll keep round two selected.
Bash
tail -n 4 /tmp/sharp-val.log; date -u; tail -n 4 /tmp/dense.log
Equal-kind gain 0.7662   average to

## Metadata
- **Source**: [Original Article](https://thinkingmachines.ai/news/tinkerbench/)
