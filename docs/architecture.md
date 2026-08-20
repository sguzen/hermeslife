# HermesLife (OSiS) — Architecture

```
HermesLife/
├── core/
│   ├── setup/           # interview → config + domain folders
│   ├── memory/          # KB creation, retrieval, validation
│   ├── review/          # daily/weekly/monthly review
│   ├── coach-protocol/  # generic intake → profile → specialization
│   └── shared/          # baseline rules every skill references
├── domains/             # optional catalog expert packs
│   ├── writing-coach/
│   ├── chess-coach/
│   └── _template/
├── templates/
│   ├── knowledge-base/  # portable KB skeleton
│   ├── config/          # osls.yaml
│   └── domain-profile.yaml
└── bundle/              # Hermes bundle for one-command install
```

## Responsibilities

- **Hermes runtime:** models, tools, channels, memory infrastructure, cron,
  gateway, and skill loading.
- **OSiS core:** setup, privacy/provenance conventions, file-based memory,
  review, and the generic coach protocol. `core/shared/` holds the rules that
  apply to more than one skill — `coach-baseline.md` (KB paths, coaching loop,
  no-presumption rules, interaction style, reminders, safety, verification
  baseline) and `kb-conventions.md` (provenance, privacy, record hygiene).
  Skills link to them instead of restating them.
- **Catalog domain packs:** optional expert guidance for common domains. They
  read the user's profile and shared KB; they do not replace user state.
- **User state:** `config/osls.yaml` and markdown/YAML files under the user's
  KB. State is declarative data, never generated executable code.

## Progressive specialization

```text
generic intake → declarative domain profile → user-specific plan
                                           ↘ optional catalog expert pack
```

The generic coach starts an unfamiliar domain, asks a few adaptive questions,
and writes `30-domains/<id>/profile.yaml`. It then uses that profile to adapt
plans, measurements, questions, and review language. This happens over a few
useful interactions, not necessarily during one setup form.

A catalog pack can add deeper knowledge later. If no pack exists, the generic
protocol remains the coach. Unknown domains therefore work without predefined
folders or executable skill generation.

## Dynamic domains

`30-domains/<id>/` is created on demand for every domain the user chooses. The
core does not hardcode running, nutrition, writing, sports, or any other area.
Each profile records only user-provided or source-grounded information;
unknown fields remain unknown.

## How OSiS rides on Hermes

OSiS is a skill bundle + templates, not a separate app. It uses Hermes's native
memory, gateway (Telegram/etc.), cron, model/provider routing, and skill
system. The core bundle is loaded with `/hermeslife`; catalog packs load by
trigger when available.

OSiS is model-agnostic: correctness depends on observable conversation
behavior, validated declarative files, provenance, and privacy rules — not on a
specific model family.

## Architecture invariants

- Core works with zero domains enabled.
- Unknown domains work without a prewritten coach.
- Setup never generates executable skill code during normal specialization.
- Catalog packs are optional and must respect profile, privacy, and uncertainty.
- Significant profile changes remain traceable in dated events.
- Markdown is the detailed source of truth; indexes and app views are
  rebuildable derivatives.
- No user data is sent to third parties without explicit approval.

## Security boundary

Generated content can create profiles, plans, notes, and configuration data.
It must not create or execute code, install dependencies, modify Hermes core,
or broaden tool permissions without explicit user approval.

## Model independence

The same protocol should work with different capable models. Tests should
cover setup, unknown-domain discovery, profile correction, privacy boundaries,
and retrieval rather than comparing model-specific wording.
