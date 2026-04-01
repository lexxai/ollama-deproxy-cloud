import sys
from pathlib import Path

from ollama_deproxy import run

env_file = Path(".env")
if env_file.exists():
    sys.argv.extend(["--env_path", str(env_file)])


run()