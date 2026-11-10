import importlib.util
from pathlib import Path
import tempfile
import unittest
import zipfile

spec=importlib.util.spec_from_file_location('package_source',Path(__file__).resolve().parents[1]/'scripts/package_source.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)


class SourcePackageTests(unittest.TestCase):
    def test_export_preserves_sources_but_excludes_credentials_and_caches(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            wanted=['README.md','LICENSE','.github/workflows/test.yml','nexum/main.py','nexum/assets/image.png','android/app/build.gradle']
            excluded=['.git/config','.venv/lib/pkg.py','android/local.properties','android/key.jks','android/.gradle/cache','nexum/__pycache__/main.pyc']
            for name in wanted+excluded:
                p=root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text('sample')
            (root/'nexum/leak.py').symlink_to(root/'.git/config')
            result=module.package(root,root/'dist/source.zip')
            self.assertEqual(result['files'],len(wanted))
            with zipfile.ZipFile(result['file']) as archive:
                self.assertEqual(set(archive.namelist()),{'Nexum-Workbench/'+n for n in wanted}|{'Nexum-Workbench/SOURCE-MANIFEST.json'})
