"""Build either the developer distribution or a ready-to-extract ReShade install ZIP."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import tempfile
import tarfile
import zipfile

import importlib.util

ROOT = Path(__file__).resolve().parents[1]
_help_spec = importlib.util.spec_from_file_location("cyrs_documentation_build", ROOT / ".CyDocBuild/build.py")
_help_module = importlib.util.module_from_spec(_help_spec)
_help_spec.loader.exec_module(_help_module)
validate_help = _help_module.validate

VERSION = re.search(r"project\(CyRSAssistant VERSION ([0-9.]+)", (ROOT / "CMakeLists.txt").read_text(encoding="utf-8-sig")).group(1)
RUNTIME_FILES = ("dxcompiler.dll", "dxil.dll", "LICENSE-LLVM.txt", "LICENSE-MS.txt")


REQUIRED_LICENSES = (
    'AssistantRuntime-Notices.txt',
    'CyRSAssistant-GPL-3.0.txt',
    'CyDoc.txt',
    'CyMCPSDK.txt',
    'curl.txt',
    'cpp-httplib.txt',
    'PicoSHA2.txt',
    'DXC-LLVM.txt',
    'DXC-Microsoft.txt',
    'DearImGui.txt',
    'Expat.txt',
    'Microsoft-Visual-C-Runtime.docx',
    'Microsoft-Windows-Runtime.txt',
    'OpenSSL.txt',
    'PyInstaller.txt',
    'Python.txt',
    'ReShade.txt',
    'SOURCES.txt',
    'XZ.txt',
    'bzip2.txt',
    'libffi.txt',
    'nlohmann-json.txt',
    'zlib.txt',
)


def validate_delivery(binary, service):
    sdk_cli = binary.with_name('CyRSAssistantCLI.exe')
    sdk = json.loads(sdk_cli.with_suffix('.build.json').read_text(encoding='utf-8'))
    expected_sdk = json.loads((ROOT / 'tools/cymcpsdk.lock.json').read_text(encoding='utf-8'))
    expected_curl = json.loads((ROOT / 'tools/curl.lock.json').read_text(encoding='utf-8'))
    if sdk['application_version'] != VERSION or sdk['sdk'] != expected_sdk or sdk.get('curl') != expected_curl or sdk['sha256'] != hashlib.sha256(sdk_cli.read_bytes()).hexdigest():
        raise ValueError('SDK executable is stale. Rebuild tools/build.py.')
    source_archive = ROOT / expected_sdk['archive']
    if hashlib.sha256(source_archive.read_bytes()).hexdigest() != expected_sdk['sha256']:
        raise ValueError('Pinned SDK sources differ from the built SDK')
    with tarfile.open(source_archive) as source:
        for notice, member in [('CyMCPSDK.txt','LICENSE'),('cpp-httplib.txt','third_party/httplib/LICENSE'),('PicoSHA2.txt','third_party/picosha2/LICENSE')]:
            if (ROOT/'LICENCES'/notice).read_bytes() != source.extractfile(member).read():
                raise ValueError('SDK license differs from original: '+notice)
    if hashlib.sha256((ROOT/'LICENCES/curl.txt').read_bytes()).hexdigest() != expected_curl['license_sha256']:
        raise ValueError('libcurl license differs from the pinned source')
    manifest = json.loads(service.with_suffix(".build.json").read_text(encoding="utf-8"))
    expected = json.loads((ROOT / "tools/runtime-licenses.lock.json").read_text(encoding="utf-8"))
    if manifest["application_version"] != VERSION or manifest["sha256"] != hashlib.sha256(service.read_bytes()).hexdigest():
        raise ValueError("Companion build is stale. Run tools/build_service.py before packaging.")
    if any(manifest["components"].get(name) != expected[name] for name in ("python", "pyinstaller", "openssl", "expat", "zlib")):
        raise ValueError("Frozen runtime does not match the licensed component versions")
    if f"CyRSAssistant {VERSION} - Cyberalien".encode() not in binary.read_bytes():
        raise ValueError("Add-on build is stale. Run tools/build.py before packaging.")
    for name in REQUIRED_LICENSES:
        if not (ROOT / "LICENCES" / name).is_file():
            raise ValueError(f"Missing required license notice: {name}")
    for name in ("Python.txt", "PyInstaller.txt"):
        if hashlib.sha256((ROOT / "LICENCES" / name).read_bytes()).hexdigest() != manifest["license_sha256"][name]:
            raise ValueError(f"License changed since the companion build: {name}")
    originals = {"CyRSAssistant-GPL-3.0.txt": ROOT / "LICENSE",
                 "ReShade.txt": ROOT / "third_party/reshade/LICENSE.md",
                 "DearImGui.txt": ROOT / "third_party/imgui/LICENSE.txt",
                 "nlohmann-json.txt": ROOT / "third_party/json/LICENSE.MIT",
                 "DXC-LLVM.txt": binary.parent / "CyRSAssistantRuntime/LICENSE-LLVM.txt",
                 "DXC-Microsoft.txt": binary.parent / "CyRSAssistantRuntime/LICENSE-MS.txt"}
    for name, original in originals.items():
        if (ROOT / "LICENCES" / name).read_bytes() != original.read_bytes():
            raise ValueError(f"License differs from the distributed component: {name}")
    for name, item in expected["notices"].items():
        if hashlib.sha256((ROOT / "LICENCES" / name).read_bytes()).hexdigest() != item["sha256"]:
            raise ValueError(f"License differs from the pinned upstream text: {name}")


def copy_licenses(destination):
    destination.mkdir(parents=True, exist_ok=True)
    for name in REQUIRED_LICENSES:
        shutil.copyfile(ROOT / "LICENCES" / name, destination / name)


def installation_notes():
    return f"""CyRSAssistant {VERSION} - Windows x64

ENGLISH
Requires ReShade 6.8 with full add-on support in a 64-bit Windows game
and the Microsoft Visual C++ 2015-2022 x64 runtime.

1. Close the game. Keep a copy of any previous CyRSAssistant installation.
2. Extract this ZIP next to the ReShade DLL, keeping its folder structure.
   CyRSAssistant.addon64, CyRSAssistantCompanion.exe, CyRSAssistantCLI.exe
   and CyRSAssistantRuntime
   must be together. For engines with a launcher, use the game executable's
   actual folder, not the launcher's folder.
3. Start the game and open CyRSAssistant in the ReShade overlay.
4. In Connection, choose a provider and click Connect. Codex and Claude use
   their installed CLI and existing login. Alternatively, configure an
   OpenAI-compatible API or a local model. Python is bundled; no separate
   Python installation or manual service launch is required.
5. Write in Chat and click Send, or use Ctrl+Enter.
6. Optional external tools: run CyRSAssistantCLI.exe --help. MCP uses
   CyRSAssistantCLI.exe mcp (read-only unless --allow-write). Ask mode
   also requires approval in the overlay.
   For optional local HTTP MCP, enable it in Options and copy its address.
   Free is the default profile: no token or additional action confirmation.
   Other profiles remain available; argument validation always applies.
7. Open Help > Open documentation for the complete local CyDoc manual,
   or use a contextual Help button. It opens the matching language/page via
   file:// in your default browser. You can also open
   CyRSAssistant/Documentation/Documentation.html directly. Keep its DocData
   folder and DocAI.md sidecar with it.

The interface defaults to English. French is available in Options > Language.
The language and permission mode are remembered per game. API keys are kept
in memory for the current session. This ZIP does not contain a preset or
replace your ReShade.ini.

FRANÇAIS
Nécessite ReShade 6.8 avec prise en charge complète des add-ons dans un jeu
Windows 64 bits, ainsi que le runtime Microsoft Visual C++ 2015-2022 x64.

1. Fermez le jeu. Conservez une copie de votre ancienne installation.
2. Extrayez ce ZIP à côté de la DLL ReShade, en conservant les sous-dossiers.
   CyRSAssistant.addon64, CyRSAssistantCompanion.exe, CyRSAssistantCLI.exe
   et CyRSAssistantRuntime
   doivent rester ensemble. Si le jeu utilise un lanceur, choisissez le
   dossier du véritable exécutable du jeu.
3. Lancez le jeu et ouvrez CyRSAssistant dans l'overlay ReShade.
4. Pour le français : Options > Language > Français.
5. Dans Connexion, choisissez un fournisseur puis Connecter. Codex et Claude
   utilisent leur CLI installé et leur session existante. Vous pouvez aussi
   configurer une API compatible OpenAI ou un modèle local. Python est intégré ;
   aucune installation séparée ni aucun lancement manuel du service n'est requis.
6. Écrivez dans Tchat et cliquez sur Envoyer, ou utilisez Ctrl+Entrée.
7. Outils externes facultatifs : CyRSAssistantCLI.exe --help. MCP utilise
   CyRSAssistantCLI.exe mcp (lecture seule sans --allow-write). Le mode
   À la demande nécessite aussi une validation dans le panneau.
   Pour le MCP HTTP local facultatif, activez-le dans Options puis copiez
   son adresse. Free est le défaut, sans jeton ni confirmation supplémentaire.
   Les autres profils restent disponibles ; les arguments sont toujours validés.
8. Ouvrez Aide > Ouvrir la documentation, ou un bouton d'aide contextuel.
   CyDoc ouvre la bonne langue/page via file:// dans le navigateur par défaut.
   Vous pouvez aussi ouvrir CyRSAssistant/Documentation/Documentation.html.
   Conservez DocData et DocAI.md avec ce fichier.

La langue et les autorisations sont mémorisées par jeu. Les clés API restent
uniquement en mémoire pour la session. Ce ZIP ne contient pas de preset et
ne remplace pas votre ReShade.ini.

SOURCES AND LICENSES
CyRSAssistant by Cyberalien - GPL-3.0-only. Full license texts, runtime
notices and source references are in ../LICENCES/ at the ZIP root.
Keep that folder with the installed product. DXC notices also remain
beside its DLLs. Third-party components retain their original licenses.
CyToolsCore and CyUEMCPSDK are not bundled or required.

Keep CyRSAssistant-{VERSION}.zip alongside this install ZIP; its source/
folder contains the corresponding sources and build instructions.
Official repository: https://github.com/MrMybal/CyRSAssistant

UPDATING AND ROLLING BACK
Close the game. Back up the previous add-on, companion, runtime and notices.
Merge the new files into the game folder. Do not delete CyRSAssistant/library/,
ReShade.ini, presets or generated shaders. Their formats are unchanged.
Restore the previous binaries and runtime together to roll back.
Closing the game ends the in-memory chat, as in previous versions.
"""


def package(install=False):
    binary = ROOT / "build/bin/Release/CyRSAssistant.addon64"
    service = binary.with_name("CyRSAssistantCompanion.exe")
    if not binary.is_file() or not service.is_file():
        raise SystemExit("Build the add-on and companion first: tools/build.py and tools/build_service.py")
    validate_delivery(binary, service)
    documentation = validate_help(ROOT)
    suffix = "-windows-x64" if install else ""
    archive_path = ROOT / "dist" / f"CyRSAssistant-{VERSION}{suffix}.zip"
    archive_path.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="cyrs-package-") as staging:
        destination = Path(staging) / f"CyRSAssistant-{VERSION}"
        destination.mkdir()
        for path in (binary, service, binary.with_name("CyRSAssistantCLI.exe")):
            shutil.copy2(path, destination / path.name)
        runtime = destination / "CyRSAssistantRuntime"
        runtime.mkdir()
        for name in RUNTIME_FILES:
            shutil.copy2(binary.parent / "CyRSAssistantRuntime" / name, runtime / name)
        metadata = destination / "CyRSAssistant" if install else destination
        metadata.mkdir(exist_ok=True)
        for name in ("LICENSE", "THIRD_PARTY.md"):
            shutil.copy2(ROOT / name, metadata / name)
        if install:
            notice = (metadata / "THIRD_PARTY.md").read_text(encoding="utf-8")
            (metadata / "THIRD_PARTY.md").write_text(notice.replace("(LICENCES/", "(../LICENCES/"), encoding="utf-8")
        copy_licenses(destination / "LICENCES")
        shutil.copytree(documentation, destination / "CyRSAssistant/Documentation")
        shutil.copy2(ROOT / "tools/dependencies.lock.json", metadata / "dependencies.lock.json")
        shutil.copyfile(ROOT / "assets/sdk-options.example.json", metadata / "sdk-options.example.json")
        if install:
            (metadata / "INSTALL.txt").write_text(installation_notes(), encoding="utf-8")
        else:
            shutil.copytree(ROOT / "assets", destination / "assets")
            for name in ("README.md", "README.fr.md", "VERSION.md", "VERSION.fr.md"):
                shutil.copy2(ROOT / name, destination / name)
                if name.startswith("README"):
                    readme = destination / name
                    readme.write_text(readme.read_text(encoding="utf-8").replace("(.CyDocBuild/DocAI.md)", "(source/.CyDocBuild/DocAI.md)"), encoding="utf-8")
            shutil.copytree(ROOT / "companion", destination / "companion", ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            for module, name in (("companion.mcp", "run_mcp.py"), ("companion", "run_companion.py")):
                (destination / name).write_text(f'import runpy\nrunpy.run_module("{module}", run_name="__main__")\n', encoding="utf-8")
            sources = destination / "source"
            sources.mkdir()
            shutil.copytree(ROOT / "vendor/cymcpsdk", sources / "vendor/cymcpsdk")
            for name in ("src", "companion", "tools", "tests", "assets", "LICENCES"):
                shutil.copytree(ROOT / name, sources / name, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            for name in ("CMakeLists.txt", "README.md", "README.fr.md", "VERSION.md", "VERSION.fr.md", "LICENSE", "THIRD_PARTY.md"):
                shutil.copy2(ROOT / name, sources / name)
            # Documentation authoring inputs belong only to the dedicated source
            # tree; never copy private work records into a distributable manual.
            shutil.copytree(ROOT / ".CyDocBuild", sources / ".CyDocBuild",
                            ignore=shutil.ignore_patterns("node_modules", "generated", "internal", "cydoc.build-config.json", "__pycache__", "*.pyc"))
        with zipfile.ZipFile(archive_path, "w", zipfile.ZIP_DEFLATED) as archive:
            base = destination if install else destination.parent
            for path in sorted(destination.rglob("*")):
                if path.is_file():
                    archive.write(path, path.relative_to(base))
    archive_path.with_suffix(".zip.sha256").write_text(hashlib.sha256(archive_path.read_bytes()).hexdigest() + "  " + archive_path.name + "\n", encoding="ascii")
    print(archive_path)
    return archive_path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--install", action="store_true", help="Create a runtime-only ZIP to extract next to ReShade")
    package(parser.parse_args().install)
