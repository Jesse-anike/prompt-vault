# PROMPT VAULT — Prompt Template & Version Registry

A local prompt-template manager with variable validation, prompt linting, and JSON version history.

## Features
- Render reusable templates with {{variable}} placeholders.
- Reject missing variables and validate lowercase prompt IDs.
- Save immutable prompt versions to a JSON registry.

## Run
```bash
python -m unittest discover -s tests -v
python main.py render samples/support_reply.txt --var customer_name=Ada --var issue=Refund
python main.py lint samples/support_reply.txt
python main.py save support-reply samples/support_reply.txt --registry prompts.json
```
Python 3.10+. Standard library only. Sample data is synthetic. Author: Anike-Moses Melie Jesse. MIT License.
