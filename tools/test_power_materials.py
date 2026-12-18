"""Verify that both downloadable packages agree with the checked-in course."""
import csv
import json
from pathlib import Path
from subprocess import check_output
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / 'power-electronics'


class DownloadTests(TestCase):
    def test_example_archive_reproduces_cli_and_browser_data(self):
        expected = {'examples/' + file for file in ('README.md', 'buck.py', 'design.py', 'test_examples.py')}
        with ZipFile(COURSE / 'examples.zip') as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual(set(archive.namelist()), expected)
            for path in expected:
                self.assertEqual(archive.read(path), (COURSE / path).read_bytes(), path)
            with TemporaryDirectory(dir=ROOT, prefix='power-example-') as folder:
                archive.extractall(folder)
                check_output([sys.executable, '-m', 'unittest', 'discover', '-s', 'examples'], cwd=folder)

                def design(*args):
                    return check_output([sys.executable, 'examples/design.py', *args], cwd=folder, text=True)

                cases = json.loads(design())
                self.assertEqual(len(cases), 36)
                self.assertEqual(sum(case['passes'] for case in cases), 16)
                self.assertEqual(len(list(csv.DictReader(design('--csv').splitlines()))), len(cases))
                self.assertEqual(design('--browser-data'), (COURSE / 'assets/buck-data.js').read_text(encoding='utf-8'))

    def test_study_archive_keeps_figures_and_exercises(self):
        catalog = json.loads((COURSE / 'course.json').read_text(encoding='utf-8'))
        paths = {figure['file'] for figure in catalog['visuals']} | {'study/README.md', 'study/acceptance.md'}
        with ZipFile(COURSE / 'study-pack.zip') as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual(set(archive.namelist()), {'study-pack/' + path for path in paths})
            for path in paths:
                self.assertEqual(archive.read('study-pack/' + path), (COURSE / path).read_bytes(), path)
