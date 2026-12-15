import json
import sys
from pathlib import Path

file = Path(__file__).resolve().parent / "code/ch02/catalogue.py"
entry = {"command": sys.executable, "args": [str(file)]}
print(json.dumps({"mcpServers": {"reading-room": entry}}, indent=2))
