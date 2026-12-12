# 6.3 On-call, capacity, and operational load metrics

## Overview and why e matter

Di reliability wey topik 6.1 introduce and di incident response wey topik 6.2
measure both depend on human system wey dis topik measure direct: di on-call
rotation, di engineer wey carry pager and respond wen somtin spoil, and di
infrastructure capacity wey decide how much load system fit absorb before e start to
break at all. Organization fit get excellent SLO, well-designed error budget, and
truly blameless incident culture, and still burn out im on-call engineer through load
wey no sustainable, wey eventually degrade di very reliability wey dose oda practice
dem build to protect.

Dis topik treat operational load as metric family by imself, direct connected to
topik 3.2 well-being and [burnout](https://en.wikipedia.org/wiki/Occupational_burnout) measurement but specific to di particular, sharp
stress of to carry pager: interrupted sleep, di mind cost of to dey on call even wen
notin happen, and di piling toll of frequent, badly distributed incident load.
Organization wey measure im system reliability carefully but never measure di
sustainability of di human dem wey keep dose system reliable dey measure only half of
di picture, and di unmeasured half tend to show eventually as attrition, degraded
incident response quality from tired responder, or both.

For big team, on-call and capacity metric show load-balancing problem wey mirror
topik 3.5 knowledge-concentration concern: small number of engineer dey absorb
share of page wey pass proportion, often di most experienced pipol precisely because
dem fit resolve incident fastest, wey create both burnout risk and bus-factor risk at
di same time. Enterprise and gofament organization wey dey run round-the-clock
critical service depend on dis topik metric to staff on-call rotation sustainably
instead of to discover di real cost only through attrition.

## Main prinsipol dem

- **On-call load na measurable, manageable resource**, no be unavoidable, unlimited
  burden wey engineer just gats carry.
- **Page frequency and page distribution both important.** Team-wide average fit hide
  serious concentration on small number of individual.
- **Interruption during on-call carry cost even wen no incident actually happen**, di
  mind weight of to dey reachable and responsible.
- **Capacity planning and on-call load connect.** Under-provisioned infrastructure
  generate more page, direct increase on-call burden.
- **Sustainable on-call system protect reliability imself**, since tired responder make
  slower, more error-prone decision during incident.

## Wetin we advise

### Track page frequency and distribution, no be only team-level average

Measure how many page each individual on-call engineer dey receive, no be only
team-wide average wey fit hide serious concentration. Similar to topik 3.5 bus-factor
and topik 2.9 reviewer-load concern, on-call load often gather on small number of
experienced pipol wey fit resolve incident fastest, exactly di pattern wey create both
burnout risk and dangerous single point of failure. Rebalance rotation deliberately
wen dis concentration appear.

### Measure di mind cost of to dey on call, no be only active incident time

To dey on call carry real cost even during shift wit zero real page: reduced sleep
quality from to expect possible interruption, limited personal activity, and di
low-grade stress of ongoing responsibility. Where e possible, capture dis through
survey data (topik 3.7) specifically about on-call experience, separate from general
satisfaction, since team fit report reasonable general satisfaction while on-call
specifically dey quietly spoil well-being.

### Set clear limit on sustainable on-call frequency

Set maximum reasonable frequency for how often any individual suppose dey on call,
commonly no pass one week inside four or five, and track real rotation frequency
against dat limit. Rotation wey technically get enough pipol listed but practically
dey rely on two or three of dem because of skill gap or availability constraint no
actually dey meet di limit, no matter wetin di nominal schedule show.

### Connect capacity planning direct to on-call load

Under-provisioned infrastructure, not enough headroom for traffic spike, bad
auto-scaling configuration, by definition generate more page, direct increase on-call
burden. Track infrastructure capacity utilization and correlate am wit page frequency:
service wey dey run near im capacity ceiling regularly and dey generate share of page
wey pass proportion na direct, quantifiable argument for capacity investment, no be
only vague operations complaint.

### Use on-call metric to inform staffing and hiring decision, no be individual evaluation

Aggregate on-call load data for team level to make di case for extra headcount, better
tooling to reduce false-positive page, or architecture investment to reduce real
incident frequency. Follow dis book consistent guidance for any metric wey touch
individual direct (topik 1.2, topik 3.4), never use individual page-response metric to
evaluate specific engineer performance; di goal na sustainable staffing and system
design, no be individual score-keeping.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| No formal on-call load tracking | No overhead | Burnout risk and bus-factor concentration stay invisible until dem show as attrition |
| Team-average page frequency only | Simple to calculate | Hide serious individual concentration |
| Individual-level page distribution tracking | Show concentration and burnout risk direct | Need care to use only in aggregate, never for individual evaluation |
| Capacity investment to reduce page volume for di source | Address di root cause, reduce burden sustainably | Need up-front infrastructure investment |

Di main tension na **acceptance versus investment**. E easy to treat high page volume
as just di unavoidable cost of to run reliable service and ask on-call engineer to
carry am, but dat acceptance eventually cost di organization through attrition and
degraded incident response quality from tired responder. Solve am by to treat high
on-call load as signal wey dey call for real investment, capacity improvement, better
alerting to reduce false positive, bigger rotation staffing, instead of unavoidable
burden to just endure forever.

## Kweshon to discuss wit your team

1. **Wetin be our real page distribution across individual for di rotation, no be only
   di team average?** Pull di real, individual-level data; team average wey look
   reasonable fit hide one or two pipol wey dey absorb dramatically disproportionate
   share.

2. **We don ever measure di mind cost of to dey on call separately from general
   satisfaction?** If no, discuss whether dedicated, short survey kweshon specifically
   about on-call experience go show somtin wey your general satisfaction survey (topik
   3.2) dey miss now.

3. **Our nominal on-call rotation schedule reflect reality, or e practically rely on
   only two or three pipol because of skill gap or availability?** Be honest about
   dis; schedule wey list eight name but practically depend on two no dey meet any
   reasonable sustainability limit.

4. **Which of our service dey generate share of page wey pass proportion compare to im
   capacity headroom, and extra infrastructure investment go reduce dat load direct?**
   Cross-reference page frequency against capacity utilization data clear to build dis
   case wit real evidence.

5. **On-call load data dem don ever use, even informally, to evaluate individual
   performance instead of to inform staffing and architecture decision?** Dis risk di
   same individual-evaluation trap wey topik 3.4 warn against for activity data, apply
   here to operational load instead.

6. **Wetin e go cost us to lose our most-paged on-call engineer to burnout or
   attrition, and how dat compare to di cost to rebalance di rotation or invest for
   root-cause fix now?** Dis solid comparison often make stronger case for early
   investment pass abstract appeal to sustainability alone.

## How e be for different sector

**Startup.** On-call often informal and concentrate on founder or small early
engineering team by necessity. Di risk na to normalize unsustainable pace early,
before anybody don ever consider deliberate rotation design, wey go far harder to undo
once e don turn default expectation for new hire wey join later.

**Small business.** Simple, clear rotation schedule wit clear sustainability limit (no
pass one week inside four, for eksampol) dey achievable even without special on-call
tooling. Di main discipline na simply to make di rotation and im fairness visible and
clear instead of to leave am as informal, unstated arrangement.

**Enterprise.** Page-distribution concentration and di burnout and bus-factor risk wey
follow am scale badly here, since more service and more complexity generally mean more
possible page, and expertise concentration make di problem worse. Invest for
individual-level load tracking (use only in aggregate for staffing decision), capacity
investment to reduce page volume for di source, and deliberate rotation rebalancing.

**Gofament.** Critical public infrastructure often need round-the-clock on-call
coverage wit real consequence if response delay, wey raise both di importance of
sustainable staffing and di difficulty to achieve am under typical public-sector
headcount constraint. Use on-call load data clear and direct to justify staffing
request, frame sustainable on-call capacity as direct, quantifiable reliability
requirement instead of discretionary staffing preference.

## Eksampol dem

**Enterprise.** One cloud infrastructure company find, after e finally pull
individual-level page data for di first time, say two senior engineer out of
fifteen-person on-call rotation don personally handle over 60% of all page for di
previous year, both because dem fastest to resolve complex incident and because oda
rotation member don learn to informally leave am for dem instead of to try resolve am
demsef. Both engineer report big burnout symptom for di company well-being survey
(topik 3.2) without leadership don previously connect dat survey signal to di specific,
quantifiable on-call concentration data. Deliberate rebalancing effort, including
targeted training to build resolution confidence across di wider rotation and formal
cap on how many consecutive page any individual fit get, reduce di two engineer share
to under 25% inside six months, wit matching improvement for dia reported well-being.

**Gofament.** One regional water utility on-call engineering team don dey operate wit
nominal four-person rotation for critical infrastructure monitoring, but
capacity-utilization data show say one specific old pumping station, wey dey run
consistently near im operating ceiling, generate almost half of all page across di
whole rotation. Capacity upgrade to dat one pumping station, wey dem fund direct using
di page-frequency-versus-capacity correlation as solid supporting evidence for di budget
request, reduce total organization-wide page volume by about 40% inside di next year,
and show say di on-call burden don be mostly capacity problem wey wear disguise instead
of pure staffing or process problem.

## Business case: why, ROI, and TCO

Di return to manage on-call and capacity load deliberately na avoided attrition and
avoided reliability degradation from tired responder wey dey make slower, more
error-prone decision. Di cloud infrastructure eksampol above show di compounding risk
direct: unmanaged concentration create burnout and bus-factor exposure at di same time
wey straightforward, data-informed rebalancing effort resolve for modest cost compare to
di risk to lose either senior engineer to attrition.

Di total cost of ownership include di instrumentation to track individual-level page
distribution (use carefully, only in aggregate) and, where e dey indicated, real capacity
investment to reduce page volume for di source. Di water utility eksampol show say dis
investment fit pay for imself direct and measurably, since one single, well-targeted
capacity fix reduce organization-wide operational burden well.

## Bad habit and trap dem

- **To track only team-level average page count:** hide serious individual concentration
  wey drive both burnout and bus-factor risk.
- **To treat nominal rotation schedule as reality:** schedule wey practically depend on two
  or three pipol no sustainable no matter how many name dey listed.
- **To use individual page-response data to evaluate performance:** repeat di
  individual-evaluation trap wey dis book warn against throughout, apply here to
  operational load.
- **To accept high page volume as unavoidable cost of reliability instead of to
  investigate capacity as root cause:** miss direct fix wey often dey available.
- **Never to connect on-call load data to well-being survey data:** miss di chance to
  identify and act on compounding burnout risk before e show as attrition.
- **To ignore di mind cost of to dey on call wit zero real page:** under-count di real
  burden of rotation.

## Maturity model

- **Level 1, Initiate:** On-call load dem no track at all, or track only as team-wide
  average wey hide individual concentration.
- **Level 2, Develop:** Some individual-level page data dey, but e no connect to
  well-being survey data or capacity investment decision.
- **Level 3, Standardize:** Individual-level page distribution and capacity-utilization
  correlation dem track consistently, wit clear sustainability limit on rotation
  frequency.
- **Level 4, Manage:** On-call load data dem actively use to drive capacity investment and
  rotation rebalancing, clearly connected to well-being survey signal.
- **Level 5, Orchestrate:** Di organization fit point to specific, measurable improvement
  for both operational load and well-being from targeted capacity investment and rotation
  redesign, and sustainable on-call staffing na routine, well-justified input to headcount
  and infrastructure planning.

## Tin to yarn about

1. How our real, individual-level page distribution look right now?
2. Our nominal rotation schedule reflect who really resolve most incident?
3. Which single capacity investment go reduce our current page volume pass?
4. We don ever connect on-call load data to well-being survey signal?
5. Wetin e go cost us to lose our most heavily paged engineer to burnout?

## Main tin to carry go

- On-call load na **measurable, manageable resource**; track individual-level
  distribution, no be only team-wide average wey fit hide serious concentration.
- To dey on call carry **mind cost even wit zero real page**; measure dis separately from
  general satisfaction.
- **Capacity planning and on-call load connect direct**; under-provisioned infrastructure
  generate more page and more burden.
- Use on-call data for **staffing and capacity decision**, never for individual
  performance evaluation.
- Sustainable on-call system **protect reliability imself**, since tired responder make
  slower, more error-prone decision.

## Reference and more tin to read

- *Site Reliability Engineering: How Google Runs Production Systems*, by Betsy Beyer, Chris
  Jones, Jennifer Petoff, and Niall Richard Murphy, eds. (on-call practice and sustainable
  operational load).
- *The Site Reliability Workbook*, by Betsy Beyer, Niall Richard Murphy, David K. Rensin,
  Kent Kawahara, and Stephen Thorne, eds. (practical on-call rotation design guidance).
- *The Burnout Challenge: Managing People to Avoid Burnout and Improve Wellbeing*, by
  Christina Maslach and Michael P. Leiter (organization causes and intervention for
  burnout, wey apply to on-call stress).
- *Seeking SRE: Conversations About Running Production Systems at Scale*, edited by David
  N. Blank-Edelman (practitioner view on sustainable operations practice).
