# 9.4 Templates

Copy-paste template for document wey dey repeat. Worked, filled-in eksampol of di first two
dey inside [`docs/examples/`](../eksampol-dem/index.md).

## Metrics charter template

```markdown
# Metrics charter: [team or metric set name]

- **Team:** [team wey own am]
- **Owner:** [person name or role]
- **Reviewed:** [schedule, e.g. every quarter]

## Purpose

[One or two sentence: wetin dis charter govern and why.]

## What we track

| Metric | Source of truth | Owner |
| --- | --- | --- |
| [metric] | [system] | [named owner] |

## Non-goals

[Clear statement of wetin dis metric no dey used for, e.g.
individual performance evaluation, cross-team ranking without context.]

## Guardrails

[For each incentivized metric, name im paired guardrail and which gaming
pattern e catch.]

## Review cadence

[Wen and how dis charter dey revisited; wetin trigger metric
retirement.]
```

## Dashboard specification template

```markdown
# Dashboard specification: [dashboard name]

## Audience

[Who dis dashboard dey for, and which decision e inform. Talk
clear if e no be for individual evaluation.]

## Tiles (in display order)

1. **[Metric name]**, [time window], [chart type]. [Any specific
   visualization note: axis rule, annotation.]
2. ...

## Visualization rules

- Axis start at zero unless you talk oda wise, wit di exception
  documented for di tile.
- [Any oda project-specific honesty rule.]

## Refresh cadence

[How often each tile dey update, and from which source.]

## What this dashboard deliberately excludes

[Name anytin wey you leave out on purpose, and why, e.g. individual activity
count.]
```

## Metric review meeting agenda template

```markdown
# Metric review: [date]

## Attendees

[Name and role]

## Metrics reviewed

For each metric:
- Current reading and trend
- Any movement outside normal variation (topik 1.6)
- Paired guardrail status, if e apply
- Decision wey dis reading inform, if any

## New metrics proposed

[Run each one through di new metric review checklist, topik 9.3.]

## Metrics considered for retirement

[Which metric never inform decision for di last two cycle?]

## Action items

| Item | Owner | Due |
| --- | --- | --- |
| | | |
```

## Blameless postmortem template

```markdown
# Postmortem: [incident name], [date]

## Summary

[One paragraph: wetin happen, user impact, how long.]

## Timeline

- Detection: [time, how dem detect am]
- Acknowledgement: [time, who respond]
- Resolution: [time, wetin fix am]

## Severity

[Classification against documented criteria, topik 6.2.]

## Root cause

[Wetin allow dis to happen, framed as system kweshon, no be
individual one.]

## What went well

[Specific tin wey work for di response.]

## Action items

| Item | Owner | Due |
| --- | --- | --- |
| | | |

## Follow-up

[Confirmation say action item dem track to completion, per di
next review cycle.]
```

## ROI case template

```markdown
# ROI case: [initiative name]

## Cost (total cost of ownership, topic 5.5)

- Upfront: [development cost]
- Ongoing: [maintenance, infrastructure, support, per year]
- Opportunity cost: [wetin else dis capacity for fit do]

## Benefit (documented evidence, topics 5.1-5.3)

- [Benefit 1], wey [data source] prove
- [Benefit 2], wey [data source] prove

## Range and assumptions

- Conservative case: [figure]
- Optimistic case: [figure]
- Main assumption wey drive di range: [name am]

## Confounds considered and ruled out

[Wetin else fit explain di projected benefit, and why you rule am
out or account for am.]

## Post-completion check (fill in after the initiative completes)

- Actual outcome: [figure]
- Compared to projected range: [above / within / below]
- Wetin dis one teach us for di next estimate: [note]
```
