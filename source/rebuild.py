"""Rebuild the standalone lecture notes with the original Markdown and KaTeX pipeline."""
from pathlib import Path
import argparse
import os
import subprocess
import sys

parser=argparse.ArgumentParser()
parser.add_argument('--web-only',action='store_true',help='Generate Markdown, SVG and offline HTML only')
parser.add_argument('--check',action='store_true',help='Run browser checks after building the PDF')
args=parser.parse_args()
os.chdir(Path(__file__).resolve().parent)
os.environ['PYTHONUTF8']='1'
subprocess.run(['node','build.cjs'],check=True)
if not args.web_only:
    subprocess.run(['node','publish.cjs'],check=True)
    subprocess.run([sys.executable,'-B','finalize.py'],check=True)
    if args.check:
        Path('qa').mkdir(exist_ok=True)
        subprocess.run(['node','test.cjs'],check=True)
