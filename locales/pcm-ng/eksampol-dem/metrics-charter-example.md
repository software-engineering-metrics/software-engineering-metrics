# Eksampol: metrics charter for payments platform team

Worked eksampol of metrics charter, di kind of one-page document wey
[topik 1.4, Metrics governance and ownership](../topik-dem/01-04-metrik-governance-and-ownership.md) describe.
Di point na di shape: stated purpose, clear non-goal, named owner,
and review schedule. Charter wey short like dis suppose dey read, no be to file am away.

- **Team:** Payments platform
- **Owner:** Platform engineering manager
- **Reviewed:** Every quarter, for di platform review

## Purpose

Dis charter govern di metric wey di payments platform team dey track about im
own delivery and reliability. E dey so everybody, inside and outside
di team, fit see wetin dem measure, why, and wetin e no be for.

## Wetin we dey track

| Metric | Source of truth | Owner |
| --- | --- | --- |
| Deployment frequency | CI/CD pipeline | Platform lead |
| Lead time for changes | Git plus deployment pipeline | Platform lead |
| Change failure rate | Incident tracker, tagged by deploy | On-call lead |
| Failed deployment recovery time | Incident tracker | On-call lead |
| P99 API latency (SLI) | Observability platform | SRE lead |
| Error budget burn | Observability platform | SRE lead |

## Non-goals

Dem never use dis metric, one by one or together, to rank
engineer, evaluate performance review, or compare dis team against anoda
team roadmap without also compare scope, staffing, and system maturity.
Any use outside di purpose wey dey above need sign-off from di
engineering director and di team imself.

## Guardrails

Every metric above wey carry incentive get paired guardrail. Lead
time for changes dem watch beside change failure rate, so team no fit
improve im speed number by ship riskier change. Deployment frequency dem
watch beside error budget burn, for di same reason.

## Review schedule

Di team dey review dis charter every quarter. Metric wey never change any
decision for two quarter in a row na candidate to retire.
