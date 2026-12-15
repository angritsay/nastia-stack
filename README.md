# nastia-stack

**Not 500 prompts. Nine Claude skills I actually run every week.**

I'm a product designer who builds with AI agents. These are the skills behind that work: the growth method I tested on a personal account that went from zero to 25M+ views in its first 14 months, a critic that tells me what's weakest before anyone else does, game loops and iPhone game feel for the apps I design, and the small tools that keep many agent sessions in order. Each one is a single folder with steps and a self-check, so you can take one and leave the rest.

For designers, founders and creators who run their own product and content with Claude Code or claude.ai.

## Start in two minutes

1. **Claude Code:** copy the skills you want from `skills/` into `~/.claude/skills/` (or into your project's `.claude/skills/`).
   **claude.ai:** zip each skill's folder and upload it as a skill in your claude.ai settings.
2. Ask in your own words. Each skill's `description` says when it starts, for example *"Be blunt: review this landing page as a skeptical buyer."*

## Where things are

| Skill | Use it when |
| --- | --- |
| `skills/growth-marketing` | You need positioning, a bio, rubrics, a content plan, a script, a funnel, or to know why content isn't growing. Writes a Growth Brief |
| `skills/critic` | You want an outside review (verdict first, weakest part first) and then a fix pass |
| `skills/game-loop-design` | You design mechanics, progression, rewards or an economy for a game or a learning app |
| `skills/ios-game-feel` | You design or build iPhone screens with motion, haptics and sound that feel native |
| `skills/work-log` | Several people or agent sessions share projects and need one log and an evening digest |
| `skills/days-recap` | You want a day-by-day story of the last few days, and a version for a partner |
| `skills/hackathon-kit` | You pick hackathons by your odds and plan an entry backwards from the deadline |
| `skills/read-along-subtitles` | You burn styled subtitles into a talking-head video with ffmpeg |
| `skills/card-studio` | You make post cards or Stories in one style from a JSON file: photo with a native window, big number, or list |

| Other folders | What |
| --- | --- |
| `templates/` | Work log, hackathon submission, subtitle style |
| `tools/card-studio/card_studio.py` | Renders the cards with headless Chrome; Python standard library only (Pillow optional) |
| `prompts/evening-digest.md` | A scheduled task that turns the work log into a digest each evening |
| `examples/tidepool` | A Growth Brief, a critic review, a week of work log and three rendered cards for a made-up swim app |

Release work for iPhone apps lives in [app-release-kit](https://github.com/angritsay/app-release-kit); from-call-to-PRD work lives in [meeting-to-prd](https://github.com/angritsay/meeting-to-prd).

## What it never does

- Invents numbers, reviews or results. Targets are labelled as targets.
- Uses fake scarcity, confirm-shaming or punishing streaks.
- Publishes, posts or sends anything for you.
- Installs packages or runs scripts on your computer without asking.

## Credits

Made by [Nastia Gritsay](https://github.com/angritsay). The growth cheat sheets condense well-known consumer psychology and memory research and what I learned growing an account from zero; the rest comes from shipping an iPhone game and a course with AI agents.

If one skill earns a place in your setup, a ⭐ helps others find it. More kits like this: [my GitHub](https://github.com/angritsay).

Code under MIT, written method under CC BY 4.0. See `LICENSE` and `LICENSE-docs.md`.
