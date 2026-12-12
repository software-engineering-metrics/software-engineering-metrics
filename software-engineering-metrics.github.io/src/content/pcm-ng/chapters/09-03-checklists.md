# 9.3 Checklists

Ready-to-use quick-reference checklist. Copy one into your own process and adapt am; di point na
coverage, no be exact wording.

## Checklist for new metric review (before you add any metric to dashboard)

- [ ] Di metric get named decision wey e inform (topik 1.1)
- [ ] Di metric dem classify as diagnostic or evaluative, in writing (topik 1.1)
- [ ] If e dey incentivized, guardrail metric dem define at di same time (topik 1.2)
- [ ] Di gaming vector dem don name: how rational team go make dis number look good without
      improve di real outcome (topik 1.2)
- [ ] Di metric dem classify as input, output, or outcome (topik 1.3)
- [ ] Di metric get named owner and documented source system and collection method (topik 1.4,
      1.5)
- [ ] Di metric go use median or percentile, no be average, if di underlying data skew (topik 1.6)
- [ ] Di metric dem never use for individual evaluation, or dat use dem disclose separately and
      clearly (topik 1.1)

## Checklist for dashboard launch

- [ ] Di dashboard get one named, specific audience and decision (topik 8.1)
- [ ] Every incentivized metric appear for di same view as im guardrail (topik 1.2, 8.1)
- [ ] Axis start at zero unless stated, visible exception dey documented (topik 1.6)
- [ ] Trend over time dem show, no be single snapshot (topik 1.6)
- [ ] Di dashboard get named owner and review schedule (topik 1.4)
- [ ] Visible statement talk wetin di dashboard no be for, if e apply (topik 1.1)
- [ ] Data source get basic health check so broken pipeline no go silently show as current
      (topik 1.5)

## Checklist for metrics programme rollout

- [ ] Purpose and clear non-goals dem communicate before launch, no be reactively (topik 8.3)
- [ ] Di pipol wey dem dey measure involve for metric selection (topik 8.3)
- [ ] Di programme start for diagnosis-only mode, wit committed minimum proving period
      (topik 8.3)
- [ ] Quick, visible response protocol dey for any future misuse incident (topik 8.3)
- [ ] Pilot team dem select wey truly volunteer, no be one wey dem force (topik 8.5)
- [ ] Foundashon governance (charter, ownership, diagnostic policy) dey in place before
      instrumentation start (topik 1.4, 8.5)

## Checklist for incident and postmortem

- [ ] Di postmortem investigate di system, no be di individual (topik 6.2)
- [ ] Severity dem classify against documented, standardized criteria (topik 6.2)
- [ ] Detection, acknowledgement, and resolution time dem record separately (topik 6.2)
- [ ] Action item specific, assigned, and tracked to completion (topik 6.2)
- [ ] Di postmortem dem share without fear of individual consequence (topik 6.2, 8.3)

## Checklist for AI-era metric audit

- [ ] Each dashboard metric dem don test against: "team wey dey use heavy AI assistance but dey
      produce no more real value go show better reading here" (topik 7.1)
- [ ] Change failure rate and defect rate dem review beside any rise for AI-assisted deployment
      frequency or commit volume (topik 7.1)
- [ ] Review capacity and depth dem monitor as AI-generated code volume change (topik 7.1)
- [ ] Escaped defect dem tag by AI-assistance level to test, no be to assume, whether di
      historical defect-rate relationship still hold (topik 7.1, 7.3)
- [ ] Detection method wey resist "look correct" defect (mutation testing, property-based testing)
      dey in place for AI-heavy code path (topik 7.3)
- [ ] Di metrics charter dem don clearly revisit and update for dis shift, no leave am to drift
      unexamined (topik 1.4, 7.1)

## Checklist for metrics programme audit (yearly)

- [ ] Every metric still get named owner (topik 1.4)
- [ ] At least one metric dem don retire for di last cycle if e stop to earn im keep (topik 1.1)
- [ ] Di five-dimension maturity assessment dem don do honest, score by minimum, no be average
      (topik 8.4)
- [ ] No metric don drift from diagnostic to evaluative use without clear, disclosed decision
      (topik 1.1)
- [ ] Definition dem don spot-check against real instrumentation for drift (topik 1.2, 2.4, 5.1,
      6.2, 6.4)
- [ ] Di outcome-to-output ratio for main dashboard dem don calculate and review (topik 7.4)
