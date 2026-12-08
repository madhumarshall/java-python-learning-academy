from __future__ import annotations

import json
import shutil
import subprocess
import sys
import threading
import unittest
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from catalog import LearningCatalog
from runtime_tools import execute_topic, inspect_process_flags
from web_server import AcademyServer


class LearningAcademyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.catalog = LearningCatalog()

    def test_catalog_covers_broad_curriculum_and_versions(self) -> None:
        java = self.catalog.topics("java")
        python = self.catalog.topics("python")
        self.assertGreaterEqual(len(java), 50)
        self.assertGreaterEqual(len(python), 35)
        self.assertIn("Concurrency and Threads", self.catalog.groups("java"))
        self.assertIn("Concurrency and Parallelism", self.catalog.groups("python"))
        self.assertIn("version-java-27", self.catalog.by_language["java"])
        self.assertIn("version-python-3-15", self.catalog.by_language["python"])
        self.assertIn("Process-Level Flags", self.catalog.groups("java"))
        self.assertIn("Process-Level Flags", self.catalog.groups("python"))
        self.assertGreaterEqual(len(self.catalog.topics("java", "Process-Level Flags")), 10)
        self.assertGreaterEqual(len(self.catalog.topics("python", "Process-Level Flags")), 10)
        for item in [*java, *python]:
            with self.subTest(language=item.language, topic=item.id):
                self.assertTrue(item.summary)
                self.assertTrue(item.purpose)
                self.assertTrue(item.use_cases)
                self.assertTrue(item.cautions)
                self.assertGreater(len(item.example.splitlines()), 2)
                if item.group == "Process-Level Flags":
                    self.assertTrue(item.process_commands)

    def test_all_python_examples_execute(self) -> None:
        for item in self.catalog.topics("python"):
            with self.subTest(topic=item.id):
                result = execute_topic(item)
                self.assertTrue(result["ok"], result["stderr"])

    def test_java_examples_compile_and_run(self) -> None:
        if not shutil.which("javac") or not shutil.which("java"):
            self.skipTest("JDK is not available")
        for item in self.catalog.topics("java"):
            with self.subTest(topic=item.id):
                result = execute_topic(item)
                if "cannot find symbol" in result["stderr"] and int(
                    item.introduced.removeprefix("Java ").split(";", 1)[0].split("+", 1)[0]
                    if item.introduced.startswith("Java ")
                    and item.introduced.removeprefix("Java ").split(";", 1)[0].split("+", 1)[0].isdigit()
                    else "0"
                ) > 21:
                    self.skipTest("Host JDK is older than topic")
                self.assertTrue(result["ok"], result["stderr"])

    def test_cli_lists_and_runs_examples(self) -> None:
        listed = subprocess.run(
            [sys.executable, str(ROOT / "runManually.py"), "--list", "--language", "java"],
            capture_output=True,
            text=True,
            check=False,
            timeout=30,
        )
        self.assertEqual(0, listed.returncode, listed.stderr)
        self.assertIn("virtual-threads", listed.stdout)
        self.assertIn("Version Timeline", listed.stdout)
        shown = subprocess.run(
            [
                sys.executable,
                str(ROOT / "runManually.py"),
                "--language",
                "python",
                "--topic",
                "asyncio",
                "--run",
            ],
            capture_output=True,
            text=True,
            check=False,
            timeout=30,
        )
        self.assertEqual(0, shown.returncode, shown.stderr)
        self.assertIn("one complete", shown.stdout)

    def test_process_flags_are_discovered_from_the_installed_runtime(self) -> None:
        java = inspect_process_flags("java")
        python = inspect_process_flags("python")
        self.assertTrue(java["ok"] or not shutil.which("java"))
        self.assertTrue(python["ok"])
        if shutil.which("java"):
            self.assertTrue(any(section["command"].endswith("-X") for section in java["sections"]))
        self.assertTrue(any("-X help" in section["command"] for section in python["sections"]))

    def test_browser_catalog_and_execution_api(self) -> None:
        server = AcademyServer(("127.0.0.1", 0))
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        host, port = server.server_address
        base = f"http://{host}:{port}"
        try:
            with urllib.request.urlopen(base + "/", timeout=5) as response:
                self.assertIn("Java + Python Learning Academy", response.read().decode())
            with urllib.request.urlopen(base + "/static/index.html", timeout=5) as response:
                self.assertIn("Latest Updates", response.read().decode())
            with urllib.request.urlopen(base + "/api/catalog", timeout=5) as response:
                catalog = json.loads(response.read())
                self.assertEqual(
                    {(item["language"], item["id"]) for item in catalog},
                    {
                        (item.language, item.id)
                        for item in self.catalog.all_topics
                    },
                )
                self.assertTrue(any(item["language"] == "java" for item in catalog))
                self.assertTrue(any(item["language"] == "python" for item in catalog))
            request = urllib.request.Request(
                base + "/api/run",
                data=json.dumps({"language": "python", "id": "syntax-variables"}).encode(),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(request, timeout=30) as response:
                result = json.loads(response.read())
                self.assertTrue(result["ok"], result["stderr"])
                self.assertIn("Ada", result["stdout"])
            inspect_request = urllib.request.Request(
                base + "/api/inspect-flags",
                data=json.dumps({"language": "python"}).encode(),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(inspect_request, timeout=30) as response:
                inspection = json.loads(response.read())
                self.assertTrue(inspection["ok"])
                self.assertTrue(any("-X help" in section["command"] for section in inspection["sections"]))
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=5)

    def test_browser_launcher_files_share_the_existing_entry_point(self) -> None:
        python_launcher = (ROOT / "runManuallyUi.py").read_text(encoding="utf-8")
        shell_launcher = (ROOT / "runManuallyUi.sh").read_text(encoding="utf-8")
        self.assertIn("AcademyServer", python_launcher)
        self.assertIn("runManuallyUi.py", shell_launcher)
        self.assertIn('exec "$PYTHON"', shell_launcher)


if __name__ == "__main__":
    unittest.main()
