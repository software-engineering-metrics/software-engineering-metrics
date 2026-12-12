# Eksampol: dashboard specification for delivery-metrics dashboard

Worked dashboard specification, wey follow
[topik 8.1, Designing an engineering metrics dashboard](../topik-dem/08-01-designing-engineering-metrik-dashboard.md).
Di point na di shape: named audience, small number of tile, honest
visualization standard, and stated refresh schedule.

## Audience

Engineering leadership and di platform team, wey dem review for di every-two-week
delivery review. No be for individual performance evaluation.

## Tile dem (for display order)

1. **Deployment frequency**, last 4 weeks, by team. Line chart, weekly
   bucket, axis start at zero.
2. **Lead time for changes**, median and 90th percentile, last 4 weeks.
   Bar chart wit both series wey show, no be only di median.
3. **Change failure rate**, last 4 weeks, wit di team agreed
   definition of "failure" linked from di tile.
4. **Failed deployment recovery time**, median, last 4 weeks.
5. **Error budget wey remain**, current quarter, per service, as percentage.

## Visualization rule

- Every trend chart show at least eight data point, never one single
  snapshot.
- Axis start at zero unless stated exception dey documented for di tile.
- Deploy, incident, and holiday dem annotate for di timeline so reader
  fit separate real shift from noise.
- No dual axis, no 3-D effect, no cherry-picked date range.

## Refresh schedule

Tile wey come from pipeline (deployment frequency, lead time) dey refresh every hour.
Tile wey come from incident (change failure rate, recovery time) dey refresh wen
postmortem close. Di dashboard show im own last-refreshed time.

## Wetin dis dashboard leave out on purpose

Individual commit count, individual pull request count, and lines of code.
Dis na activity metric wit well-documented history of being gamed and
of measure effort instead of outcome (topik 3.4).
