# Lokale Vorschau der Seitenfassung – academy-toolbox, actions/solution-pages.
# Aufruf im Wurzelverzeichnis des Lösungs-Repos:
#   python /pfad/zu/academy-toolbox/actions/solution-pages/preview.py
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import argparse
import os
import subprocess
import sys
import tempfile

TOOL_DIR = Path(__file__).resolve().parent
ROOT = Path(subprocess.run(
    ["git", "rev-parse", "--show-toplevel"],
    text=True,
    capture_output=True,
    check=True,
).stdout.strip())
TMP = Path(tempfile.gettempdir()) / "solution-pages-preview" / ROOT.name
SITE = TMP / "_site"

parser = argparse.ArgumentParser()
parser.add_argument("--port", type=int, default=8000)
parser.add_argument(
    "--simulate-pr",
    nargs="?",
    const="main",
    metavar="BASE",
    help="Probe-PR: Arbeitsverzeichnis gegenüber BASE (Standard: main)",
)
args = parser.parse_args()

generate_args = ["--local"]
if args.simulate_pr:
    generate_args += ["--simulate-pr", args.simulate_pr]

subprocess.run(
    [sys.executable, str(TOOL_DIR / "generate.py"), *generate_args],
    cwd=ROOT,
    env={**os.environ, "SOLUTION_PAGES_TMP": str(TMP)},
    check=True,
)

os.chdir(SITE)

server = ThreadingHTTPServer(("127.0.0.1", args.port), SimpleHTTPRequestHandler)
print(f"Lokale Vorschau: http://127.0.0.1:{args.port}/")
print("Beenden mit Ctrl+C")
server.serve_forever()
