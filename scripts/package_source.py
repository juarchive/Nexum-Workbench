"""Build a complete source ZIP without Git, caches, credentials or local data."""
from pathlib import Path
import argparse
import hashlib
import json
import zipfile

ROOT = Path(__file__).resolve().parents[1]
TREES = {'nexum', 'android', 'packaging', 'scripts', 'tests', 'examples', 'docs', '.github'}
SKIP = {'__pycache__', '.gradle', '.idea', 'build', 'dist', 'node_modules'}
ROOT_FILES = {'.gitattributes', '.gitignore', 'requirements.txt'}


def source_files(root):
    for path in sorted(root.rglob('*')):
        rel = path.relative_to(root)
        if path.is_symlink() or not path.is_file():
            continue
        if any(p in SKIP or (p.startswith('.') and p != '.github') for p in rel.parts[:-1]):
            continue
        if len(rel.parts) == 1:
            if not (path.suffix in {'.md', '.sh', '.cmd', '.command'} or path.name in ROOT_FILES or path.name == 'LICENSE'):
                continue
        elif rel.parts[0] not in TREES:
            continue
        if path.suffix.lower() in {'.pyc', '.pyo', '.jks', '.keystore', '.apk', '.aab'} or path.name in {'local.properties', '.DS_Store'}:
            continue
        yield path, rel.as_posix()


def package(root, destination, validation=False):
    root, destination = Path(root), Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    files = list(source_files(root))
    if validation:
        for name in ('summary.json', 'tests.txt'):
            p = root/'build/validation'/name
            if p.is_file():
                files.append((p, 'validation/'+name))
    manifest = {}
    with zipfile.ZipFile(destination, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path, relative in files:
            content = path.read_bytes()
            manifest[relative] = hashlib.sha256(content).hexdigest()
            info = zipfile.ZipInfo('Nexum-Workbench/'+relative, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o100755 if path.suffix in {'.sh', '.command'} else 0o100644) << 16
            archive.writestr(info, content)
        archive.writestr('Nexum-Workbench/SOURCE-MANIFEST.json', json.dumps(manifest, indent=2, ensure_ascii=False)+'\n')
    with zipfile.ZipFile(destination) as archive:
        if archive.testzip() is not None:
            raise RuntimeError('ZIP corrompido.')
        for relative, checksum in manifest.items():
            if hashlib.sha256(archive.read('Nexum-Workbench/'+relative)).hexdigest() != checksum:
                raise RuntimeError('Checksum divergente: '+relative)
    return {'file': str(destination), 'files':len(manifest), 'bytes':destination.stat().st_size,
            'sha256':hashlib.sha256(destination.read_bytes()).hexdigest()}


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT/'dist/Nexum-Workbench-source.zip')
    parser.add_argument('--validation', action='store_true', help='Incluir relatório da última validação local')
    args=parser.parse_args()
    print(json.dumps(package(ROOT, args.output, args.validation), ensure_ascii=False))
