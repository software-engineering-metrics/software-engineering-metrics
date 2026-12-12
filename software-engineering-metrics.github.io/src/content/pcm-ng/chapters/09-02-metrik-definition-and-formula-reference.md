# 9.2 Metric definitions and formulas reference

Every formula from di book, gathered for one place. Each entry name di topik wit di full
discussion, including im gaming risk and guardrail. Use dis as quick look-up, no be replacement
for di topik imself.

## Flow metrics (Part 2)

| Metric | Formula | Topik |
| --- | --- | --- |
| Flow velocity | Count of flow item wey complete per unit time | 2.3 |
| Flow distribution | (Completed item of one flow item type) / (Total completed item) x 100% | 2.3 |
| Flow time | Time from wen flow item enter value stream to im delivery | 2.4 |
| Flow load | Count of flow item wey currently dey active or dey wait for value stream | 2.4 |
| Little's law | Flow load (work in process) = Arrival rate x Flow time (cycle time) | 2.4, 2.7 |
| Flow efficiency | Active work time / Total time wey pass x 100% | 2.5 |
| Cycle time | Sum of stage duration: coding + pickup + review + test + deploy | 2.6 |
| Utilization | Arrival rate / Service rate | 2.7 |
| Percent complete and accurate (%C/A) | (Unit wey downstream fit use without rework) / (Total unit) x 100% | 2.8 |
| Rolled throughput yield | %C/A of stage 1 x %C/A of stage 2 x ... x %C/A of stage N | 2.8 |
| Takt time | Available working time / Customer demand over dat period | 2.8 |
| Time to first review | Time from wen dem open pull request to first real reviewer response | 2.9 |
| Deployment frequency | Count of successful production deployment per unit time | 2.10 |
| Lead time for changes | Time from first commit to successful production deployment (report median and 90th percentile) | 2.10 |
| Change failure rate | (Deployment wey cause failure) / (Total deployment) x 100% | 2.10 |
| Failed deployment recovery time | Time from failure detection to real service restoration | 2.10 |

## Developer experience (Part 3)

| Metric | Formula | Topik |
| --- | --- | --- |
| Focus time | Count and duration of uninterrupted two-hour-plus block per week, from calendar data | 3.6 |
| Response rate | (Survey response wey dem receive) / (Survey invitation wey dem send) x 100% | 3.7 |

## Code and quality (Part 4)

| Metric | Formula | Topik |
| --- | --- | --- |
| Cyclomatic complexity | Independent path through control flow (edges − nodes + 2, per McCabe) | 4.1 |
| Test coverage | (Line/branch wey test execute) / (Total line/branch) x 100% | 4.2 |
| Mutation kill rate | (Mutant wey test suite kill) / (Total mutant wey dem put in) x 100% | 4.2 |
| Code churn | Line added + modified + deleted per file over time window | 4.3 |
| Hotspot score | Churn x Complexity, ranked per file | 4.3 |
| Debt carrying cost | Estimated ongoing cost of no fix one item (slower related work, higher defect risk) | 4.5 |

## Product and business (Part 5)

| Metric | Formula | Topik |
| --- | --- | --- |
| Escaped defect rate | (Severity-weighted escaped defect) / (Unit of delivery or time) | 5.1 |
| Initial adoption | (User wey try di feature at least once) / (Target audience) x 100% | 5.2 |
| Retained adoption | (User wey still dey use di feature after N week) / (User wey first try am) x 100% | 5.2 |
| Unit cost | Total cost (pipol + infrastructure + tooling) / Meaningful unit (customer, transaction) | 5.4 |
| ROI | (Total benefit − Total cost of ownership) / Total cost of ownership, presented as range | 5.5 |

## Reliability, operations, and security (Part 6)

| Metric | Formula | Topik |
| --- | --- | --- |
| Error budget | (1 − SLO target) x Time window (e.g., 0.1% of 30 days ≈ 43 minutes) | 6.1 |
| Error budget burn rate | Error budget wey dem chop / Error budget wey dem allot, over given window | 6.1 |
| MTTD | Time from incident start to detection | 6.2 |
| MTTA | Time from incident notification to acknowledgement | 6.2 |
| MTTR (incident) | Time from acknowledgement to real service restoration | 6.2 |
| On-call page distribution | Page wey each individual receive, over rolling window (no be team average) | 6.3 |
| Vulnerability time-to-remediate | Time from discovery to real fix, tracked by severity | 6.4 |

## Note on how to use dis formula

- **Always pair speed or output formula wit im guardrail** (topik 1.2): change failure rate wit
  deployment frequency and lead time; escaped defect rate wit delivery speed; error budget burn
  wit deployment activity.
- **Use median and percentile, no be average, for time-based formula** (topik 1.6) unless formula
  clearly ask for mean.
- **Every formula need documented source system and collection method** (topik 1.5) beside im
  mathematical definition; two team wey calculate di same formula from different source no go
  produce comparable number.
- **Severity weighting dem no show clearly for every formula above** but e apply wherever
  "severity-weighted" appear; see di relevant topik for di full classification scheme.
