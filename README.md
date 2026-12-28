# Strategic Consultant

Strategy consulting with an Enterprise Architect's reality check: hypothesis first, evidence labelled, decisions at the end.

Built for [MODA](#about) readers: IT leaders, CTOs and Enterprise Architects.

> **Status:** design phase. The skills below are specified but not yet implemented.
> Not affiliated with or endorsed by McKinsey, BCG or any consulting firm.

## Principles

1. **No brief, no analysis.** Context is collected once and reused.
2. **Every claim is labelled:** `[FACT: source, date]`, `[ESTIMATE: method]` or `[ASSUMPTION]`.
3. **No invented benchmarks.** Missing data is reported as missing.
4. **Code does the math.** Financial figures come from scripts or spreadsheet formulas.
5. **Every output ends with a decision:** what to do, what would change our mind.
6. **Can we actually build and adopt it?** Every recommendation is checked for feasibility, architecture impact, regulation and change resistance.

## Who it is for: three contexts

`engagement-brief` asks for the context once. Every other skill adapts to it.

| Skill | SaaS | Digital product | Internal enterprise initiative |
|---|---|---|---|
| `market-sizing` | TAM / SAM / SOM | reachable audience | users, volumes, cost base |
| `competitor-landscape` | competitors | substitutes, creators | build, buy, do nothing |
| `value-proposition` | buyer and user | buyer | sponsor and user |
| `pricing-strategy` | subscription tiers | one-off and bundles | chargeback or cost per user |
| `break-even-model` | MRR, churn, runway | units and margin | TCO, payback, NPV |
| `kpi-dashboard` | ARR, NRR, LTV/CAC | conversion, refunds | adoption, time saved, run cost |

## Skills

| Skill | Question it answers | Reads | Writes (in `strategy/`) |
|---|---|---|---|
| `engagement-brief` | What are we deciding, and what must be true? | your answers, your files | `brief.md` |
| `market-sizing` | Is the prize big enough? (TAM/SAM/SOM) | brief | `market.md` |
| `competitor-landscape` | Who do we fight, and where can we win? | brief, market | `competitors.md` |
| `swot-priorities` | What do we do in the next 30/90 days? | brief, competitors | `swot.md` |
| `value-proposition` | Why should the customer choose us? | brief, competitors | `value.md` |
| `pricing-strategy` | How much, and how do we package it? | market, competitors, value | `pricing.md` |
| `break-even-model` | When does it pay back, and when do we stop? | pricing, market | `model.xlsx`, `model.md` |
| `kpi-dashboard` | How do we know it is working? | brief, model | `kpi.md` |

Outputs are Markdown and Excel only. Slide decks are out of scope: feed the Markdown to a dedicated deck skill.

## Workflow

```mermaid
flowchart LR
  B[engagement-brief] --> M[market-sizing]
  M --> C[competitor-landscape]
  C --> S[swot-priorities]
  C --> V[value-proposition]
  V --> P[pricing-strategy]
  P --> F[break-even-model]
  F --> K[kpi-dashboard]
```

Each skill also works on its own: if an input is missing, it asks for the minimum it needs and marks the rest as assumptions.

## Domain model

- **Engagement:** one business question, one `strategy/` folder.
- **Claim:** a statement with a label (fact, estimate, assumption).
- **Option:** a possible course of action, with trade-offs.
- **Decision:** the chosen option, owner, success metric and kill criterion.

## Repository structure

```text
strategic-consultant/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── skills/
│   ├── engagement-brief/SKILL.md
│   ├── market-sizing/SKILL.md
│   ├── competitor-landscape/SKILL.md
│   ├── swot-priorities/SKILL.md
│   ├── value-proposition/SKILL.md
│   ├── pricing-strategy/SKILL.md
│   ├── break-even-model/
│   │   ├── SKILL.md
│   │   └── scripts/
│   └── kpi-dashboard/SKILL.md
├── shared/
│   ├── evidence-rules.md    # claim labels
│   ├── ea-lens.md           # feasibility and adoption checks
│   └── contexts.md          # SaaS, digital product, internal
├── evals/
├── LICENSE
└── README.md
```

## Installation

Available once the first release is published. In Claude Code:

```text
/plugin marketplace add fgaravaglia/strategic-consultant
/plugin install strategic-consultant@<marketplace-name>
```

`<marketplace-name>` is the `name` set in `marketplace.json`.

## Example

> "Should we launch a paid compliance kit for small businesses?"

`engagement-brief` turns it into a decision and three hypotheses. The other skills test them and end with go, change or stop.

## Roadmap

Each release must work on one real case per context before the next starts.

- [ ] v0.1: `engagement-brief`, `competitor-landscape`, `swot-priorities`
- [ ] v0.2: `market-sizing`, `value-proposition`, `pricing-strategy`
- [ ] v0.3: `break-even-model`, `kpi-dashboard`
- [ ] Later: `assumption-test` (cheap experiments), `adoption-plan` (stakeholders and resistance)

## Limits

This plugin structures your thinking. It does not replace customer interviews, real data, or legal and financial advice. Do not commit confidential data to a public repository.

## About

MODA (Modern Digital Architecture) is Francesco Garavaglia's newsletter and podcast on architecture and IT leadership.

📬 [Subscribe to the newsletter](https://francescogaravaglia.substack.com)

## License

Licensed under the [Apache License 2.0](LICENSE).