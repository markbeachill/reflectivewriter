# Reflective Desktop · Windows preview

Extract the whole Windows ZIP into a folder. Open Reflective Desktop.exe inside that folder. The neighbouring files are part of the application. Keep the app separate from Draft Desk.

## Try a fictional reflection

1. Choose a writing guide. Try “I made a change to the meeting format. The discussion was shorter. I am unsure whether that helped.” The guide prompts are optional. Switching steps leaves the writing intact.
2. Give the entry a title. Save a version with Ctrl+S, revise, then compare under Versions. A restore also keeps a copy of the writing you are leaving.
3. Select just the words you want to review. Choose Review selection. Remove identifiers and choose Depth Ladder or Reflective Voice and Tense. Preview the complete prompt. The default copies it for use in your own chat after confirmation. Paste the response into Feedback and choose Keep feedback. Replies never replace the draft.
4. Add a future action and a review date. The journal filter shows actions to revisit. Record what happened and how you used AI. The journal automatically marks a written follow-up as reviewed.
5. Export one reflection as Word or Markdown. The export omits tutor replies and old versions. Back up the journal separately for full recovery. Restoring a backup adds entries with new identifiers, so importing twice produces duplicates.

## Privacy and storage

Use fictional or fully anonymised material. An automatic warning checks some obvious identifiers. It cannot determine whether context identifies someone. Review course, employer and placement requirements before using any AI service. The editor, guides, history and export work offline. No AI request is made automatically. Direct requests send one approved template and its excerpt. Conversation history, saved notes and the rest of the journal are excluded. Each request stands alone. The Help button beside How to ask, and at the top of Journal settings, opens the website page that explains the choices (written in scripts/build_site_main.py).

For direct feedback, type an installed Ollama model name or choose a supported API and enter a model identifier and one-request key. The Ollama connection targets 127.0.0.1 port 11434. Check whether the chosen model is cloud-backed. OpenAI, Anthropic, Google and OpenRouter can process data externally and charge for usage. No provider credentials are written into the journal. Check for updates contacts GitHub only on request.

Saved entries, kept feedback and versions are plain JSON in %APPDATA%\Reflective Desktop\journal. A previous copy protects against an interrupted save. A deleted entry may persist in that previous copy. Clear this journal removes both active files. Separate exports, other people's copies, damaged files preserved during recovery, external chats and clipboard data are outside that operation. Keep copies in an appropriate private location. The temporary journal keeps its entries out of the journal files. Switching back or closing discards temporary entries. It is not a secure erasure or an encrypted environment.

## Build and test

From this directory on Windows with Python 3.12+ and Node 22+ installed, run the following commands.

    npm ci
    npm test
    node test-shell.cjs
    npm run smoke
    npm start
    npm run dist:portable
    npm run dist:win

prepare.py uses the pinned prompt composer to build RF6 and RF8 for chat and direct delivery. ui/templates.js is generated. The shared desktop modules are pinned by desktop-platform.json. Update from desktop-platform/vendor.py. Run the Windows workflow before distribution. It checks the Electron window with a temporary profile and builds the portable ZIP and NSIS installer without publishing. The preview is unsigned.
