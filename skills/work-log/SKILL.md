---
name: work-log
description: Use when several people or AI sessions work on the same projects and you want one shared log, one line per finished piece of work, plus an evening digest of what moved, what is stuck and what to decide.
---

# Shared work log

One log that every session appends to, one line per finished piece of work. In the evening a digest turns it into four short lists. Two people (or one person and many agent sessions) stay in sync without a meeting.

## The log

A shared file or doc shaped like `templates/work-log.md`: newest day first, one line per finished piece of work:

```
project · what changed · waiting on whom
```

- "What changed" says the result, not the effort: "Store texts in 12 languages pass the checker", not "worked on store texts".
- "Waiting on whom" names a person, or "nobody".
- Only finished work. Plans and ideas go elsewhere.

## When to append

After every real piece of work: something merged, published, sent, decided or delivered. Read the log's last lines first so you don't add the same line twice.

## The evening digest

Run once a day (by hand or as a scheduled task with `prompts/evening-digest.md`). Read today's lines and write:

- **Moved**: what got done, grouped by project, one line each.
- **Stuck**: what is waiting, on whom, since when.
- **Decisions**: what someone has to decide, with the name of who decides.
- **Tomorrow's one problem**: the single thing that unblocks the most.

Keep the digest under 150 words. Post it where both people read, or as a doc.

## Never

- Private details (health, family, money) in the log. It is shared.
- A line for work that isn't finished.

## Self-check

- Every line has all three parts.
- Every Stuck item names a person.
