import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from nexum.cli import main


class CommandLineTests(unittest.TestCase):
    def test_reproducible_dilution_record_and_failed_run_preserves_file(self):
        with tempfile.TemporaryDirectory() as folder:
            inputs = Path(folder) / 'inputs.json'
            output = Path(folder) / 'result.json'
            inputs.write_text('{"c1":"1","v1_ml":"10","c2":"0.1"}')
            self.assertEqual(main(['calculate', 'dilution', str(inputs), '--output', str(output)]), 0)
            original = output.read_bytes()
            record = json.loads(original)
            self.assertEqual(record['result']['value'], '100 mL')
            self.assertEqual(record['inputs']['v1_ml'], '10')
            self.assertIn('mol/L', record['input_labels']['c1'])
            inputs.write_text('{"c1":"nan","v1_ml":"10","c2":"0.1"}')
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(main(['calculate', 'dilution', str(inputs), '--output', str(output)]), 2)
            self.assertEqual(output.read_bytes(), original)
            self.assertEqual(len(list(Path(folder).glob('*.tmp'))), 0)

    def test_catalog_and_example_roundtrip(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(main(['list']), 0)
        self.assertEqual(len(json.loads(out.getvalue())), 43)
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            self.assertEqual(main(['example', 'dilution']), 0)
        self.assertEqual(json.loads(out.getvalue())['c2'], '0.1')
        self.assertIn('não são medições', err.getvalue())

    def test_invalid_input_is_actionable(self):
        for body in ['null', '[]', '{', 'x'*100001]:
            from unittest.mock import patch
            with patch('sys.stdin', io.StringIO(body)), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(main(['calculate', 'dilution', '-']), 2)
