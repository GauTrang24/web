import os

os.environ.setdefault("DB_PATH", "/tmp/app.db")
os.environ.setdefault("OUT_DIR", "/tmp/out")
os.environ.setdefault("LLM_MODE", "offline")

from app.main import app
from app import agent_store

agent_store.initialize()
