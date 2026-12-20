"""Build the four reviewed app prompts. Never embed a student's text."""
from pathlib import Path
import json, sys
here = Path(__file__).resolve().parent
root = here.parent
sys.path.insert(0, str(root / "scripts"))
from compose import build, read_json

from check_labels import apps
from product_labels import emit
emit(root/"src/product.labels.json", here/"ui/catalogue.js")
(here/'ui/icon.svg').write_bytes((here/'build/icon.svg').read_bytes())
templates = {}
for tool in ("rf6", "rf8"):
    for delivery in ("chat", "direct"):
        key = f"{tool}-{delivery}"
        recipe = read_json(root/"src"/"prompt-library"/"recipes"/(key+".json"))
        text, manifest = build(recipe, [root])
        if manifest["fields"] != ["EXCERPT"] or text.count("[[EXCERPT]]") != 1:
            raise ValueError(key)
        templates[key] = {"text":text,"sha256":manifest["sha256"],"version":manifest["releases"]["reflectivewriter"]}
(here/"ui/templates.js").write_bytes(("window.templates = "+json.dumps(templates,ensure_ascii=False)+";\n").encode("utf8"))
print("Prepared",len(templates),"templates")

