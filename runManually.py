#!/usr/bin/env python3
"""Command-line Java and Python fundamentals-to-advanced academy."""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from catalog import LearningCatalog, Topic
from latest_updates import check_latest_updates, format_latest_updates
from runtime_tools import copy_text, execute_topic, inspect_process_flags

BACK = "__back__"
NEXT = "__next__"
QUIT = "__quit__"
COLORS = {
    "reset": "\033[0m",
    "bold": "\033[1m",
    "cyan": "\033[96m",
    "green": "\033[92m",
    "yellow": "\033[93m",
    "red": "\033[91m",
    "magenta": "\033[95m",
    "dim": "\033[2m",
}
USE_COLOR = sys.stdout.isatty() and os.environ.get("TERM") != "dumb" and "NO_COLOR" not in os.environ


def paint(text: str, *styles: str) -> str:
    if not USE_COLOR:
        return text
    return "".join(COLORS[name] for name in styles) + text + COLORS["reset"]


def heading(title: str) -> None:
    rule = "=" * min(96, max(56, len(title) + 10))
    print("\n" + paint(rule, "cyan", "dim"))
    print(paint(title, "cyan", "bold"))
    print(paint(rule, "cyan", "dim"))


def menu(title: str, items: list[tuple[str, Any]], *, back: bool = True) -> Any:
    heading(title)
    for index, (label, _) in enumerate(items, 1):
        print(f"{paint(str(index), 'green', 'bold')}. {label}")
    if back:
        print(f"{paint('B', 'yellow', 'bold')}. Back")
    print(f"{paint('Q', 'red', 'bold')}. Quit")
    while True:
        try:
            selected = input(paint("Select: ", "bold")).strip()
        except (EOFError, KeyboardInterrupt):
            return QUIT
        if selected.lower() in {"q", "quit", "exit", "0"}:
            return QUIT
        if back and selected.lower() in {"b", "back"}:
            return BACK
        if selected.isdigit() and 1 <= int(selected) <= len(items):
            return items[int(selected) - 1][1]
        print(paint("Choose a listed number, B, or Q.", "yellow"))


def numbered(source: str) -> str:
    return "\n".join(f"{number:>4} | {line}" for number, line in enumerate(source.splitlines(), 1))


class LearningApp:
    def __init__(self) -> None:
        self.catalog = LearningCatalog()

    def understand(self, topic: Topic) -> None:
        heading(f"{topic.title} [{topic.language.upper()}]")
        print(paint("Track", "magenta", "bold") + f": {topic.group}")
        print(paint("Level", "magenta", "bold") + f": {topic.level}")
        print(paint("Available since", "magenta", "bold") + f": {topic.introduced}")
        print(paint("\nWhat it is", "cyan", "bold") + f": {topic.summary}")
        print(paint("Why it matters", "cyan", "bold") + f": {topic.purpose}")
        print(paint("\nTypical uses", "green", "bold") + ":")
        for value in topic.use_cases:
            print("  - " + value)
        print(paint("\nCautions", "yellow", "bold") + ":")
        for value in topic.cautions:
            print("  - " + value)
        if topic.process_commands:
            print(paint("\nPROCESS-LEVEL COMMANDS", "cyan", "bold") + ":")
            for command in topic.process_commands:
                print("  " + command)

    def show_code(self, topic: Topic) -> None:
        self.understand(topic)
        print(paint("\nCOMPLETE EXAMPLE", "cyan", "bold"))
        print(numbered(topic.example))

    def run(self, topic: Topic) -> None:
        result = execute_topic(topic)
        heading(f"Run result: {topic.title}")
        print(f"Success: {result['ok']}")
        print(f"Tool: {result['tool']}")
        if result["stdout"]:
            print(paint("\nOUTPUT", "green", "bold"))
            print(result["stdout"])
        if result["stderr"]:
            print(paint("\nDIAGNOSTIC", "red", "bold"))
            print(result["stderr"])

    def inspect_flags(self, language: str) -> None:
        result = inspect_process_flags(language)
        heading(f"Installed {language.upper()} process options")
        for section in result["sections"]:
            print(paint("\n$ " + section["command"], "cyan", "bold"))
            print(section["output"])
        if result["error"]:
            print(paint(result["error"], "red"))

    def latest_updates(self) -> None:
        print(format_latest_updates(check_latest_updates()))

    def topic_screen(self, topic: Topic) -> str:
        while True:
            action = menu(
                f"{topic.title} [{topic.language.upper()} {topic.introduced}]",
                [
                    ("Understand: concept, usage and cautions", "understand"),
                    ("Copy process-level commands", "copy-commands") if topic.process_commands else ("View process-level commands", "commands"),
                    ("View full code example", "code"),
                    ("Copy code example", "copy"),
                    ("Run code example", "run"),
                    ("Inspect all flags on the installed runtime", "inspect"),
                    ("Next topic", NEXT),
                ],
            )
            if action in {BACK, QUIT, NEXT}:
                return action
            if action == "understand":
                self.understand(topic)
            elif action == "code":
                self.show_code(topic)
            elif action == "copy":
                print(copy_text(topic.example)["message"])
            elif action == "copy-commands":
                print(copy_text("\n".join(topic.process_commands))["message"])
            elif action == "commands":
                print("No process-specific commands for this topic.")
            elif action == "run":
                self.run(topic)
            elif action == "inspect":
                self.inspect_flags(topic.language)

    def browse_group(self, language: str, group: str) -> str:
        topics = self.catalog.topics(language, group)
        index = 0
        while True:
            action = self.topic_screen(topics[index])
            if action == QUIT:
                return QUIT
            if action == BACK:
                return BACK
            if action == NEXT:
                if index + 1 < len(topics):
                    index += 1
                else:
                    print(paint("Reached the final topic in this group.", "green"))
                    return BACK

    def browse_language(self, language: str) -> str:
        while True:
            groups = self.catalog.groups(language)
            action = menu(
                f"{language.upper()} learning tracks",
                [(f"{group} ({len(self.catalog.topics(language, group))})", group) for group in groups],
            )
            if action in {BACK, QUIT}:
                return action
            result = self.browse_group(language, action)
            if result == QUIT:
                return QUIT

    def search(self) -> str:
        try:
            query = input(paint("Search Java and Python topics: ", "bold")).strip()
        except (EOFError, KeyboardInterrupt):
            return QUIT
        matches = self.catalog.search(query)
        if not matches:
            print(paint("No matching topic.", "yellow"))
            return BACK
        selected = menu(
            f"Search: {query}",
            [(f"{item.language.upper()} — {item.group} — {item.title}", item) for item in matches[:100]],
        )
        if isinstance(selected, Topic):
            return self.topic_screen(selected)
        return selected

    def browse_process_flags(self) -> str:
        language = menu(
            "Process Flags and Interpreter Options",
            [
                ("JVM/JDK process flags and launch options", "java"),
                ("Python interpreter and environment flags", "python"),
            ],
        )
        if language in {BACK, QUIT}:
            return language
        return self.browse_group(language, "Process-Level Flags")

    def start(self) -> int:
        while True:
            selected = menu(
                "Java + Python Learning Academy",
                [
                    ("Latest Updates — official Java and Python references", "latest"),
                    ("Java — fundamentals through advanced Java 27 topics", "java"),
                    ("Python — fundamentals through advanced Python 3.15 topics", "python"),
                    ("Process flags — JVM and Python single/multiple application launch", "flags"),
                    ("Search all topics", "search"),
                ],
                back=False,
            )
            if selected == QUIT:
                return 0
            if selected == "latest":
                self.latest_updates()
            elif selected == "search":
                if self.search() == QUIT:
                    return 0
            elif selected == "flags":
                if self.browse_process_flags() == QUIT:
                    return 0
            elif self.browse_language(selected) == QUIT:
                return 0


def arguments() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Java and Python learning academy")
    parser.add_argument("--language", choices=("java", "python"))
    parser.add_argument("--topic")
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--show", action="store_true")
    parser.add_argument("--run", action="store_true")
    parser.add_argument("--copy", action="store_true")
    parser.add_argument("--doctor", action="store_true")
    parser.add_argument("--inspect-flags", action="store_true")
    parser.add_argument("--latest", action="store_true", help="Check bounded official Java and Python sources.")
    return parser


def main() -> int:
    args = arguments().parse_args()
    app = LearningApp()
    if args.latest:
        app.latest_updates()
        return 0
    if args.doctor:
        import shutil
        print(f"Java topics: {len(app.catalog.topics('java'))}")
        print(f"Python topics: {len(app.catalog.topics('python'))}")
        print(f"Python runtime: {sys.version.split()[0]}")
        print(f"Java runtime: {shutil.which('java') or 'missing'}")
        print(f"Java compiler: {shutil.which('javac') or 'missing'}")
        return 0
    if args.inspect_flags:
        if not args.language:
            print("--inspect-flags requires --language", file=sys.stderr)
            return 2
        app.inspect_flags(args.language)
        return 0
    if args.list:
        if not args.language:
            print("--list requires --language", file=sys.stderr)
            return 2
        for group in app.catalog.groups(args.language):
            print(f"\n{group}")
            for topic in app.catalog.topics(args.language, group):
                print(f"  {topic.id}: {topic.title} [{topic.level}]")
        return 0
    if args.topic:
        if not args.language:
            print("--topic requires --language", file=sys.stderr)
            return 2
        topic = app.catalog.get(args.language, args.topic)
        if args.show:
            app.show_code(topic)
        elif args.run:
            app.run(topic)
        elif args.copy:
            print(copy_text(topic.example)["message"])
        else:
            app.understand(topic)
        return 0
    return app.start()


if __name__ == "__main__":
    raise SystemExit(main())
