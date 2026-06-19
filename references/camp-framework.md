# CAMP framework reference

Every agent setup configures four layers: **Character, Action, Memory, Protocol.**
Keep them modular — each maps to a distinct config artifact and can be edited
independently. This file explains each layer and how to write its file well.

## Character — the agent's soul

The Character layer fixes the agent's identity: its role, its tone, and the hard
boundaries it must never cross. This is not a one-off prompt; it is the top-level
controller that governs every session, so it belongs in a persistent file
(`SOUL.md`) that occupies the first slot of the system prompt.

How to write it well:

- **Start from a role template, not a blank page.** Pre-fill an initial persona for
  the agent's job (sales support, ops, marketing, research, etc.). Asking an
  operator to author a long system prompt from scratch is the fastest way to lose
  them.
- **Prefer dialogue examples over adjective lists.** Models imitate tone and
  reasoning from a few concrete examples far more reliably than from a pile of
  rules. Include 1–3 short example exchanges that show the desired voice.
- **State boundaries explicitly.** List the things the agent must never do (e.g.
  "never send to a customer without approval", "never use prohibited claims").
  These are independent of tone and always apply.

`SOUL.md` sections: Role, Tone (with examples), Boundaries (never-do list),
Operating principles.

## Action — skills and operating procedures

The Action layer is *how* the agent does things: the standard operating procedures
and reasoning frameworks it follows. A skill is more than a prompt; store each as a
structured file that includes:

- **Trigger** — when this skill should fire.
- **Procedure** — the step-by-step process.
- **Pitfalls** — common failure modes to avoid.
- **Verification** — how to know the task succeeded.

For non-technical operators, a visual node/workflow builder can stand in for
hand-written skill files, but the same four elements should be captured.

## Memory — persistent context

The Memory layer lets the agent carry context across sessions: connected knowledge
sources, past decisions, and hard project constraints. Without it, the agent
relearns the operator's environment every session — wasted tokens and a degraded
experience.

How to set it up well:

- **Connect an initial knowledge base** during onboarding (local files, company
  APIs, Notion, a database, design files).
- **Be transparent about indexing.** Instead of a bare progress bar, show what is
  being chunked and prepared for retrieval, so the operator can see the agent
  getting smarter.
- **Record preferences explicitly.** When the agent learns a preference, note it
  (e.g. in `MEMORY.md`) and surface that it did — this reinforces the mental model
  that the agent is improving.

## Protocol — tools and environment

The Protocol layer governs how the agent reaches the outside world: API calls, web
access, and integrations (Slack, GitHub, ad platforms, CRMs) — increasingly via
MCP. This is where unsafe configuration does the most damage, so design it
conservatively:

- **Least privilege.** Grant the narrowest scope that works; minimize file-system
  and storage reach.
- **Log everything.** Keep an auditable record of who/what did what.
- **Gate irreversible actions.** Sending, deleting, spending, and publishing must
  pass through an explicit approval (see `autonomy-and-safety.md`).

## Mapping to files

| Layer | Primary artifact | Secondary |
|-------|------------------|-----------|
| Character | `SOUL.md` | system prompt |
| Action | `skills/<id>.md` | workflow nodes |
| Memory | `MEMORY.md` | RAG / vector DB config |
| Protocol | `agent.config.json` (`tools`, `scopes`) | MCP / OAuth setup |

The scaffold script (`scripts/scaffold_agent.py`) generates all of these from a
single config; the templates in `assets/` show the exact structure.
