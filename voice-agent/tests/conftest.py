import sys
from pathlib import Path

# The agent runs as `python src/agent.py`, so its modules import each other by
# bare name (`from script import ...`). Make the same imports work in tests.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
