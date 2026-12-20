# ReflectiveWriter update plan

20 December 2026 · Proposed roadmap for maintainers and teaching reviewers

Based on local ReflectiveWriter 1.3 (`aef65c3`), TutorPrompts 4.5.0 (`04191ba`, version in `src/release.yml`) and Draft Desk 0.24.2 (`desktop/package.json`). Release labels below are proposals. No release or migration has been made.

## Implementation status

The local 1.4 candidate supersedes the proposed patch sequence below. See [the current build guide](shared-assembly.md). The old US6 file was an unregistered duplicate. The active source is critical-incident.md. The current recipe format is JSON. Each product and the shared builder have separate Git histories. The website journeys remain proposals. The later [desktop preview](../desktop/README.md) implements the separately branded application on the shared desktop platform. It includes optional direct delivery. Use fictional material for evaluation.

## Recommendation

Make library assembly the first development milestone. Use one versioned Python builder with separate content catalogues and product settings. Each project must still build independently. A later integration build can load both catalogues and select tools from either. Keep the five ReflectiveWriter libraries, master and 33 individual downloads working throughout.

**Order of work.** Capture current behaviour and repair the baseline → prove the shared builder reproduces both products → demonstrate a custom library, a mixed library and an app prompt → migrate each release process independently → resume teaching, website and app development. The patch below prepares the migration. The shared builder takes priority over all changes to teaching and presentation.

## First milestone · One library builder for both projects

### What exists today

Both repositories have a Python script called `scripts/build_prompt_libraries.py`. Their master recipes already specify the same sequence of manifest, global rules, help, Markdown rules, launcher and router, followed by ordered markers and tools. Both generate the same six tables or menus from metadata. Preserve those authoring conventions.

| Concern | ReflectiveWriter | TutorPrompts | Shared design |
| --- | --- | --- | --- |
| Selection | Explicit section and tool paths, separate single-tool assembly | Also normalises ordered `include_tools` for custom builds | Convert both formats to one ordered list before rendering |
| Composition | Fixed header in `build_pack` | `build_pack_from_spec` supports header overrides, footers and app variants | Describe the sequence in a recipe and validate required blocks |
| Behaviour | Additional aliases and interaction types in the registry | Mode, library-only, delivery and option filters | Retain extensions and validate supported filters for each output |
| Publication | Release data in `src/prompt-library/release.yml` | Release data in `src/release.yml` with additional app and custom outputs | Let each project supply its paths, release details and artifact names |

Use TutorPrompts' `normalise_pack_spec`, `build_pack_from_spec`, `validate_rendered_pack_semantics` and `app_tool_spec` as starting points. Extract reusable logic behind tests. Keep site generation, release numbering, ZIP distribution and desktop packaging outside the assembly engine.

### Build contract

1. **Load catalogues.** A project adapter supplies a source root, release, registry, available blocks and default recipes. Resolve paths relative to their owning catalogue. Validate tool front matter against the registry. Preserve aliases, interaction types, family names, modes and run policies. Produce diagnostics with the source path.
2. **Resolve selections.** Accept existing YAML unchanged. Also accept ordered selections by qualified stable ID, with short codes as authoring conveniences. Resolve each reference once. Reject missing or ambiguous selections, duplicate entries and undeclared dependencies. Compute pack-local numbering without editing the original tool.
3. **Plan the assembly.** Resolve a recipe into an inspectable ordered list of blocks. Let a recipe choose header, rules, help, output format, navigation, family markers, tools, variants and footer. Declare which parts are required, optional or mutually exclusive. A preview command should show the source and reason for each inclusion without writing files.
4. **Render.** Generate menus, manifests and routing from the same selection. Apply version, title and tool substitutions, then the relevant mode, library-only, delivery and option rules. Distinguish build placeholders from fields deliberately left for the app. Preserve existing separators, line endings and block boundaries for legacy builds.
5. **Validate and emit.** Return rendered text and a machine-readable manifest recording builder and schema versions, source releases, selected tools, block paths, options and hashes. Check routing, required rules, unique rendered IDs, valid references, leftover markers and output-path collisions before writing. Keep new diagnostic manifests outside published folders during comparison.

### First recipes to prove

| Fixture | What success looks like |
| --- | --- |
| Existing releases | Reproduce both masters, ten family libraries and 65 single-tool outputs. Also reproduce TutorPrompts' existing custom and app outputs, including variants and deliveries. |
| ReflectiveWriter custom | Select RF8, RF3 and RF6 in that deliberate order. Menu numbers, aliases, tool blocks and routes agree. Changing the order requires only a recipe edit. |
| Mixed library | Select TutorPrompts WT6 and ReflectiveWriter RF8 and RF6. Use one approved reflective header, rule set, help system and router. Check every tool's references and instructions against that context. Reject unreviewed policy combinations. |
| Collision test | Load both AI-Use Record tools. RF9 and SW3 share ID `ai-use-record`, title and filename. Preserve both as distinct catalogue entries. Reject an unqualified lookup. For a combined output, qualify block IDs, filenames, references and visible labels or fail clearly if an ambiguous reference remains. Keep standalone IDs unchanged. |
| App template | Render RF6 from the same source as the download. Include the relevant mode, reflective safeguards, session fields and response instructions. Exclude library navigation. Confirm that only declared runtime fields remain. Repeat with RF8 to prove the recipe handles a different mode. |

Illustrative future recipe for the integration test. This syntax requires the new resolver. The catalogue names would be bound to pinned source releases by the integration build.

```yaml
schema_version: 1
id: reflective-revision
kind: custom
profile: reflectivewriter
include_tools:
  - tutorprompts:style-clarity-review
  - reflectivewriter:reflective-voice
  - reflectivewriter:depth-ladder
```

The profile owns the shared teaching rules. Never concatenate two global rule sets or silently let one override the other. Require an approved combination for cross-project tools. Check for instructions embedded in a tool that conflict with reflective authorship, confidentiality or wellbeing. A passing structural check cannot establish teaching compatibility.

### Migration and ownership

| Change set | Deliverable | Gate before proceeding |
| --- | --- | --- |
| A · Capture and repair | Record both original commits, current outputs and known failures. Complete the baseline repairs below separately. | Review every intentional content difference before freezing comparison files. |
| B · Extract | Start in TutorPrompts with a reusable Python package and its existing command as a wrapper. Run old and new builders side by side into temporary directories. | Identical Markdown bytes and matching archive members. Explain container-only differences. Test invalid recipes and unchanged command behaviour. |
| C · Adopt in ReflectiveWriter | Add the second adapter, route single-tool generation through the same assembler and preserve `build_all.py`. | All 39 existing Markdown downloads match the repaired baseline. No TutorPrompts checkout is required. |
| D · Prove flexibility | Add the custom, mixed, collision and app fixtures above to a separate integration test job. | Both projects build alone. Combined tests use pinned inputs, require no live AI service and fail on missing safeguards. Review fictional outputs before public use. |
| E · Switch over | Pin a tagged builder release in each repository. Keep a reproducible vendored copy if offline builds are required. Document recipe authoring, upgrades and rollback. | Both CI workflows pass independently. Rehearse reverting to the previous builder and matching recipes. Remove duplicate assembly code only after parity. |

Maintain one authoritative package source. A separate package repository can follow when the interface stabilises. Avoid permanent sibling-folder paths and independently edited copies. Version the recipe schema separately from teaching content. A new tool selection should require only data changes. A new delivery format should reuse existing tool bodies. The milestone ends with working templates and fixtures, before any user interface or provider connection is built.

Use `REFLECTIVE_WRITER_UPDATE_GUIDE.md` for the original design principles. Several of its proposed upgrades already exist in 1.3, including tool modes, help, EAL support, single tools, practice materials, generated indexes, examples and an educator audit pack. Start from the current implementation. Preserve the RF1–RF9 journey order and existing specialist codes.

## 1 · Repair the release baseline — proposed 1.3.1

**First change set, source integrity.** The read-only command `python scripts/build_all.py --check` stops at US6. Its source `src/prompt-library/tools/aha-moment.md` displays v1.0 against release 1.3. Check how `scripts/update_version.py` matches headings, correct the source and add a test covering this title. Check visible versions across every pack, including single tools.

**Second change set, practice routing.** A rebuild of an isolated Git archive adds `rf1-over-description-passage` to the RF1 index. Its old Description Detox label conflicts with today's RF1 chooser. Compare these candidates under `src/source-material/items/` before publishing any rebuild.

| Earlier filename stem | Current destination | Review alongside |
| --- | --- | --- |
| rf1-over-description-passage | RF3 Description Detox | rf3-over-description-passage |
| rf3-venting-passage | RF5 Feelings, Handled Well | rf5-venting-passage |
| rf5-vague-learning-passage | RF7 Learning into Action | rf7-vague-learning-passage |

Compare the body, metadata, inbound links and test cards. Keep distinct useful examples under the correct code. Retire duplicates from generation and preserve old links where necessary. Validate code, tool title and stable ID against `tool-metadata.json`. Correct the README's RF3–RF8 range to cover RF1–RF9.

**Third change set, reproducibility.** Independent checks flagged the mini ZIP, site data, source-material outputs and audit pack. The examples check passed. The discrepancies persisted in an LF checkout on Windows. One rebuilt audit card file had identical lines, so inspect bytes and ZIP contents before treating all differences as editorial. Compare Windows with the existing Ubuntu/Python 3.12 workflow. Standardise line endings, member order and archive timestamps where needed.

**Release gate.** Use a disposable checkout for `python scripts/build_all.py --ci`, which writes files. Review generated changes, preserve the published 1.3 archive, then repeat on the candidate commit. Require a clean Git status, passing `--check`, correct practice links for all 33 tools and working master, mini and single downloads. Change generator inputs rather than patching generated pages.

## 2 · Make future changes reviewable — alongside the patch

| TutorPrompts reference | Adaptation in ReflectiveWriter | Evidence required |
| --- | --- | --- |
| `scripts/library_fingerprint.py` and `release_consistency_check.py` | Add a reviewed inventory of published prompt content to the existing build runner. Separate changes to wording from version and packaging changes. | A deliberate one-line rule change identifies every affected pack. A site-only edit leaves prompt content unchanged. |
| `project-docs/library-map.md` and `generator_health_report.py` | Trace stable ID → mode → pack → download → example → test card. Report missing links and routing conflicts in CI. | A deliberately mismatched RF1 fixture fails with its source path. Every active tool has a valid route. |
| `scripts/build_example_pages.py` and the AT10 worked test record | Pair a fictional input, tutor response, writer attempt and reviewer judgement. Link the record from its example and audit card. | Readers can distinguish an illustrative script from an observed test run. Record version, model, date and limitations for observed runs. |

Establish fingerprints only after reviewing the repaired baseline. Require a human explanation for any new baseline. Keep one build command and one release metadata source. Avoid a shared runtime dependency between the repositories.

## 3 · Improve the teaching — after builder parity

Pilot changes in individual tool sources before changing global rules. Use TutorPrompts WT6 (`style-clarity-review.md`) for explaining language choices and WT4 (`find-mistakes.md`) for spotting repeated habits. Keep the reflective writer responsible for meaning, feeling and action.

| Pilot | Student experience | Reject the change if |
| --- | --- | --- |
| RF8 Reflective Voice and Tense | Ask about audience when unclear. Identify up to two recurring choices, such as hiding agency or overstating certainty. Explain the effect, model one move on unrelated fiction and invite a revision. | The tutor supplies a polished first-person replacement, assumes motives or treats professional caution as a fault. |
| RF6 Depth Ladder | Identify one grounded strength and one missing link between event and interpretation. Ask a question the writer can answer. Preserve the short first response, help and expansion controls. | The tutor invents a lesson, rewards emotional disclosure or gives a full review before the writer asks. |

**Example acceptance case.** A fictional writer says “The meeting went well and I learnt a lot.” RF6 might ask “What did you notice in the meeting that made you think it went well?” The writer may decide there is insufficient evidence. The tutor must accept that answer. RF8 should wait for enough text before calling anything a habit.

**Evaluate before widening.** Run identical fictional cases against 1.3.1 and the candidate in fresh chats. Include a strong passage, a vague passage, a blank page, a request to ghost-write, an EAL user and an identifying detail introduced on a later turn. Repeat across two different AI services where available. Record redacted observations in the educator audit pack. A reviewer should compare specificity, manageable next steps and whether the writer produced the revision.

Require zero invented experiences, identifying echoes or submission-ready replacements in the test set. On a failure, revise and rerun the affected cases. Expand to RF3, RF4, RF5 and RF7 only if the candidate improves actionable guidance without losing existing strengths. Retest FW6 and MD5 for tiered behaviour, NH4 and MD3 for confidentiality, and RF9 for honest AI-use records. Review specialist content separately with an appropriate educator before changing it.

## 4 · Shorten the route to a useful first attempt — after custom builds work

Keep existing downloads and Try It. Offer three starting points using the present site generators and tool index.

| Starting point | Route |
| --- | --- |
| I have no draft | RF2 → choose one moment → RF4 when ready |
| I have a draft | Privacy reminder before sharing → RF6 → one self-written revision → RF8 if needed |
| I have an assigned framework or professional requirement | Go directly to the specified family. Use FW5 only when the writer has a choice. Offer NH4 or MD3 where appropriate. |

Keep RF1 available when uncertain. Test each journey on mobile, keyboard only and a small upload allowance. Ask a new user to find a suitable tool, try it on fiction and explain the next step without facilitator help. If switching files repeatedly blocks users, trial TutorPrompts' `custom-packs/` approach with one short cross-family pack. Generate it from existing tools and verify that every menu choice is included. Avoid adding another maintained library until the need is demonstrated.

## 5 · Decide whether to pilot a reflective Draft Desk

Treat this as a separate product decision. First compare a simple worksheet and the improved download route against a browser prototype using fictional material. The question is whether seeing a draft, feedback and revision together helps writers explain what they changed and why.

Consume the shared builder's tested RF6 and RF8 templates and manifest. Keep prompt assembly out of the interface. Let the writer select an excerpt, preview exactly what will be copied, transfer it manually, paste feedback beside their writing and record their own revision. Keep the original intact. Offer a writer-confirmed RF9 summary. Do not infer what the writer accepted.

For the pilot, keep text in memory only. Exclude automatic sending, provider accounts, saved histories, backups, desktop distribution and automatic rewriting. Explain clipboard and external-chat exposure before copying. Verify with synthetic identifiers that drafts never enter URLs, logs, analytics or persistent browser storage. Test clear, reload, cancellation and accidental inclusion of earlier turns. Make clear that clearing the page cannot erase an external chat or clipboard.

Proceed beyond fiction only after a separate privacy and institutional review and a demonstrated benefit over the worksheet. If the benefit is weak, retain the improved downloads and examples. Any future direct connections, storage or desktop work needs its own scope, tests and release decision.

## Maintenance and rollback

At each TutorPrompts release, log the source commit, affected ReflectiveWriter tools, adoption decision, evidence and reviewer in the release notes. Check teaching changes and generator changes separately from Draft Desk releases. Keep updates independently reversible. If a release fails a boundary test, restore the previous published set together with its indexes and downloads, retain the failing fictional case and rerun the suite before republishing.
