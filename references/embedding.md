# Embedding the onboarding wizard

The generated `onboarding-wizard.html` is a single self-contained file. It reads its
options from a global `ONBOARDING_CONFIG` object. In the raw template that global
defaults to the bundled `DEFAULT_CONFIG` (via the line
`var ONBOARDING_CONFIG = DEFAULT_CONFIG;`), and the scaffold script swaps that line
for your config. When the user finishes, it hands the result off through one of three
completion hooks — checked in this order.

## Completion hooks (in priority order)

1. **`ONBOARDING_CONFIG.onComplete` endpoint** — if set, the wizard `POST`s the
   result as JSON to your backend. Best for a hosted product.
2. **`window.onAgentHired(result, config)`** — if you embed the wizard and define
   this function, it's called with the result. Best for SPA / inline embeds.
3. **`sendPrompt(msg)`** — if running inside a chat host that exposes it, the wizard
   sends a first-task message. Falls back to `alert` if nothing else is available.

## Result payload

All hooks receive the same shape:

```json
{
  "agentName": "Ari",
  "persona": "trendy",
  "memory": ["site", "review"],
  "skills": ["research", "creative"],
  "tools": ["meta", "slack"],
  "autonomy": 2,
  "firstTask": "research",
  "completedAt": "2026-06-18T04:00:00.000Z"
}
```

`persona`, `memory`, `skills`, `tools`, and `firstTask` contain the `id` values from
the config you supplied, so you can map them straight back to your definitions.

## Option 1 — POST to your backend

Add an `onComplete` block to the agent config before scaffolding:

```json
{
  "agent": { "name": "Ari", "accent": "#3B5BDB" },
  "onComplete": {
    "endpoint": "https://api.example.com/agents/onboard",
    "method": "POST",
    "headers": { "Authorization": "Bearer YOUR_TOKEN_HERE" }
  }
}
```

The wizard shows a "Saving…" → "Saved" state and surfaces errors if the endpoint is
unreachable. Headers are sent verbatim — there is no `${VAR}` expansion, so put the
real value in the config (or inject it when you generate the file). Omit `onComplete`
to keep the file previewable offline.

## Option 2 — Embed inline and handle the callback

Drop the wizard's markup into your page (or load the file in an `<iframe>`), and
define the callback before it runs:

```html
<script>
  window.onAgentHired = function (result, config) {
    // persist result, then route the user into the agent's first task
    fetch('/api/agents', { method: 'POST', body: JSON.stringify(result) });
    location.href = '/agents/' + encodeURIComponent(result.agentName);
  };
</script>
```

If you use an `<iframe>`, either give the iframe document its own `onComplete`
endpoint (option 1), or `postMessage` from inside the wizard — the inline-callback
hook only fires in the same document.

## Extra steps with `customSteps`

The built-in steps cover one persona axis (the `voices` step). When an agent needs a
second independent choice — e.g. a Voice Agent that picks an *industry* (auto /
hospital / B2B) separately from its *tone* — add a `customSteps` array. Each entry is
a `single`- or `multi`-select step inserted after the step named by `after`
(default `name`):

```json
"customSteps": [
  {
    "field": "industry", "kind": "single", "after": "name", "cellLabel": "Industry",
    "q": "Which industry?", "sub": "Sets the STT/LLM/tool preset.",
    "note": "Optional safety note shown under the options.",
    "items": [
      { "id": "auto", "title": "Automotive", "desc": "Lead qual + routing", "icon": "ti-car" }
    ]
  }
]
```

The selection is required (for `single`), shown on the completion card (using
`cellLabel`), and included in the result payload under `field`. See
`assets/examples/voice.config.json` for a worked example.

## Customizing options without the script

You don't have to run `scaffold_agent.py`. The template ships with a working
`DEFAULT_CONFIG`, and `ONBOARDING_CONFIG` defaults to it, so you can edit
`DEFAULT_CONFIG` by hand: change `agent.accent` for theming, and edit the `voices`,
`memory`, `skills`, `tools`, `autonomy`, and `tasks` arrays. Any step whose array is
empty is skipped automatically, so a minimal agent can have just a name, an autonomy
dial, and a first task. To localize the chrome, add a `copy` block (see any of the
`assets/examples/*.json`).
