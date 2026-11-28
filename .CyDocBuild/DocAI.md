# CyRSAssistant documentation: application-specific assistant guide

Keep this guide separate from the human manual. The generated Documentation/DocAI.md includes the CyDoc guidance followed by this application-specific workflow. Do not index either guide in the reader.

## References and scope

Use CyDoc 0.2.0 at commit 9837f815cdaa67e3206f68e15d04f4700f040dbf, built from [the official repository](https://github.com/MrMybal/CyDoc/tree/9837f815cdaa67e3206f68e15d04f4700f040dbf). Read its packaged ai/README.md, ai/UPDATE.md, ai/INTEGRATION.md and ai/AUTHORING.md under .CyDocBuild/node_modules/cydoc before editing. Application instructions and the user's scope take precedence. No publication or GitHub Actions is needed to generate the offline manual.

## Inputs and generation

Author complete English and French pages in .CyDocBuild/manual/en and manual/fr. Keep page IDs, explicit anchors, media IDs and aliases stable. public-addresses.json records the pre-migration address contract. Update revision/sourceRevision together after reviewing both languages. Use kind: guide for illustrated guides; protocol and the extracted python-client are public API references.

The native help already opens Documentation.html with a platform-encoded file URL. Keep that entry point, its locale/page/anchor/query fragments and the legacy index.html, index.en.html and index.fr.html redirects. The reader uses CyDoc's stock mountViewer with a small application bootstrap for F1, legacy routes, query search, theme defaults and local binary assets. Keep CyDoc's own Escape handlers for dialogs and focus restoration.

Run from the repository root with Node.js 22+ and Python:

```powershell
npm --prefix .CyDocBuild ci --omit=peer
python .CyDocBuild/build.py --check
node .CyDocBuild/check.mjs Documentation
node .CyDocBuild/tests/browser_smoke.mjs Documentation
python -m unittest discover -s tests -p test_manual.py
```

Both CyDoc build and check write the export. build.py checks the package hash and installed files, stages a clean export, validates it, then replaces Documentation. It also creates build/generated/manual_data.hpp for native help. Source examples for python-client come from bilingual reviewed companion/transport.py docstrings; api-revisions.json guards their content. Edit inputs and regenerate rather than patching bundles or manifests. Ship the whole Documentation folder, including DocAI.md, DocData assets and dependency notices. The only optional reader needed here is image; the nine diagrams per language are static SVG with stock text alternatives and enlargement.

## Review

Follow each learning path, search by prose/code/symbol and matching section, change locale while on an anchor, inspect both images and diagram enlargement, and verify reading state after navigating back. Preserve all entries in public-addresses.json. The browser smoke test runs headlessly against file://, blocks HTTP(S) and stores previews privately in .CyDocBuild/internal/previews. It does not take over the desktop or validate a running ReShade session. Keep verification logs and migration notes outside manual/en and manual/fr. Do not claim GitHub publishing, target-device validation or live F1 interaction unless actually performed.
