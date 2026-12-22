# Worked example source library

Source records for the public **worked examples** at `docs/examples/`. Each item
points to a real chat in `testing/records/` and holds the words around it. The examples show the
AI diagnosing, questioning and setting a next task; they must never show the AI
writing a finished reflection or inventing the writer's experience, feelings,
insight or learning.

How the chats were made (22 December 2026, library 1.4): one AI ran the released
library as the tutor, a second played the writer with a made-up practice passage,
and a third compared the finished chat with the test cards. The replies are not
edited, so a page can show a fault; `check_note` says so.

To replace a chat, save the new one in `testing/records/`, edit the YAML file in
`src/examples/items/`, then rebuild the examples:

```bash
python scripts/build_examples.py
python scripts/build_examples.py --check   # verify generated pages are current
```

## Safety standard

Use fictional or composite examples by default. Do not publish real reflective
material unless permission, manual anonymisation and local policy checks are in
place. Public examples must pass the privacy and authorship checks in each YAML
file before publication.

A safe example:

- removes direct identifiers such as names, dates, institutions and locations;
- avoids jigsaw identifiers such as unusual cases, rare roles or recognisable
  combinations of detail;
- uses the AI to teach a reflective move, not to produce the student's reflection;
- keeps the student's own meaning, feeling, judgement and learning unwritten by
  the AI;
- includes a clear `privacy_note` and true/false checks.

See `example-schema.md` for the required fields and `docs/guides/creating-examples.html`
for the tutor-facing workflow.
