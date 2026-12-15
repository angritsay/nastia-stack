# Rules for agents working in this repo

- This repo is a set of independent Claude skills. Keep each one self-contained: a `SKILL.md` with `name` and `description` front matter, plain steps, a self-check. A skill may point to another repo's skill but must work without it.
- Write in plain English: short sentences, no jargon a designer wouldn't use.
- Examples use the made-up app Tidepool only. Never add real people, real accounts or handles, real client names, real numbers from someone's account, keys or tokens.
- No course material copied or closely restated. Cheat sheets are written in our own words and cite public research by author and year.
- `tools/card-studio/card_studio.py` uses Python's standard library only (Pillow optional). After changing it, re-render `examples/tidepool/cards/` and look at every image.
- No GitHub Actions workflows.
