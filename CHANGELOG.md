# Changelog

## v1.5 — 2026-12-22

Made-up examples that leave the thinking to the writer, and repaired menu characters.

- Shared rules: a made-up example must use a different setting, a different kind of problem and a different sentence pattern.
- Repaired garbled dashes and arrows in the menus and tool lists.

## v1.4 — 2026-12-20

Shared library assembly and reflective feedback improvements.

- RF6 checks for evidence and RF8 teaches choices in context. Remove outdated practice routes and validate tool titles.

## v1.3 — 2026-07-04

Journey-ordered menus, single-tool downloads, complete practice-passage coverage, and a testing/audit regression update.

- Renumbered the Reflective Foundations family into journey order: RF1 Which Tool Do I Need?, RF2 Find Your Focus, RF3-RF8 the core skills, RF9 AI-Use Record (v1.2 codes shift accordingly).
- Added single-tool downloads: every tool as a minimal one-tool pack with the shared rules, plus a zip, manifest and site page, for free plans and tight upload limits.
- Help system updated for tiered tools: after a Tier 1 summary, 'help' explains the summary and 'more' expands it; stale mode wording removed; a strong-passage rule asks reviews to name one thing that genuinely works.
- Source-material library now covers all 33 tools with fictional practice passages, and the step-by-step test cards reference them.
- Testing/audit pack: eight new regression cards (tiered discipline, ask blocks, rolling anonymity, blank-page path, and the three new tools' boundaries), matching audit criteria, and a new universal test-cards file.
- New guides: free-tier use, directing AI well, deployment routes, and customising the libraries; home page reordered with the library chooser first; generated release manifest added.

## v1.2 — 2026-07-03

Prompt-quality release: tiered reviews, standardised tool prompts, and three new tools (Find Your Focus, AI-Use Record, Which Tool Do I Need?).

- Added a global Precision and plain wording rule, and defined all four tool modes, including how tiered reviews behave (short verdict first, full breakdown on request).
- RF4 Depth Ladder, FW6 Anti-Box-Ticking Check and MD5 Tone and Safety Check now give a short Tier 1 verdict first and expand only when asked.
- Every tool now asks for missing input with a fixed, minimal prompt; interactive tools ask at most one or two questions per turn; anonymity checking is now a rolling per-turn check.
- New tools: RF7 Find Your Focus (choose an experience worth reflecting on), RF8 AI-Use Record (honest, declarable record of AI use, included in every library), RF9 Which Tool Do I Need? (quick routing helper).
- Launchers now signpost both entry paths (draft in hand, or nothing written yet), and the site gained a 'Which library do I need?' chooser.

## v1.1 — 2026-06-23

Architecture and maintenance refresh for the Reflective Writer prompt-library system.

- Added help, stuckness and EAL behaviour across the prompt libraries.
- Added explicit `tool_mode` metadata and validation for all 30 tools.
- Changed the master library to family-first routing while preserving direct tool codes.
- Moved worked examples into structured source records with privacy and authorship checks.
- Added generated site-data JSON for release, tools, packs and source material.
- Added a lightweight audit/testing pack for reflective-writing failure modes.
- Added maintainer documentation and an all-in-one build/check runner.
- Added a version-update workflow so release metadata, archives, prompt manifests, audit stamps, changelog and site output stay aligned.

## v1.0 — 2026-06-13

First public release.

- Two general libraries: Reflective Foundations and Reflective Frameworks.
- Three specialist libraries: NHS & Healthcare (NMC), Medical (GMC / AoMRC), and US & Academic (DEAL).
- Thirty tools in total, plus a combined master library.
- Strengthened no-ghost-writing rule: the tutor never invents the writer's experience, feelings, insight or learning.
- Anonymisation and confidentiality checks built into the healthcare and medical libraries, with a dedicated safety guide.
- Worked example pages for every tool, shown as chat transcripts using a separate chat stylesheet.
- Tutor and teacher guide, an educator case, and a ten-minute deployment check for confirming a tool refuses to ghost-write before classroom use.
- Source-material library of copy-ready practice passages, plus student guides for the reflective writing workflow and AI setup.
- A “Try it” page linking hosted ChatGPT and Gemini versions of the tutor, with a privacy and behaviour warning.
- File-based prompt source under `src/`: one Markdown file per tool, with pack manifests compiled by the build script.
