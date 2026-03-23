# Downloads Agent

A fully local AI agent that watches your Downloads folder and automatically organizes files by categorizing, checks duplicate, and moving them. no cloud, no API keys.

Built with LangChain, Ollama, and Watchdog.

## How it works

When a new file lands in your Downloads folder, the agent wakes up and runs it through a pipeline of tools:

1. **Categorize** — checks the file extension and maps it to a category (Images, Documents, Code, etc.)
2. **Dedupe** — hashes the file and compares it against everything already in the organized folder. Duplicates get moved to `_duplicates/` instead
3. **Move** — moves the file into `Downloads/_organized/<category>/`

The agent runs entirely locally using Ollama, so nothing leaves your machine.

## Project structure

```
downloads-agent/
├── main.py           # Entry point, starts the file watcher
├── agent.py          # LangChain agent wired up with all tools
├── config.py         # Paths, model name, and category mappings
└── tools/
    ├── categorize.py  # Maps file extension to category
    ├── dedupe.py      # Hash-based duplicate detection
    └── move.py        # Moves file to the correct folder
```

## Requirements

- [Ollama](https://ollama.com) running locally with `ministral` pulled
- [uv](https://github.com/astral-sh/uv) as the package manager

## Stack

- [LangChain](https://github.com/langchain-ai/langchain)
- [Ollama](https://ollama.com)
- [Watchdog](https://github.com/gorakhargosh/watchdog)
