# Python examples

Needs Python 3.10 or later.

```sh
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp ../.env.example ../.env       # then paste your key in it
python examples/quickstart.py
```

`vkob.py` is the small client that every example uses: `call()` for texts, `send_file()` for files.

Some examples take a path, and use a sample when you give none:

```sh
python examples/process_file.py contract.pdf masked.pdf
python examples/process_folder.py documents masked-documents
python examples/clean_logs.py server.log > masked.log
python examples/report.py contract.docx
```

## With Claude

`llm/ask_claude.py` sends Claude a message whose values are tokens, then puts the real values back in the reply.

```sh
pip install -r llm/requirements.txt
ant auth login   # or set ANTHROPIC_API_KEY, ant CLI: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart
python llm/ask_claude.py
```

It uses Claude Opus 5.6, which keeps requests for 30 days. For another assistant, start from `llm/ask_any_assistant.py`.
