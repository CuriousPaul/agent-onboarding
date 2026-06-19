# Onboarding flow patterns

The first session decides retention. Agent products show category-leading initial
activation but punishing drop-off when value isn't felt fast: most users who don't
reach a first valuable result in the first week churn, and an early irreversible
mistake without an undo path tends to be permanent. Design the first few minutes
around reaching one successful autonomous result.

## Kill the blank canvas

An empty prompt box signals infinite possibility and, simultaneously, paralysis.
Users freeze, not knowing how to structure intent. Replace "ask me anything" with
**3–5 concrete, runnable guided first tasks** drawn from the operator's profile or
domain — e.g. "summarize last week's pipeline", "write unit tests", "analyze the
latest error log". These shortcut the path to the first success.

## The "hire" metaphor

Bringing on an agent is psychologically closer to onboarding a digital employee than
creating a software account. Prefer wording like "hire", "first task", and "first
day" over "save settings". It sets the right expectation: like a new hire, the agent
needs time and data (Memory & Skills) to absorb context before it's at full speed.

## Productive wait states

Indexing a repo or provisioning integrations is where users bail. A bare spinner or
progress bar is the worst pattern. Instead, stream something of value during the
wait — an architecture diagram, an initial summary, the documents being analyzed —
so the operator sees value being created.

## Progressive autonomy and intent preview

Start at autonomy level 2 (propose with approval) and show an intent preview before
anything irreversible. Raise autonomy only after proposals are accepted at a high
rate. Details in `autonomy-and-safety.md`.

## Activation metrics that justify all of this

Track these to know whether onboarding is working:

- **First autonomous result success rate** — did the agent succeed at its first task?
- **Time to value** — sign-up to first successful result (compress aggressively).
- **Day-1 / Day-7 retention** — early drop-off is steep; first-week workflow
  integration is decisive.
- **Proposal acceptance ratio** — go vs. proposed; the basis for the autonomy nudge.

## Onboarding is an activation problem (BMAP)

Treat the whole setup as one behavior you want to happen: the operator finishes
configuring and runs a first task. Per Fogg's model, behavior happens only when
Motivation, Ability, and a Prompt converge — so design each step against all three:

- **Motivation** — show *why* up front. A short value strip on the intro ("5x faster
  to live", "1 person operates it") supplies the emotional reason to continue.
- **Ability** — lower the cost of every step: role templates, valid defaults
  (autonomy starts at L2), skip steps whose option list is empty, keep each step to
  one decision. Friction is the usual reason setup stalls.
- **Prompt** — the guided first task is the trigger that converts a configured agent
  into an activated one.

Diagnostic: if completion drops at a step, ask which of M / A / P is missing there —
usually it's Ability (too much friction) or Motivation (value not yet felt).

## Design the Peak and the End (Peak-End rule)

People remember an experience by its most intense moment (the Peak) and its ending
(the End), not its average. Onboarding has both — design them deliberately:

- **The Peak is the first autonomous result.** Elevate it: during the productive
  wait, stream the actual artifact taking shape so the payoff lands hard.
- **The End is the completion screen.** Make it a real moment — confirm the hire,
  show what the agent became, and present exactly one clear next action ("start the
  first task"). A flat "settings saved" wastes the most-remembered beat.
- **Front-load the peak.** Most users drop off early, so order the guided first
  tasks with the highest-value one first; don't bury the win behind setup.

## Honest activation nudges — and the one guardrail

Onboarding exists to drive activation and retention, so motivational design belongs
here. The test isn't "persuasion vs none" — it's whether a nudge serves the user
reaching *their own* aha moment (good) or manufactures pressure that serves only the
vendor (bad, and it erodes the very retention you want). Use the freely:

- progress / completion cues (the progress bar, "one step to your first result"),
- goal-gradient framing as the finish nears,
- honest social proof ("teams like yours usually start here"),
- a curiosity gap paid off immediately (preview the wow output during the wait),
- commitment through naming the agent (the "hire" identity investment),
- a Zeigarnik re-engagement nudge for unfinished setup.

Avoid fake scarcity, fabricated countdowns, and manufactured FOMO — for a tool the
operator depends on daily, these buy a click and cost trust.

**The agent-specific guardrail:** never use persuasion to lower the user's guard
about *permissions or autonomy*. Drive activation everywhere else, but the
tool-scope and autonomy steps must stay sober and honest. This is the one place
where a nudge that lifts activation can destroy retention — one over-permissioned,
irreversible mistake is what makes users abandon an agent for good.

## The 3-column builder layout (optional)

When the agent needs a full builder UI (skills, memory, tool permissions, live
test in one screen), the converged industry pattern is a three-column shell:

- **Left** — navigation and global context: agent list, recent activity, connected
  knowledge sources, workspace switching.
- **Center** — the interaction canvas: chat, intent previews, execution logs, a
  visual node editor, and final artifacts.
- **Right** — properties and context: fine-tune the soul, skills, and tool
  permissions; manage variables; inspect citations and active plugins.

On desktop, show all three columns; collapse the side panels responsively on
tablet/mobile to focus the center.

## Inclusivity

Don't model the agent's persona on a single "ideal user" that mirrors the design
team. Seed persona templates from diverse, research-based profiles (including
neurodiverse users, lower-tech-literacy users, and varied roles). Beyond ethics,
inclusive inputs make the agent accept a wider range of user intent without
misreading it — a real quality gain at global scale.
