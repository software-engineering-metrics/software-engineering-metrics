# 1.5 Data source and instrumentation

## Overview and why e matter

Metric trustworthy only like di data wey dey under am, and most metric
programme spend far more effort to design dashboard pass to verify di pipeline
wey dey feed am. Dis one na upside down. Chart wey dem design fine fine but
build on inconsistent, self-reported, or quietly broken instrumentation bad pass
no chart at all, because e look authoritative while e dey wrong. Dis topik na
about di foundation wey no get glamour wey di rest of dis book take as given:
where engineering data really dey come from, when to trust automated
instrumentation pass self-report, and di data-quality failure wey dey quietly
spoil metric before anybody notice.

Software engineering data dey come from small number of source type, each wit
different reliability. Version control and [CI/CD](https://en.wikipedia.org/wiki/CI/CD) pipeline dey generate objective,
timestamped, hard-to-fake record of wetin really happen. Issue tracker and
project management tool dey generate record wey depend on human to update
state correct and on time, wey dem often do inconsistent. Survey dey generate
self-reported data wey dey invaluable for tins wey no system fit observe, like
satisfaction, but e suffer recall bias and social desirability effect.
Observability platform dey generate system-level telemetry wey objective but
only cover wetin dem instrument. To know which category metric data come from
tell you how much to trust am and which failure mode to watch for.

For enterprise and gofament scale, data quality problem dey pile up because
distance between data origin and im final use for dashboard dey grow through
several system, integration, and transformation. Field wey mean one tin for
source system fit mean somtin small different by di time e reach reporting
layer, and nobody downstream notice because di number still look plausible. To
get instrumentation right no dey exciting like to get framework right, but na di
foundation wey everytin else for dis book stand on.

## Main prinsipol dem

- **Prefer instrumentation over self-report anywhere system fit observe di
  event direct.** Deploy timestamp from pipeline trustworthy pass team
  self-reported deploy count.
- **Use self-report only for wetin you no fit observe direct.** Satisfaction,
  friction wey pipol feel, and well-being no get system-of-record substitute;
  ask direct and design di survey well (topik 3.7). Keep self-report specially
  for dat category.
- **Every metric data get source system, collection method, and known failure
  mode.** Document all three, no be only di definition.
- **Data quality dey decay quietly.** Pipeline wey work correct one year ago fit
  quietly break today, and dashboard go keep render wrong number without
  complain.
- **Instrument at di point of truth, no be downstream of translation.** Every
  hop between di event and di dashboard na chance for meaning to drift.

## Wetin we advise

### Map every metric to im real source system before you trust am

For each metric for dashboard, call di specific system wey generate di event
under am: di CI/CD pipeline for deploy event, di version control host for commit
and merge event, di incident tracker for outage record, di survey platform for
self-reported satisfaction. If you no fit call di exact system, you no really
know where di number come from, and you no fit judge im reliability. Dis mapping
na prerequisite for di governance charter for topik 1.4, no be separate
exercise.

### Instrument at di event, no be at di report

Di most reliable data dey capture event automatically at di moment e happen:
pipeline record deploy di instant e finish, version control system record merge
di instant e land. Data wey depend on human to remember to update status field
afterwards, mark ticket "done," log deploy by hand inside spreadsheet, dey lose
accuracy as e far from di real event and as di responsible pesin dey busy.
Anywhere automated event dey, prefer am pass human-reported proxy for di same
fact.

### Keep survey for wetin only pesin fit tell you

Some tins truly no fit observe from system telemetry: whether engineer feel say
dia work get meaning, whether process dey frustrate, whether burnout risk dey
rise. Dis ones require to ask direct, and well-designed survey (topik 3.7 cover
di mechanics) na di right tool. Di mistake na to use self-report for tins wey
system fit observe direct, to ask engineer to estimate dia own deployment
frequency instead of to pull am from pipeline, wey introduce unnecessary noise
and bias into data wey for dey objective.

### Build data-quality check inside di pipeline itself

Treat metric pipeline wit di same strictness like production code: add
automated check wey dey flag wen source stop to send data, wen field
distribution shift unexpectedly, or wen count drop to zero unexpectedly.
Dashboard wey quietly render stale or broken data as if e current bad pass
dashboard wey visibly show "data unavailable," because di first one dey wear
trust invisibly while di second at least dey talk truth about im own limit.

### Document di collection method beside di definition

Metric definition ("lead time for changes") no complete without im collection
method (measured from first commit timestamp for version control to production
deploy timestamp for pipeline, wit hotfix branch excluded). Two team wit di same
definition but different collection method still go produce number wey no fit
compare. Record both inside di metric charter from topik 1.4, and treat change
to any of dem as change wey need di same documented review.

## Trade-off: di good and di bad

| Source type | Good side | Bad side |
| --- | --- | --- |
| Automated pipeline instrumentation (CI/CD, version control) | Objective, timestamped, hard to fake, small ongoing effort | Need upfront engineering investment to build and maintain |
| Issue tracker and project management data | Dey everywhere, team sabi am | Depend on human diligence; often inconsistent across team |
| Survey and self-report | Only source for subjective experience (satisfaction, well-being) | Recall bias, social desirability bias, response tiredness |
| Observability and telemetry platform | Rich, real-time, system-level signal | Cover only wetin dem instrument on purpose; fit expensive for scale |

Di main tension na **objectivity versus coverage**. Automated instrumentation na
di most trustworthy source but e no fit observe subjective experience at all,
while survey fit reach exactly wetin automation no fit but e carry real bias
risk. Solve am by to use automated instrumentation anywhere you fit observe
event direct, and keep self-report specifically and only for wetin really need
to ask pesin, never as lazy replacement for data wey system for fit give.

## Kweshon to discuss wit your team

1. **For our five most important metric, we fit call di exact source system and
   collection method for each, abi we dey assume definition without know where di
   data really come from?** Dis na gap wey common well well: dem adopt metric
   from framework or vendor default dashboard, and nobody for di current team
   really know which system generate di data or how. Trace each one back to im
   origin as group exercise.

2. **Which of our metric dey rely on self-report for somtin wey system fit
   observe direct, and wetin e go take to replace dat self-report wit real
   instrumentation?** Self-reported deploy count, self-reported hour wey pipol
   work, and self-estimated cycle time be common eksampol of wrong data source
   for somtin wey automation fit capture more reliably. Identify dem and
   prioritize to replace di highest-stake ones.

3. **How we go know if one of our data pipeline break quietly?** Most
   organization only discover broken metric pipeline wen somebody notice number
   wey look implausible, wey fit take months. Discuss whether any of your
   pipeline get automated health check today, and if no, which one need am
   first pass.

4. **Where translation between system don change metric meaning without
   anybody decide dat on purpose?** Field wey mean one tin for source system fit
   mean somtin small different after integration or migration, and di number wey
   result fit look plausible while e dey wrong. Waka your most consequential
   metric full data path and look for translation point.

5. **We dey document collection method, no be only definition, for our metric
   charter?** Two team fit share metric name and definition while dem compute am
   from different collection method, and produce number wey no really comparable.
   Audit sample of your charter against dis particular gap.

6. **How we dey tell between real trend and data-quality artefact wen number
   move unexpectedly?** Sudden shift for metric often be di first sign of either
   real change or broken pipeline, and to tell di two apart need you to sabi di
   data source well enough to investigate quick. Discuss your team real process
   for di last metric shift wey nobody fit explain.

## How e be for different sector

**Startup.** Wit small stack, most of your metric fit come direct from your
CI/CD provider, version control host, and light survey tool, without build
custom pipeline. Di risk na to skip even basic health check because di team dey
move fast; five-minute automated check say data source still dey send event na
cheap insurance against to fly blind quietly.

**Small business.** Lean on di built-in report of your existing tool instead of
to build custom data pipeline wey you no get capacity to maintain. Talk clear
which number come from automated system and which be estimate wey somebody type
inside spreadsheet, because di two carry very different reliability, even if dem
end up for di same page.

**Enterprise.** Data quality problem dey pile across integration, migration, and
business-unit boundary. Invest for centralized, well-monitored data pipeline for
your most consequential metric, build automated data-quality check as standard
practice, and audit collection method, no be only definition, anytime you
compare metric across business unit.

**Gofament.** Data provenance fit carry law and audit weight: published
performance figure fit need survive external audit of no be only im value but im
whole collection chain. Document data lineage clear, keep historical
collection-method record even after methodology change, and be ready to show
exactly how dem produce number, no be only wetin e dey read now.

## Eksampol dem

**Enterprise.** One financial services company engineering leadership don dey
track "lead time for changes" for two years before dem discover say data
pipeline migration eighteen months earlier don quietly switch di timestamp
source from first commit to pull request creation, wey shorten di apparent lead
time by average of several hour across every team without anybody notice or
approve di change. Di fix na data-quality check wey dey compare each metric
distribution week over week and flag statistically unusual shift for human
review, and e catch two more quiet pipeline issue inside di following year.

**Gofament.** One transportation agency public-facing service-reliability
dashboard dey rely on mix of automated sensor telemetry and incident report wey
regional office type by hand. Audit find say region wey get small staff capacity
dey systematically under-report minor incident, no be because of dishonesty but
just because manual entry dey compete for time wit more urgent work, and dat
mean di published reliability figure beta pass reality exactly for di region wey
no fit afford make under-resourced maintenance pass without notice. Di agency
fix replace manual incident entry wit automated sensor-triggered logging
anywhere e feasible and add documented estimate of manual-reporting coverage
beside di published figure.

## Business case: why, ROI, and TCO

Di return for solid instrumentation na confidence: leadership team wey trust im
data fit act on am decisively, while team wey quietly broken pipeline don burn
before start to doubt every number, and dat dey slow every decision wey depend on
metric. Dat loss of confidence expensive and hard to repair, often dey take far
longer to rebuild pass wetin di original instrumentation investment for cost.

Di total cost of ownership of good instrumentation include upfront engineering
work to build reliable pipeline and ongoing cost of data-quality monitoring,
both wey easy to underinvest because neither produce visible dashboard tile of
im own. Dat underinvestment na false economy: di cost to discover quietly broken
pipeline after months of decision dem make on bad data far high pass di cost to
build di health check wey for don catch am on day one.

## Bad habit and trap dem

- **To trust number without know im source system:** metric wey dem adopt from
  framework or vendor default wit nobody to trace where di data really come
  from.
- **To self-report wetin system fit observe direct:** e introduce unnecessary
  noise and bias into data wey for dey objective.
- **No automated data-quality check for metric pipeline:** pipeline wey quietly
  break fit render wrong number for months without anybody detect am.
- **To document only definition, no be collection method:** two team wit di same
  metric name fit still dey compute number wey no fit compare.
- **Dashboard wey render "0" or stale data as if e current, with no sign of
  source failure:** e bad pass visible "data unavailable" message.
- **Under-resourced region or team wey dey systematically under-report because
  of manual entry burden:** data-quality gap wey dey match exactly di area wey
  need attention pass.

## Maturity model

- **Level 1, Initiate:** Nobody fit reliably trace metric back to im source
  system; pipeline no get health check and failure dey pass without notice.
- **Level 2, Develop:** Some metric get documented source, but collection method
  inconsistent and data-quality check be ad hoc at best.
- **Level 3, Standardize:** Every governed metric document im source system and
  collection method; automated pipeline dem prefer pass self-report anywhere you
  fit observe event direct.
- **Level 4, Manage:** Automated data-quality check dey monitor every
  consequential pipeline, flag anomaly for review, and data lineage dey
  documented and auditable.
- **Level 5, Orchestrate:** Di organization treat data quality as first-class
  engineering discipline wit im own monitoring and incident response, and e fit
  show full provenance for any published metric on demand.

## Tin to yarn about

1. We fit trace our top three metric back to dia exact source system right now, live, for dis meeting?
2. Which of our current metric dey rely on self-report for somtin wey system fit measure direct?
3. Any of our metric pipeline get automated health check today?
4. When we last discover quietly broken data pipeline, and how long e don dey wrong?
5. Where manual data entry create gap between wetin dem report and wetin really be?

## Main tin to carry go

- Prefer **automated instrumentation** over self-report anywhere system fit
  observe di event direct; keep self-report for truly subjective experience.
- Every metric need documented **source system and collection method**, no be
  only definition.
- Data quality **dey decay quietly**; build automated check inside di pipeline
  itself instead of to discover di breaking by accident.
- Instrument **at di event**, no be downstream of translation, to reduce drift
  between wetin happen and wetin di dashboard show.
- Di cost of quietly broken pipeline, months of decision dem make on bad data,
  far pass di cost of di health check wey for catch am.

## Reference and more tin to read

- *Observability Engineering*, by Charity Majors, Liz Fong-Jones, and George
  Miranda (instrumentation and telemetry design prinsipol).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (instrumentation approach behind di DORA metric).
- *Data Quality: The Accuracy Dimension*, by Jack E. Olson (data-quality idea
  wey fit apply to metric pipeline).
- *How to Measure Anything*, by Douglas W. Hubbard (measurement method for
  quantity wey look hard to observe direct).
