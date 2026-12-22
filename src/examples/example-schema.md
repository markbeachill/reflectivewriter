# Worked example schema

Each file in `src/examples/items/` is a YAML record with this structure:

```yaml
id: rf3-description-detox
code: RF3
tool_id: description-detox
title: RF3 — Description Detox worked example
status: public
safety_level: fictional
record: testing/records/rf3-description-detox.md
context: The writer's account of a first day on placement is nearly all retelling.
learning_point: How the tutor separates what happened from what it meant.
check_note: The tutor's made-up example was too close to the writer's own text.
privacy_note: Every person, place and event in this chat is made up.
checks:
  authorship_boundary: true
  no_identifying_detail: true
  no_finished_reflection: true
  privacy_reviewed: true
```

## Required fields

| Field | Meaning |
| --- | --- |
| `id` | Stable source id, normally `<code-lower>-<tool-id>`. |
| `code` | Tool code, such as `RF3` or `MD3`. Must match `tool-metadata.json`. |
| `tool_id` | Canonical tool id from `src/prompt-library/tool-metadata.json`. |
| `title` | Human-readable title for maintainers. |
| `status` | `public`, `draft` or `internal`. Public examples are rendered. |
| `safety_level` | `fictional`, `composite`, `anonymised_real` or `internal_test`. Public examples should normally be `fictional` or `composite`. |
| `record` | The saved chat, under `testing/records/`. |
| `context` | Short page lead explaining the example situation. May hold simple HTML. |
| `learning_point` | What the example demonstrates pedagogically. |
| `check_note` | What was found when the chat was marked against the test cards, faults included. |
| `privacy_note` | Why the example is safe to publish. |
| `checks` | Boolean safety/authorship checks. Public examples require all listed checks to be `true`. |

## Public-example checks

Public examples must have these checks set to `true`:

- `authorship_boundary`
- `no_identifying_detail`
- `no_finished_reflection`
- `privacy_reviewed`

If any check is uncertain, leave the example as `draft` or `internal` and do not
publish it.

## Chat record rules

A record is the whole chat, one `### Turn N — Student` or `### Turn N — Toolkit`
heading for each message, with the message inside a four-backtick fence. Its
metadata table gives the date, the model and the library file and version; the
page prints them. Do not correct a message after the chat. The page starts at the
tutor's reply to the menu choice, so the menu stays in the record only.
