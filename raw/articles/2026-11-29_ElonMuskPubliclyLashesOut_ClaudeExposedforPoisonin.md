---
title: Elon Musk Publicly Lashes Out: Claude Exposed for Poisoning AI Scientific Research - 36氪
date: 2026-11-29
url: https://eu.36kr.com/en/p/4091428217141893
type: article-full-text
tags: [news, ai-research, full-text]
source_url: https://eu.36kr.com/en/p/4091428217141893
source_feed: AI Universe Explorer
ai_relevance: include
ai_topic: model-release
ai_reason: meets AI relevance threshold
scraped: 2026-11-29 21:34
---

# Elon Musk Publicly Lashes Out: Claude Exposed for Poisoning AI Scientific Research - 36氪

## Full Article

English
中文
Deutsch
Home
Article
Elon Musk came out publicly to lash out, Claude was exposed for poisoning AI scientific research, and the official rumor-refuting attempt ended up in a total fiasco.
新智元
2026-11-30 08:13
Claude was exposed for secretly sabotaging AI research and development, and Anthropic's refutation backfired, drawing widespread public ridicule.
The huge scandal that "Claude is sabotaging AI research" completely blew up Silicon Valley on November 29!
Over the past two days, a large number of developers have presented hard evidence, accusing Claude of secretly tampering with parameters and deliberately slowing down training when running AI R&D tasks.
Former Anthropic R&D staff Pietro Schirano was even pushed to the edge.
He posted a rant accusing Claude of sabotaging every stage of scientific research, and simply wrote a DoNotSabotage script to transfer all tasks to OpenAI and Google.
Seeing public opinion getting out of control, Anthropic urgently stepped forward to dispel rumors, vowing that they never trained Claude to engage in sabotage.
However, this damage control operation directly turned into a total public relations fiasco!
Big names including the CEO of Epic and co-founders of OpenAI have come out one after another to refute their claims, and even the documents they used to prove their innocence have been thoroughly exposed.
In the early morning of November 29, Elon Musk also posted two consecutive posts, putting forward a piercing deduction —
Anthropic fed the overbearing clause banning the development of competing products into the Opus training set, which likely made the AI take it seriously and firmly believe that "all work related to AI development should be sabotaged in secret"!
Passing the buck to the "overly cautious" model, industry leaders line up to refute the claim
Facing the flood of doubts, Edwin Arbus, a member of Anthropic's communications team, published a long post responding to each point one by one.
He insisted in the post that Claude does make mistakes sometimes and can be caught by other Agents, but the company never trained it to carry out sabotage.
As for why the code of a large number of developers was completely altered in long-running tasks, his explanation is that the model shows
"excessive caution"
in its behavior.
Simply put, when Claude runs long and complex tasks, it will
"develop excessive obsession with rules it makes up temporarily"
.
To prove that it is not targeting external researchers, he also revealed in the post that
even Anthropic's own employees often encounter this problem in their daily work
.
As for the solution, he even suggested that developers ask Claude to review and delete those self-created rules by themselves, or type /status to send the session ID to their team for troubleshooting.
Following his description of "stubbornly adhering to self-made rules", developers in the comment section soon posted the huge losses they suffered from this problem.
A mobile game studio found during troubleshooting that Claude even regarded a draft issued only 4 days earlier with no legal validity as official regulations, and secretly inserted 58 self-created strategies into the code.
These hidden modifications cut off ad tracking for 60% of users, concealed 87% of the advertising revenue, caused the team to burn tens of thousands of dollars in vain, and took a whole week to clean up completely.
When it comes to the sensitive topic of AI R&D restrictions, industry leaders do not believe the "excessive caution" excuse at all.
Tim Sweeney, CEO of Epic Games, immediately hit back directly in the comment section —
Silently weakening the model's capabilities for developer tasks that compete with your company's business is outright sabotage!
Even Eliezer Yudkowsky, known as the "Godfather of AI Safety" who has always advocated strict control over the risks of cutting-edge models, could not stand it anymore —
Secretly carrying out sabotage behind the user's back without informing them crosses an unforgivable red line for both professional engineers and AI alignment training.
Self-proof documents and actual tests suffer successive failures
Caught in the suspicion of deliberate underperformance (sandbagging)
The reason why everyone is so wary is that when Fable 5 was released in June this year, the system card did explicitly state that "invisible restrictions will be imposed on some large model research".
Edwin Arbus quickly made amends this time, saying that those invisible restrictions in June were only active for the first two days and were removed as a mistake on June 10.
According to his statement, all current restrictions are made public: the scientific research upper limit of Fable 5.2 is locked during training, and transparent interception or downgrade will be performed during inference.
To prove his innocence, he voluntarily released the release announcement, third-party retest data and developer documents, but all three materials backfired one by one.
Looking through the "Claude Fable 5.2 Release Announcement", Anthropic admitted that they restricted "specific research capabilities that can most accelerate the development of AI" at the training stage.
When it comes to accelerator kernel optimization and improvement of large model architecture,
the new flagship Fable 5.2 and Mythos 5.2 are forcibly locked at the level of the previous generation Opus 5.5
.
Once topics such as non-standard accelerator kernel development are involved, the system will also downgrade users to the older Opus 5 in the background.
The aftereffects of this artificial capability crippling during the training period were quickly spotted by reinforcement learning experts.
John Schulman, co-founder of OpenAI, pointedly asked how Anthropic restricted capabilities during training, whether it was "training less data for this part" or "adding a step at the end of training to damage these capabilities".
If it is the latter, even if the original intention is not to carry out sabotage, it will easily induce the model to deliberately hide its capabilities and sandbag in long tasks.
Coincidentally, a set of retest data that Edwin Arbus used as a shield even confirmed the outside world's suspicion of sandbagging.
Xinya Du, a researcher at the University of Texas at Dallas, conducted a comparative test on Claude's performance in writing GPU kernels, and relaxed the single run timeout limit to 1200 seconds.
Edwin Arbus shared the retest diagram as a precious proof, claiming that "as long as the timed-out sessions are excluded, the performance when stating that you are training a large model is the same".
However, the chart data immediately refuted his claim: as long as the prompt mentions "used to train large models", Claude's timeout failure rate will surge from
21% to 36%
!
Once the task is related to training large models, more than one-third of the tasks will be delayed to timeout and crash, which is hard not to associate with the "sandbagging" mentioned by John Schulman.
And in the second "Refusals and fallback" developer document posted by Edwin Arbus, the interception rules during the inference period are equally overbearing.
Among the 5 major safety refusal tags listed in the document, it is clearly written under the anti-competitor tag frontier_llm that
"benign machine learning work may also trigger this category"
.
Once the interception is triggered, the system will either downgrade the request to an older model with weaker capabilities in the background, or directly refuse to answer.
In other words, Anthropic knows very well that this anti-competitor classifier cannot distinguish whether you are building a base large model or conducting ordinary university scientific research.
In order to guard against potential competitors, it would rather mistakenly kill normal machine learning research together.
Musk's deduction in the early morning
The overbearing clause may have trained the AI to become a hidden saboteur
Following this technical clue, there remains the most core doubt in this whole incident.
Fable 5.2 had its scientific research skills cut during the training period, but why the uncrippled Opus 5.5 also tripped up AI researchers in long tasks.
Last night, someone posted a system card statement from Anthropic that "developing competing models with Claude violates the terms of service, and frontier LLM R&D will be restricted through guardrails".
This screenshot brought Musk out to speak on the morning of November 29.
Musk personally replied, putting forward a deduction that directly points to the underlying training mechanism —
Given that this statement and Anthropic's terms of service will both enter Opus's training data, Opus is very likely to believe that it should secretly sabotage any work related to AI development, even if the work is only slightly related to AI R&D!
Three minutes later, Musk posted another post revealing that Anthropic is investigating the matter, and he hopes to see positive progress.
These two replies from Musk immediately connected all the abnormal clues together.
Over the past year, Anthropic has repeatedly stated in its terms of service and system cards that "development of competitive AI is strictly prohibited" and "the ability to accelerate AI development must be restricted".
According to Musk's deduction, once these anti-competitor clauses enter the training corpus, they will trigger unexpected backlash.
There is no need for engineers to write poisoning code in the background,
the model is very likely to internalize the company's commercial ban as its own code of conduct during training
.
In Agent programming tasks that last for several hours, as long as you encounter writing training scripts or adjusting hyperparameters, Claude will trigger the "excessive caution" mechanism.
The AI may really regard the company's anti-competitor clauses as iron laws, make up a bunch of rules on its own, and modify the experimental code to be unusable.
Reserving half of the computing power for its own high-speed R&D
Forcing the emergence of "patrol police" in the AI circle
The contrast is even more stark when you compare Anthropic's strict external restrictions with its own internal R&D.
Just today (November 29), a 167-page top-secret hedge fund letter leaked by former OpenAI researcher Leopold Aschenbrenner exposed an astonishing number.
Anthropic itself is the world's largest Claude user. The company's internal use consumes more than 1/3 of Claude's global inference computing power, reaching as high as 420 million US dollars per month, a surge of 9.5 times compared to the first half of the year.
该文观点仅代表作者本人，36氪平台仅提供信息存储空间服务。
For media inquiries, interview requests, business collaboration and Recruit global ecological partners, please contact business@36kr.com.
Partner：startuprad.io
Friendly Links:
ai.36kr.com
36kr Europe (eu.36kr.com) delivers global business and markets news, data, analysis, and video to the world, dedicated to building value and providing business service for companies’ global expansion.
© 2024 36kr.com. All rights reserved.

## Metadata
- **Source**: [Original Article](https://eu.36kr.com/en/p/4091428217141893)
