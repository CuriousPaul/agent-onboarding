# Autonomy dial and safety net

Autonomy is not an on/off switch — it is a spectrum. Granting full autonomy on day
one is risky both technically and psychologically: operators who feel they've lost
control disengage, and a single early mistake causes abandonment. So expose autonomy
as a dial and raise it only as trust is earned.

## The 4-level autonomy dial

| Level | Behavior | When to use |
|-------|----------|-------------|
| **1 — Observe & suggest** | Monitors and surfaces insight; takes no action and proposes no plan. | Early, while the operator is still evaluating the agent's judgment. |
| **2 — Propose with approval** | Produces a concrete plan and acts only after explicit go/no-go. | **Default onboarding state.** The core of trust-building. |
| **3 — Act with notification** | Acts autonomously within a pre-approved scope, then reports a receipt after the fact. | After acceptance is high, for familiar, repetitive work. |
| **4 — Act autonomously** | Acts independently with no prompt; logs only exceptions. | Very low-risk, fixed tasks (auto-categorization, small reversible operations). |

**Start at level 2.** When the agent's proposals are accepted at a high rate
(~85% acceptance over the early sessions is a reasonable threshold), offer a
contextual nudge to move up one level — don't jump levels automatically.

Tailor the labels to the domain when helpful. For example, a marketing agent's
levels often read as: insight only → prepare drafts up to publish-ready (approval to
go live) → publish on approval → auto-publish low-risk campaigns. The underlying
ladder is the same.

## Intent preview (intentional friction)

Before a multi-step or irreversible action, show a short plain-language plan and ask
to proceed, e.g. *"I'll cancel flight A and request a refund on hotel B. Proceed?"*
This is not a usability tax — it prevents the agent from becoming a black box and
lets the operator catch errors before they happen. For financial transactions, data
deletion, sending, and publishing, intent preview is mandatory, not optional.

## In-action and post-action safety net

Onboarding doesn't end at setup. Sustained adoption depends on four guarantees:

1. **Explainable rationale.** When asked "why did you do that?", explain from the
   operator's past inputs and configured preferences, not raw logs — e.g. "you set a
   rule to auto-approve refunds under $50." This shows decisions aren't random.
2. **Confidence signal.** Let the agent express how sure it is. Down-weight
   high-confidence (95%+) actions visually and highlight low-confidence ones for
   review — this counters automation bias.
3. **Action audit & undo.** Record every action in an activity timeline, backed by
   real state rollback (not just a text delete). This is the psychological safety net
   that lets operators grant higher autonomy.
4. **Escalation & human handoff.** For ambiguous or high-risk work the agent should
   stop and escalate. A good handoff summarizes what it tried, why it stopped, and a
   recommended next step — not just "needs attention."

## Pre-deploy ethics check

Before shipping an agent — and especially before exposing higher autonomy levels or
broad tool scopes — run three quick tests. They cost a minute and protect the
retention you're optimizing for, since one regrettable autonomous action is what
makes users abandon an agent permanently.

- **Regret test** — would the operator regret what this agent can do on its own when
  they see it later? If yes, narrow the scope or drop the autonomy default.
- **Black Mirror test** — how could this configuration be abused at the extreme?
  Apply it hardest to autonomy level 4 and to any send/spend/delete/publish scope.
  If a plausible misuse is severe and irreversible, gate it behind approval.
- **In-real-life test** — if this agent were a human colleague, would its tone and
  actions read as kind and respectful, or pushy and careless?

One firm rule pairs with this: **never use persuasive nudges to push a user toward
more permission or higher autonomy.** Activation nudges belong everywhere else in
onboarding (see `onboarding-flow.md`), but the permission and autonomy steps must
present the real cost plainly. A nudge that wins a wider scope today is exactly the
kind that loses the user tomorrow.
