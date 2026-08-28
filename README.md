# Support Assistant — AIML Customer Support Chatbot

A rule-based customer support chatbot built with **AIML** (Artificial
Intelligence Markup Language). It handles common support intents —
greetings, order tracking, returns/refunds, payment issues, complaints,
and escalation to a human agent — using pattern-matching, no ML training
required.

## Project structure

```
customer-support-chatbot/
├── aiml/
│   ├── greetings.aiml              # small talk
│   ├── orders.aiml                 # order tracking / cancellation
│   ├── returns_refunds.aiml        # returns, refunds, exchanges
│   ├── payments.aiml                # payment failures, double charges
│   ├── complaints_escalation.aiml  # complaints, human handoff
│   └── fallback.aiml               # catch-all "*" pattern (loaded last)
├── bot.py           # loads AIML files, terminal chat loop
├── app.py           # Flask web server wrapping the same kernel
├── templates/
│   └── index.html   # simple chat widget UI
├── requirements.txt
└── README.md
```

## Setup

```bash
pip install -r requirements.txt
```

## Run — terminal version

```bash
python bot.py
```

Type messages at the `You:` prompt. Type `quit` to exit.

## Run — web version

```bash
python app.py
```

Then open **http://127.0.0.1:5000** in your browser.

## How it works

- Each `.aiml` file contains `<category>` blocks: a `<pattern>` (what the
  user might say) mapped to a `<template>` (the bot's response).
- `*` in a pattern is a wildcard — e.g. `TRACK MY ORDER *` matches
  "TRACK MY ORDER 12345" and captures "12345" via `<star/>` in the
  template.
- `<srai>` lets one pattern redirect to another category's template, so
  you don't have to duplicate responses for every phrasing of the same
  intent (e.g. "HI", "HEY", "GOOD MORNING" all redirect to "HELLO").
- `fallback.aiml` has a single `*` pattern with the lowest priority in
  AIML's matching, so it only fires when nothing more specific matches.
- On first run, `bot.py` compiles all `.aiml` files into a `bot_brain.brn`
  cache file for faster subsequent startup. Delete this file if you edit
  the `.aiml` files and want them reloaded.

## Extending it

To add a new intent, add a new `<category>` to an existing `.aiml` file
(or create a new one — `bot.py` loads every `.aiml` file in the folder
automatically). Delete `bot_brain.brn` afterward so it picks up the
change.

## Suggested report/demo structure

1. **Problem** — customer support teams get repetitive queries that a
   rule-based bot can deflect.
2. **Why AIML** — lightweight, interpretable, no training data or GPU
   needed, easy to extend, deterministic answers (good for support use
   cases where you don't want a model "hallucinating" policy details).
3. **Architecture** — pattern/template categories, wildcards, `<srai>`
   redirection, fallback handling.
4. **Demo** — live conversation covering each intent + one fallback.
5. **Limitations** — no real language understanding, brittle to
   unexpected phrasing, doesn't handle multi-turn context deeply.
6. **Future work** — combine with a small NLP layer (e.g. TF-IDF or
   intent classification) to route free-form input into the right AIML
   category, improving robustness beyond exact pattern matches.
