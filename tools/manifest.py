"""在提交新的版本前，更新已经加入版本控制的资料文件清单。"""
import hashlib,subprocess
from pathlib import Path
root = Path(__file__).resolve().parents[1]
files = subprocess.check_output(['git','ls-files','-z','--','outputs','pdf','source','tex'],cwd=root).decode().split('\0')
rows = [hashlib.sha256((root/p).read_bytes()).hexdigest()+'  '+p+'\n' for p in sorted(files) if p]
(root/'SHA256SUMS').write_text(''.join(rows),encoding='utf8')
