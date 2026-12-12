# 6.2 Incident metrics: detection, response, and recovery

## Overview and why e matter

Dis topik measure wetin happen wen di error budget from topik 6.1 dey get spent
through real failure: **incident**, unplanned event wey spoil or interrupt service.
Four metric form di standard vocabulary to measure how well organization handle
dis: **mean time to detect (MTTD)**, how long before di organization notice say
somtin wrong; **mean time to acknowledge (MTTA)**, how long before person take
ownership to respond; **mean time to resolve** or **recover (MTTR)**, how long until
service dey restored, di same idea wey topik 2.10 cover specifically for failure wey
deployment cause, now generalized to any incident no matter cause; and **incident
frequency**, simply how often incident dey happen at all.

Dis topik central concern, wey echo topik 2.10 treatment of change failure rate, be
say dis number only trustworthy as di organization culture around to report and
classify incident honestly. Team wey fear blame for incident get every incentive to
under-report, delay acknowledgement to avoid to dey "on di clock," or classify
serious event as minor to protect im own metric. **[Blameless](https://en.wikipedia.org/wiki/Just_culture) postmortem** practice,
wey organization like Etsy pioneer and wey Google SRE literature formalize, dey
specifically to commot dat incentive, and dis topik treat am as prerequisite for
trustworthy incident data, no be optional culture nicety wey dem put on top of di
metric.

For big team, incident metric show whether organization detection and response
capability, topik 2.10 rollback tooling among oda investment, really dey work under
real, different condition, no be only di specific deployment-caused failure scenario
wey dat topik cover. Enterprise and gofament organization wey dey run critical
infrastructure depend on dis metric both inside, to drive real operations
improvement, and outside, to show customer, regulator, or di public say incident dem
handle competently and e dey improve over time.

## Main prinsipol dem

- **Blameless culture na prerequisite for trustworthy incident data**, no be optional
  addition; fear of blame spoil reporting, acknowledgement speed, and severity
  classification all together.
- **Detection, acknowledgement, and resolution na different phase wit different
  fix.** Slow overall recovery time fit hide very different problem under am
  depending on which phase really slow.
- **Incident frequency and MTTR na paired signal**, similar to DORA change failure
  rate and recovery time (topik 2.10): neither one alone tell di whole story.
- **Severity classification need di same rigour as escaped defect classification**
  (topik 5.1): consistent, documented criteria, no be ad hoc judgement.
- **Postmortem value dey for system learning, no be to produce number.** Di metric na
  by-product of good practice, no be di goal of am.

## Wetin we advise

### Break incident response time into im different phase

Measure and report detection time (from di real start of failure to person notice
am), acknowledgement time (from notification to person take ownership), and
resolution time (from ownership to real recovery) separately, instead of only one
single, blended total. Each phase point to different fix: slow detection point to
monitoring and alerting gap, slow acknowledgement point to on-call process or
escalation problem, and slow resolution point to tooling, runbook, or diagnosis
capability gap (topik 2.10 cover dis specifically for deployment-caused failure).

### Build and protect truly blameless postmortem process

**Blameless postmortem** investigate wetin happen and why di system allow am to
happen, and clearly avoid to put fault on individual for mistake wey any reasonable
pesin for di same situation, wit di same information, fit plausibly make. Protect dis
discipline actively: leadership wey dey show non-punitive response to incident,
clear written policy, and habit to ask "wetin for our system allow dis" instead of
"who do dis" all necessary, ongoing investment, no be one-time policy statement.

### Classify severity wit consistent, documented, audited criteria

Apply di same discipline wey topik 5.1 advise for escaped defect to incident severity
classification: fixed, documented scale based on real customer or business impact,
applied consistently across team, audited from time to time for drift. Inconsistent
classification, some team generous, some strict, make organization-wide incident data
as unreliable for comparison as inconsistently classified defect data for be.

### Track incident frequency and MTTR together, never alone

MTTR wey dey improve beside incident frequency wey dey rise fit mean team dey better
at firefighting while di system reliability under am actually dey degrade; incident
frequency wey dey drop beside MTTR wey dey worsen fit mean rarer but more serious,
harder-to-diagnose failure dey replace frequent small ones. Review both together,
exactly mirror di speed-and-stability pairing discipline from Part 2 DORA metric, to
get honest combined picture.

### Extract and track system action item from postmortem, no be only metric

Di real value of di postmortem process na di specific, system action item wey e
produce: missing alert wey dem add, runbook wey dem improve, single point of failure
wey dem commot. Track dis action item to completion wit di same discipline like di
technical debt backlog from topik 4.5, since postmortem wey produce insight but no
follow-through waste di organization learning wey di process suppose capture.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Blended, one single incident-response-time metric | Simple to report | Hide which specific phase, detection, acknowledgement, resolution, na di real problem |
| Incident metric wey dem break into phase | Diagnosis, point direct to di correct fix | Need more careful instrumentation of each phase transition |
| Blame-based incident review | Feel accountable, satisfy wish to put responsibility | Spoil future reporting honesty and rarely fix di real system cause |
| Blameless postmortem practice | Produce honest data and real system fix | Need sustained culture investment and leadership discipline to keep |

Di main tension na **di appeal of individual accountability versus di practical need
for honest reporting**. To blame individual after incident fit feel satisfying and fit
look like decisive leadership, but e reliably spoil every future incident data, because
pipol under-report, delay acknowledgement, or misclassify severity once dem fear
personal consequence. Solve am for favour of blameless practice on purpose and
consistently, understand say real accountability come from to fix di system wey allow
di failure, no be from to punish di individual wey happen to dey dia wen e happen.

## Kweshon to discuss wit your team

1. **We break incident response time into detection, acknowledgement, and resolution
   phase, or only track one blended number?** If only blended number dey, pick recent
   big incident and try rebuild di phase breakdown backward to see wetin e for show.

2. **Our team go truly believe say our postmortem process blameless, or fear of
   consequence still shape how incident dey reported and discussed?** Ask dis direct
   and honest; stated blameless policy wey nobody really live by no produce
   trustworthy data.

3. **Two different team go classify di same incident severity di same way?** Pick
   real, unclear past incident and make representative from different team classify am
   separately, then compare result.

4. **We review incident frequency and MTTR together, or one get more attention pass
   di oda?** Check your real reporting practice and review for dis pairing, mirror di
   same discipline topik 2.10 advise for di DORA stability metric.

5. **Which percentage of our postmortem action item from di last six months dem really
   don complete?** If you no currently track dis, dat gap worth to name; postmortem
   process wit low action-item completion rate dey produce insight without
   follow-through.

6. **Fear of blame don ever cause somebody to delay to report or acknowledge
   incident?** Dis na uncomfortable but important kweshon; honest "yes, and na wetin
   happen be dis" ansa far more valuable to di health of your incident process pass
   quick "no."

## How e be for different sector

**Startup.** Incident response often informal by necessity wit small team, and formal
phase breakdown fit no necessary at first. Di habit worth to adopt early na blameless
discussion norm from di very first incident, since culture habit wey dem set early
far easier to sustain pass to add later once blame-prone pattern don take root.

**Small business.** Simple, shared incident log, even informal, wit basic severity
classification and short blameless retrospective for anytin big, capture most of dis
topik value without need sophisticated tooling or special incident-management
platform.

**Enterprise.** Consistent severity classification and real, sustained blameless
culture both harder to keep for scale, and both essential for trustworthy, comparable
incident data across dozens of team. Invest for documented classification criteria,
periodic auditing, and leadership wey actively show blameless response, since culture
drift toward blame tend to creep in small small without deliberate, ongoing
counter-pressure.

**Gofament.** Incident wey affect public service or critical infrastructure often face
outside scrutiny, media attention, or formal inquiry, wey create strong pressure
toward to look for who to blame wey fit direct spoil inside blameless practice if
nobody actively manage am. Keep clear inside blameless discipline for real system
learning, separate from any outside accountability process wey fit follow serious
incident, and communicate dat difference clear to staff.

## Eksampol dem

**Enterprise.** One payments company engineering culture don, for years, informally
treat incident as somtin to avoid to acknowledge quick to no look responsible, wey
lead to consistently poor detection and acknowledgement time wey leadership first
attribute to inadequate monitoring tooling. Culture shift toward truly blameless
postmortem, including leadership wey publicly and specifically praise fast, honest
incident acknowledgement instead of to praise only fast resolution, produce
measurable improvement for both detection and acknowledgement time inside two quarter,
and show say di original bottleneck na culture, fear of blame, no be technical,
inadequate tooling, as dem first assume.

**Gofament.** One public transit agency operations centre don historically classify
almost every service disruption as "minor" for im inside incident log, pattern wey one
new safety director find suspicious given persistent, informal complaint from field
staff about serious repeating problem. Investigation show say di "minor"
classification avoid heavy formal reporting process wey higher severity require, wey
create unintended incentive to under-classify. Di agency simplify im formal reporting
requirement for all severity and clearly protect staff from blame for honest severity
reporting, and later incident data show more accurate, and far higher, rate of truly
significant disruption, finally give leadership honest picture to prioritize
infrastructure investment against.

## Business case: why, ROI, and TCO

Di return for truly blameless, well-classified, phase-broken incident metric na honest
data wey really drive system improvement, instead of comforting but false picture wey
fear-driven under-reporting or misclassification produce. Di payments company eksampol
above show dis for real: culture fix, no be tooling investment, resolve wetin
leadership don misdiagnose as technical detection problem.

Di total cost of ownership mostly culture and process investment: sustained leadership
commitment to blameless practice, documented and audited severity classification
criteria, and di discipline to track postmortem action item to completion. Dat
investment cost less pass di alternative, incident metric programme wey produce
confidently wrong data because fear don spoil every input inside am.

## Bad habit and trap dem

- **Blame-based incident review:** spoil reporting honesty, acknowledgement speed, and
  severity classification for every future incident.
- **To track only blended response-time number:** hide which specific phase,
  detection, acknowledgement, resolution, na really di problem.
- **Inconsistent severity classification across team:** make organization-wide incident
  data unreliable for comparison.
- **To review incident frequency and MTTR alone:** miss di combined, honest picture wey
  di paired signal give.
- **Postmortem process wey produce insight but no completed action item:** waste di
  organization learning wey di process suppose capture.
- **Stated blameless policy wey leadership no really live by:** produce di same
  fear-driven data corruption like openly blame-based culture.

## Maturity model

- **Level 1, Initiate:** Incident response informal, reporting no consistent, and
  blame-prone culture actively discourage honest reporting.
- **Level 2, Develop:** Some incident tracking dey, but severity classification no
  consistent and blameless practice dey talked but no consistently lived.
- **Level 3, Standardize:** Incident metric wey dem break into phase wit consistent,
  documented severity classification dem track across di organization, wit truly
  blameless postmortem practice.
- **Level 4, Manage:** Incident frequency and MTTR dem review together, postmortem
  action item dem track to completion, and classification dem audit from time to time
  for consistency.
- **Level 5, Orchestrate:** Di organization get shown, sustained track record of
  blameless practice wey produce honest data and real system fix, and incident metric
  direct and reliably inform reliability investment decision.

## Tin to yarn about

1. Our postmortem process go survive honest test of whether e truly blameless?
2. Wetin be di phase breakdown, detection, acknowledgement, resolution, of our slowest recent incident?
3. Two team go classify our last big incident severity di same way?
4. Which percentage of our recent postmortem action item dem really don complete?
5. Fear of blame don ever shape how incident dey reported or discussed for our team?

## Main tin to carry go

- **Blameless postmortem culture na prerequisite** for trustworthy incident data; fear
  of blame spoil reporting, acknowledgement speed, and classification all together.
- Break response time into **detection, acknowledgement, and resolution** phase, each
  one dey point to different fix.
- Classify severity wit **consistent, documented, audited criteria**, mirror topik 5.1
  escaped defect discipline.
- Review **incident frequency and MTTR together**, never alone, di same pairing
  discipline like DORA stability metric.
- Track **postmortem action item to completion**; di metric na by-product of good
  practice, no be di goal of am.

## Reference and more tin to read

- *Site Reliability Engineering: How Google Runs Production Systems*, by Betsy Beyer,
  Chris Jones, Jennifer Petoff, and Niall Richard Murphy, eds. (blameless postmortem
  practice and incident metric).
- *The Site Reliability Workbook*, by Betsy Beyer, Niall Richard Murphy, David K.
  Rensin, Kent Kawahara, and Stephen Thorne, eds. (practical incident-response and
  postmortem guidance).
- *The Field Guide to Understanding Human Error*, by Sidney Dekker (di foundashon case
  for system-level, blameless failure investigation).
- Allspaw, John, "Blameless PostMortems and a Just Culture," Etsy Engineering Blog
  (2012): one early, influential statement of blameless practice for software
  operations.
