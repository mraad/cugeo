# SPDX-FileCopyrightText: Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class IssueLinks(unittest.TestCase):
    def test_dependency_cycle_leaves_the_issue_unchanged(self):
        tool = Path(__file__).resolve().parents[3] / "tools/markdown_issues.py"
        with tempfile.TemporaryDirectory() as directory:
            command = [sys.executable, str(tool), "--directory", directory]
            for title in ("first", "second", "third"):
                subprocess.run([*command, "create", "--title", title, "--apply"], check=True)
            for source, target in (("1", "2"), ("2", "3")):
                subprocess.run([*command, "link", source, "--blocked-by", target, "--apply"], check=True)
            third = Path(directory) / "0003.md"
            before = third.read_bytes()
            result = subprocess.run([*command, "link", "3", "--blocked-by", "1", "--apply"])
            self.assertEqual(result.returncode, 1)
            self.assertEqual(third.read_bytes(), before)
