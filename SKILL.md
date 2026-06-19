---
name: agent-onboarding
description: >-
  Onboard a newly deployed AI agent so it reaches its first successful autonomous
  result fast and safely. Use this skill whenever someone is setting up, deploying,
  configuring, or "hiring" a new agent (Claude Code, OpenClaw, Hermes, or any
  custom agent runtime) and needs to define its persona, memory, skills, tool
  permissions, autonomy level, and guided first task — even if they don't say the
  word "onboarding." Trigger on phrases like "set up a new agent", "configure this
  agent", "give my agent a persona / SOUL.md", "what should the agent be allowed to
  do", "how much autonomy", "first task for the agent", or "make an onboarding flow
  for my agent". Produces config files (SOUL.md, MEMORY.md, skill files,
  agent.config.json) and, optionally, a self-contained interactive onboarding
  wizard (HTML).
license: MIT
---

# Agent Onboarding

Onboarding a new AI agent is not the same as onboarding a human into a piece of
software. With traditional software you teach the *user* how to drive a UI. With an
agent the relationship is inverted: the operator teaches the *agent* the context it
needs, and the agent is "activated" the moment it produces its **first successful
autonomous result** — not when someone finishes a tour.

This skill helps you run that process well. The guiding goal in every mode below is
the same: get the agent to a trustworthy first result quickly, while keeping the
human in control through transparency and safe defaults.

Why this matters: agents that don't deliver value in the first session are
abandoned at brutal rates, and a single bad irreversible action early on reads as
"the product failed." So we front-load context, start with conservative autonomy,
and always show intent before doing anything destructive.

## When to use this skill

Use it whenever a new or reconfigured agent needs an identity, knowledge, abilities,
permissions, an autonomy level, and a first task. It works for any runtime — the
concepts map onto whatever config format the target uses (file-based like
`SOUL.md` / `MEMORY.md` / `SKILL.md`, or a single `agent.config.json`).

## The four things this skill can do

Pick whichever the situation calls for — they compose.

1. **Guided CAMP interview** — Walk the operator through a short, structured setup,
   one decision at a time, and capture their answers. This is the default entry
   point. See "Running the interview" below.
2. **Scaffold config files** — Turn the captured answers into real files
   (`SOUL.md`, `MEMORY.md`, skill stubs, `agent.config.json`) using
   `scripts/scaffold_agent.py` and the templates in `assets/`.
3. **Generate an interactive onboarding wizard** — Emit a self-contained HTML
   wizard (the "character builder" flow) customized to this agent, so end users can
   onboard it themselves. The same scaffold script does this from the config.
4. **Apply the onboarding patterns** — When designing the agent's runtime behavior,
   follow the autonomy and safety patterns in `references/`.

## CAMP: the four things every agent setup defines

Every agent setup, regardless of runtime, is really configuring four layers. Keep
them modular so each can be reasoned about and changed independently.

| Layer | What it fixes | Maps to |
|-------|---------------|---------|
| **Character** | Role, tone, and the hard behavioral boundaries it must never cross | `SOUL.md` / system prompt |
| **Action** | The skills / standard operating procedures it follows, each with a trigger, steps, pitfalls, and a verification check | skill files / workflow nodes |
| **Memory** | Persistent context — knowledge sources, prior decisions, project constraints — so it doesn't relearn every session | `MEMORY.md` / RAG / vector store |
| **Protocol** | Which tools and external systems it may touch, and with what permission scope | function calling / MCP / OAuth |

Full detail, including how to write each file well, is in
`references/camp-framework.md` — read it before scaffolding so the generated files
are good, not just present.

## Running the interview

Ask one decision at a time, in CAMP order, then autonomy, then the first task.
Don't make the operator face a blank system-prompt textarea — offer concrete
options and sensible defaults at every step. Keep the framing warm: you are helping
them bring on a new teammate, so words like "hire" and "first task" set better
expectations than "save settings."

Suggested order:

1. **Identity (Character)** — name, role/template, and domain. A role template
   (e.g. sales support, ops, marketing, research) should pre-fill an initial
   persona so they aren't starting from scratch.
2. **Voice & boundaries (Character)** — pick a tone, and state the things the agent
   must never do (these become hard boundaries, independent of tone). Prefer a few
   concrete dialogue examples over long lists of adjectives — models imitate tone
   from examples far better than from rules.
3. **Memory** — which knowledge sources to connect (docs, URLs, CRM, Notion, design
   files). Be transparent about what will be indexed.
4. **Action / skills** — which capabilities to enable. Each should carry a trigger,
   a procedure, known pitfalls, and a success check.
5. **Protocol / tools** — which integrations to connect and the permission scope.
   Default to least privilege; log every access; gate irreversible actions.
6. **Autonomy** — set the autonomy level. **Default to level 2 ("propose with
   approval").** See `references/autonomy-and-safety.md`.
7. **Guided first task** — pick one concrete, high-value task the agent can succeed
   at immediately. This is the activation moment; choose something tied to the
   agent's core value, never "ask me anything."

To choose the identity and the first task well, anchor on the operator's real
situation rather than a feature list: what does a good outcome look like (the happy
ending), and what painful struggle does this agent remove to get there? Work back
from that. Then order the guided first tasks with the highest-value one first — most
users drop off early, so the win shouldn't be buried (see the Peak-End and activation
guidance in `references/onboarding-flow.md`).

After the interview, write the answers into a config (see the example at
`assets/agent.config.example.json`, or the worked agents in `assets/examples/`) and
proceed to scaffolding.

## Scaffolding config files

Once you have a config, generate the artifacts:

```bash
python scripts/scaffold_agent.py --config agent.config.json --out ./<agent-name>/
```

This writes, into the output directory:

- `SOUL.md` — Character layer (role, tone, boundaries) from `assets/SOUL.template.md`
- `MEMORY.md` — Memory layer scaffold from `assets/MEMORY.template.md`
- `skills/<id>.md` — one skill stub per enabled skill from `assets/skill-file.template.md`
- `agent.config.json` — normalized machine config (autonomy default, tools/scopes, guided first tasks)
- `onboarding-wizard.html` — the interactive wizard (unless `--no-wizard`)

The script is stdlib-only (no pip installs needed). It validates the config first
and exits with a clear message if any `skills`/`tools`/`memory`/`guidedFirstTasks`
item is missing an `id`. Run `python scripts/scaffold_agent.py --help` for all flags,
or `--selftest` to build the bundled examples and verify nothing is broken.

Re-running into the same `--out` overwrites the generated files, so review and edit
the generated `SOUL.md` and skill stubs in place (or scaffold to a fresh directory)
— the scaffold gives you a correct, well-structured starting point, not a finished
identity.

## Generating just the interactive wizard

The wizard is a single self-contained HTML file driven by an embedded config, so
end users can onboard the agent through a friendly step-by-step flow (name it, pick
persona, connect knowledge, choose skills/tools, set the autonomy dial, pick a first
task). To produce only the wizard from an existing config:

```bash
python scripts/scaffold_agent.py --config agent.config.json --wizard-only --out ./
```

The template lives at `assets/onboarding-wizard.template.html`. It ships with a
working `DEFAULT_CONFIG` and the line `var ONBOARDING_CONFIG = DEFAULT_CONFIG;`, so
the raw file previews on its own; the script swaps that line for your config. You can
also just hand-edit `DEFAULT_CONFIG` in the template if you prefer not to run the
script.

When the user finishes, the wizard hands off the result through the first available
of three hooks: an `onComplete` endpoint (POSTs the result to a backend), an inline
`window.onAgentHired(result, config)` callback, or a chat host's `sendPrompt`. See
`references/embedding.md` for the payload shape and integration recipes.

## Behavioral patterns for the running agent

Onboarding doesn't end at setup — the agent earns trust over time. When designing
its runtime behavior, apply these (detailed in `references/`):

- **Intent preview before irreversible actions** — show a plain-language plan and
  get a go/no-go before anything destructive (sending, deleting, spending, publishing).
- **Progressive autonomy** — start at level 2; only suggest raising autonomy after
  the agent's proposals are accepted at a high rate (a good threshold is ~85%).
- **Safety net** — activity log with real undo/rollback, explainable rationale,
  confidence signals, and an escalation path to a human for ambiguous/high-risk work.

See `references/autonomy-and-safety.md` and `references/onboarding-flow.md`.

## Reference files

Read these when you need the detail; don't inline their contents into your answers.

- `references/camp-framework.md` — the four layers in depth, plus how to write each
  config file well.
- `references/autonomy-and-safety.md` — the 4-level autonomy dial, defaults, the
  85% nudge policy, and the in-action/post-action safety patterns.
- `references/onboarding-flow.md` — the first-session flow: killing the blank
  canvas, guided first tasks, productive wait states, the "hire" metaphor, the
  3-column builder layout, and the activation metrics that justify all of it.
- `references/embedding.md` — how to wire the generated wizard into a product:
  the three completion hooks, the result payload, and embed recipes.
- `references/wizard-ux-checklist.md` — a B.I.A.S review pass for the generated
  wizard (Hick's-Law option limits, benefit-first copy, valid defaults, feedback).

## Composes with product psychology

Onboarding is an activation problem — driving more users to the first aha moment and,
through that, retention. When you design the wizard's screens and copy, the
psychology frameworks in the companion skill `product-psychology-for-vibe-coding`
(6P storyboard, BMAP, B.I.A.S, Peak-End, the ethics tests) apply directly; this
skill already folds their core ideas into `references/onboarding-flow.md`,
`references/autonomy-and-safety.md`, and `references/wizard-ux-checklist.md`. Use
honest activation nudges freely — with one carve-out: keep the permission and
autonomy steps sober, never nudging users toward broader scope.

## Assets

- `assets/SOUL.template.md`, `assets/MEMORY.template.md`,
  `assets/skill-file.template.md` — config file templates.
- `assets/agent.config.example.json` — a worked example config.
- `assets/onboarding-wizard.template.html` — the config-driven interactive wizard.
