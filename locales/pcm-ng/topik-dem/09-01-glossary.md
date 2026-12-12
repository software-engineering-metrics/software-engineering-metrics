# 9.1 Glossary

Definition of term and acronym wey dem use across di book. Each entry name di topik where dem
introduce di term deeply.

**Activity metric.** Count of engineering movement (commit, pull request, lines of code) wey
measure volume, no be value. See topik 3.4.

**Bus factor.** Di number of pipol wey go need dey unavailable before system or piece of
knowledge turn impossible to maintain. Bus factor of one na serious risk. See topik 3.5.

**Change failure rate.** Di percentage of deployment wey cause production failure wey need fix.
One of di four DORA metric. See topik 2.10.

**Control chart.** Chart wey show metric normal range of change over time, wey dem use to
separate real shift from ordinary noise. See topik 1.6.

**Cycle time.** Di internal breakdown of lead time into stage: coding, review, testing, and
deployment. See topik 2.6.

**CVSS (Common Vulnerability Scoring System).** Standardized scale to score how serious security
vulnerability be. See topik 6.4.

**Cyclomatic complexity.** Count of di independent path through one piece of code control flow,
wey Thomas J. McCabe introduce for 1976. See topik 4.1.

**DevEx (developer experience).** Di wider, related framing to SPACE, wey dem organize around
feedback loop, cognitive load, and flow state. See topik 3.7.

**Deployment frequency.** How often team successfully release go production. One of di four DORA
metric. See topik 2.10.

**DORA metrics.** Four metric from di DevOps Research and Assessment programme: deployment
frequency, lead time for changes, change failure rate, and failed deployment recovery time. See
topik 2.10.

**Error budget.** Di allowed shortfall between service level objective and 100% reliability, wey
dem treat as spendable resource. See topik 6.1.

**Escaped defect.** Defect wey reach production and affect real user, different from one wey dem
catch for review or testing. See topik 5.1.

**FinOps.** Di discipline to bring money accountability to variable cloud infrastructure spend.
See topik 5.4.

**Flow distribution.** Di proportion of completed flow item wey belong to each flow item type for
given period. See topik 2.3.

**Flow efficiency.** Di ratio of active work time to total time wey pass for one piece of work
wey dey move through delivery pipeline. See topik 2.5.

**Flow Framework.** Management model, wey Mik Kersten create, wey treat software delivery as value
stream and measure am wit four flow item type and five flow metric. See topik 2.1.

**Flow item.** Di Flow Framework unit of work: feature, defect, risk, or debt item, classified for
intake. See topik 2.2.

**Flow load.** Di total number of flow item wey currently dey active or dey wait for one value
stream, di Flow Framework name for work in process. See topik 2.4.

**Flow time.** Di total time wey pass from wen flow item enter di value stream to im delivery,
wey span di whole value stream instead of only engineering. See topik 2.4.

**Flow velocity.** Di number of flow item wey complete over given period, di Flow Framework measure
of throughput. See topik 2.3.

**Goodhart's law.** Di prinsipol say wen measure turn target, e stop to be good measure. Di
central, governing idea of dis book. See topik 1.2.

**Guardrail metric.** Paired counter-metric wey no suppose degrade while incentivized metric dey
improve, wey dem design to catch gaming. See topik 1.2.

**Hotspot.** File or module wey both dey change often (high churn) and very complex, identified
through hotspot analysis. See topik 4.3.

**Lead time for changes.** Di time from code change first commit to im successful deployment for
production. One of di four DORA metric. See topik 2.10.

**Little's law.** Di proof say di average number of item for stable queue equal di average arrival
rate multiplied by di average time wey item spend inside di system. Apply to delivery, work in
process equal arrival rate times cycle time. See topik 2.7.

**Metric tree.** Structure wey connect top-level outcome metric down through im driver to di
operations metric wey individual team own. See topik 1.3.

**MTTA (mean time to acknowledge).** Di time from incident notification to person take ownership
to respond. See topik 6.2.

**MTTD (mean time to detect).** Di time from incident real start to person notice say e happen.
See topik 6.2.

**MTTR (mean time to recovery / mean time to resolve).** Di time to fully restore service after
failure. Dem use am for both deployment-caused failure (topik 2.10) and general incident
(topik 6.2).

**Mutation testing.** Technique wey deliberately put small, artificial fault inside code to check
whether test suite really catch dem, as complement to coverage. See topik 4.2.

**North-star metric.** Di single measure wey best capture di core value wey organization deliver,
wey siddon for di top of metric tree. See topik 1.3.

**Outcome telemetry.** Continuous, instrumented measurement of real outcome instead of activity or
output. See topik 7.4.

**Percent complete and accurate (%C/A).** Di percentage of unit wey downstream team fit process
without need rework, from classical Lean value stream mapping. See topik 2.8.

**Process time (PT).** Di real hands-on time wey dem spend to work on one single unit, different
from time wey dem spend dey wait, from classical Lean value stream mapping. See topik 2.8.

**Queueing theory.** Di mathematical study of waiting line, wey dem apply to delivery pipeline to
explain how work in process, arrival rate, and utilization drive wait time. See topik 2.7.

**ROI (return on investment).** Di money return of one initiative compare to im cost, wey dem
build here from documented cost and outcome evidence instead of assumption. See topik 5.5.

**Rolled throughput yield.** Di percent complete and accurate figure of every stage for value
stream multiplied together, wey show how rework dey compound across multi-stage pipeline. See
topik 2.8.

**SLI (service level indicator).** Direct measured signal of service health, like latency or error
rate. See topik 6.1.

**SLO (service level objective).** Di target range for service level indicator. See topik 6.1.

**SPACE framework.** Five-dimension framework for developer productivity: Satisfaction and
well-being, Performance, Activity, Communication and collaboration, and Efficiency and flow. See
topik 3.1.

**SRE (site reliability engineering).** Di discipline, wey Google pioneer, to apply software
engineering approach to operations and reliability. See topik 6.1.

**Takt time.** Di maximum acceptable time to complete one unit of work to match customer demand
clean, from classical Lean value stream mapping. See topik 2.8.

**Technical debt.** Di piled-up cost of past shortcut for codebase, metaphor for manageable
trade-off, no be shameful secret. See topik 4.5.

**TCO (total cost of ownership).** Di full cost of one initiative or system over im lifetime,
including ongoing maintenance and infrastructure, no be only up-front cost. See topik 5.5.

**Unit economics.** Cost wey dem express per meaningful unit of value wey dem deliver (per
customer, per transaction), instead of as opaque total. See topik 5.4.

**Utilization.** Di proportion of one resource available capacity wey dey busy, calculated as
arrival rate divided by service rate. Wait time dey grow sharply, no be small small, as
utilization approach full capacity. See topik 2.7.

**Value stream.** Di end-to-end sequence of activity wey turn idea into value wey customer
receive, di Flow Framework unit of measurement. See topik 2.1.

**Vanity metric.** Metric wey reliably rise, look impressive, and change no decision. See topik
1.1.

**Work in process (WIP).** Di count of item wey dem dey actively work on at any one time across
team or system. See topik 2.5.
