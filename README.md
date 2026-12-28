# Vkob examples

Working examples for the [Vkob](https://vkob.com) API, which finds personal data in texts and files and masks it. They are in Python, JavaScript, curl, PowerShell and Postman.

```
Hi, Nadia Ferreira here. Call me at 902-555-0147.
Hi, [PERSON_NAME] here. Call me at [PHONE_NUMBER].
```

## Start

1. Sign in at [portal.vkob.com](https://portal.vkob.com) with your email address, open **API keys** and create a key. It is free.
2. Copy `.env.example` to `.env` and paste your key in it.
3. Run a first example:

```sh
cd python
pip install -r requirements.txt
python examples/quickstart.py
```

or, with Node.js 22 or later and nothing to install:

```sh
cd javascript
node examples/quickstart.js
```

## Find an example

| I want to | Python | JavaScript |
|---|---|---|
| Mask a text | [quickstart](python/examples/quickstart.py) | [quickstart](javascript/examples/quickstart.js) |
| List what was found, with its place and score | [detect](python/examples/detect.py) | [detect](javascript/examples/detect.js) |
| Look for some types only, or leave some values alone | [choose_types](python/examples/choose_types.py) | [choose_types](javascript/examples/choose_types.js) |
| Write a number, stars or made-up data in place of a value | [replace_values](python/examples/replace_values.py) | [replace_values](javascript/examples/replace_values.js) |
| Encrypt values and read them again | [encrypt_decrypt](python/examples/encrypt_decrypt.py) | [encrypt_decrypt](javascript/examples/encrypt_decrypt.js) |
| Join two tables without seeing the people | [join_tables](python/examples/join_tables.py) | |
| Replace values with tokens and put them back | [tokenize_restore](python/examples/tokenize_restore.py) | [tokenize_restore](javascript/examples/tokenize_restore.js) |
| Keep the same tokens through a conversation | [conversation](python/examples/conversation.py) | |
| Mask a PDF, a Word file or a picture | [process_file](python/examples/process_file.py) | [process_file](javascript/examples/process_file.js) |
| Mask a whole folder | [process_folder](python/examples/process_folder.py) | |
| Share a table with made-up people | [share_table](python/examples/share_table.py) | [share_table](javascript/examples/share_table.js) |
| Mask a log file | [clean_logs](python/examples/clean_logs.py) | |
| Mask a text of more than 10,000 characters | [long_text](python/examples/long_text.py) | |
| Count what a file holds, without showing it | [report](python/examples/report.py) | |
| Hide values from Claude, then restore its reply | [ask_claude](python/llm/ask_claude.py) | |
| Do the same with another assistant | [ask_any_assistant](python/llm/ask_any_assistant.py) | [tokenize_restore](javascript/examples/tokenize_restore.js) |

Other tools: [curl](curl/examples.sh), [PowerShell](powershell), [Postman](postman).

## Good to know

- The free API takes 10,000 characters a text, 5 MB a file, 60 requests a minute and 200,000 characters a day. A file counts as 10,000 characters. [All limits](https://vkob.com/docs/errors)
- Both clients, `python/vkob.py` and `javascript/vkob.js`, wait and try again when the service is busy. You can copy them into your project.
- Keep your key on a server. In a web page or an app, anyone can read it.
- A tool like this can miss a value. Read the result on your own texts before you rely on it, and look at every masked scan.
- Results can change a little when the model is updated.
- Every person, number and document in `samples/` is made up.

## Learn more

[Documentation](https://vkob.com/docs) · [Types of data](https://vkob.com/docs/entities) · [API reference](https://vkob.com/docs/api)

The code of these examples is under the [MIT licence](LICENSE). It does not cover the Vkob service or its model.
