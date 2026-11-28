---
title: 'OpenAI now watermarks text: math barely takes it, edits erase it'
description: 'EU rules pushed OpenAI to watermark ChatGPT text. Math is hard to mark. Swapping 25% of words drops detection from 92% to 17%.'
pubDate: '2026-10-15'
heroImage: '../../assets/cover-openai-text-watermark-math-editing-en.jpg'
tags: ['LLM', '产品']
lang: en
translationKey: 'openai-text-watermark-math-editing'
---

> Source: [Our approach to EU text provenance rules](https://openai.com/index/eu-text-provenance/) (OpenAI, Oct 5 2026)
> Technical report: [textGrain: Entropy-Calibrated Watermarking for Language Model Text](https://cdn.openai.com/pdf/e9508624-d767-41b6-a26d-e34ca798ada6/textgrain-entropy-calibrated-watermarking-for-language-model-text.pdf)

On October 5, OpenAI announced it would start watermarking text. The reason is direct. Article 50 of the EU AI Act has applied since August 2. It requires providers of generative AI to mark generated text in a form that machines can read and that can be detected.

The arrangement has three parts. ChatGPT and Codex inside the EU will, over the coming weeks, add an invisible watermark to text by default. API customers worldwide can turn it on themselves. It is off by default. The detector is open only to researchers and organizations that have been approved. It is not open to the public.

What is most worth reading in the announcement is that OpenAI laid the limits out itself. **Math is hard to watermark. After editing, detection falls sharply.** Neither point is a matter of engineering that has not been tuned yet. Both follow from how a text watermark works.

## The numbers OpenAI published

![OpenAI's detection rates: shorter, stricter, more edited means harder to detect](../../assets/inline-openai-text-watermark-math-editing-01-en.jpg)

All of the numbers below were measured at a target false-positive rate of 1%. That means, out of every 100 passages a person wrote, about 1 would be wrongly flagged as watermarked.

On length, for answers in psychology, a passage of 200 tokens was detected about 80% of the time, and a passage of 400 tokens about 95%. On topic, detection for math was substantially lower. The original post shows this only in a chart, with no number in the text, so I will not invent one. On editing, an unedited passage of 400 tokens was detected about 92% of the time. Swapping 10% of the words for synonyms dropped that to 66%. Swapping 25% left 17%.

Put plainly, **a passage that was caught about nine times out of ten is caught fewer than two times out of ten, once a quarter of its words change.**

## Why math resists: there is no randomness to borrow

To see why, you need to know how a watermark gets into text.

A language model writes one token at a time. At each step it assigns probabilities to the candidate words, then draws one according to those probabilities. A watermark **uses a secret key to quietly steer that draw**. When several words would all fit, it nudges the choice toward one of them. Each word looks normal on its own. Across a passage, the choices line up with the key in a statistical way. A detector holding the same key can measure that.

![Why math resists watermarks: no randomness to borrow](../../assets/inline-openai-text-watermark-math-editing-02-en.jpg)

The catch is the premise that several words would all fit.

In a psychology explanation, the phrase about long-term stress making people feel a certain way can continue with feel, become, more, or struggle. The model was going to pick among them at random anyway. The watermark borrows that randomness, and a reader notices nothing. In a derivation, "2x + 6 = 12, so x =" can only continue with 3. The watermark cannot touch it. If it does, the answer is wrong.

The technical report states this precisely. textGrain uses a parameter, β, to cap what fraction of each step's randomness, its entropy, may be spent on the watermark. The report shows that the dependence between the word chosen and the key equals exactly the entropy that was removed. So **where a step's entropy is near zero, any fraction of it is still near zero, and so is the signal you can hide there.**

Derivations, formulas, code, proper names, and fixed formats are full of steps whose entropy is near zero. Fewer positions that can carry a signal means less evidence in a passage of the same length, and detection is lower.

The help center says it more bluntly. Even if not a word is changed, detection is not guaranteed in text where there is little room to choose different words. The EU code of practice simply exempts two kinds of content. Text under 200 tokens, and snippets of code.

## Why a small edit does so much: one word breaks a run

The second problem is editing. Swapping 10% of the words costs 26 points of detection, which looks out of proportion. A detail in the technical report explains it.

![Change one word, break more than one position](../../assets/inline-openai-text-watermark-math-editing-03-en.jpg)

At each position, the keyed randomness textGrain uses is computed from the key plus the preceding tokens. At detection time, the detector recomputes that randomness the same way, position by position, and checks whether the word that was chosen matches. It adds the scores, and compares the total with the level you would expect if there were no watermark.

So changing one word breaks more than that one position. The edited word no longer carries a signal. The next few positions now have a different preceding context, so the randomness computed for them changes, and the original signal no longer matches.

Editing 10% of the words can wipe out far more than 10% of the positions that score. If the total falls short of the threshold, the detector can only say it did not detect a watermark. This is my plain reading of the mechanism. OpenAI did not break those numbers down this way. The direction is consistent.

There are also more thorough ways around it. Back in 2024, OpenAI said that global rewriting, such as translating into another language and translating back, or having another model rewrite the passage, makes the watermark easy to get around.

## Who actually gets caught

Put the limits together, and the result is a little ironic.

![Who the watermark catches: mostly people who change nothing](../../assets/inline-openai-text-watermark-math-editing-04-en.jpg)

Open-ended writing pasted as it is, such as an essay, an email, or a review, is likely to be caught. Constrained content pasted as it is, such as math, code, and a short answer, is much harder. Snippets of code are not even required to carry a watermark under the EU code. Anything reworded by about a quarter, translated, or polished by another model is rarely caught.

What the watermark mostly catches is **people who paste a long ChatGPT answer word for word**. Someone who actually wants to hide the trace only needs to change about a fifth to a third of the words.

OpenAI lists five things a watermark cannot tell you. Anyone who wants to make a decision with it should read them.

1. It does not measure how much a person contributed.
2. It does not establish who owns it, or who is responsible.
3. It does not identify who generated it.
4. It does not say whether the content is true.
5. **No detected watermark does not prove a person wrote it.** The text may be too short, edited, or translated. It may come from a model that is not supported, from a version before the watermark, or from another company.

## From 99.9% to 17%

There is a backstory.

In August 2024, the Wall Street Journal reported that OpenAI already had a working text watermark. Internal documents called it 99.9% effective when enough new text was generated. It had sat unreleased for about a year. Two numbers stood out. Nearly 30% of loyal users said they would use ChatGPT less if it watermarked and a rival did not. 69% worried that anti-cheating technology would lead to false accusations.

OpenAI's public reasons at the time were that a global rewrite made it easy to get around, and that it could stigmatize people who are not native speakers of English and who use AI as a writing tool.

Two years later, the watermark shipped. What pushed it was the law, not a breakthrough in the technique. The way it shipped shows restraint at every turn. It is on by default only in the EU. The detector is not public. A large part of the announcement explains what the watermark cannot tell you.

99.9% and 17% do not contradict each other. The first is the ideal case, long enough and untouched. The second is what happens after a light edit in real use. **Publishing the curve under real conditions is far more useful than the 99.9% headline.**

## My take

First, a watermark is a tool for compliance. It is not a lie detector. The question it can answer is narrow. Does this text carry a statistical trace left by an OpenAI model? It cannot answer whether this is cheating, whether this is plagiarism, or how much AI a person used.

Second, it is weakest exactly where people most want to use it. Teachers most want to check homework in math and in programming. Those are exactly the kinds with the weakest signal. Snippets of code are exempt in the EU altogether.

Third, a 1% false-positive rate adds up at scale. A school that collects 10,000 assignments written by people in a term would wrongly flag about 100 of them, at 1%. That is why OpenAI is not making the detector public. It is the same risk I wrote about when a 45-year-old paper was flagged as AI.

Fourth, "not detected" carries almost no information. Too short, edited, translated, or another model. Any one of these defeats it. Treating "not detected" as "a person wrote this" is as risky as treating "detected" as "cheating."

Fifth, text will always be the weakest layer of tracing where content came from. Images and audio can carry both C2PA metadata and a SynthID watermark, so the watermark remains when the metadata is stripped. Plain text cannot carry metadata, so it relies on the watermark alone, and the watermark relies on randomness in the choice of words. The EU code asks for at least two techniques, and lets free-form text use only one. That concedes the point.

The more meaningful direction is the one OpenAI mentions at the end. Telling assistance apart from authorship. Almost any text today may have been touched by AI, so the question of whether there is a trace is becoming the wrong question.

## What this means for different roles

Teachers and reviewers should not treat a watermark result as evidence. At most it is a lead. For math and programming, assess the process. Have the student explain the reasoning aloud, derive it on the spot, or fix a solution that has a flaw. AI cannot do these in the student's place, and no detector is needed.

Developers and API customers who serve the EU and need to comply should turn it on. The cost is close to zero. Across eight benchmarks, OpenAI saw little difference with or without the watermark. On GPQA Diamond the scores were 94.44% and 93.94%. Do not promise your users that you can identify content generated by AI. The signal is weak to begin with when the product generates code.

For people who write, being flagged does not mean you copied. Not being flagged does not mean you are safe. What can actually show the work is yours is the process. Drafts, a history of versions, notes on the thinking. No watermark can give you those.

## Closing

A text watermark hides its signal in the freedom to choose words. The more freedom, the more room to hide a signal. The less freedom, the less room. Math has no such freedom, so nothing fits. Editing redistributes that freedom, so the signal washes out.

The most honest thing OpenAI did here was to draw that curve. Once you understand it, you will not expect text watermarks to do what they cannot. **They let people who comply show that they comply. They cannot make it impossible for someone who wants to hide.**

## Related posts

- [[ai-proof-human|When a 45-year-old paper is flagged as AI]]
- [[chatgpt-critical-thinking-students|ChatGPT Improves Answers; Critical Thinking Widens Ideas]]
- [[ai-code-review-ratio|How much AI-written code should you review? Go by risk]]
