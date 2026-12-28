---
name: engagement-brief
description: >-
  Frames a strategic question before any analysis: the decision to take, testable
  hypotheses, constraints and available evidence, saved to strategy/brief.md.
  Use it whenever the user wants to launch, assess, price, position or justify a
  SaaS, digital product or internal enterprise initiative, asks "should we...",
  wants a SWOT, market, competitor, pricing or business case and no brief exists,
  even if they never say "brief".

---

# Engagement Brief

Turn a vague ambition into a decision that evidence can change. The other skills
read the brief, so a weak brief weakens all of them.

## Metadata

- **Version**: 1.0.0
- **Category**: Strategy

## Workflow

1. **Read before asking.** Check `strategy/brief.md`, attached files and the conversation. If a brief exists, update it; do not start over.
2. **Pick the context:** SaaS, digital product or internal initiative. Read `references/contexts.md`. If unclear, ask.
3. **Ask only what is missing**, at most 5 questions in one round. Ask only questions whose answer would change the brief. If the user cannot answer, record an `[ASSUMPTION]` and move on.
4. **Challenge the framing** once, before writing:
   - Is this a solution disguised as a problem?
   - What happens if nothing is done?
   - Which option is the user ignoring?
   - What answer is the user hoping for? (confirmation bias)
5. **Draft the brief** from `assets/brief-template.md`. Label claims as in  `references/evidence-rules.md`.
6. **Run the architect check** in `references/ea-lens.md`.
7. **Save** to `02_outputs/strategy/brief.md` (if you cannot write files, show it in chat).
8. **Close** with the riskiest assumption, the cheapest way to test it and the next skill to run.

## Rules

- **One decision per brief.** Two decisions mean two briefs, because their evidence and owners differ.
- **Exactly 3 hypotheses**, each with what would disprove it. A hypothesis that nothing can disprove is an opinion.
- **At least 3 options**, including "do nothing". Two options are usually a decision already taken.
- **No invented numbers.** Write `unknown` and say how to find out.
- **One page.** Longer briefs are not read, so they are not challenged.
- **Flag confidential data** before it goes into a file that may be shared.
- Write in the user's language.

## Example of a reframe

Request: "We need an AI chatbot for support."
Decision: "How do we cut first-level ticket handling cost within 12 months?"
The chatbot becomes one option, next to better documentation and doing nothing.
