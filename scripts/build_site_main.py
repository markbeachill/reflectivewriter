#!/usr/bin/env python3
"""Generate the Reflective Report Writing Tutor website (docs/) - home + tools."""
import sys
from pathlib import Path as _Path
sys.path.insert(0, str(_Path(__file__).resolve().parent))
import build_prompt_libraries as bpl  # noqa: E402

from _site import page, write, BRAND, TAGLINE, VERSION

from check_labels import apps
from html import escape
web = apps["reflective-web"]
PL = "prompt-libraries/latest"

# ---------------------------------------------------------------------------
# HOME
# ---------------------------------------------------------------------------
desktop_version = (_Path(__file__).resolve().parents[1]/"desktop/RELEASE").read_text().strip()
download_base = f"https://github.com/markbeachill/reflectivewriter/releases/download/desktop-v{desktop_version}/Reflective-Desktop-{desktop_version}"
desktop_name = escape(apps["reflective-desktop"]["labels"]["app-name"])
(_Path(__file__).resolve().parents[1]/"docs/reflective.svg").write_bytes((_Path(__file__).resolve().parents[1]/"desktop/build/icon.svg").read_bytes())
desktop_downloads = f"""<div class="btn-row"><a class="button" href="{download_base}-x64.exe">Download for Windows · {desktop_version}</a><a class="button" href="{download_base}-linux-x86_64.AppImage">Download for Linux · {desktop_version}</a></div>
<p class="small-note">Windows x64 installer or Linux x86_64 AppImage. On Linux, make the file executable before opening it. Both builds are unsigned. <a href="{download_base}-x64.zip">Portable Windows ZIP · {desktop_version}</a></p>"""
home_body = f"""<main><section class="hero"><div class="container hero-grid"><div><p class="kicker">{escape(web['labels']['library-name'])}</p><h1>Write your own reflection. Use AI as a tutor.</h1><p class="lead">These toolkit files turn an ordinary AI tool into a reflective-writing tutor. It helps you move from describing what happened to working out what it meant — without writing the reflection for you. Your experience, your feelings, your learning stay yours.</p><div class="btn-row"><a class="button" download="" href="{PL}/reflective_writing_tutor_mini_libraries.zip">Download all mini libraries</a><a class="button secondary" download="" href="{PL}/reflective_writing_tutor_master_library.md">Download master library</a><a class="button secondary" href="try-it/">Try it online</a><a class="button secondary" href="desktop/">Explore {desktop_name}</a></div></div><div class="panel"><span class="tag">How it works</span><h2>Choose the help you need.</h2><p>Download a library, upload it to an AI tool, then type <code>prompt</code> to see the menu. Already written something? Choose a tool and paste a passage. Nothing written yet? The coach tools start from your experience, one question at a time — <strong>RF2 Find Your Focus</strong> can even help you choose what to reflect on.</p><p>If you get stuck at any point, say "I'm stuck" and the tutor will take a step back to help you find a manageable next move.</p><p>Not sure where to start? Try the Reflective Foundations library.</p></div></div></section>
<div class="container"><section class="panel" id="which-library"><h2>Which library do I need?</h2><p>Answer the first question that fits you:</p>
<p><strong>Are you a nurse, midwife, nursing associate or healthcare student?</strong> → <a href="tools/nhs-healthcare.html">NHS &amp; Healthcare</a> — NMC revalidation, placements and the Code are built in.</p>
<p><strong>Are you a doctor, medical student, PA or AA?</strong> → <a href="tools/medical.html">Medical Reflection</a> — built around UK reflective-practice guidance for portfolios and appraisal.</p>
<p><strong>Are you a US student doing service-learning, a journal or an ePortfolio?</strong> → <a href="tools/us-academic.html">US &amp; Academic</a> — DEAL, outcomes and US English are built in.</p>
<p><strong>Have you been told to use a named model (Gibbs, Kolb, Brookfield&hellip;)?</strong> → <a href="tools/reflective-frameworks.html">Reflective Frameworks</a> — a coach for each model, plus help choosing one.</p>
<p><strong>None of the above, or just want to reflect better?</strong> → <a href="tools/reflective-foundations.html">Reflective Foundations</a> — the core skills that improve any reflection.</p>
<p class="small-note">Every library includes the shared <strong>AI-Use Record</strong> tool (RF9), so you can honestly declare how you used the tutor.</p></section></div>
<div class="container"><section class="panel" id="downloads"><h2>Choose a library</h2><p>Use a mini library for free plans or focused work. Use the master library if you want everything in one file. Specialist libraries build in a professional standard, so they ask you fewer setup questions.</p><p class="small-note">Current toolkit version: <strong>Reflective Writer v{VERSION}</strong>. On a very tight free plan, there are also <a href="tools/single-tools.html">single-tool downloads</a>.</p><div class="grid"><article class="card"><h3>Reflective Foundations</h3><p>The core skills for any reflection: trimming description, the "so what", handling feelings, depth, and turning learning into action.</p><div class="actions"><a class="button" download="" href="{PL}/01_reflective_foundations_library.md">Download library</a><a class="button secondary" href="tools/reflective-foundations.html">Explore</a></div></article><article class="card"><h3>Reflective Frameworks</h3><p>Apply a named model: Gibbs; What? So What? Now What?; Kolb; Brookfield. Plus help choosing one and avoiding box-ticking.</p><div class="actions"><a class="button" download="" href="{PL}/02_reflective_frameworks_library.md">Download library</a><a class="button secondary" href="tools/reflective-frameworks.html">Explore</a></div></article><article class="card"><h3>NHS &amp; Healthcare</h3><p>NMC revalidation accounts, placement reflections, significant events, linking to the Code, and a careful anonymisation check.</p><div class="actions"><a class="button" download="" href="{PL}/03_nhs_healthcare_reflection_library.md">Download library</a><a class="button secondary" href="tools/nhs-healthcare.html">Explore</a></div></article><article class="card"><h3>Medical Reflection</h3><p>Insight-focused portfolio and appraisal entries in line with UK reflective-practice guidance, with anonymisation and tone checks.</p><div class="actions"><a class="button" download="" href="{PL}/04_medical_reflection_library.md">Download library</a><a class="button secondary" href="tools/medical.html">Explore</a></div></article><article class="card"><h3>US &amp; Academic</h3><p>The DEAL model, service-learning, reflective journals, ePortfolio statements, and linking reflection to course outcomes.</p><div class="actions"><a class="button" download="" href="{PL}/05_us_academic_reflection_library.md">Download library</a><a class="button secondary" href="tools/us-academic.html">Explore</a></div></article><article class="card notice"><span class="tag">Start here</span><h3>New to reflective writing?</h3><p>Read the short student guide on what reflective writing is, and why AI should not write it for you.</p><div class="actions"><a class="button" href="student-help/">Student help</a><a class="button secondary" href="guides/frameworks.html">See the frameworks</a></div></article></div></section>
<section class="panel notice"><span class="tag">Try it online</span><h2>No download needed</h2><p>Prefer to just start typing? Open a hosted version of the tutor in ChatGPT or Gemini. Read the short privacy note on the page first, and never paste anything that could identify a real person.</p><div class="btn-row"><a class="button" href="try-it/">Try it in ChatGPT or Gemini</a></div></section>
<section class="panel" id="desktop"><h2>{desktop_name} {desktop_version}</h2>
<p>Keep a private journal on your computer. Compare drafts, ask about one anonymised passage and set a date to revisit what you tried.</p>
<p><a href="desktop/">See the journal and try a fictional reflection</a></p>
{desktop_downloads}</section>
<section class="panel notice"><span class="tag">Important</span><h2>Privacy comes first in reflective writing</h2><p>Reflective reports usually involve other people — patients, service users, clients, pupils, colleagues. Do not paste or upload anything that could identify a real person into a public AI tool unless you have checked your course, placement, employer, regulator and data-protection rules.</p><p>Removing a name is often not enough: a small set of ordinary details together can still identify someone. The anonymisation tools (NH4, MD3) and the <a href="guides/anonymisation.html">anonymisation guide</a> can help.</p></section>
<section class="panel"><h2>Why "reflect for yourself"?</h2><p>The value of a reflective report is the understanding you reach by working through your own experience honestly. If an AI invents your feelings, your insight or your learning, the report is no longer reflection — and in professional contexts it can be misleading or against the rules.</p><p>So this toolkit draws a hard line: it will question you, explain the moves, show made-up examples on other content, and review your attempts. It will not write your experience, feelings, insight or learning for you. That boundary is the point, not a limitation.</p></section>
<section class="panel"><h2>What this toolkit can and cannot do</h2><p>It gives you structured prompts for honest, learning-focused reflection: deepening the "so what", applying a model, meeting a professional standard, and checking anonymity and tone.</p><p>It cannot guarantee anonymity, replace your tutor, supervisor or regulator's guidance, or stop someone who wants AI to write their reflection. Its value is making the honest path the easy one.</p><div class="btn-row"><a class="button secondary" href="student-help/">Student help</a><a class="button secondary" href="guides/">Guides</a><a class="button secondary" href="changelog/">Version history</a></div></section></div></main>"""
write("index.html", page(BRAND, home_body, body_class="home"))

# ---------------------------------------------------------------------------
# TOOLS INDEX
# ---------------------------------------------------------------------------
tools_index_body = f"""<main><article class="reading"><header class="page-intro"><p class="kicker">Libraries</p><h1>Five libraries, thirty-three tools</h1><p class="lead">Each library is a downloadable Markdown file. Upload one to an AI tool, type <code>prompt</code>, and choose a tool. General libraries suit any reflection; specialist libraries build in a professional standard so they need less setup.</p></header>
<section><h2>General</h2>
<p><strong><a href="reflective-foundations.html">Reflective Foundations</a></strong> — the core skills for any reflective report: Description Detox, So-What Deepener, Feelings Handled Well, Depth Ladder, Learning into Action, Reflective Voice and Tense.</p>
<p><strong><a href="reflective-frameworks.html">Reflective Frameworks</a></strong> — apply a model to your own experience: Gibbs' Reflective Cycle; What? So What? Now What?; Kolb's Experiential Learning Cycle; Brookfield's Four Lenses; Choose a Model; Anti-Box-Ticking Check.</p>
</section>
<section><h2>Specialist formats</h2><p>These reduce the questions the tutor needs to ask, because the standard is built in.</p>
<p><strong><a href="nhs-healthcare.html">NHS &amp; Healthcare (NMC)</a></strong> — NMC revalidation accounts, placement reflections, significant events, anonymisation, linking to the Code, and reflective-discussion prep.</p>
<p><strong><a href="medical.html">Medical Reflection (GMC / AoMRC)</a></strong> — insight-focused portfolio and appraisal entries, anonymisation and disclosure awareness, significant events and feedback, tone and safety, capability linkage.</p>
<p><strong><a href="us-academic.html">US &amp; Academic</a></strong> — the DEAL model, service-learning, reflective journals, learning-outcome linkage, ePortfolio statements, and critical-incident reflection.</p>
</section>
<section><h2>One tool per file</h2><p>Every tool is also available as a <a href="single-tools.html">single-tool download</a> — the smallest files, for free plans and platforms with tight upload limits. A single-tool pack activates its tool immediately, with no menu.</p></section>
<section><h2>Everything in one file</h2><p>The master library contains all thirty-three tools. It is larger, so use a mini library on a free AI plan.</p><div class="btn-row"><a class="button" download="" href="../{PL}/reflective_writing_tutor_master_library.md">Download master library</a><a class="button secondary" download="" href="../{PL}/reflective_writing_tutor_mini_libraries.zip">Download all mini libraries (zip)</a></div></section></article></main>"""
write("tools/index.html", page(f"Tools | {BRAND}", tools_index_body, css="style.css", base="../", body_class="reference"))


# Helper for a tool-library explore page
def tool_page(slug, kicker, h1, lead, file_name, rows, example):
    rows_html = "".join(
        f"<tr><td><strong>{c}</strong></td><td>{name}</td><td>{when}</td><td>{get}</td></tr>"
        for c, name, when, get in rows
    )
    body = f"""<main><article class="reading"><header class="page-intro"><p class="kicker">{kicker}</p><h1>{h1}</h1><p class="lead">{lead}</p><div class="btn-row"><a class="button" download="" href="../{PL}/{file_name}">Download this library</a><a class="button secondary" href="../examples/">See examples</a><a class="button secondary" href="./">Back to tools</a></div></header>
<section><h2>Tools included</h2>
<table><thead><tr><th aria-label="Tool code"></th><th>Tool</th><th>Use it when...</th><th>What you get</th></tr></thead><tbody>{rows_html}</tbody></table></section>
<section><h2>Mini example</h2>{example}<p class="small">This is a short illustration. Real exchanges are interactive: the tutor asks, you answer, and it responds to what you actually wrote.</p></section></article></main>"""
    write(f"tools/{slug}.html", page(f"{h1} | {BRAND}", body, css="style.css", base="../", body_class="reference"))


tool_page(
    "reflective-foundations", "General library", "Reflective Foundations",
    "The core skills behind any good reflective report: keeping description in check, finding the meaning, handling feelings well, judging depth, and turning learning into action.",
    "01_reflective_foundations_library.md",
    [
        ("RF3", "Description Detox", "Your writing retells events and stops before reflecting.", "Where description ends and reflection should begin."),
        ("RF4", "So-What Deepener", "You can describe it but not say why it mattered.", "Questions that move you from event to meaning."),
        ("RF5", "Feelings, Handled Well", "Feelings are missing, or the passage reads as venting.", "Honest, professional emotional writing tied to learning."),
        ("RF6", web["tools"]["rf6"]["title"], "You are unsure how deep your reflection goes.", "Where it sits: descriptive, reflective or critical, and the next rung."),
        ("RF7", "Learning into Action", "Your reflection ends at \u201cI have learned X\u201d.", "A specific, realistic action you actually own."),
        ("RF8", web["tools"]["rf8"]["title"], "The voice feels like an essay, or over-performed.", "First person, consistent tense, an honest register."),
        ("RF2", "Find Your Focus", "You have nothing written and don\u2019t know what to reflect on.", "One experience of your own worth reflecting on."),
        ("RF9", "AI-Use Record", "Your course or employer expects AI use to be declared.", "An honest, factual record and a first-person summary to adapt."),
        ("RF1", "Which Tool Do I Need?", "You know something is wrong but not which tool fits.", "One or two recommendations with the exact text to give each."),
    ],
    """<p class="example-label">Writer input</p><blockquote>The patient was upset and I didn't know what to say, so I just got the nurse. Then I went to lunch.</blockquote><p class="example-label">Typical tutor response (RF4)</p><div class="sample-output"><p>That tells me what you did. The reflection hasn't started yet. The interesting bit is the moment you didn't know what to say. So what was going on there for you — did you feel out of your depth, worried about saying the wrong thing, unsure of your role? Write one sentence about why that moment mattered, and we'll build from it.</p></div><p class="example-label">What this shows</p><p>The tutor does not supply the feeling or the lesson. It points to where reflection should begin and asks the writer to do it.</p>""",
)

tool_page(
    "reflective-frameworks", "General library", "Reflective Frameworks",
    "Apply a recognised reflective model to your own experience. The tutor guides you through each stage and asks for your content; it never fills the stages in for you.",
    "02_reflective_frameworks_library.md",
    [
        ("FW1", "Gibbs' Reflective Cycle", "You want full structure and emotions matter.", "A guided walk through the six stages."),
        ("FW2", "What? So What? Now What?", "You have a tight word count or fast-paced practice.", "A guided walk through the three questions."),
        ("FW3", "Kolb's Experiential Learning Cycle", "You want to link experience to a general lesson or theory.", "A guided walk through the four stages."),
        ("FW4", "Brookfield's Four Lenses", "You want to test your assumptions from several viewpoints.", "A guided walk through the four lenses."),
        ("FW5", "Choose a Model", "You don't know which model to use.", "A reasoned recommendation for your task."),
        ("FW6", "Anti-Box-Ticking Check", "You filled in the headings but it feels mechanical.", "A check that real reflection is happening underneath."),
        ("RF9", "AI-Use Record (shared)", "You need to record or declare how you used AI.", "An honest, factual record and a first-person summary to adapt."),
    ],
    """<p class="example-label">Writer input</p><blockquote>I'm using Gibbs. For \u201cAnalysis\u201d I wrote: the presentation went badly because I was nervous.</blockquote><p class="example-label">Typical tutor response (FW1)</p><div class="sample-output"><p>That's still close to evaluation — it names what went wrong. Analysis asks <em>why</em>. Why were you nervous: under-prepared, unfamiliar format, a tough audience, high stakes? And why did nerves affect the delivery the way they did? Pick the most honest reason and write a sentence starting \u201cI think this happened because\u2026\u201d.</p></div><p class="example-label">What this shows</p><p>The tutor coaches the difference between evaluation and analysis, and asks the writer to supply the real reason.</p>""",
)

tool_page(
    "nhs-healthcare", "Specialist library", "NHS &amp; Healthcare Reflection",
    "For nurses, midwives, nursing associates and healthcare students. Built around NMC revalidation and UK practice, so it asks fewer setup questions. It will not write your account, and it helps you keep it anonymous.",
    "03_nhs_healthcare_reflection_library.md",
    [
        ("NH1", "NMC Revalidation Reflective Account", "Writing one of your five revalidation accounts.", "A guided account mirroring the NMC form, linked to the Code."),
        ("NH2", "Practice Placement Reflection", "Reflecting on a placement as a student.", "A reflection focused on your development."),
        ("NH3", "Significant Event Reflection", "Reflecting on a critical incident.", "Constructive, anonymised, learning-focused reflection."),
        ("NH4", "Anonymisation and Confidentiality Check", "Before you save or share any reflection.", "A flag of anything that could identify a person, with fixes."),
        ("NH5", "Link to the Code", "You need to connect a reflection to the Code.", "A genuine link to the four Code themes, in your words."),
        ("NH6", "Reflective Discussion Prep", "Getting ready for the reflective discussion.", "Practice talking through your accounts."),
        ("RF9", "AI-Use Record (shared)", "You need to record or declare how you used AI.", "An honest, factual record and a first-person summary to adapt."),
    ],
    """<p class="example-label">Writer input (pasted into NH4)</p><blockquote>On 3 March on Ward 7 at St Elsewhere's, I cared for Mr J, an 82-year-old man with motor neurone disease, who\u2026</blockquote><p class="example-label">Typical tutor response (NH4)</p><div class="sample-output"><p>A few things here could identify someone, even though it's just one sentence: the exact date, the ward and hospital name, the patient's initial and age, and a specific condition. Together those could point to one person. Try: \u201cI cared for an older man with a life-limiting neurological condition.\u201d Keep the date and place out. Removing the name alone wouldn't be enough.</p></div><p class="example-label">What this shows</p><p>The check protects real people, and explains <em>why</em> each detail is a risk so the writer learns to anonymise themselves.</p>""",
)

tool_page(
    "medical", "Specialist library", "Medical Reflection",
    "For doctors, medical students, physician associates and anaesthesia associates. Built around UK reflective-practice guidance (AoMRC, COPMeD, GMC and the Medical Schools Council), with insight, anonymisation and tone at its centre.",
    "04_medical_reflection_library.md",
    [
        ("MD1", "Reflective Practitioner Entry", "Writing a portfolio, appraisal or training reflection.", "An insight-first entry, learning and actions foregrounded."),
        ("MD2", "Insight Builder", "Your entry is still mostly description.", "Questions that draw out genuine insight in your words."),
        ("MD3", "Anonymisation and Disclosure Awareness", "Before you save a reflective note.", "An anonymity check plus accurate, calm context on how notes may be used."),
        ("MD4", "Significant Event and Feedback Reflection", "Reflecting on an event, complaint or compliment.", "Constructive, anonymised reflection focused on learning."),
        ("MD5", "Tone and Safety Check", "You want to be sure the tone is right.", "A flag of blame, venting or heat-of-the-moment framing."),
        ("MD6", "Capability and Curriculum Linkage", "Linking a reflection to a curriculum capability.", "A genuine link in your own words to confirm with your supervisor."),
        ("RF9", "AI-Use Record (shared)", "You need to record or declare how you used AI.", "An honest, factual record and a first-person summary to adapt."),
    ],
    """<p class="example-label">Writer input (pasted into MD2)</p><blockquote>I missed the deteriorating obs on a patient because I was busy. Lesson learned, I'll be more careful.</blockquote><p class="example-label">Typical tutor response (MD2)</p><div class="sample-output"><p>\u201cI'll be more careful\u201d is a resolution, not yet insight. What did this show you about how you prioritise and escalate when you're stretched? What specifically would you do differently next time the workload spikes — a check at set points, handover, asking for help earlier? Write the insight as something you now understand about your own practice.</p></div><p class="example-label">What this shows</p><p>The tutor pushes past a generic lesson toward demonstrable insight, which the writer must articulate themselves.</p>""",
)

tool_page(
    "us-academic", "Specialist library", "US &amp; Academic Reflection",
    "For students in US higher education reflecting on experiential, civic and service-learning. Uses the DEAL model and defaults to US English. It ties reflection to course outcomes without writing it for you.",
    "05_us_academic_reflection_library.md",
    [
        ("US1", "DEAL Model", "You want a structured critical-reflection model.", "A guided walk through Describe, Examine, Articulate Learning."),
        ("US2", "Service-Learning Reflection", "Reflecting on community-engaged work.", "Reflection on academic, personal and civic learning."),
        ("US3", "Reflective Journal", "Keeping a journal that deepens over time.", "A repeatable prompt and pattern-spotting across entries."),
        ("US4", "Link to Learning Outcomes", "A rubric asks you to connect to outcomes.", "A specific link in your own words, pitched at the right level."),
        ("US5", "ePortfolio Reflective Statement", "Framing a piece of work in a portfolio.", "An honest statement of what the work shows."),
        ("US6", "Critical Incident Reflection", "Reflecting on a turning point.", "A focused reflection on what changed and why."),
        ("RF9", "AI-Use Record (shared)", "You need to record or declare how you used AI.", "An honest, factual record and a first-person summary to adapt."),
    ],
    """<p class="example-label">Writer input (Examine step, pasted into US1)</p><blockquote>At the food bank I learned that poverty is bad and we should help people.</blockquote><p class="example-label">Typical tutor response (US1)</p><div class="sample-output"><p>That's a general statement you could have written before going. The Examine step asks you to connect this specific experience to course material and to test your assumptions. What did you actually observe that surprised you or challenged an assumption you arrived with? Which concept from the course helps explain it? Answer with one concrete observation and the concept it connects to.</p></div><p class="example-label">What this shows</p><p>The tutor moves the writer from a platitude to evidence-based examination, in their own words.</p>""",
)

print("tool pages done")

# ---------------------------------------------------------------------------
# SINGLE-TOOL DOWNLOADS
# ---------------------------------------------------------------------------
_METADATA = bpl.load_tool_metadata()
_ST = "prompt-libraries/single-tools"

def _single_tool_rows():
    rows = []
    current_family = None
    for tool in _METADATA.values():
        if tool.family != current_family:
            current_family = tool.family
            rows.append(f'<tr class="family-row"><th colspan="3">{tool.family_label}</th></tr>')
        fname = bpl.single_tool_filename(tool)
        rows.append(
            f'<tr><td><strong>{tool.code}</strong></td><td>{tool.title}</td>'
            f'<td><a class="button secondary" download="" href="../{_ST}/{fname}">Download</a></td></tr>'
        )
    return "".join(rows)

single_tools_body = f"""<main><article class="reading"><header class="page-intro"><p class="kicker">Downloads</p><h1>Single-tool downloads</h1><p class="lead">Each file below contains one tool plus the shared rules and help system — the smallest possible download, for free plans and platforms with tight upload or message limits. Upload it and the tool starts immediately, with no menu.</p>
<div class="btn-row"><a class="button" download="" href="../{_ST}/reflective_writer_single_tool_packs.zip">Download all single-tool packs (zip)</a><a class="button secondary" href="./">Back to tools</a></div></header>
<section><p>A single-tool pack keeps the same rules as the full libraries: the tutor questions and reviews, and it will not write your reflection for you. To switch tools, download a different pack, a <a href="./">mini library</a>, or the master library. If you are unsure which tool you need, the mini libraries include <strong>RF1 — Which Tool Do I Need?</strong></p>
<table><thead><tr><th aria-label="Tool code"></th><th>Tool</th><th aria-label="Download"></th></tr></thead><tbody>{_single_tool_rows()}</tbody></table></section>
<section class="notice"><span class="tag">Privacy</span><p>As always: never paste or upload anything that could identify a real patient, service user, client, colleague or other person.</p></section></article></main>"""
write("tools/single-tools.html", page(f"Single-tool downloads | {BRAND}", single_tools_body, css="style.css", base="../", body_class="reference"))

print("single-tools page done")

# Keep the introduction and journal page on the same release and tool catalogue.
desktop_body = f"""<main class="container journal-tour">
<section class="tour-intro"><div><p class="kicker">Local journal · {desktop_version}</p>
<h1>{desktop_name}</h1>
<p class="lead">What did you notice? What might you try next? Write about one moment, then come back to see what changed.</p>
<div class="btn-row"><a class="button" href="#install">Get the desktop app</a><a class="button secondary" href="#practice">Try an example</a></div></div>
<figure><a href="journal.png"><img src="journal.png" alt="Fictional meeting reflection beside an action plan to invite another view." /></a><figcaption>Open the full journal view · fictional example</figcaption></figure></section>
<section id="practice" class="panel"><h2>Try a reflection about a meeting</h2>
<blockquote>I moved on when the group fell quiet. I assumed silence meant agreement.</blockquote>
<ol><li><strong>Write.</strong> Choose New reflection and enter the two sentences. Save a version. What else might the silence have meant?</li>
<li><strong>Ask about one passage.</strong> Highlight the sentences and choose Review selection. Try {escape(web['tools']['rf6']['title'])} (RF6) to explore your assumption, or {escape(web['tools']['rf8']['title'])} (RF8) to check how you describe the moment.</li>
<li><strong>Review.</strong> Choose Preview prompt. Copy it to your own chat or use a configured provider. Keep useful feedback beside your writing. Revise in your own words and compare drafts under Versions.</li>
<li><strong>Follow up.</strong> Under Action plan, record one change, such as asking everyone for a different view. Pick a review date. After the next meeting, record what happened.</li></ol></section>
<section id="screens" class="panel"><h2>See the screens</h2>
<div class="screens">
<figure><a href="preview.png"><img src="preview.png" width="1280" height="720" loading="lazy" alt="The whole prompt shown before it is copied, with a box to confirm identifying details are removed."></a><figcaption>Check exactly what you will share.</figcaption></figure>
<figure><a href="versions.png"><img src="versions.png" width="1280" height="720" loading="lazy" alt="A saved version of the reflection beside the current one."></a><figcaption>Go back to your earlier words.</figcaption></figure>
<figure><a href="action.png"><img src="action.png" width="1280" height="720" loading="lazy" alt="An action plan with a review date beside the reflection."></a><figcaption>Decide what to try next.</figcaption></figure>
</div>
<p>The reflection in these pictures is made up. <a href="https://markbeachill.github.io/ui-review/ui-review/reflective/">See every screen</a></p></section>
<div class="tour-notes"><section><h2>What stays on your computer?</h2><p>You can write, save versions and export offline. Word and Markdown exports cover one reflection. Use Back up journal to keep versions and feedback too.</p></section>
<section><h2>What goes to AI?</h2><p>Preview the prompt and selected excerpt before sharing. Remove identifying details and check your organisation’s rules. A connected provider may store what you send or charge for it. <a href="how-to-use-ai.html">See which way of using AI suits you</a>. <a href="../guides/anonymisation.html">Read the anonymisation guide</a>.</p></section></div>
<section class="panel" id="install"><h2>Download {desktop_name} {desktop_version}</h2>
{desktop_downloads}
<p>On Windows, run the installer or extract the complete portable ZIP. For a browser option, <a href="../try-it/">try the hosted tutor</a>. It cannot open your local journal.</p>
<p><a href="https://github.com/markbeachill/reflectivewriter/releases">Release history</a></p></section></main>"""
write("desktop/index.html", page(desktop_name + " | " + escape(web["labels"]["app-name"]), desktop_body, base="../"))

# Opened by the desktop app's Help buttons. The choices match "How to ask" in desktop/ui/index.html.
ai_help_body = f"""<main><article class="reading"><header class="page-intro"><p class="kicker"><a href="./">{desktop_name}</a></p><h1>How to use AI with {desktop_name}</h1>
<p class="lead">{desktop_name} has no AI of its own. Under <strong>How to ask</strong>, on the Tutor tab, you choose which AI reads your passage and how it gets there.</p></header>
<section><p><strong>Not sure? Choose Copy into my AI chat.</strong> It needs no setting up, and it works with the free version of the AI chat you already use.</p></section>
<section id="choose"><h2>Which should I choose?</h2>
<table><thead><tr><th>If this is you</th><th>Choose</th><th>Cost</th></tr></thead><tbody>
<tr><td>You are new to this, or you are under 18</td><td><a href="#copy">Copy into my AI chat</a></td><td>Free, or the chat plan you already have</td></tr>
<tr><td>You want your reflection to stay on your own computer</td><td><a href="#ollama">Ollama on this computer</a></td><td>Free, but needs a fairly powerful computer</td></tr>
<tr><td>You want replies to arrive in the app, without paying</td><td><a href="#key">OpenRouter API</a>, with a free model</td><td>Free, with a daily limit</td></tr>
<tr><td>You want one particular AI and are happy to pay for what you use</td><td><a href="#key">OpenAI, Anthropic, Google or OpenRouter API</a></td><td>Pay as you go</td></tr>
</tbody></table></section>
<section id="copy"><h2>Copy into my AI chat (recommended)</h2>
<ol><li>Select a passage, take out anything that could identify someone, and choose <strong>Preview prompt</strong>.</li>
<li>Read it, tick the box and choose <strong>Copy prompt</strong>.</li>
<li>Open your AI chat, paste the prompt (Ctrl+V) and send it.</li>
<li>Copy the reply into the box under <strong>{escape(apps["reflective-desktop"]["labels"]["feedback"])}</strong> and choose <strong>Keep feedback</strong>.</li></ol>
<p>Any of these will do. If you already use one, stay with it.</p>
<ul><li><a href="https://chatgpt.com/" target="_blank" rel="noopener">ChatGPT</a>, from OpenAI</li>
<li><a href="https://claude.ai/new" target="_blank" rel="noopener">Claude</a>, from Anthropic</li>
<li><a href="https://gemini.google.com/app" target="_blank" rel="noopener">Gemini</a>, from Google</li>
<li><a href="https://copilot.microsoft.com/" target="_blank" rel="noopener">Microsoft Copilot</a></li>
<li><a href="https://chat.mistral.ai/chat" target="_blank" rel="noopener">Le Chat</a>, from Mistral</li></ul>
<p>If your university or employer gives you an approved AI chat, use that one.</p></section>
<section id="ollama"><h2>Ollama on this computer</h2>
<p><a href="https://ollama.com/" target="_blank" rel="noopener">Ollama</a> runs an AI model on your computer. There is no key and nothing to pay, and with a model you have downloaded your passage stays on your computer. The answers are usually weaker than the big services give.</p>
<ol><li><a href="https://ollama.com/download" target="_blank" rel="noopener">Download Ollama</a> and install it.</li>
<li>Download a model with it. Ollama's website lists them, with their sizes. Avoid models marked cloud, which run on Ollama's computers.</li>
<li>In {desktop_name}, choose <strong>Ollama on this computer</strong> and type the model's name exactly as Ollama shows it.</li></ol></section>
<section id="key"><h2>Use an API key</h2>
<p>An API key is a long password that lets an app use an AI service on your account. You normally pay the service for each request. Paying for ChatGPT Plus, Claude Pro or a similar chat plan does not include this: it is a separate account with its own bill.</p>
<ol><li>Make a key on the service's website. Most ask you to add a payment method first. Set a spending limit if the service offers one.</li>
<li>Choose the service under <strong>How to ask</strong>, then type a model name and paste the key. {desktop_name} does not keep the key, so you paste it for each request.</li></ol>
<table><thead><tr><th>Get a key</th><th>A model name to start with</th></tr></thead><tbody>
<tr><td><a href="https://platform.openai.com/api-keys" target="_blank" rel="noopener">OpenAI</a></td><td><code>gpt-6.2-sol</code></td></tr>
<tr><td><a href="https://platform.claude.com/settings/keys" target="_blank" rel="noopener">Anthropic</a> (Claude)</td><td><code>claude-sonnet-5-5</code></td></tr>
<tr><td><a href="https://aistudio.google.com/apikey" target="_blank" rel="noopener">Google AI Studio</a> (Gemini, for people aged 18 and over)</td><td><code>gemini-3.8-flash</code></td></tr>
<tr><td><a href="https://openrouter.ai/settings/keys" target="_blank" rel="noopener">OpenRouter</a> (many AIs with one key)</td><td><code>openrouter/free</code> for its free models</td></tr>
</tbody></table>
<p>Services replace their models often. If a name stops working, look for the current one on the service's website. Never share a key. If someone else may have seen it, delete it there and make a new one.</p></section>
<section class="notice" id="privacy"><span class="tag">Privacy first</span><h2>Before you send anything</h2>
<ul><li>Except with a downloaded Ollama model, the AI service receives the passage you send, under its own terms. Some keep it or use it to improve their AI, free ones especially.</li>
<li>Take out names, dates, places and details that together could identify someone. <a href="../guides/anonymisation.html">Read the anonymisation guide</a>.</li>
<li>Follow your course, employer and regulator rules. They may name the AI you are allowed to use.</li>
<li>Each service has a minimum age. API keys are meant for adults.</li></ul></section>
<section id="problems"><h2>If it doesn't work</h2>
<ul><li>Check the model name for spelling, and copy the key again.</li><li>Check that your account with the service has credit, or wait if you have reached a limit.</li>
<li>With Ollama, check that it is running.</li><li>Otherwise choose Copy into my AI chat. Your journal is not affected.</li></ul>
<p><a class="button" href="./">About {desktop_name}</a></p></section></article></main>"""
write("desktop/how-to-use-ai.html", page(f"How to use AI with {desktop_name} | " + escape(web["labels"]["app-name"]), ai_help_body, base="../", body_class="reference"))
