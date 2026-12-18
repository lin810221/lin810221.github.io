"""Verify the PCB downloads and the reproducible browser data."""
import csv
import json
from pathlib import Path
from subprocess import check_output
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / 'pcb-si-pi'


class DownloadTests(TestCase):
    def test_example_archive_replays_report(self):
        files = ('README.md', 'board_report.py', 'interconnect.py', 'pdn.py', 'test_examples.py')
        expected = {'examples/' + name for name in files}
        with ZipFile(COURSE / 'examples.zip') as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual(set(archive.namelist()), expected)
            for name in expected:
                self.assertEqual(archive.read(name), (COURSE / name).read_bytes(), name)

            with TemporaryDirectory(dir=ROOT, prefix='pcb-examples-') as folder:
                archive.extractall(folder)
                check_output([sys.executable, '-m', 'unittest', 'discover', '-s', 'examples'], cwd=folder)

                def replay(*arguments):
                    command = [sys.executable, 'examples/board_report.py', *arguments]
                    return check_output(command, cwd=folder, encoding='utf-8')

                report = json.loads(replay())
                self.assertEqual(len(report['si']), 8)
                self.assertEqual(len(report['tdr']), 4)
                self.assertEqual(set(report['pdn']), {'bulk', 'local', 'damped'})
                rows = list(csv.DictReader(replay('--pdn-csv').splitlines()))
                self.assertEqual(len(rows), sum(len(case['points']) for case in report['pdn'].values()))
                self.assertEqual(replay('--browser-data'), (COURSE / 'assets/board-data.js').read_text(encoding='utf-8'))

    def test_study_archive_contains_current_figures_and_worksheet(self):
        catalog = json.loads((COURSE / 'course.json').read_text(encoding='utf-8'))
        figures = {figure['file'] for figure in catalog['visuals']}
        self.assertEqual(len(figures), 12)
        expected = figures | {'study/README.md', 'study/acceptance.md'}
        with ZipFile(COURSE / 'study-pack.zip') as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual(set(archive.namelist()), {'study-pack/' + name for name in expected})
            for name in expected:
                self.assertEqual(archive.read('study-pack/' + name), (COURSE / name).read_bytes(), name)
