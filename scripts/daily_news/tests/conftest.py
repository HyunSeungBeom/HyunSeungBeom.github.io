import sys
from pathlib import Path

# 레포 루트에서 `scripts.daily_news`로 가져올 수 있게 한다
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
