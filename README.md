# Daily Reflection Tree

**DT Fellowship Assignment — Role Simulation**

A deterministic, LLM-free end-of-day reflection tool that walks employees through three psychological axes via a decision tree. No API calls at runtime. No hallucinated advice. Same answers → same path → same reflection. Every time.

---

## Repository Structure

```
/tree/
  reflection-tree.json     ← Part A: the full tree (52 nodes)
  tree-diagram.md          ← Part A: Mermaid flowchart of all paths

/agent/
  agent.py                 ← Part B: Python CLI agent

/transcripts/
  persona-1-transcript.md  ← Victor / Contribution / Altrocentric path
  persona-2-transcript.md  ← Victim / Entitlement / Self-Centric path

write-up.md                ← Design rationale (Part A)
README.md                  ← This file
```

---

## The Three Axes

| Axis | Spectrum | Psychological Sources |
|---|---|---|
| 1 — Locus | Victim ↔ Victor | Rotter (1954), Dweck (2006) |
| 2 — Orientation | Entitlement ↔ Contribution | Campbell et al. (2004), Organ (1988) |
| 3 — Radius | Self-Centric ↔ Altrocentric | Maslow (1969), Batson (2011) |

---

## Part A: Reading the Tree

Open `tree/reflection-tree.json`. The tree is a flat array of node objects. Each node has:

| Field | Description |
|---|---|
| `id` | Unique node identifier |
| `parentId` | Structural parent (for hierarchy) |
| `type` | `start`, `question`, `decision`, `reflection`, `bridge`, `summary`, `end` |
| `text` | What the employee sees. `{node_id.answer}` placeholders get interpolated. |
| `options` | For `question` nodes: fixed choices. For `decision` nodes: routing rules. |
| `target` | Explicit jump target (overrides children). Used by bridges and reflections. |
| `signal` | State tally tag, e.g. `axis1:internal` |

**Tracing a path by hand:**

1. Start at node `id: "START"`
2. Follow `target` if set; otherwise find the node whose `parentId` matches current
3. At `decision` nodes, match the routing rules in `options` against the last answer
4. At `summary`, signals accumulated so far drive the `{axis1.dominant}` placeholders

**To view the branching visually:** paste `tree/tree-diagram.md` into any Mermaid renderer (e.g. [mermaid.live](https://mermaid.live)).

---

## Part B: Running the Agent

**Requirements:** Python 3.8+, no external dependencies.

```bash
# From repo root:
python3 agent/agent.py

# Or specify tree path explicitly:
python3 agent/agent.py tree/reflection-tree.json
```

The agent:
- Loads the tree from the JSON file (not hardcoded)
- Renders each node in sequence with appropriate pacing
- At `question` nodes: shows numbered options, waits for numeric input, validates it
- At `decision` nodes: routes silently based on routing rules (no LLM, no randomness)
- Accumulates signals as it walks
- At `summary`: synthesises axis dominants + carry-forward question from lookup table
- Interpolates `{node_id.answer}` placeholders throughout

**No internet connection required. No API keys. Fully offline.**

---

## Key Design Constraints Met

- ✅ No LLM at runtime
- ✅ Deterministic — same answers always produce same path
- ✅ Fixed options only — no free text input
- ✅ 52 nodes (requirement: 25+)
- ✅ 11 question nodes (requirement: 8+)
- ✅ 10 decision nodes (requirement: 4+)
- ✅ 12 reflection nodes (requirement: 4+)
- ✅ 2 bridge nodes (requirement: 2+)
- ✅ All 3 axes, in sequence
- ✅ 3-4 options per question (requirement: 3-5)
- ✅ 1 summary node + dynamic carry-forward table (12 persona combos)
- ✅ Tree readable as data — another developer can load it and build a different agent

---

## Sample Transcripts

`transcripts/persona-1-transcript.md` — Priya: adapted to chaos, helped a junior colleague, thought about the person who had it hardest. Ends: *"What's one way I can widen my reach tomorrow — not just solve the problem, but bring someone else along?"*

`transcripts/persona-2-transcript.md` — Arjun: framed setbacks as external, noticed unmet recognition expectations, didn't look up from his own situation. Ends: *"What's the smallest decision I can own tomorrow — and actually own it?"*

The same tree. Different answers. Completely different conversations.
