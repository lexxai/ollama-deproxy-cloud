try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    ...

from ollama_deproxy.main import app #noqa




