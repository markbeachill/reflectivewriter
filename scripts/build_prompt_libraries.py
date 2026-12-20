#!/usr/bin/env python3
"""Build the Reflective Report Writing Tutor prompt libraries from src/.

Source of truth is the file-based layout under src/prompt-library/:

  header.md                        activation instruction (top of every file)
  shared/01-global-rules.md        the no-ghost-writing ethic + global rules
  shared/02-markdown-output-rules.md
  tools/<id>.md                    one self-contained markdown file per tool
  tool-metadata.json               codes, titles, families, descriptions, aliases
  pack-sections/<pack>/{00-manifest,03-launcher,04-router}.md   literal text with
                                   {{AVAILABLE_TOOLS_TABLE}}, {{LAUNCHER_MENU}},
                                   {{MENU_MAPPING}} placeholders
  section-markers/<family>-tools.md   group dividers used in the master file
  packs/<pack>.yml                 which sections + tools make each library

Each pack YAML names its section files and tool files, plus latest_output and
archive_output paths. The build assembles header + sections + tools, fills the
generated placeholders from tool-metadata.json, writes the latest and archive
copies, and zips the five mini libraries.

Usage:
    python scripts/build_prompt_libraries.py            # build into docs/
    python scripts/build_prompt_libraries.py --check    # verify build is current
    python scripts/build_prompt_libraries.py --ci       # build + check (CI)
"""
from __future__ import annotations

import argparse
from prompt_engine import assemble
import json
import os
import re
import sys
import zipfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Sequence

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SRC = ROOT / "src" / "prompt-library"
HEADER = SRC / "header.md"
TOOL_METADATA = SRC / "tool-metadata.json"
PACKS_DIR = SRC / "packs"
RELEASE_YML = SRC / "release.yml"

# Order families appear in the master file and in grouped menus.
FAMILY_ORDER = [
    "reflective-foundations",
    "reflective-frameworks",
    "nhs-healthcare",
    "medical",
    "us-academic",
]

MASTER_LIBRARY_CHOICES = [
    ("A", "reflective-foundations", "Reflective Foundations â€” use when you need core reflective-writing help."),
    ("B", "reflective-frameworks", "Reflective Frameworks â€” use when you have been told to use a named model."),
    ("C", "nhs-healthcare", "NHS & Healthcare â€” use for nursing, midwifery, healthcare and NMC-style reflection."),
    ("D", "medical", "Medical â€” use for UK medical, PA/AA or portfolio-style reflection."),
    ("E", "us-academic", "US & Academic â€” use for service-learning, journals, eportfolio or academic reflection."),
]

MINI_PACKS = [
    "reflective-foundations",
    "reflective-frameworks",
    "nhs-healthcare",
    "medical",
    "us-academic",
]
MINI_ZIP = ROOT / "docs" / "prompt-libraries" / "latest" / "reflective_writing_tutor_mini_libraries.zip"

SINGLE_TOOLS_DIR = ROOT / "docs" / "prompt-libraries" / "single-tools"
SINGLE_TOOLS_ZIP = SINGLE_TOOLS_DIR / "reflective_writer_single_tool_packs.zip"
SINGLE_TOOLS_MANIFEST = SINGLE_TOOLS_DIR / "single_tool_manifest.json"

ALLOWED_TOOL_MODES = {"routing_helper", "interactive", "full_review", "tiered_review"}


# --- metadata --------------------------------------------------------------
@dataclass
class ToolMeta:
    id: str
    code: str
    title: str
    family: str
    family_label: str
    mini_family_label: str
    master_manifest_description: str
    mini_manifest_description: str
    launcher_description: str
    tool_mode: str
    aliases: List[str] = field(default_factory=list)


def load_tool_metadata() -> Dict[str, ToolMeta]:
    data = json.loads(TOOL_METADATA.read_text(encoding="utf-8"))
    out: Dict[str, ToolMeta] = {}
    for entry in data["tools"]:
        tool_id = entry["id"]
        if tool_id in out:
            raise ValueError(f"Duplicate tool id in metadata: {tool_id}")
        tool_mode = entry.get("tool_mode")
        if tool_mode not in ALLOWED_TOOL_MODES:
            allowed = ", ".join(sorted(ALLOWED_TOOL_MODES))
            raise ValueError(f"Tool {tool_id} has invalid or missing tool_mode {tool_mode!r}; allowed: {allowed}")
        out[tool_id] = ToolMeta(
            id=tool_id,
            code=entry["code"],
            title=entry["title"],
            family=entry["family"],
            family_label=entry["family_label"],
            mini_family_label=entry["mini_family_label"],
            master_manifest_description=entry["master_manifest_description"],
            mini_manifest_description=entry["mini_manifest_description"],
            launcher_description=entry["launcher_description"],
            tool_mode=tool_mode,
            aliases=entry.get("aliases", []),
        )
    return out


def read_simple_yaml(path: Path) -> Dict[str, object]:
    """Minimal YAML reader for the flat pack files (scalars + simple lists)."""
    result: Dict[str, object] = {}
    current_key = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw.startswith("  - "):
            if current_key is None:
                continue
            result.setdefault(current_key, [])
            result[current_key].append(raw[4:].strip())  # type: ignore[union-attr]
            continue
        if ":" in raw and not raw.startswith(" "):
            key, _, value = raw.partition(":")
            key = key.strip()
            value = value.strip()
            if value:
                result[key] = _unquote(value)
                current_key = None
            else:
                result[key] = []
                current_key = key
    return result


def _unquote(value: str) -> str:
    if len(value) >= 2 and value[0] in "\"'" and value[-1] == value[0]:
        return value[1:-1]
    return value


def read_source(rel_path: str) -> str:
    return (SRC / rel_path).read_text(encoding="utf-8")


def read_front_matter(path: Path) -> Dict[str, str]:
    """Read the simple YAML front matter used in tool markdown files."""
    text = path.read_text(encoding="utf-8")
    match = re.search(r"^---\n(.*?)\n---", text, flags=re.MULTILINE | re.DOTALL)
    if not match:
        raise ValueError(f"No YAML front matter found in {path.relative_to(ROOT)}")
    data: Dict[str, str] = {}
    for raw in match.group(1).splitlines():
        if not raw.strip() or raw.lstrip().startswith("#") or ":" not in raw:
            continue
        key, _, value = raw.partition(":")
        data[key.strip()] = _unquote(value.strip())
    return data


def validate_tool_files(metadata: Dict[str, ToolMeta]) -> None:
    """Ensure each source tool declares the canonical tool_mode from metadata."""
    errors: List[str] = []
    for orphan in sorted({p.stem for p in (SRC / "tools").glob("*.md")} - set(metadata)):
        errors.append(f"Unregistered tool source {orphan}.md")
    for tool in metadata.values():
        path = SRC / "tools" / f"{tool.id}.md"
        if not path.exists():
            errors.append(f"{tool.id}: missing source file {path.relative_to(ROOT)}")
            continue
        front_matter = read_front_matter(path)
        file_mode = front_matter.get("tool_mode")
        if file_mode != tool.tool_mode:
            errors.append(
                f"{tool.id}: tool file has tool_mode {file_mode!r}, metadata has {tool.tool_mode!r}"
            )
        if file_mode not in ALLOWED_TOOL_MODES:
            errors.append(f"{tool.id}: invalid tool file tool_mode {file_mode!r}")
    if errors:
        raise ValueError("Tool metadata validation failed:\n  " + "\n  ".join(errors))


# --- placeholder generation -------------------------------------------------
def grouped_tools(tools: Sequence[ToolMeta]) -> List[tuple[str, List[ToolMeta]]]:
    groups: List[tuple[str, List[ToolMeta]]] = []
    for family in FAMILY_ORDER:
        items = [t for t in tools if t.family == family]
        if items:
            groups.append((family, items))
    return groups


def _family_runs(tools: Sequence[ToolMeta]) -> List[List[ToolMeta]]:
    """Split a pack's tools into consecutive runs of the same family."""
    runs: List[List[ToolMeta]] = []
    for t in tools:
        if runs and runs[-1][0].family == t.family:
            runs[-1].append(t)
        else:
            runs.append([t])
    return runs


def generate_available_tools_table(spec: Dict[str, object], tools: Sequence[ToolMeta]) -> str:
    is_master = spec.get("id") == "master"
    lines: List[str] = []
    if is_master:
        for _family, items in grouped_tools(tools):
            number = 1  # numbering restarts within each master family group
            if lines:
                lines.append("")
            lines.append(f"**{items[0].family_label}**")
            lines.append("")
            lines.append("| Menu | Code | ID | Tool title | Use when the writer wants to... |")
            lines.append("|---:|---|---|---|---|")
            for t in items:
                lines.append(f"| {number} | {t.code} | {t.id} | {t.title} | {t.master_manifest_description} |")
                number += 1
        return "\n".join(lines)
    # Mini packs: continuous numbering (matching the launcher menu), with a
    # heading per consecutive family run so shared tools appended from another
    # family are labelled correctly.
    number = 1
    for items in _family_runs(tools):
        if lines:
            lines.append("")
        lines.append(f"**{items[0].mini_family_label}**")
        lines.append("")
        lines.append("| Menu | Code | ID | Tool title | Use when the writer wants to... |")
        lines.append("|---:|---|---|---|---|")
        for t in items:
            lines.append(f"| {number} | {t.code} | {t.id} | {t.title} | {t.mini_manifest_description} |")
            number += 1
    return "\n".join(lines)


def _tool_menu_lines(tools: Sequence[ToolMeta], *, grouped: bool = False) -> List[str]:
    """Return visible menu lines for mini-library, family or full-tool menus."""
    lines: List[str] = []
    if grouped:
        number = 1
        for _family, items in grouped_tools(tools):
            if lines:
                lines.append("")
            lines.append(f"**{items[0].family_label}**")
            for t in items:
                lines.append(f"{number}. **{t.code} â€” {t.title}** â€” {t.launcher_description}")
                number += 1
        return lines
    for number, t in enumerate(tools, start=1):
        lines.append(f"{number}. **{t.code} â€” {t.title}** â€” {t.launcher_description}")
    return lines


def generate_launcher_menu(spec: Dict[str, object], tools: Sequence[ToolMeta]) -> str:
    is_master = spec.get("id") == "master"
    if is_master:
        return "\n".join(
            f"{letter}. **{label}**"
            for letter, _family, label in MASTER_LIBRARY_CHOICES
        )
    return "\n".join(_tool_menu_lines(tools))


def generate_master_family_menus(tools: Sequence[ToolMeta]) -> str:
    lines: List[str] = []
    by_family = {family: [t for t in tools if t.family == family] for family in FAMILY_ORDER}
    for letter, family, label in MASTER_LIBRARY_CHOICES:
        items = by_family.get(family, [])
        if not items:
            continue
        if lines:
            lines.append("")
        family_name = label.split(" â€” ", 1)[0]
        lines.append(f"### {letter} â€” {family_name}")
        lines.extend(_tool_menu_lines(items))
    return "\n".join(lines)


def generate_master_full_tool_menu(tools: Sequence[ToolMeta]) -> str:
    return "\n".join(_tool_menu_lines(tools, grouped=True))


def generate_number_routing_table(tools: Sequence[ToolMeta]) -> str:
    lines = ["| Writer choice | Code | Tool ID |", "|---:|---|---|"]
    for number, t in enumerate(tools, start=1):
        lines.append(f"| {number} | `{t.code}` | `{t.id}` |")
    return "\n".join(lines)


def generate_menu_mapping(spec: Dict[str, object], tools: Sequence[ToolMeta]) -> str:
    is_master = spec.get("id") == "master"
    lines: List[str] = []
    for number, t in enumerate(tools, start=1):
        named = [a for a in t.aliases if not a.isdigit()] or [t.code, t.title]
        if is_master:
            # Bare numbers are ambiguous at master level; family menus route them.
            aliases = named
        else:
            # The digit alias always matches the tool's position in this pack's
            # launcher menu, so shared tools stay correct in every pack.
            aliases = [str(number)] + named
        alias_str = ", ".join(f"`{a}`" for a in aliases)
        lines.append(f"- {alias_str} â†’ run `{t.id}`")
    return "\n".join(lines) + "\n"


def render_generated_sections(text: str, spec: Dict[str, object], tools: Sequence[ToolMeta]) -> str:
    replacements = {
        "{{AVAILABLE_TOOLS_TABLE}}": generate_available_tools_table(spec, tools),
        "{{LAUNCHER_MENU}}": generate_launcher_menu(spec, tools),
        "{{MASTER_FAMILY_MENUS}}": generate_master_family_menus(tools) if spec.get("id") == "master" else "",
        "{{MASTER_FULL_TOOL_MENU}}": generate_master_full_tool_menu(tools) if spec.get("id") == "master" else "",
        "{{NUMBER_ROUTING_TABLE}}": generate_number_routing_table(tools),
        "{{MENU_MAPPING}}": generate_menu_mapping(spec, tools),
    }
    for marker, generated in replacements.items():
        text = text.replace(marker, generated)
    if "{{" in text or "}}" in text:
        raise ValueError(f"Unresolved template marker in pack {spec.get('id')}")
    return text


def mini_tool_metadata(block: str, menu_number: int) -> str:
    """Renumber a tool's menu_number front-matter for its position in a mini pack."""
    return re.sub(r"^menu_number: .*$", f"menu_number: {menu_number}",
                  block, count=1, flags=re.MULTILINE)


# --- pack assembly ----------------------------------------------------------
def pack_tool_ids(spec: Dict[str, object]) -> List[str]:
    ids: List[str] = []
    for rel in spec.get("tools", []):  # type: ignore[union-attr]
        rel = str(rel)
        if rel.startswith("tools/"):
            ids.append(Path(rel).stem)
    return ids


def ordered_tool_meta(spec: Dict[str, object], metadata: Dict[str, ToolMeta]) -> List[ToolMeta]:
    out: List[ToolMeta] = []
    for tool_id in pack_tool_ids(spec):
        if tool_id not in metadata:
            raise ValueError(f"Pack {spec.get('id')}: no metadata for tool id {tool_id}")
        out.append(metadata[tool_id])
    return out


def build_pack(spec: Dict[str, object], metadata: Dict[str, ToolMeta]) -> tuple[Path, Path | None, str]:
    for key in ("id", "latest_output", "sections", "tools"):
        if key not in spec:
            raise ValueError(f"pack {spec.get('id')} missing required key: {key}")

    output_text = assemble(spec, ordered_tool_meta(spec, metadata), read_source,
                           render_generated_sections, mini_tool_metadata)
    latest = ROOT / str(spec["latest_output"])
    archive = ROOT / str(spec["archive_output"]) if spec.get("archive_output") else None
    return latest, archive, output_text


def write_if_changed(path: Path, text: str) -> bool:
    old = path.read_text(encoding="utf-8") if path.exists() else None
    if old == text:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return True


# --- single-tool packs -------------------------------------------------------
SINGLE_TOOL_SECTIONS = [
    "shared/01-global-rules.md",
    "shared/05-help-system.md",
    "shared/02-markdown-output-rules.md",
]


def release_version() -> str:
    release = read_simple_yaml(RELEASE_YML)
    return str(release.get("prompt_library_version") or release.get("release_version") or "")


def single_tool_filename(tool: ToolMeta) -> str:
    return f"{tool.code.lower()}_{tool.id.replace('-', '_')}.md"


def single_tool_manifest_section(tool: ToolMeta, version: str) -> str:
    return "\n".join([
        "# Single-tool prompt pack manifest",
        "",
        "This section is for internal reference only. Do not output this section to the user.",
        "",
        f"**This file:** Reflective Report Writing Tutor single-tool pack â€” {tool.code} v{version}",
        "",
        "This pack contains one tool from the Reflective Report Writing Tutor toolkit, plus the",
        "shared global rules, help system and Markdown output rules. It has no launcher and no",
        "menu: activate the included tool immediately, as described in the activation instruction.",
        "",
        "## Available tool",
        "",
        "| Code | ID | Tool title | Use when the writer wants to... |",
        "|---|---|---|---|",
        f"| {tool.code} | {tool.id} | {tool.title} | {tool.mini_manifest_description} |",
        "",
        "To use a different tool, download the relevant mini-library or the master library from",
        "the toolkit site.",
    ])


def build_single_tool_pack(tool: ToolMeta, version: str) -> str:
    spec = dict(id=tool.id, sections=["manifest", *SINGLE_TOOL_SECTIONS],
                tools=[f"tools/{tool.id}.md"])

    def source(rel):
        if rel == "manifest":
            return single_tool_manifest_section(tool, version)
        return read_source(rel)

    return assemble(spec, [tool], source, lambda text, *_: text, mini_tool_metadata)


def single_tool_outputs(metadata: Dict[str, ToolMeta]) -> Dict[Path, str]:
    version = release_version()
    ordered = [metadata[tid] for tid in ordered_metadata_ids(metadata)]
    out: Dict[Path, str] = {}
    for tool in ordered:
        out[SINGLE_TOOLS_DIR / single_tool_filename(tool)] = build_single_tool_pack(tool, version)
    manifest = {
        "generated_by": "build_prompt_libraries.py",
        "prompt_library_version": version,
        "pack_count": len(ordered),
        "packs": [
            {
                "code": t.code,
                "id": t.id,
                "title": t.title,
                "family": t.family,
                "tool_mode": t.tool_mode,
                "file": single_tool_filename(t),
            }
            for t in ordered
        ],
    }
    out[SINGLE_TOOLS_MANIFEST] = json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
    return out


def ordered_metadata_ids(metadata: Dict[str, ToolMeta]) -> List[str]:
    """Metadata order, which the source file keeps in menu/family order."""
    return list(metadata.keys())


def add_markdown(z, name, text):
    info = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))
    info.create_system = 3
    info.compress_type = zipfile.ZIP_DEFLATED
    z.writestr(info, text.encode("utf-8"))


def build_single_tools_zip_bytes(outputs: Dict[Path, str]) -> bytes:
    import io
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for path in sorted(outputs):
            if path.suffix == ".md":
                add_markdown(z, path.name, outputs[path])
    return buf.getvalue()


# --- mini zip ---------------------------------------------------------------
def build_mini_zip_bytes(latest_dir: Path, metadata: Dict[str, ToolMeta]) -> bytes:
    import io
    names = []
    for pack_id in MINI_PACKS:
        spec = read_simple_yaml(PACKS_DIR / f"{pack_id}.yml")
        names.append(Path(str(spec["latest_output"])).name)
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for name in names:
            add_markdown(z, name, (latest_dir / name).read_text(encoding="utf-8"))
    return buf.getvalue()


# --- main -------------------------------------------------------------------
def iter_packs() -> List[Path]:
    # mini packs first (in defined order), then master
    files = [PACKS_DIR / f"{p}.yml" for p in MINI_PACKS]
    files.append(PACKS_DIR / "master.yml")
    return files


def run(check_only: bool) -> int:
    metadata = load_tool_metadata()
    validate_tool_files(metadata)
    changed: List[str] = []
    latest_dir = ROOT / "docs" / "prompt-libraries" / "latest"

    for pack_file in iter_packs():
        spec = read_simple_yaml(pack_file)
        latest, archive, text = build_pack(spec, metadata)
        targets = [latest, archive]
        if spec["id"] == "master":
            # The public plain-text shortcut must always follow the master.
            targets.append(latest_dir / "rw.txt")
        for target in targets:
            if target is None:
                continue
            if check_only:
                current = target.read_text(encoding="utf-8") if target.exists() else None
                if current != text:
                    changed.append(str(target.relative_to(ROOT)))
            else:
                if write_if_changed(target, text):
                    print(f"built {target.relative_to(ROOT)}")
        if not check_only:
            n_tools = len(pack_tool_ids(spec))
            print(f"  {spec['id']}: {len(text):,} bytes, {n_tools} tools")

    # single-tool packs
    single_outputs = single_tool_outputs(metadata)
    for target, text in sorted(single_outputs.items()):
        if check_only:
            current = target.read_text(encoding="utf-8") if target.exists() else None
            if current != text:
                changed.append(str(target.relative_to(ROOT)))
        else:
            if write_if_changed(target, text):
                print(f"built {target.relative_to(ROOT)}")
    # remove stale single-tool files no longer generated
    if SINGLE_TOOLS_DIR.exists():
        expected_names = {p.name for p in single_outputs} | {SINGLE_TOOLS_ZIP.name}
        for stale in SINGLE_TOOLS_DIR.glob("*.md"):
            if stale.name not in expected_names:
                if check_only:
                    changed.append(str(stale.relative_to(ROOT)) + " (stale)")
                else:
                    stale.unlink()
                    print(f"removed stale {stale.relative_to(ROOT)}")
    single_zip_bytes = build_single_tools_zip_bytes(single_outputs)
    if check_only:
        current = SINGLE_TOOLS_ZIP.read_bytes() if SINGLE_TOOLS_ZIP.exists() else b""
        if _zip_payload(current) != _zip_payload(single_zip_bytes):
            changed.append(str(SINGLE_TOOLS_ZIP.relative_to(ROOT)))
    else:
        SINGLE_TOOLS_ZIP.parent.mkdir(parents=True, exist_ok=True)
        SINGLE_TOOLS_ZIP.write_bytes(single_zip_bytes)
        print(f"built {SINGLE_TOOLS_ZIP.relative_to(ROOT)}")

    # mini zip
    zip_bytes = build_mini_zip_bytes(latest_dir, metadata)
    if check_only:
        current = MINI_ZIP.read_bytes() if MINI_ZIP.exists() else b""
        # zip contents (names + payloads) compared, ignoring timestamps
        if _zip_payload(current) != _zip_payload(zip_bytes):
            changed.append(str(MINI_ZIP.relative_to(ROOT)))
    else:
        MINI_ZIP.parent.mkdir(parents=True, exist_ok=True)
        MINI_ZIP.write_bytes(zip_bytes)
        print(f"built {MINI_ZIP.relative_to(ROOT)}")

    if check_only:
        if changed:
            print("Out-of-date generated files:", file=sys.stderr)
            for c in changed:
                print(f"  {c}", file=sys.stderr)
            print("\nRun: python scripts/build_prompt_libraries.py", file=sys.stderr)
            return 1
        print("Prompt libraries are up to date.")
    return 0


def _zip_payload(data: bytes) -> Dict[str, bytes]:
    import io
    if not data:
        return {}
    out: Dict[str, bytes] = {}
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        for name in sorted(z.namelist()):
            out[name] = z.read(name)
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Build the reflective-writing prompt libraries.")
    parser.add_argument("--check", action="store_true", help="verify generated files are current")
    parser.add_argument("--ci", action="store_true", help="build then check (for CI)")
    args = parser.parse_args()

    if args.check:
        return run(check_only=True)
    rc = run(check_only=False)
    if rc != 0:
        return rc
    if args.ci:
        rc = run(check_only=True)
        if rc == 0:
            print("CI checks passed.")
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
