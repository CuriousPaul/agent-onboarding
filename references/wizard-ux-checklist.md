# Wizard UX checklist (B.I.A.S)

A quick review pass for the generated onboarding wizard — or any onboarding screen.
Based on the B.I.A.S filter: a screen has to get through the brain's filter (Block),
be understood (Interpret), be easy to act on (Act), and leave a good memory (Store).
It pairs with the activation/Peak-End guidance in `onboarding-flow.md`.

## Quick pass (the five that catch most problems)

1. **≤ 6 choices on one screen?** (Block — Hick's Law) More options = slower
   decisions and freezing. Group or tuck the rest behind "show more."
2. **Benefit before feature?** (Interpret) Each option's label says what the user
   gets, not just what it is.
3. **Is the next action obvious?** (Act) One clear primary button per screen.
4. **Immediate feedback after a choice?** (Store) Selecting something visibly changes
   state right away.
5. **Would the user regret anything here?** (Ethics — Regret test) Especially on the
   permission and autonomy steps.

## How the wizard already satisfies this

- **Block** — one decision per step; steps with empty option lists are skipped; long
  option lists support a `core` flag so only the essential set shows first (mark the
  6 most-common options `"core": true` and the rest collapse behind "show more").
- **Interpret** — every option carries a short benefit description; the autonomy dial
  shows a plain-language label and description per level.
- **Act** — valid defaults (autonomy starts at L2); a single primary button; a
  goal-gradient hint ("N steps to your first result") near the progress bar.
- **Store** — the live avatar and stat bars react to each choice; the completion
  screen is a deliberate End with one clear next action.

## When you customize a config

- If a multi-select step has more than ~6 options, mark the essential ones
  `"core": true` so the step stays within Hick's Law.
- Keep option titles benefit-led and short enough to scan.
- Don't add scarcity, countdowns, or FOMO copy to the permission/tool or autonomy
  steps — keep those sober (see `autonomy-and-safety.md`).
