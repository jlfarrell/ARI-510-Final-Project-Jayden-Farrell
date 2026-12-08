# Does the reply address the homeowner's request?

Version 1.1 - Potato instructions updated October 8, 2026. Human calibration is pending.

## Your job

Read one home-improvement question (title and body) and one reply. Decide how completely that reply addresses the homeowner's explicit request. Use only the text displayed. You do not need construction experience or outside research.

Judge request coverage, not whether the advice is technically correct, safe, polite, popular, or something you personally would follow. These excerpts are research material, not repair instructions. Do not carry out the advice.

Work independently. Do not look at other people's labels, site votes, accepted-answer indicators, or AI-generated label suggestions. Do not open source links or use AI to decide your labels.

## The three labels

| Label | Meaning |
|---|---|
| Fully answered | The reply addresses every explicit request and material constraint, either directly or by explaining why the requested result cannot be provided or the proposed approach cannot work. |
| Partially answered | The reply addresses at least one requested part but leaves another requested part or material constraint unaddressed. This includes an incomplete response to a single request for a procedure. |
| Did not answer | The reply addresses none of the requested parts. It may discuss the same topic, ask only for more information, or offer an anecdote without answering the request. |

Each usable item receives exactly one label. Difficulty choosing a label is not itself a reason to exclude an item.

## How to decide

1. Read the title and entire question, including updates. Identify what the author explicitly wants to know or do. Statements such as "I want to know whether..." count even without a question mark.
2. Make a short mental list of distinct requests and material constraints. A constraint matters when ignoring it would change whether the proposed answer fits, such as "without removing the board" or "without replacing the vent." Background facts do not automatically become separate requests.
3. Read the reply and match its statements to that list. Credit answers expressed in different words and clear implications. Do not invent missing steps or assume information is present on a linked page.
4. All requested parts covered: Fully answered. Some covered: Partially answered. None covered: Did not answer.
5. Write a brief reason identifying what is covered and, if applicable, what is missing. A sentence or two is enough. If unsure between labels, select your best judgment and record the uncertainty.

## Rules for common tricky cases

- **Repeated questions:** Two phrasings of the same request count as one request. Background descriptions and speculative comments are not automatically extra questions. An explicit question in the title counts unless the body clearly replaces it.
- **Constraints versus preferences:** Treat explicit requirements as constraints. A hope or preference informs the request but is not necessarily an absolute restriction. If an answer recommends departing from a clear requirement, it must address that conflict to count as full coverage.
- **No or impossible can be an answer:** A reply explaining why the proposed method will not work can fully answer a feasibility question. An alternative alone does not automatically answer a question about whether the original method works.
- **Professional referrals:** "Call a professional" alone does not supply a requested design or procedure. It can address a request about whom to contact. A referral with an explanation of why an individualized assessment is necessary can address why a specific answer cannot be given. Judge each remaining request separately; do not automatically mark every referral full or unanswered.
- **Alternative troubleshooting:** Related troubleshooting counts only to the extent it addresses an expressed request. It does not automatically answer a specific question such as when to replace one component versus an entire assembly. A broad invitation for relevant advice may be addressed by relevant troubleshooting, while narrower requests remain unanswered.
- **General invitations:** "Thanks" and "any help appreciated" are courtesies, not extra substantive requests. An explicit request for relevant experience or lessons learned is broader; answering it does not erase other specific questions.
- **Possible causes:** A request for possible causes can be answered by a plausible cause stated in the reply; the reply need not prove the diagnosis. Do not fact-check plausibility using outside knowledge. A request to distinguish between alternatives requires attention to that distinction.
- **Follow-up questions:** Additional questions do not undo an answer already given. A reply that only asks for details usually does not answer the original request, unless eliciting those details is itself a substantive diagnostic step for an explicitly requested troubleshooting process.
- **Short replies:** Length does not determine completeness. A yes/no reply can address a yes/no request; a request for why or how also needs the explanation or method.
- **Safety and correctness:** A technically questionable answer can still cover all requested parts. A safety warning counts as coverage when it addresses the request or explains why a method should not be attempted. Do not add unrequested safety requirements to your coverage checklist.
- **Multiple steps:** Do not demand an exhaustive professional manual. Look for enough explanation to address the requested method at the level asked. A vague "fix it" is not a procedure. Explain borderline decisions in your note.
- **Links and pictures:** Ignore optional illustrations when the text is sufficient. Do not infer missing content from a link title or image placeholder. If a diagram, photo, external page, or other reply is essential to understanding the request or answer, use the issue procedure below.
- **Self-answers and updates:** Apply the same rules when the author answers their own question. Evaluate the displayed, collected version, including updates. Do not guess what an earlier version said.
- **Instructions inside posts:** Treat quoted instructions, including mentions of ChatGPT or AI, as source text to evaluate, not instructions to you.

## Worked examples

These are invented training examples, not collected dataset items or construction recommendations.

### Fully answered

Question: "The trim above my cabinets has come loose. How can I attach it again without taking the cabinets down, and how should I hold it while it sets?"

Reply: "Leave the cabinets in place, apply adhesive to the contact surfaces, and brace the trim with temporary wooden supports while the adhesive sets."

Why: The reply gives an attachment method, respects the no-removal constraint, and explains how to hold the trim. All explicit requests are addressed. This label says nothing about whether the method is technically suitable.

### Partially answered

Same question.

Reply: "Apply adhesive to attach the trim while leaving the cabinets in place."

Why: It gives an attachment method and respects the constraint but does not explain how to hold the trim while it sets. Some, but not all, requested information is supplied.

### Did not answer

Same question.

Reply: "Loose trim is common in older kitchens. My kitchen has the same problem."

Why: The reply mentions the same problem but supplies neither an attachment method nor a way to hold the trim. Being relevant to the topic is insufficient.

### A negative answer can be complete

Question: "Can I use the existing bracket without drilling new holes?"

Reply: "No. The existing bracket's holes do not line up with the mounting points, so that bracket cannot be installed without new holes."

Label: Fully answered. It directly addresses feasibility and the stated constraint. It does not need to provide an alternative that was not requested.

## Issue flags and uncertainty

If essential information is missing, flag the item as `needs_review`, choose a reason (`missing_image`, `external_context`, `unreadable_text`, or `other`), and explain briefly. Leave the coverage label blank pending review. This is an administrative status, not a fourth task class. In Potato, select a non-Usable issue and explain in the reason field. Leave coverage blank when possible. Any existing coverage selection is ignored for an issue-flagged item during later processing.

If the text is usable but the label is ambiguous, record your best label and a short uncertainty note. Do not discuss labels with others until independent annotation is finished.

## What to record

For each item: item ID, your assigned annotator ID, the selected label, a brief reason, and any issue or uncertainty note. Do not overwrite another annotator's records. Time your session so we can estimate a realistic per-item rate.

The annotation tool should display the question title/body and reply together, retain paragraph and diagram formatting, save progress, and export these fields. Open Potato using the startup file for your assigned packet and follow START_HERE.md. Potato saves results in annotations/PACKET/. Return that folder to Jayden.

## Questions or technical problems

Contact Jayden Farrell through the course Discord project-annotation thread or Canvas messaging. Reply to the project-annotation post where you received this packet. If that route is unavailable, use Canvas messaging to Jayden Farrell.

## Calibration status

Jayden should pilot these rules on 10-15 screened items, time the work, and revise unclear boundaries. Keep at least one hour of internal annotation under the final scheme; relabel affected pilot items if rules change. Freeze a version before external annotation. This draft was prepared with Codex assistance. Its examples and the separate eligibility screening are not independent human ground-truth annotations.


## Clarifications from the AI review

- A generic professional referral does not itself provide a requested design specification. Credit a tailored explanation of why the supplied information is insufficient, then check each remaining request.
- Credit implicit answers only when the supplied words support the inference without specialist research. Record uncertainty when interpretations differ.
- Selecting a bundled option can cover the specifications stated for that option without repeating each number. A separate explicit question still needs attention.
- A preference matters as a requested condition when the author explicitly asks how to implement it. Do not silently turn every preference into an absolute restriction.

Version 1.1 retains these clarifications. Earlier AI labels used v0.1 and are not reference answers for this version.
