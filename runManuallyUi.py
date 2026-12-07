#!/usr/bin/env python3
"""Open the Java and Python learning academy in a local browser."""
from __future__ import annotations

import argparse
import os
import sys
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from web_server import AcademyServer


def browser_controller(name: str) -> webbrowser.BaseBrowser | None:
    candidates = {
        "chrome": ("google-chrome", "chrome", "chromium", "chromium-browser"),
        "firefox": ("firefox", "firefox-esr"),
        "edge": ("microsoft-edge", "msedge"),
        "default": (),
    }[name]
    if name == "default":
        return webbrowser.get()
    for candidate in candidates:
        try:
            return webbrowser.get(candidate)
        except webbrowser.Error:
            continue
    if os.name == "nt":
        paths = {
            "chrome": [
                r"%ProgramFiles%\Google\Chrome\Application\chrome.exe",
                r"%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe",
                r"%LocalAppData%\Google\Chrome\Application\chrome.exe",
            ],
            "firefox": [
                r"%ProgramFiles%\Mozilla Firefox\firefox.exe",
                r"%ProgramFiles(x86)%\Mozilla Firefox\firefox.exe",
                r"%LocalAppData%\Mozilla Firefox\firefox.exe",
            ],
            "edge": [
                r"%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe",
                r"%ProgramFiles%\Microsoft\Edge\Application\msedge.exe",
            ],
        }[name]
        for raw in paths:
            path = os.path.expandvars(raw)
            if Path(path).is_file():
                return webbrowser.BackgroundBrowser(f'"{path}" %s')
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the Java/Python academy in a browser")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument(
        "--browser",
        choices=("default", "chrome", "firefox", "edge"),
        default="default",
    )
    parser.add_argument("--no-browser", action="store_true")
    args = parser.parse_args()

    server = AcademyServer((args.host, args.port))
    host, port = server.server_address
    url = f"http://{host}:{port}/"
    print(f"Java + Python Learning Academy: {url}")
    print("Use the Quit button in the page or Ctrl+C in this terminal.")
    try:
        if not args.no_browser:
            browser = browser_controller(args.browser)
            if browser:
                browser.open(url, new=1, autoraise=True)
            else:
                print(f"{args.browser.title()} browser not found; open {url} manually.")
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping academy…")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
