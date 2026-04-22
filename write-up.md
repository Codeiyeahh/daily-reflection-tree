# Write-Up: Design Rationale for the Daily Reflection Tree

## Why These Questions

The hardest part of designing a reflection tool isn't the structure — it's the first question. If it feels like a survey, people click through. If it feels like a real question, they pause.

**Axis 1 opens with weather.** "If today were a weather report, what would it be?" is borrowed from a technique in appreciative inquiry. It's metaphorical, low-stakes, and immediately breaks people out of report mode. It also front-loads the session with the employee's own framing of the day, which the tree then echoes back in later questions ("You said 'Stormy'..."). This creates a conversational feel without requiring free text.

The key design challenge for Axis 1 was avoiding the word "control." Rotter's original locus of control scale is fairly direct: "I am the master of my fate" vs. "luck plays a big role." Direct questions like that produce socially desirable answers — almost everyone will claim internal locus when asked bluntly. The approach here is indirect: route by *vocabulary*. Someone who says "I adapted" or "I prepared" is already narrating through an internal lens. Someone who says "The team dropped the ball" is already narrating through an external one. The questions surface the frame the employee is already using.

**Axis 2 opens with a role question, not a feelings question.** "Were you giving or receiving?" is more concrete than "Were you generous today?" It maps to observable behaviour, which reduces the gap between self-perception and reality. The entitlement probe questions ("when did you last do something expecting nothing back?") are the most psychologically careful in the tree — they never use the word "entitled," they never frame the question as an accusation. The goal is the employee *discovering* the scoreboard, not being told it's there.

**Axis 3 uses widening circles.** The options for "who comes into focus?" progress from self → team → specific colleague → end user. This maps directly to Maslow's concentric circles of concern. The follow-up questions don't push the employee toward any answer — they simply ask what happened with the awareness they already had. Someone who noticed a struggling colleague and did nothing gets a different question than someone who didn't notice at all.

## How I Designed the Branching

The primary branching logic is **answer-first, not signal-first** for early questions. This means the tree branches off what the employee *said* rather than accumulating a score before routing. The score (signals) matters at the summary stage, not during the conversation — this keeps the experience feeling personal rather than calculated.

Key trade-off: **depth vs. coverage.** A fully branching tree across 3 axes with 4 options each could easily reach 100+ nodes. Instead, I used a compression strategy: the first two questions on each axis do most of the branching; the third question per axis has fewer branches because by that point the employee's orientation is already clear enough to route to a meaningful reflection. This keeps the tree to ~52 nodes while still producing meaningfully different conversations.

I deliberately avoided **symmetrical branching**. Each axis doesn't have exactly one "internal" question and one "external" question. Some paths have a third mid-route question; some connect directly to reflection. This prevents the tree from feeling mechanical. The employee never feels like they're going "left" or "right" — they're just answering questions.

The **carry-forward** question at the end is the hardest-earned part. I built a lookup table of 12 persona combinations (axis1 × axis2 × axis3) and wrote a distinct question for each. The question isn't a summary — it's forward-looking and specific to where this particular person landed. This is where determinism does something an LLM actually couldn't do reliably: it guarantees that the same combination always generates the same question, and that question was *written by a human* who thought about what this specific combination needs to hear.

## Psychological Sources

- **Rotter (1954):** Internal vs. external locus of control — directly maps to Axis 1. The key insight from Rotter is that locus is revealed by *causal attribution language*, not by asking directly. The tree tries to surface causal language through scenario-based questions.
- **Dweck (2006):** Growth mindset language ("I adapted") vs. fixed mindset language ("luck mostly"). The "what made it work?" question is designed to elicit this distinction.
- **Campbell et al. (2004) on psychological entitlement:** The scoreboard metaphor and the "expecting nothing back" question are grounded in entitlement's core marker: disconnection between effort and reward expectations.
- **Organ (1988) on OCB:** Organizational Citizenship Behavior is specifically *discretionary* — beyond job requirements. The "beyond your role" question is the direct operationalization of OCB in the tree.
- **Maslow (1969):** The concentric circles of concern in Axis 3 follow Maslow's post-actualization argument: the most developed human orientation is outward, toward what the world needs from you, not what you need from the world.
- **Batson (2011) on perspective-taking:** The "who comes into focus" question is a cognitive perspective-taking prompt, not an empathy prompt. Empathy asks how you *feel* about others. Perspective-taking asks who you *see*. The distinction keeps the question behaviorally grounded.

## What I'd Improve With More Time

1. **A "re-entry" branch.** Currently, if the same employee uses the tool on a second day, they get the same tree. With state persistence (even a simple JSON file), the tree could remember yesterday's dominant signals and open with a reference: "Yesterday you said you felt like the weather was stormy. Today?" This would make repeated use meaningfully richer.

2. **More nuanced Axis 2 branching for the "mixed" persona.** The `A2_R_MIXED` reflection is the weakest in the tree. "Honest mix of care and hope of recognition" is true but vague. A real edge case — someone who helps others primarily for visibility — deserves a sharper question before the reflection.

3. **A therapist-free edge case handler.** Some employees will arrive at a session having had a genuinely terrible day. The tree has no node that detects extreme distress and gently changes register. A real product would need a light-touch detection mechanism — perhaps triggered by selecting "Stormy" and then "I genuinely can't remember" on the give-without-return question — to surface a different kind of reflection.

4. **Testing against real employees.** I used two simulated personas (Priya and Arjun). The real test is sitting someone down who had an actual Tuesday and watching where they get confused, impatient, or genuinely surprised by a question. That's the data the tree needs.
