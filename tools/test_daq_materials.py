"""Verify the exact files and reproducibility of the DAQ downloads."""
import csv
import json
from pathlib import Path
from subprocess import check_output
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / 'measurement-daq'


class DownloadTests(TestCase):
    def test_example_archive_reproduces_original_data_and_browser(self):
        expected = {'examples/' + file for file in ('README.md', 'pt100.py', 'pt100_report.py', 'test_examples.py')}
        with ZipFile(COURSE / 'examples.zip') as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual(set(archive.namelist()), expected)
            for name in expected:
                self.assertEqual(archive.read(name), (COURSE / name).read_bytes(), name)

            with TemporaryDirectory(dir=ROOT, prefix='daq-examples-') as folder:
                archive.extractall(folder)
                check_output([sys.executable, '-m', 'unittest', 'discover', '-s', 'examples'], cwd=folder)

                def replay(*arguments):
                    cmd = [sys.executable, 'examples/pt100_report.py', *arguments]
                    return check_output(cmd, cwd=folder, text=True)

                rows = list(csv.DictReader(replay('--case', 'gaps', '--csv').splitlines()))
                self.assertEqual(len(rows), 19)
                self.assertNotIn('7', {row['seq'] for row in rows})
                self.assertEqual([row['seq'] for row in rows if row['flag'] == 'overrange'], ['13'])
                self.assertEqual(json.loads(replay('--case', 'gaps'))['report']['valid'], 18)
                self.assertEqual(replay('--browser-data'), (COURSE / 'assets/measurement-data.js').read_text(encoding='utf-8'))

    def test_study_archive_contains_current_figures_and_worksheet(self):
        catalog = json.loads((COURSE / 'course.json').read_text(encoding='utf-8'))
        expected = {figure['file'] for figure in catalog['visuals']} | {'study/README.md', 'study/acceptance.md'}
        with ZipFile(COURSE / 'study-pack.zip') as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual(set(archive.namelist()), {'study-pack/' + name for name in expected})
            for name in expected:
                self.assertEqual(archive.read('study-pack/' + name), (COURSE / name).read_bytes(), name)
