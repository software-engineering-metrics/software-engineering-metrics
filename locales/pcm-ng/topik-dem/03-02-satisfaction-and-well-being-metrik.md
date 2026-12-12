# 3.2 Satisfaction and well-being metrics

## Overview and why e matter

**Satisfaction and well-being**, di S for SPACE (topik 3.1), na di dimension wey no
system telemetry fit see direct. Whether engineer find dia work meaningful, whether
dem feel say dia team support dem, whether dem dey head toward burnout, none of dis
one leave trace for version control log or CI pipeline. You gats ask. Dis topik na
about to ask well: to design measurement wey produce trustworthy signal about truly
subjective, truly important condition, instead of number wey look precise but
measure almost notin real.

Dis dimension matter because na di leading indicator for cost wey dey show
somewhere else, far later, and far more expensive. Satisfaction wey dey drop predict
attrition before exit interview do am. Rising burnout risk predict quality collapse
before defect rate show am. Organization wey only dey watch delivery and activity
metric find out about well-being problem only wen e don already turn departure,
incident, or quiet, steady drop for output wey take months to diagnose. To measure
satisfaction and well-being direct na wetin buy organization di lead time to act
before dat one happen.

For big team, dis dimension also be where di diagnostic and evaluative difference
from topik 1.1 matter pass sharp. Satisfaction data wey you use to understand and
improve team condition valuable and low-risk. Di same data wey you use to rank team
or, worse, individual against each oda spoil di survey instrument almost
immediately, because pipol stop to ansa honestly di moment dem suspect say dem go
use di ansa against dem or dia team. Enterprise and gofament organization, wit dia
formal performance-review cycle, dey especially prone to dis drift and need guard
against am clear.

## Main prinsipol dem

- **Satisfaction and well-being no fit dey observed from system telemetry.** You
  gats ask dis dimension, on purpose and well.
- **Anonymity no be optional.** Any perceived link between honest ansa and personal
  consequence destroy di signal.
- **Dis dimension na leading indicator, no be lagging one.** E predict attrition and
  quality problem before dem show somewhere else.
- **Burnout na specific, recognizable pattern, no be just general unhappiness.**
  Measure am clear instead of to depend on vague satisfaction score alone.
- **Trend matter pass any single reading.** One satisfaction score na snapshot; di
  trend over successive survey na di real signal.

## Wetin we advise

### Use validated survey instrument instead of to invent your own

Well-being and burnout get established, validated measurement instrument, di most
popular na di [Maslach Burnout Inventory](https://en.wikipedia.org/wiki/Maslach_Burnout_Inventory), wey measure burnout across three
recognized dimension: emotional exhaustion, depersonalization or cynicism, and
reduced sense of personal achievement. To borrow from established, validated
instrument, even short adapted version, produce more trustworthy data pass ad hoc set
of kweshon wey dem invent inside, because validated instrument don already dey tested
for whether dem really measure wetin dem claim.

### Guarantee real anonymity, and be transparent about how you do am

State clear, and mean am, say individual response no fit trace back to pesin,
especially for small team where response pattern fit otherwise be guessed. Use
third-party survey tool wey di organization itself no fit de-anonymize, publish
aggregate result only above minimum group size (commonly five or more respondent) to
stop guess for small team, and communicate dis policy clear before you ask anybody to
join. One single incident where anonymity break, even by accident, destroy trust for
every future survey.

### Track trend over time, no be single reading alone

One single satisfaction score get small diagnosis value by imself; downward trend
across three consecutive survey cycle na far stronger and more actionable signal. Run
di survey on consistent, moderate schedule, quarterly common, and always present
result beside di historical trend line instead of as one number alone, so both reader
and respondent fit calibrate against real change instead of one-off noise.

### Separate general satisfaction from specific burnout risk

General satisfaction kweshon ("how satisfied you be wit your work?") and
burnout-specific kweshon ("you dey feel emotionally drained by your work?") measure
related but different tin, and team fit score fine on di first while dem show real
warning sign on di second. Put both for your survey design, and treat
burnout-specific warning sign as somtin wey need quicker, more direct follow-up pass
general satisfaction drop.

### Pair survey data wit objective supporting signal, carefully

Where e dey available, support satisfaction trend wit objective signal wey reasonably
relate to well-being: voluntary attrition rate, sustained after-hours work pattern,
or rising rate of unused leave. Use dem as support, never as substitute to ask
direct, and be careful say dis support no turn surveillance system wey itself damage
trust and, ironically, satisfaction.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Ad hoc internal survey kweshon | Quick to build, tailored to context | Unvalidated; no clear whether e really measure wetin e claim |
| Validated instrument (e.g., Maslach Burnout Inventory, adapted) | Tested, comparable, more trustworthy signal | Need more setup and fit need adaptation for engineering context |
| Frequent short pulse survey | Low respondent tiredness, near-real-time signal | Less depth per survey; risk of noise if you over-interpret |
| Rare, deep survey | Rich, detailed signal | Slower to catch problem wey dey grow quick like acute burnout |

Di main tension na **depth versus frequency**. Deep, validated survey wey run
quarterly give trustworthy, detailed picture but fit miss problem wey dey grow quick
between cycle; frequent short pulse survey catch problem faster but risk shallow,
noisy data and respondent tiredness if you overuse am. Solve am by to run deeper,
validated survey on quarterly schedule as di primary instrument, add very short,
optional pulse check (one or two kweshon) more often for early warning, without ask
for di same depth of engagement every time.

## Kweshon to discuss wit your team

1. **We use validated survey instrument, or kweshon wey we invent by ourself wit no
   evidence say dem really measure satisfaction or burnout?** If dem build your
   current survey anyhow, consider whether to adapt from established instrument like
   di Maslach Burnout Inventory go produce more trustworthy data.

2. **We fit honestly guarantee anonymity, including for small team where response
   pattern fit otherwise be guessed?** Waka through your real survey tool and
   aggregation practice and check whether determined manager fit, for practice, guess
   individual ansa, even if policy talk say dem no suppose fit.

3. **We don ever see satisfaction data signal ahead attrition spike or quality problem
   wey show later for oda metric?** Look back your survey history against your
   attrition and incident data and see if leading-indicator pattern dey visible wen
   you look back. If you never check, dat itself worth to discuss.

4. **We separate general satisfaction from specific burnout risk for our survey, or
   we depend on one blended kweshon?** Team fit look fine for general satisfaction
   while dem show real burnout warning sign under am; check whether your current
   instrument fit really catch dat difference.

5. **Dem don ever use satisfaction data, even informally, to compare or rank team
   against each oda?** Dis drift toward evaluative use spoil di survey instrument
   almost immediately, because respondent change dia ansa once dem suspect
   competitive consequence.

6. **Wetin be our real response rate, and wetin response rate wey dey drop itself go
   tell us?** Response rate wey dey drop over successive survey na signal by imself,
   often of trust for di process wey dey wear away or survey tiredness, and e
   deserve investigation by im own instead of to dismiss am as data-collection
   wahala.

## How e be for different sector

**Startup.** Wit handful of pipol, formal anonymous survey fit feel unnecessary, and
direct talk often surface satisfaction matter faster pass quarterly instrument. Di
risk na founder to mistake say no complaint mean no problem; introduce even light,
anonymous check-in once team grow pass di size where everybody dey talk every day.

**Small business.** Simple, free or cheap anonymous survey tool, wey run quarterly
wit short, adapted set of validated kweshon, fit achieve without special
people-analytics function. Resist di temptation to skip anonymity guarantee because
team feel close-knit; dat closeness na exactly wetin make honest negative feedback
harder to give direct.

**Enterprise.** Survey infrastructure for dis size need real investment: proper
third-party tool, minimum-group-size aggregation policy, and clear, consistently
communicated non-evaluative-use policy. Di payoff also bigger by size, since to catch
burnout trend for big-headcount organization before e drive attrition protect far
bigger amount of institutional knowledge.

**Gofament.** Retention pressure from public-sector pay limit make dis dimension
strategically important, no be optional. Well-being data fit direct justify budget
request for non-money retention investment (tooling, protected time, workload
management) wey salary limit alone no fit address, provided di data collection itself
trustworthy enough to cite wit confidence.

## Eksampol dem

**Enterprise.** One cloud infrastructure company platform team score fine for general
satisfaction for over one year while burnout-specific kweshon, wey dem adapt from di
Maslach Burnout Inventory emotional-exhaustion subscale, show steady drop across four
consecutive quarter. Leadership, wey first want dismiss di concern because di general
satisfaction number look fine, investigate further after second consecutive quarter of
drop and find say di team don dey absorb on-call load wey no sustainable (topik 6.3)
for nearly one year after headcount freeze. To restore adequate on-call staffing
reverse di burnout trend inside two quarter, well before e don turn di attrition spike
wey di company data show na di typical downstream consequence of dis pattern.

**Gofament.** One state gofament IT agency, wey dey face chronic difficulty to compete
on salary wit private-sector employer, use well-being survey data specifically to
build budget case for protected-focus-time policy instead of salary increase wey e no
fit secure. Di survey show say interruption frequency and meeting load, no be pay, na
di strongest predictor of intent-to-leave among respondent wey show say dem dey
actively look for work. Di policy wey result, to block two uninterrupted afternoon
block per week for focused engineering work, correlate wit measurable improvement for
both satisfaction score and voluntary retention over di next year, at small fraction
of di cost wey competitive salary increase for need.

## Business case: why, ROI, and TCO

Di return to measure satisfaction and well-being direct na early warning: organization
wey catch burnout trend one full year before e turn attrition fit step in at small
fraction of di cost to recruit and onboard replacement, wey typically take months to
reach full productivity even once you hire. Voluntary attrition of experienced
engineer cost organization far pass di survey infrastructure wey for give di warning.

Di total cost of ownership include survey tooling, di discipline to guarantee and keep
real anonymity, and di organization commitment to act on wetin di data show instead of
to collect am and ignore result wey no sweet. Dat last cost, willingness to act, often
be di real bottleneck, no be di measurement itself; survey wey show problem wey nobody
address wear away trust for di instrument just as sure as broken anonymity guarantee.

## Bad habit and trap dem

- **Ad hoc, unvalidated survey kweshon:** produce data of unclear reliability.
- **Weak or broken anonymity guarantee:** destroy honest response and trust for di
  instrument, often permanently.
- **To react to single reading instead of to track trend:** over-react to noise or
  miss real slow drop.
- **To blend general satisfaction wit burnout-specific kweshon:** fit cover real
  warning sign inside average wey look fine.
- **To use satisfaction data to rank or compare team:** di evaluative drift wey spoil
  honest response.
- **To collect di data but never act on result wey no sweet:** e wear away trust for di
  survey as much as broken anonymity promise.

## Maturity model

- **Level 1, Initiate:** Satisfaction and well-being no dey measured at all, or only
  through informal, unstructured talk.
- **Level 2, Develop:** Ad hoc survey dey but e no get validation, consistent
  schedule, or strong anonymity guarantee.
- **Level 3, Standardize:** Validated or adapted survey instrument dey run on
  consistent schedule wit strong, communicated anonymity guarantee, across di
  organization.
- **Level 4, Manage:** Trend dem actively track over successive cycle, burnout-specific
  signal dem separate from general satisfaction, and di organization get documented
  process to act on warning sign.
- **Level 5, Orchestrate:** Well-being data direct inform workforce planning and
  retention investment, dem support am carefully wit objective signal, and di
  organization fit point to specific intervention wey reverse measured drop before e
  turn attrition or quality problem.

## Tin to yarn about

1. Our current survey instrument go survive check as truly anonymous?
2. Satisfaction or burnout trend don ever predict problem wey show later somewhere else?
3. Wetin be our process to act on survey result wey we no wan hear?
4. We currently separate burnout risk from general satisfaction for our measurement?
5. Which non-money investment our well-being data go justify best right now?

## Main tin to carry go

- Satisfaction and well-being gats **be asked direct**; no system telemetry fit see
  dis dimension.
- Use **validated instrument** where possible, and guarantee real, well-communicated
  **anonymity**.
- Dis dimension na **leading indicator** for attrition and quality problem wey for
  otherwise surface far later and more expensive.
- Separate **general satisfaction from specific burnout risk**, and track **trend over
  time**, no be single reading.
- Never use dis data to **rank or compare team**; dat drift spoil honest response
  almost immediately.

## Reference and more tin to read

- Maslach, Christina, and Susan E. Jackson, *Maslach Burnout Inventory*
  (di validated, widely used instrument to measure burnout across three
  dimension).
- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021).
- *Drive: The Surprising Truth About What Motivates Us*, by Daniel H. Pink
  (motivation and satisfaction research wey relevant to survey design).
- *The Burnout Challenge: Managing People to Avoid Burnout and Improve
  Wellbeing*, by Christina Maslach and Michael P. Leiter (organization cause
  and intervention for burnout).
