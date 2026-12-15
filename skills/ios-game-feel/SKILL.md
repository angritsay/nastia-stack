---
name: "ios-game-feel"
description: "Use when designing or vibecoding iPhone screens, interactions, motion, haptics or sound for an Expo or React Native iOS app or game."
---

# iOS game feel — design + build for Expo / React Native

Goal: the app should feel like a native Apple app with game-level "juice", while staying premium and restrained (Swiss typography, asymmetry, no cheap tinted cards or dashboard clutter).

## The project's rules come first
Before designing or coding, read the project's `AGENTS.md` and any design system docs. When they disagree with this skill, they win: a fixed orientation, no scrolling, a custom component set, or a feedback facade for haptics and sound all override the generic patterns below.

## Safety rules (always first)
- Never run npm/npx/yarn/pnpm install, `expo start`, a dev server or any downloaded script on the owner's computer. If something seems to need it, stop and ask.
- Do not add new dependencies on your own. Use only what the project already has, plus Expo's own first-party modules (expo-haptics, expo-audio, expo-router, expo-blur, expo-symbols) and react-native-reanimated / react-native-gesture-handler. Any other package: name it, explain why, and wait for a yes. A package with native code only reaches testers with a new build.
- Before proposing any package, check: official publisher, actively maintained, widely used, no install scripts; pin an exact version. Never suggest a package found only in a blog post or AI answer — typosquats and fake packages are the main npm risk.
- Never copy-paste code from unknown sources that runs shell commands, fetches remote code, or uses eval.
- No secrets, API keys or tokens in app code or in chat; they live in the server (server secrets).
- Do not connect new MCP servers or tools without asking.
- Every interaction gets three layers designed together: visual, haptic, sound. Never one in isolation.

## Native iOS patterns
- Navigation: native stack with swipe-back; tab bar max 5 tabs, bottom; modals as sheets with detents (medium/large) and grabber.
- Touch targets ≥ 44×44 pt; primary actions within thumb reach (in landscape: the lower corners); respect safe areas, the notch and the Dynamic Island on both sides in landscape.
- Type: SF Pro via system font, support Dynamic Type up to at least XL without clipping; max 4 levels (H1, H2, body, caption).
- Icons: SF Symbols where possible; consistent weight.
- Dark mode first-class (games are played at night); test both.
- System behaviours users expect: pull-to-refresh, long-press context menus, swipe actions in lists, keyboard avoidance, haptic on toggles.
- Respect Reduce Motion (swap springs for fades), Reduce Transparency, Bold Text, VoiceOver labels on every tappable element.

## Haptics map (expo-haptics, or the project's wrapper)
| Moment | Call |
|---|---|
| Tab change, picker tick, chip select | `selectionAsync()` |
| Button press, card drop | `impactAsync(Light)` |
| Hit landed, piece placed | `impactAsync(Medium)` / `Rigid` for crisp |
| Big hit, level boss, KO | `impactAsync(Heavy)` |
| Soft UI (sheet snap) | `impactAsync(Soft)` |
| Correct answer, win, purchase done | `notificationAsync(Success)` |
| Streak at risk, low time | `notificationAsync(Warning)` |
| Wrong answer, loss, error | `notificationAsync(Error)` |

Rules: fire on the frame the visual lands, not on touch-down; throttle (≥ 60 ms apart); no haptic on every row; sequence for combos (Light → Medium → Heavy rising); a Settings toggle to turn haptics off; haptics are silent when the system setting is off or while the mic records — never use them as the only feedback.

## Motion
- Run animations on the UI thread (Reanimated worklets), target 120 fps on ProMotion.
- Springs over linear timings. Start points: UI damping 18–22 / stiffness 180–240; playful game feedback damping 10–14.
- Durations: micro 120–200 ms, transitions 250–350 ms, celebrations ≤ 1.2 s and skippable by tap.
- Game juice toolkit (use sparingly): anticipation before action, squash/stretch on impact, 40–80 ms hit-stop, ≤ 4 pt screen shake, number tick-up for XP, particle burst on win, a mascot reaction.

## Sound
- SFX respect the silent switch; music and voice lines are separate volume channels with toggles.
- Short, dry SFX under 300 ms for UI; keep a mascot's sonic character consistent across generated sounds (one character, one voice).
- Duck music under voice; never autoplay sound on first launch before the user acts.

## Output format
When designing: one screen or flow at a time, all states (default, loading, empty, error, success, offline, locked/paywalled), each with a one-line reason. When coding: the component plus a short table of which haptic/sound/motion fires on which event, and a line "New dependencies: none" (or the list waiting for approval).