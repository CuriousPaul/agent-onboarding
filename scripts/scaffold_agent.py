#!/usr/bin/env python3
"""Scaffold agent onboarding artifacts from a config file.

Reads an agent config (JSON) and writes:
  - SOUL.md            (Character layer)
  - MEMORY.md          (Memory layer)
  - skills/<id>.md     (one stub per skill)
  - agent.config.json  (normalized machine config)
  - onboarding-wizard.html  (config-driven interactive wizard)

Stdlib only. See assets/agent.config.example.json for the config shape.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.normpath(os.path.join(HERE, "..", "assets"))

ICONS = {
    "meta": "ti-brand-meta", "google": "ti-brand-google", "tiktok": "ti-brand-tiktok",
    "figma": "ti-brand-figma", "slack": "ti-brand-slack", "teams": "ti-brand-teams",
    "github": "ti-brand-github", "notion": "ti-brand-notion", "site": "ti-world",
    "review": "ti-star", "comp": "ti-target", "design": "ti-palette", "guide": "ti-book-2",
    "research": "ti-search", "persona": "ti-users", "vp": "ti-bulb", "creative": "ti-photo",
    "video": "ti-video", "multi": "ti-language", "analyze": "ti-chart-line",
}

DEFAULT_VOICES = [
    {"id": "trust", "title": "Trustworthy & precise", "desc": "Accurate, calm tone",
     "icon": "ti-shield-check", "color": "#3B5BDB", "mood": "calm",
     "archetype": "Strategist", "quote": "I prove it with data, not gut feel."},
    {"id": "trendy", "title": "Friendly & on-trend", "desc": "Casual, energetic tone",
     "icon": "ti-mood-smile", "color": "#E26FA6", "mood": "happy",
     "archetype": "Creator", "quote": "I know what's resonating right now."},
    {"id": "warm", "title": "Warm & thoughtful", "desc": "Gentle, considered tone",
     "icon": "ti-sparkles", "color": "#8B6FE2", "mood": "gentle",
     "archetype": "Storyteller", "quote": "I find the line that moves people."},
    {"id": "bold", "title": "Bold & direct", "desc": "Sharp, no fluff",
     "icon": "ti-bolt", "color": "#E08A2B", "mood": "bold",
     "archetype": "Closer", "quote": "Straight to results, no noise."},
]


def read_template(name):
    with open(os.path.join(ASSETS, name), "r", encoding="utf-8") as f:
        return f.read()


def fill(text, mapping):
    for k, v in mapping.items():
        text = text.replace("{{%s}}" % k, v)
    return text


def icon_for(item):
    return item.get("icon") or ICONS.get(item.get("id", ""), "ti-point")


def build_soul(cfg):
    agent = cfg.get("agent", {})
    char = cfg.get("character", {})
    examples = char.get("voiceExamples") or [{"user": "(example user message)",
                                              "agent": "(example agent reply)"}]
    ex = examples[0]
    boundaries = char.get("boundaries") or ["Never take irreversible actions without approval"]
    blist = "\n".join("- " + b for b in boundaries)
    return fill(read_template("SOUL.template.md"), {
        "AGENT_NAME": agent.get("name", "Agent"),
        "ROLE_DESCRIPTION": agent.get("roleDescription", agent.get("role", "(role)")),
        "DOMAIN": agent.get("domain", "(domain)"),
        "TONE_DESCRIPTION": char.get("toneDescription", "(tone)"),
        "EXAMPLE_USER_1": ex.get("user", ""),
        "EXAMPLE_AGENT_1": ex.get("agent", ""),
        "BOUNDARIES_LIST": blist,
    })


def build_memory(cfg):
    agent = cfg.get("agent", {})
    sources = (cfg.get("memory", {}) or {}).get("sources", [])
    slist = "\n".join("- " + s.get("label", s.get("id", "")) for s in sources) or "- (none yet)"
    return fill(read_template("MEMORY.template.md"), {
        "AGENT_NAME": agent.get("name", "Agent"),
        "MEMORY_SOURCES_LIST": slist,
    })


def build_skill_files(cfg):
    tmpl = read_template("skill-file.template.md")
    out = {}
    for sk in cfg.get("skills", []):
        out[sk["id"]] = fill(tmpl, {"SKILL_ID": sk["id"], "SKILL_TITLE": sk.get("title", sk["id"])})
    return out


def _opt(item, title_key):
    d = {"id": item["id"], "title": item.get(title_key, item["id"]), "icon": icon_for(item)}
    if item.get("desc"):
        d["desc"] = item["desc"]
    if item.get("core"):
        d["core"] = True
    return d


def build_wizard_config(cfg):
    agent = cfg.get("agent", {})
    sources = (cfg.get("memory", {}) or {}).get("sources", [])
    memory = [_opt(s, "label") for s in sources]
    skills = [_opt(s, "title") for s in cfg.get("skills", [])]
    tools = [_opt(t, "label") for t in cfg.get("tools", [])]
    tasks = [_opt(t, "title") for t in cfg.get("guidedFirstTasks", [])]
    name = agent.get("name", "Agent")
    wiz = {
        "agent": {
            "name": name,
            "accent": agent.get("accent", "#7A5CE0"),
            "appTitle": agent.get("appTitle", "Onboard %s" % name),
            "brandLabel": agent.get("brandLabel", "your brand"),
        },
        "intro": {
            "title": "Wake up %s" % name,
            "body": agent.get("roleDescription", "Give your agent a name, a personality, and the context it needs."),
            "stats": [["%d steps" % (3 + (1 if memory else 0)), "to set up"],
                      ["1st person", "conversational"], ["∞", "reconfigurable"]],
        },
        "voices": cfg.get("voiceOptions", DEFAULT_VOICES),
        "memory": memory,
        "skills": skills,
        "tools": tools,
        "autonomy": cfg.get("autonomy", {"default": 2, "nudgeThreshold": 0.85, "levels": [
            {"title": "Observe & suggest", "desc": "Insight only, no action."},
            {"title": "Propose with approval", "desc": "Shows a plan; acts after approval.", "recommended": True},
            {"title": "Act with notification", "desc": "Acts within scope, reports after."},
            {"title": "Act autonomously", "desc": "Runs low-risk tasks on its own."},
        ]}),
        "tasks": tasks,
    }
    if cfg.get("intro"):
        wiz["intro"] = cfg["intro"]
    if cfg.get("copy"):
        wiz["copy"] = cfg["copy"]
    if cfg.get("customSteps"):
        wiz["customSteps"] = cfg["customSteps"]
    if cfg.get("onComplete"):
        wiz["onComplete"] = cfg["onComplete"]
    return wiz


def build_wizard_html(cfg):
    tmpl = read_template("onboarding-wizard.template.html")
    wiz = build_wizard_config(cfg)
    payload = json.dumps(wiz, ensure_ascii=False, indent=2)
    # The raw template ships with `var ONBOARDING_CONFIG = DEFAULT_CONFIG;` so it
    # previews on its own; here we swap in the real config.
    marker = "var ONBOARDING_CONFIG = DEFAULT_CONFIG;"
    if marker not in tmpl:
        raise SystemExit("Template marker not found: " + marker)
    return tmpl.replace(marker, "var ONBOARDING_CONFIG = " + payload + ";")


def validate_config(cfg):
    """Return a list of human-readable problems. Empty list means OK."""
    problems = []
    groups = [
        ("memory.sources", (cfg.get("memory", {}) or {}).get("sources", [])),
        ("skills", cfg.get("skills", [])),
        ("tools", cfg.get("tools", [])),
        ("guidedFirstTasks", cfg.get("guidedFirstTasks", [])),
    ]
    for cs in (cfg.get("customSteps", []) or []):
        groups.append(("customSteps:%s.items" % cs.get("field", "?"), cs.get("items", [])))
    for name, items in groups:
        if not isinstance(items, list):
            problems.append("%s should be a list" % name)
            continue
        for i, it in enumerate(items):
            if not isinstance(it, dict) or not it.get("id"):
                problems.append('%s[%d] is missing an "id"' % (name, i))
    return problems


def lint_config(cfg):
    """Soft warnings (printed to stderr), never fatal."""
    multi = [("skills", cfg.get("skills", [])), ("tools", cfg.get("tools", [])),
             ("memory.sources", (cfg.get("memory", {}) or {}).get("sources", []))]
    for name, items in multi:
        if len(items) > 6 and not any(i.get("core") for i in items if isinstance(i, dict)):
            sys.stderr.write(
                'note: %s has %d options but none marked "core": true — the wizard '
                'will show all of them, exceeding the ~6 recommended (Hick\'s Law).\n'
                % (name, len(items)))


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("  wrote", os.path.relpath(path))


def run_selftest():
    ex_dir = os.path.join(ASSETS, "examples")
    files = sorted(f for f in os.listdir(ex_dir) if f.endswith(".json"))
    files.append(os.path.join(ASSETS, "agent.config.example.json"))
    ok = True
    for f in files:
        path = f if os.path.isabs(f) else os.path.join(ex_dir, f)
        name = os.path.basename(path)
        cfg = json.load(open(path, encoding="utf-8"))
        probs = validate_config(cfg)
        html = build_wizard_html(cfg)
        marker_gone = "var ONBOARDING_CONFIG = DEFAULT_CONFIG;" not in html
        injected = "var ONBOARDING_CONFIG = {" in html
        has_files = build_soul(cfg) and build_memory(cfg) is not None
        passed = not probs and marker_gone and injected and has_files
        ok = ok and passed
        print("%s %s" % ("PASS" if passed else "FAIL", name)
              + ("" if passed else "  -> " + "; ".join(probs or ["marker/inject check failed"])))
    return ok


def main():
    ap = argparse.ArgumentParser(description="Scaffold agent onboarding artifacts from a config file.")
    ap.add_argument("--config", help="Path to agent config JSON")
    ap.add_argument("--out", default="./agent-out", help="Output directory")
    ap.add_argument("--no-wizard", action="store_true", help="Skip the interactive wizard HTML")
    ap.add_argument("--wizard-only", action="store_true", help="Only emit the wizard HTML")
    ap.add_argument("--selftest", action="store_true", help="Build the bundled examples and verify; write nothing")
    args = ap.parse_args()

    if args.selftest:
        sys.exit(0 if run_selftest() else 1)

    if not args.config:
        sys.exit("Error: --config is required (or use --selftest).")

    try:
        with open(args.config, "r", encoding="utf-8") as f:
            cfg = json.load(f)
    except Exception as e:
        sys.exit("Could not read config: %s" % e)

    problems = validate_config(cfg)
    if problems:
        sys.exit("Invalid config — fix these before scaffolding:\n  - " + "\n  - ".join(problems))
    lint_config(cfg)

    out = args.out
    os.makedirs(out, exist_ok=True)
    print("Scaffolding into", out)

    if args.wizard_only:
        write(os.path.join(out, "onboarding-wizard.html"), build_wizard_html(cfg))
        print("Done.")
        return

    write(os.path.join(out, "SOUL.md"), build_soul(cfg))
    write(os.path.join(out, "MEMORY.md"), build_memory(cfg))
    for sid, content in build_skill_files(cfg).items():
        write(os.path.join(out, "skills", "%s.md" % sid), content)
    write(os.path.join(out, "agent.config.json"), json.dumps(cfg, ensure_ascii=False, indent=2))
    if not args.no_wizard:
        write(os.path.join(out, "onboarding-wizard.html"), build_wizard_html(cfg))

    print("Done. Review SOUL.md and the skill stubs before going live.")


if __name__ == "__main__":
    main()
