"""Build pinned static libcurl with Windows TLS; prefer the local SDK's source cache."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def prepare(cmake, build_dir, generator, platform, toolset):
    lock = json.loads((ROOT / 'tools/curl.lock.json').read_text(encoding='utf-8'))
    build_dir.mkdir(parents=True, exist_ok=True)
    identity = {**{key: lock[key] for key in ('version', 'url', 'sha256')},
                'cmake': cmake, 'generator': generator, 'platform': platform, 'toolset': toolset}
    marker = build_dir / 'build.json'
    install = build_dir / 'install'
    if marker.is_file() and json.loads(marker.read_text()) == identity and (install / 'lib/libcurl.lib').is_file():
        return
    archive = build_dir / ('curl-' + lock['version'] + '.zip')
    if not archive.exists():
        cached = ROOT.parent / 'CyMCPSDK/.tools/curl' / archive.name
        if cached.is_file():
            shutil.copyfile(cached, archive)
        else:
            with urllib.request.urlopen(lock['url'], timeout=60) as response:
                archive.write_bytes(response.read())
    if hashlib.sha256(archive.read_bytes()).hexdigest() != lock['sha256']:
        raise ValueError('libcurl source checksum mismatch')
    source = build_dir / ('curl-' + lock['version'])
    with zipfile.ZipFile(archive) as bundle:
        for member in bundle.infolist():
            if not (build_dir / member.filename).resolve().is_relative_to(build_dir.resolve()):
                raise ValueError('Invalid libcurl archive member')
        bundle.extractall(build_dir)
    if (source / 'COPYING').read_bytes() != (ROOT / 'LICENCES/curl.txt').read_bytes():
        raise ValueError('libcurl license differs from the pinned source')
    command = [cmake, '-S', str(source), '-B', str(build_dir / 'build'), '-G', generator]
    if platform:
        command += ['-A', platform]
    if toolset:
        command += ['-T', toolset]
    settings = {'CMAKE_INSTALL_PREFIX': str(install), 'CMAKE_BUILD_TYPE': 'Release',
                'BUILD_SHARED_LIBS': 'OFF', 'BUILD_STATIC_LIBS': 'ON', 'BUILD_CURL_EXE': 'OFF',
                'BUILD_TESTING': 'OFF', 'BUILD_LIBCURL_DOCS': 'OFF', 'BUILD_MISC_DOCS': 'OFF',
                'CURL_USE_SCHANNEL': 'ON', 'CURL_USE_OPENSSL': 'OFF', 'CURL_ZLIB': 'OFF',
                'CURL_BROTLI': 'OFF', 'CURL_ZSTD': 'OFF', 'USE_NGHTTP2': 'OFF',
                'CURL_USE_LIBPSL': 'OFF', 'CURL_USE_LIBSSH2': 'OFF', 'CURL_USE_GSSAPI': 'OFF'}
    env = {k.upper(): v for k, v in os.environ.items()}
    subprocess.run(command + [f'-D{k}={v}' for k, v in settings.items()], env=env, check=True)
    subprocess.run([cmake, '--build', str(build_dir / 'build'), '--config', 'Release', '--parallel'], env=env, check=True)
    subprocess.run([cmake, '--install', str(build_dir / 'build'), '--config', 'Release'], env=env, check=True)
    marker.write_text(json.dumps(identity, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cmake', required=True)
    parser.add_argument('--build-dir', required=True, type=Path)
    parser.add_argument('--generator', required=True)
    parser.add_argument('--platform', default='')
    parser.add_argument('--toolset', default='')
    args = parser.parse_args()
    prepare(args.cmake, args.build_dir, args.generator, args.platform, args.toolset)
