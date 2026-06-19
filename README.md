# agent-onboarding

> An open-source [Agent Skill](https://docs.claude.com) that makes onboarding a newly deployed AI agent fast and safe — guided setup, config scaffolding, and a self-contained interactive onboarding wizard.

**[한국어](#한국어) · [English](#english)**

License: MIT · stdlib-only Python · no dependencies

---

## 한국어

새로 배포한 AI 에이전트의 온보딩을 빠르고 안전하게 만들어 주는 오픈소스 **Agent Skill**입니다. 에이전트 런타임(Claude Code, OpenClaw, Hermes 등)에 설치하면, 새 에이전트를 셋업할 때 페르소나·기억·스킬·도구 권한·자율성·첫 작업을 단계별로 잡아 주고, 설정 파일과 인터랙티브 온보딩 위저드를 자동 생성합니다.

핵심 전제: **에이전트는 튜토리얼을 끝냈을 때가 아니라, 첫 자율 결과물을 성공시켰을 때 "활성화"된다.** 그래서 맥락을 앞단에 채우고, 자율성은 보수적으로 시작하며, 비가역 작업 전에는 항상 의도를 먼저 보여줍니다.

### 무엇을 하나

- **가이드형 CAMP 인터뷰** — Character(영혼)·Action(스킬)·Memory(기억)·Protocol(도구)를 한 번에 하나씩 결정.
- **설정 파일 스캐폴딩** — `SOUL.md`, `MEMORY.md`, 스킬 스텁, 정규화된 `agent.config.json` 생성.
- **인터랙티브 온보딩 위저드** — config 주입형 단일 HTML(이름 짓기 → 페르소나 → 지식 연결 → 스킬/도구 → 자율성 다이얼 → 첫 작업). 선택에 따라 캐릭터 아바타가 실시간으로 변합니다.
- **온보딩 패턴 레퍼런스** — 자율성 다이얼, 의도 미리보기, 안전망, Peak-End·BMAP·B.I.A.S 등.

### 설치

`agent-onboarding/` 폴더를 런타임의 skills 디렉터리에 복사하거나, 패키징된 `.skill` 아카이브를 배포하세요. "새 에이전트를 셋업·설정·고용한다"는 맥락이면 스킬이 자동으로 트리거됩니다.

```bash
# OpenClaw 예시
cd ~/.openclaw/skills/ && git clone https://github.com/curiouspaul/agent-onboarding.git

# Claude Code 예시 (프로젝트별)
mkdir -p your-project/.claude/skills && cp -r agent-onboarding your-project/.claude/skills/
```

### 빠른 시작 (스캐폴딩)

```bash
# 1. 예시 config 복사·수정
cp assets/examples/lmf.config.json my-agent.json

# 2. 설정 파일 + 위저드 생성
python scripts/scaffold_agent.py --config my-agent.json --out ./my-agent/

# 위저드만:
python scripts/scaffold_agent.py --config my-agent.json --wizard-only --out ./

# 번들 예시 빌드·검증:
python scripts/scaffold_agent.py --selftest
```

의존성 없는 stdlib 전용입니다. config는 빌드 전 검증되어, `id` 누락 등이 있으면 친절한 메시지로 종료합니다.

### 워크드 예시

`assets/examples/`에 바로 스캐폴딩 가능한 실제 에이전트 config 4종이 있습니다(MFL ARMY 기반, 한국어 카피·페르소나 포함).

- `lmf.config.json` — 그로스 마케팅 / 광고 자동화
- `geo.config.json` — 생성형 엔진 최적화(AI 검색)
- `cro.config.json` — 전환율 최적화 / A·B 테스트
- `voice.config.json` — AI 아웃바운드 콜 (`customSteps`로 산업/톤 이중 축 예시)

### 제품에 위저드 임베드하기

위저드는 전역 `ONBOARDING_CONFIG`를 읽습니다(원본 템플릿은 `DEFAULT_CONFIG`로 기본 동작, 스캐폴드 시 치환). 완료 시 다음 세 훅 중 가능한 것을 순서대로 호출합니다.

1. `ONBOARDING_CONFIG.onComplete.endpoint` — 결과 JSON을 백엔드로 POST
2. `window.onAgentHired(result, config)` — 인라인 임베드 콜백
3. `sendPrompt(msg)` — 채팅 호스트 (없으면 `alert`)

다국어는 config의 `copy` 블록으로, 추가 선택 단계는 `customSteps`로 지원합니다. 자세한 내용은 `references/embedding.md` 참고.

### 폴더 구조

```
agent-onboarding/
├── SKILL.md                       # 오케스트레이터 + 트리거
├── references/
│   ├── camp-framework.md          # 4대 설정 레이어
│   ├── autonomy-and-safety.md     # 자율성 다이얼 + 안전망 + 윤리 점검
│   ├── onboarding-flow.md         # 첫 세션 플로우 · Peak-End · activation/BMAP
│   ├── embedding.md               # 위저드 임베드 (훅·customSteps·i18n)
│   └── wizard-ux-checklist.md     # B.I.A.S 점검표
├── assets/
│   ├── SOUL/MEMORY/skill 템플릿
│   ├── agent.config.example.json
│   ├── onboarding-wizard.template.html
│   └── examples/                  # lmf · geo · cro · voice
├── scripts/scaffold_agent.py
├── LICENSE
└── README.md
```

### 함께 쓰면 좋은 스킬

온보딩은 activation 문제라, 위저드 화면·카피 설계에 [`product-psychology-for-vibe-coding`](https://github.com/CuriousPaul/product-psychology-for-vibe-coding)(6P·BMAP·B.I.A.S·Peak-End·윤리 테스트)이 그대로 적용됩니다. 이 스킬은 그 핵심 아이디어를 레퍼런스에 녹였습니다 — 정직한 activation 넛지는 적극 쓰되, 권한·자율성 단계만은 절제하세요.

### 라이선스

MIT. [LICENSE](./LICENSE) 참고.

---

## English

An open-source **Agent Skill** that makes onboarding a newly deployed AI agent fast and safe. Install it into an agent runtime (Claude Code, OpenClaw, Hermes, or any custom agent) and, when you set up a new agent, it guides you through persona, memory, skills, tool permissions, autonomy level, and a guided first task — then scaffolds the config files and an optional interactive onboarding wizard.

The thesis: **an agent is "activated" when it produces its first successful autonomous result**, not when someone finishes a tutorial. So it front-loads context, starts at a conservative autonomy default, and always shows intent before doing anything irreversible.

### What it does

- **Guided CAMP interview** — Character, Action, Memory, Protocol, one decision at a time.
- **Config scaffolding** — generates `SOUL.md`, `MEMORY.md`, skill stubs, and a normalized `agent.config.json`.
- **Interactive onboarding wizard** — a single config-driven HTML (name it, pick a persona, connect knowledge, choose skills/tools, set the autonomy dial, pick a first task). The avatar reacts to choices.
- **Onboarding pattern reference** — the autonomy dial, intent preview, safety net, and Peak-End / BMAP / B.I.A.S patterns.

### Install

Copy the `agent-onboarding/` folder into your runtime's skills directory, or distribute the packaged `.skill` archive. The skill triggers automatically when you describe setting up, configuring, or "hiring" a new agent.

```bash
# OpenClaw
cd ~/.openclaw/skills/ && git clone https://github.com/curiouspaul/agent-onboarding.git

# Claude Code (per project)
mkdir -p your-project/.claude/skills && cp -r agent-onboarding your-project/.claude/skills/
```

### Quick start (scaffolding)

```bash
cp assets/examples/lmf.config.json my-agent.json
python scripts/scaffold_agent.py --config my-agent.json --out ./my-agent/
python scripts/scaffold_agent.py --config my-agent.json --wizard-only --out ./
python scripts/scaffold_agent.py --selftest
```

Stdlib-only — no dependencies. The config is validated before anything is written, exiting with a clear message if an item is missing an `id`.

### Worked examples

`assets/examples/` ships four ready-to-scaffold configs, each with a domain-tailored persona, skills, tools, autonomy ladder, and first tasks:

- `lmf.config.json` — growth-marketing / ad automation
- `geo.config.json` — generative-engine-optimization (AI search)
- `cro.config.json` — conversion-rate-optimization / A-B testing
- `voice.config.json` — AI outbound calling (shows `customSteps` for a two-axis industry + tone choice)

### Embedding the wizard

The wizard reads a global `ONBOARDING_CONFIG` (the raw template defaults to `DEFAULT_CONFIG`; the script swaps it in). On completion it hands off through the first available of three hooks:

1. `ONBOARDING_CONFIG.onComplete.endpoint` — POSTs the result JSON to your backend
2. `window.onAgentHired(result, config)` — an inline embed callback
3. `sendPrompt(msg)` — a chat host (falls back to `alert`)

Localize the chrome with a `copy` block; add extra single/multi steps with `customSteps`. See `references/embedding.md`.

### Layout

```
agent-onboarding/
├── SKILL.md                       # orchestrator + when-to-use
├── references/                    # camp / autonomy-safety / onboarding-flow / embedding / wizard-ux-checklist
├── assets/                        # templates + examples (lmf, geo, cro, voice)
├── scripts/scaffold_agent.py
├── LICENSE
└── README.md
```

### Composes with

Onboarding is an activation problem, so the wizard's screens and copy benefit from product-psychology design. This skill folds the core ideas of [`product-psychology-for-vibe-coding`](https://github.com/CuriousPaul/product-psychology-for-vibe-coding) (6P, BMAP, B.I.A.S, Peak-End, ethics tests) into its references — use honest activation nudges freely, but keep the permission and autonomy steps sober.

### License

MIT. See [LICENSE](./LICENSE).

---

<sub>Built by Paul Jung · MarketFitLab ([mfitlab.com](https://www.mfitlab.com)) · part of the MFL ARMY agent work.</sub>
