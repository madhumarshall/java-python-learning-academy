from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

from catalog import Topic


def copy_text(text: str) -> dict[str, Any]:
    commands: list[list[str]] = []
    if os.name == "nt":
        commands.append(["powershell", "-NoProfile", "-Command", "Set-Clipboard"])
    else:
        for name in ("pbcopy", "wl-copy", "xclip"):
            command = shutil.which(name)
            if command:
                commands.append([command, "-selection", "clipboard"] if name == "xclip" else [command])
                break
    for command in commands:
        try:
            completed = subprocess.run(
                command,
                input=text,
                text=True,
                capture_output=True,
                timeout=15,
                check=False,
            )
            if completed.returncode == 0:
                return {"ok": True, "message": "Copied to clipboard."}
        except (OSError, subprocess.TimeoutExpired):
            continue
    cache = Path.home() / ".cache" / "java-python-learning"
    cache.mkdir(parents=True, exist_ok=True)
    path = cache / "copied-example.txt"
    path.write_text(text, encoding="utf-8")
    return {"ok": False, "message": f"Clipboard unavailable; saved to {path}."}


def execute_topic(topic: Topic) -> dict[str, Any]:
    if topic.language == "python":
        return _run_python(topic.example)
    return _run_java(topic.example)


def inspect_process_flags(language: str) -> dict[str, Any]:
    if language == "python":
        commands = [
            [sys.executable, "-h"],
            [sys.executable, "--help-env"],
            [sys.executable, "--help-xoptions"],
            [sys.executable, "-X", "help", "-c", ""],
            [sys.executable, "-VV"],
        ]
    elif language == "java":
        java = shutil.which("java")
        if not java:
            return {
                "ok": False,
                "language": "java",
                "sections": [],
                "error": "java was not found on PATH.",
            }
        commands = [
            [java, "-version"],
            [java, "--help"],
            [java, "--help-extra"],
            [java, "-X"],
            [java, "-XX:+PrintFlagsFinal", "-version"],
            [java, "-XX:+UnlockDiagnosticVMOptions", "-XX:+PrintFlagsFinal", "-version"],
        ]
    else:
        return {
            "ok": False,
            "language": language,
            "sections": [],
            "error": f"Unsupported language: {language}",
        }
    sections = []
    any_success = False
    for command in commands:
        try:
            completed = subprocess.run(
                command,
                stdin=subprocess.DEVNULL,
                capture_output=True,
                text=True,
                timeout=30,
                check=False,
            )
            output = (completed.stdout + completed.stderr)[-120_000:]
            sections.append(
                {
                    "command": " ".join(command),
                    "exitCode": completed.returncode,
                    "output": output,
                }
            )
            any_success = any_success or completed.returncode == 0
        except (OSError, subprocess.TimeoutExpired) as exc:
            sections.append(
                {
                    "command": " ".join(command),
                    "exitCode": None,
                    "output": f"{type(exc).__name__}: {exc}",
                }
            )
    return {
        "ok": any_success,
        "language": language,
        "sections": sections,
        "error": "",
    }


def _run_python(source: str) -> dict[str, Any]:
    with tempfile.TemporaryDirectory(prefix="learning-python-") as folder:
        path = Path(folder) / "main.py"
        path.write_text(source, encoding="utf-8")
        completed = subprocess.run(
            [sys.executable, str(path)],
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
        return {
            "ok": completed.returncode == 0,
            "language": "python",
            "exitCode": completed.returncode,
            "stdout": completed.stdout[-30_000:],
            "stderr": completed.stderr[-30_000:],
            "tool": f"{Path(sys.executable).name}",
        }


def _run_java(source: str) -> dict[str, Any]:
    java = shutil.which("java")
    javac = shutil.which("javac")
    if not java or not javac:
        return {
            "ok": False,
            "language": "java",
            "exitCode": None,
            "stdout": "",
            "stderr": "JDK java/javac not found on PATH.",
            "tool": "javac + java",
        }
    with tempfile.TemporaryDirectory(prefix="learning-java-") as folder:
        root = Path(folder)
        package = re.search(r"^\s*package\s+([^;]+);", source, re.MULTILINE)
        source_path = root / "Main.java"
        source_path.write_text(source, encoding="utf-8")
        compiled = subprocess.run(
            [javac, "-d", str(root / "classes"), str(source_path)],
            capture_output=True,
            text=True,
            timeout=45,
            check=False,
        )
        if compiled.returncode != 0:
            return {
                "ok": False,
                "language": "java",
                "exitCode": compiled.returncode,
                "stdout": compiled.stdout[-30_000:],
                "stderr": compiled.stderr[-30_000:],
                "tool": "javac + java",
            }
        main_class = f"{package.group(1).strip()}.Main" if package else "Main"
        executed = subprocess.run(
            [java, "-cp", str(root / "classes"), main_class],
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
        return {
            "ok": executed.returncode == 0,
            "language": "java",
            "exitCode": executed.returncode,
            "stdout": executed.stdout[-30_000:],
            "stderr": executed.stderr[-30_000:],
            "tool": "javac + java",
        }
