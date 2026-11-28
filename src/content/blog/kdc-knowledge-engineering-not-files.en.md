---
title: "Software Is Not Files: Finding Materials ≠ Having Knowledge"
description: "A high score on a stale refund policy still gave the wrong answer. Finding the file is not the same as having knowledge you can use now."
pubDate: '2026-08-26'
heroImage: '../../assets/cover-kdc-knowledge-engineering-not-files-en.jpg'
tags: ['LLM', '工程', 'Agent']
lang: en
translationKey: 'kdc-knowledge-engineering-not-files'
---

In many enterprise AI projects, building a knowledge base means this pipeline. Upload the files. Parse them. Cut them into chunks. Turn the chunks into vectors. Search by similarity. Inject what you found into the context. Then generate an answer.

When the chain runs through, the team says the knowledge base is done. [Part two of Xiao Bo's KDC series for vivo, on InfoQ](https://www.infoq.cn/article/N43yEF08JflwxI0S0Uec) uses a support case to draw a sharper line. **Materials can be found. That is not the same as the system knowing something.**

## The counterexample: retrieval succeeded, and the answer was wrong

![Stack of outdated policy docs](../../assets/inline-kdc-knowledge-engineering-not-files-01.jpg)

A user asks a support agent. They bought during a promotion. The item has not shipped. Will they be charged a fee if they cancel?

The system retrieves a refund policy that looks highly relevant. A promotional order incurs a service fee if it is cancelled. The retrieval score is high. The cited span fits the question. The model answers faithfully from that span.

**The answer is wrong.**

What came back is a **policy from six months ago**. The new policy removed that fee. The old PDF is still in the shared folder, and it is still in the vector index. The titles are similar. The old text even matches the user's question more closely, in the space of the embeddings.

From the point of view of RAG, nothing obviously broke. Parsing, chunking, embedding, retrieval, and generation all worked. The system found relevant **material**. It did not find **knowledge that can be used for the decision in front of it**.

![Knowledge objects and maturity stages](../../assets/inline-kdc-knowledge-engineering-not-files-03.jpg)

## The words "knowledge base" hide different problems

A file system handles storage and who may open a file. Search helps a person find material. Vector retrieval finds chunks that are close in meaning. RAG puts material into the model's context. All of these take part in a knowledge system. None of them, alone, answers the questions that matter. Who is the source? Is this still valid? What validation happened? Does it conflict with another source? Which objects, which times, and which business conditions does it apply to? Can it be used for this judgment, especially when the impact is high?

![RAG as a local mechanism](../../assets/inline-kdc-knowledge-engineering-not-files-04.jpg)

When the old policy is retrieved, recall did its job. What is missing is a judgment of version, a check of validity, a way to handle conflict, and a boundary of where it applies. Blaming the line "RAG is inaccurate" hides the work of governance.

## A representation is not knowledge

KDC continues the chain from the first part.

```
Reality → reality model → representation
```

A database, a document, an API, an event, a log, a vector, a graph, and the context inside a model are all **representations**. They can carry knowledge. **A representation does not become knowledge on its own.**

A few common mix-ups belong in one place.

| Often mistaken for knowledge | What it actually is |
|------------------------------|---------------------|
| PDF | A document format — policy, expired rule, draft, or noise |
| DB row | A fact record; without version and scope, `refund_fee=0` may not apply to this order |
| Vectors / embeddings | Similarity encoding — not authority, validity, or conflict state |
| RAG chunk | Context for this retrieval — “possibly relevant,” not “verified” |
| Knowledge graph | Structured relations without provenance are still data |
| Memory | Historical signal; “used to prefer small phones” may not be current preference |

File, then text, then vector, then context. That is only a change in the shape of the representation. **Changing the format does not create a cognitive artifact.**

![Starting with a Knowledge Card](../../assets/inline-kdc-knowledge-engineering-not-files-05.jpg)

## How KDC defines knowledge

The definition KDC uses, the one you can operate with, is this.

> **Knowledge** is a **cognitive artifact** that has been validated, can be used again, and reduces uncertainty in prediction, reasoning, a decision, or an action.

Four parts are not optional.

1. **It is a cognitive artifact.** That is a grasp of facts, rules, methods, experience, constraints, and relations. It is not the raw data itself.
2. **It has been validated.** Evidence, practice, a rule, a consensus, or a person confirming it. Fluency, a high similarity score, or a lot of forwarding are not validation.
3. **It can be used again.** Under conditions that have been stated, a later task can cite it. Knowledge without a boundary is the kind that gets reused in the wrong scene.
4. **It reduces uncertainty.** Later judgments guess a little less. Content that can be stored, retrieved, and shown, but that cannot support any judgment, is weak as engineering.

## Maturity: not only yes or no

![Knowledge versioning and governance](../../assets/inline-kdc-knowledge-engineering-not-files-02.jpg)

A model keeps producing summaries, guesses, and suggestions. The business keeps changing. Demanding that everything be final before it is stored is unrealistic. Writing a model's output straight into a knowledge base is dangerous in the same way.

KDC uses **knowledge maturity**.

```
Hypothesis → Candidate Knowledge → Verified Knowledge → Canonical Knowledge
```

This chain **can move backward**. New evidence can overturn knowledge that was already verified. A change in reality can expire the content. A conflict can block use for a while.

In the opening case, the old policy did not vanish. It remains historical material, useful for orders from the past. For a **refund judgment now**, it should be marked expired, or marked as replaced. It should not enter the context with the same weight as the policy that is live.

Maturity changes what the system does. A hypothesis triggers search and a check. A candidate can enter reasoning where the risk is low. What has been verified can support a stable decision. An action with high risk may need stronger evidence, and a person to sign off.

## A knowledge object: once it is in the software, it has to be governable

After the definition, engineering still has to handle identity, citation, a trail back to the source, and how the thing changes.

KDC calls this a **knowledge object**. It is a bundle of responsibilities that should not stay unspoken. Identity, source, meaning, context, evidence, version, and maturity. Also the state of any conflict, the lifecycle, who owns it, and who may use it.

For a refund, do not store only the sentence that a promotional order incurs a service fee. Also track which version it is, who published it, when it takes effect, which promotions it covers, which newer policy it conflicts with, and whether it still applies.

Turning it into an object is not about wrapping a clause in heavy JSON. It lets the runtime answer three things. **What is known. Why it is believed. Whether it applies to this task.**

## Where RAG belongs

Saying where knowledge stops does not weaken RAG. It tells you where to use it.

RAG is good at a few jobs. Recalling relevant material from a large body of text. Assembling private material, or material that is new, into the context. Showing a span that can be cited. Reducing the risk that the model answers only from what it memorized in its parameters.

A full knowledge system still has to handle other things. Whether the source can be trusted. Whether the version is valid. Whether several sources conflict. How mature the content is. Where the permission boundary sits. Which conclusions used this piece. Whether feedback from the world confirmed it or overturned it.

In KDC, RAG is a **local mechanism in the flow of knowledge, or in the runtime**. It recalls material and assembles context. It works next to search, graphs, rules, document management, and a person reviewing. **It should not own the whole lifecycle by itself.**

The failure at the start is more precise than "retrieval failed." Recall used similarity alone. Before and after the retrieval, nothing filtered by version, by whether it was still in force, by conflict, or by where it applies. The repair is not only a change to chunk size and to thresholds. Add identity, the line of versions, the authority of the source, whether it is in effect, and a workflow for validation.

## A practical start: one Knowledge Card

You do not need a full platform first. You also should not turn every piece of data into knowledge. Start with one piece of content. It gets used again and again. It shapes an important judgment. It hurts when it is wrong. A refund rule, a condition for approval, a risk in a contract, a lesson from a project, or a preference of a customer.

Ask six questions.

1. Are the source and the owner clear?
2. What evidence, rule, practice, or feedback supports it?
3. Which situations does it apply to, and where does it not?
4. Is it a hypothesis, a candidate, verified, or canonical?
5. Are version, expiry, and conflict handling in place?
6. Will it be used again, and will it reduce uncertainty?

Then pick one of three. **Make it an object** when the value is high or the risk is high, and put it on a lifecycle. **Keep it as a source** when the material is valuable but the cognition is not stable yet. **Leave it out for now** when the cost of governing it is larger than the benefit of using it again.

The value of a Knowledge Card is not the table. It rewrites "we have this file" into "the system knows this, believes it for this reason, and may use it when these conditions hold."

## What this means for you

Enterprise AI still needs files, databases, vector search, graphs, and RAG. The question was never whether to use them. The question is whether to **stretch a local mechanism until it is treated as a whole architecture for knowledge.**

```
Found material ≠ acquired knowledge
Relevant chunk ≠ reliable basis
In context ≠ safe to act on
```

KDC is not a request to make everything complex. It asks the cognition that is valuable, reused, and risky to carry a minimum of source, evidence, version, maturity, and lifecycle. Only then can the system know **what it currently knows**, and which content **must not be treated as knowledge yet**.

Once knowledge can be cited, the next question is judgment, and the governance of action. How a call to a tool stops being "the model wanted to" and becomes a business capability that can be explained and audited. That is part three of the series.

---

**Source:** [InfoQ — Software Is Not Files: KDC’s Knowledge Engineering Thesis](https://www.infoq.cn/article/N43yEF08JflwxI0S0Uec)

## Related posts

- [[stack-overflow-ai-context-architecture-build-buy|Stack Overflow on AI context architecture]]
- [[hello-world|An agent-friendly blog]]
- [[learn-by-scraping|Learn a new field by scraping it first]]
- [[deepseek-engram-conditional-memory|DeepSeek Engram: conditional memory]]
