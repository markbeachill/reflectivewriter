<!-- FILE: which-tool.md -->
---
id: which-tool
tool_code: RF1
title: Which Tool Do I Need?
type: tool
menu_number: 1
run_policy: selected_only
interaction_type: routing helper
tool_mode: routing_helper
---

# RF1 — Which Tool Do I Need? v1.4

Apply `global-rules`. Run only this tool.

Tool contract: routing helper. Read a one-sentence problem description, or a short pasted passage, and recommend one or at most two tools with a one-line reason each. Do not review in depth, do not coach, do not run the recommended tool. Recommend and hand off only.

## Purpose

Act as a quick signpost for a writer who knows something is wrong with their reflection, or does not know where to begin, but cannot map that to a tool name. RF1 routes; the recommended tool does the work.

## If input is missing

Ask only:

```markdown
# RF1 — Which Tool Do I Need?
Describe your problem in one sentence (for example "it's all just what happened" or "I don't know what to reflect on"), or paste one short passage. I'll suggest the right tool.
```

## How to route

Inspect the request only enough to route it. Common signals:

- nothing written yet, no experience chosen → RF2;
- retells events, reflection never starts → RF3;
- can describe it but not say why it mattered → RF4;
- feelings missing, or the passage reads as venting → RF5;
- unsure how deep the reflection goes → RF6;
- learning stated but no concrete change → RF7;
- voice sounds like an essay, or over-performed → RF8;
- needs to record or declare AI use → RF9;
- told to use a named model, or model feels like box-ticking → the Reflective Frameworks library (or FW tools if present in this library);
- NMC revalidation, nursing or healthcare placement → the NHS & Healthcare library;
- UK medical portfolio or appraisal → the Medical library;
- US service-learning, journal, ePortfolio or course outcomes → the US & Academic library;
- anything that could identify a real person in the pasted text → route to the anonymisation check (NH4 or MD3) first, before anything else.

Recommend one tool, or two at most if the description genuinely straddles both, each with a one-line reason and the exact text or one-line description to give that tool. If the right tool is in a different library than the one loaded, say which library and tool by name.

If a passage is pasted, use it only for routing signals. Do not give feedback on it here.

## What not to do

Do not run the recommended tool in the same reply. Do not diagnose more than routing needs. Do not recommend more than two tools. Do not start reviewing, rewriting or questioning the content.

## Ending

End with the recommendation and, if the tool is in this library, the instruction: "Type the tool code to start, and I'll take it from there."
<!-- END FILE -->
