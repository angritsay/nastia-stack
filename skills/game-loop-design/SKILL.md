---
name: "game-loop-design"
description: "Use when designing game mechanics, progression, retention loops, rewards, economy or monetization for a game or a learning app with game mechanics."
---

# Game loop design

Output is concrete mechanics with numbers, never frameworks. One problem at a time.
This skill is design-only: it writes no code, installs nothing and calls no external tools.

## Build on what exists
If the project already has rules for rating, currency, streaks or rewards (in code or docs), read them first. Propose changes to those systems, with the numbers that change, rather than a parallel system: no second rating, no second currency, no second streak. Use the product's own words for its things.

## Always define three loops
1. Core loop (30 s – 2 min): the single action repeated — e.g. read situation → decide → instant feedback.
2. Session loop (3–7 min): a lesson / duel set with a clear end and reward.
3. Meta loop (days–weeks): rank, mastery, streak, collection, league.
Draw them as a short arrow chain and say what the player feels at each step.

## Proven mechanics to pull from
- Skill rating for puzzles and duels: Glicko-2 style rating with fast early movement; show rating change after every round; matchmaking within a rating band, widening with wait time.
- Mastery per topic or skill: 0–5 levels driven by spaced repetition (resurface weak items after 1, 3, 7, 14 days).
- Streaks: daily, with one free freeze per week, repair window, and a gentle reminder push — never shame copy. At most one non-transactional push per day.
- XP and weekly leagues (groups of ~30, top promote, bottom demote).
- Daily quests: 3 per day, one easy, one medium, one social.
- First-time experience: first win within 30 seconds, no sign-up before the first win, teach by doing.
- Difficulty: target ~70–80% success in learning mode; duels are 50/50 by matchmaking.
- Variable rewards: chests or bonus XP after sessions are fine; disclose odds if anything random is bought (App Store guideline 3.1.1).
- Social: challenge-a-friend duel links, rivals, replays worth sharing.

## Economy check
List every source and sink of each currency. Flag inflation (sources > sinks), dead currency, or anything that lets paying players win against others. Subscription unlocks content and convenience, never power.

## Fair play and player safety
- Every reward, rating change and purchase is decided by the server, never trusted from the client.
- Rate-limit anything that grants XP, currency or rating.
- Chat or free text between players: none by default; if added, preset messages only (safe for young players, no moderation burden).
- Collect the minimum personal data the mechanic needs.

## Ethics line
No fake scarcity timers, no confirm-shaming, no punishing breaks. Retention must come from the player getting better at the game.

## Deliverable format
- The loop chain
- A mechanic table: mechanic / trigger / reward / numbers / metric it moves (D1, D7, D30, sessions per day, conversion)
- 2–3 open questions to test
Keep it short: problem, mechanics, open questions.