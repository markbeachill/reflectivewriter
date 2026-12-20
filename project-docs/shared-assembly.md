# Shared prompt assembly

The existing build_prompt_libraries.py script still owns this product's release paths, metadata and output files. Its renderer now calls prompt_engine. The additional compose.py command builds selectable recipes without changing the published downloads. Run from the repository root using Python 3.12 or later.

    python scripts/test_prompt_engine.py
    python scripts/build_all.py --check
    python scripts/compose.py src/prompt-library/recipes/reflection.json
    python scripts/compose.py src/prompt-library/recipes/reflection.json --out ../reflectivewriter-preview

Omit --out to inspect the manifest. Use an empty destination for a new build. Duplicate a JSON recipe to change the order or membership. Check the profile's approved list in src/prompt-library/catalogue.json. For cross-project work pass --root once per product, and use qualified selectors. The shared platform provides a tested reflective-revision.json example.

The local 1.4 candidate keeps RF1–RF9 and the professional families. All 39 downloads used the shared engine before the 1.4 content edits. The plain-text rw.txt shortcut now follows the master. The practice index checks all 33 tool codes against their titles. Old 1.0–1.3 archives remain unchanged.

RF6 invites one evidence-based next step. RF8 distinguishes a single choice from a pattern. Both must respect anonymity before quoting. Run the new fictional checks in the educator test cards before release. RF6 and RF8 also have chat and direct recipes, for example rf6-chat.json. Each template has a single [[EXCERPT]] field. The builder is offline. The desktop application can use these templates with an explicitly selected AI service. Keep real drafts out of tests.

## Maintenance

The platform owns scripts/prompt_engine.py, scripts/compose.py and scripts/test_prompt_engine.py. The pin is scripts/prompt-platform.sha256. Run the platform's vendor.py with the product path to verify it. Use --install only to adopt a reviewed release. Keep the vendored files, pin and product changes in the same review. Revert the full adoption change to roll back. No sibling repository is needed for local builds.
