# 3.1 The SPACE framework

## Overview and why e matter

Di [SPACE framework](https://queue.acm.org/detail.cfm?id=3454124), wey dem publish for 2021 by researcher Nicole Forsgren,
Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck, and Jenna
Butler, dem build to ansa one specific problem: single-number
[developer productivity](https://en.wikipedia.org/wiki/Productivity) metric, line of code, commit count, story point, dey too
easy to game and dey routinely mislead. SPACE propose to measure across five
dimension instead: **Satisfaction and well-being**, **Performance**,
**Activity**, **Communication and collaboration**, and **Efficiency and flow**.
No single letter dem mean make e stand alone; di framework real contribution na di
discipline to hold all five for view together, so team no fit look productive for
one axis while dem quietly damage anoda.

Dis matter because developer productivity no be one tin. Team fit dey very active
(plenty commit, plenty pull request) while dem dey perform poorly (di work no move
di outcome wey matter). Team fit perform well for short term while satisfaction
dey crash, leading indicator of di attrition and quality collapse wey go show
months later. SPACE insight, wey build direct on dis book topik 1.2 and topik 1.3,
be say any one of dis dimension, wey dem pursue as standalone target, go get gamed
at di expense of di odas, and di framework dey specifically to make dat trade-off
visible before e do real damage.

For big team, SPACE give leadership shared vocabulary for conversation wey
otherwise default to whichever dimension easiest to measure, almost always
activity. Enterprise organization wey dey compare productivity across many team
need framework wey resist di pull toward to count commit; gofament organization
wey face recruitment and retention pressure for competitive labour market need
satisfaction and well-being data as seriously as dem need delivery data, because
to lose experienced engineer to burnout cost far pass wetin any one sprint output
ever save.

## Main prinsipol dem

- **No single SPACE dimension dey trustworthy alone.** Di framework value come
  specifically from to measure several together.
- **At least one metric from at least three dimension, wey mix subjective and
  objective source, na di minimum for balanced picture.** Metric set wey dem draw
  entirely from one dimension or one data type no really dey use SPACE.
- **Activity na di dimension most prone to misuse as standalone proxy.** E easiest
  to measure and represent real value least by imself.
- **Team-level and individual-level measurement need different treatment.** SPACE
  dem design mainly for team and system-level insight, no be for individual
  scorecard.
- **Di five dimension dey interact.** Change wey improve one fit spoil anoda, and
  di framework dey to catch dat trade-off.

## Wetin we advise

### Build your metric set from at least three dimension before you trust am

No adopt SPACE by to pick one favourite dimension, usually activity or
performance, and call am done. Deliberately select at least one metric from at
least three of di five dimension, mix objective instrumentation (topik 1.5) wit
subjective survey data (topik 3.7), before you present any conclusion about team
productivity. Dis minimum composition na wetin stop SPACE from collapsing back into
di single-proxy problem wey dem design am to solve.

### Treat activity metric as context, never as di headline

Commit count, line of code, and pull request count na legitimate SPACE
activity-dimension data, but dem never suppose be di primary or only metric wey
you present about team productivity. Use activity data to give context for di oda
dimension, for eksampol to notice say drop in activity happen same time as rise in
satisfaction because di team finally get room to pay down technical debt, instead
of as independent verdict. Topik 3.4 cover dis dimension specific risk deep.

### Apply SPACE at team and system level, no be individual level

SPACE original research and im later industry adoption both treat di framework as
lens to understand team and organization productivity, no be as individual
performance scorecard. To apply SPACE dimension to rank individual, especially di
activity dimension, recreate exactly di gaming risk wey topik 1.2 warn about and
misapply framework wey dem never validate for dat use.

### Watch for trade-off between dimension, no be only movement inside one

Di framework real diagnosis power come from to watch how dimension dey move
compare to each oda. Performance metric wey dey rise beside satisfaction wey dey
drop na warning sign worth to investigate quick, fit indicate pace wey no
sustainable. Activity metric wey dey rise beside flat or falling performance
suggest busywork instead of real progress. Review all five dimension together on
fixed schedule specifically to catch dis cross-dimensional pattern, no be only to
check each number alone.

### Mix schedule well across dimension

Some SPACE dimension dey change slow and best to measure from time to time
(satisfaction, usually quarterly survey cycle); odas dey change quick and benefit
from more frequent, automated tracking (activity, efficiency and flow, both largely
instrumentable from existing system). Match your measurement schedule to each
dimension natural rate of change instead of to force every metric onto di same
reporting schedule.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Single-dimension metric set (usually activity) | Simple, cheap, familiar | Easy to game, miss di human cost of practice wey no sustainable |
| Full five-dimension SPACE adoption | Balanced, resist single-axis gaming, catch trade-off | Need more instrumentation and survey investment |
| Team-level SPACE application | Match di framework validated use, protect individual from misapplication | No fit ansa individual-level kweshon wey leadership sometimes want |
| Individual-level SPACE application | Feel more direct actionable to some manager | Misapply di framework; strong gaming and morale risk |

Di main tension na **measurement completeness versus cost and complexity**. Full,
balanced SPACE implementation need more instrumentation, more survey design effort,
and more discipline to review all five dimension together pass wetin simple activity
dashboard need. Solve am by to start wit truly minimal but balanced set, at least
one metric from at least three dimension, instead of either to skip di framework
discipline entirely or to try overwhelming, fully instrumented version of all five
dimension on day one.

## Kweshon to discuss wit your team

1. **Our current productivity metric set draw from at least three SPACE dimension,
   or activity data alone dey dominate am?** Audit your dashboard against di five
   dimension clear; most organization, if dem assess honestly, dey far more
   activity-heavy pass wetin dem realize.

2. **We don ever see one SPACE dimension improve while anoda quietly drop, and we
   notice am dat time?** Dis cross-dimensional trade-off na exactly wetin di
   framework dem design to catch. Look back over di last year for period wey
   delivery metric improve and ask wetin satisfaction or well-being data show for di
   same window.

3. **SPACE data ever dem use, even informally, to evaluate or compare individual
   instead of team?** Dis misapply di framework and invite gaming. Be honest about
   how dem actually discuss dis metric for practice, no be only how di policy talk say
   dem suppose use am.

4. **How we go notice if team improve im performance metric at di cost of pace wey
   no sustainable?** Without satisfaction and well-being data wey dem review beside
   performance data, dis kind trade-off invisible until e show as attrition or quality
   collapse months later.

5. **Wetin be our measurement schedule for each of di five dimension, and e match how
   quick each dimension really dey change?** Quarterly satisfaction survey wey pair
   wit real-time activity data na reasonable difference in schedule; di same schedule
   wey dem apply to all five without think no be.

6. **If new engineering manager join tomorrow and look only our dashboard, dem go get
   balanced picture of team productivity, or one wey lean?** Dis na practical test of
   whether your metric set really achieve SPACE balance, or whether e only dey wave
   at di framework while e remain activity-dominated for practice.

## How e be for different sector

**Startup.** Full five-dimension implementation usually too much for handful of
engineer wey dey talk every day and fit feel satisfaction and collaboration health
direct. Di one habit worth to adopt early na to resist di pull toward activity-only
metric as di team start to grow pass di size where informal awareness cover
everytin.

**Small business.** Without special people-analytics function, keep am simple: pair
any delivery data wey you already get (topik 2.10) wit short, informal, regular
check-in on satisfaction, even simple one-kweshon pulse survey. Dat minimal pairing
already capture di framework core discipline far beta pass activity-only dashboard.

**Enterprise.** Na here di full framework dey earn im complexity. Standardize
balanced SPACE metric set across team so leadership fit compare productivity fairly
instead of to default to whichever team get di most impressive-looking commit graph,
and invest for di survey infrastructure wey topik 3.7 cover to make satisfaction and
collaboration data as reliable as di objective instrumentation.

**Gofament.** Recruitment and retention pressure, especially where public-sector pay
no fit always compete wit private-sector offer, make satisfaction and well-being data
truly strategic matter, no be soft add-on. Treat SPACE as serious as delivery metric
for workforce planning and budget justification, since di cost to lose experienced
engineer to burnout dem measure in months of institutional knowledge wey replacement
no fit supply quick.

## Eksampol dem

**Enterprise.** One software company engineering leadership don dey track commit count
and story point wey dem complete as dia primary productivity signal for years. After
dem adopt fuller SPACE metric set, including quarterly satisfaction survey and
collaboration-network analysis (topik 3.5), leadership discover say di team wit di
highest activity number also get di lowest satisfaction score and di highest voluntary
attrition rate over di next year. Di activity number alone don dey actively mislead;
di fuller picture lead to deliberate reduction for dat team workload at once (topik
2.5 WIP prinsipol wey dem apply at human level) and measurable recovery for both
satisfaction and, later, sustainable performance.

**Gofament.** One national digital service agency, wey dey compete for engineering
talent against private-sector salary wey e no fit match, adopt balanced SPACE metric
set specifically to make di case for non-money retention investment: beta tooling,
protected focus time, and less process friction. Satisfaction survey data wey combine
wit efficiency and flow metric (topik 3.6) show say interruption frequency, no be pay,
na di strongest predictor of intent-to-leave for exit interview data. Di agency later
investment for protected focus-time policy, justified direct by dis SPACE data,
correlate wit measurable improvement for retention over di next eighteen months.

## Business case: why, ROI, and TCO

Di return to adopt SPACE fully na attrition wey you avoid and burnout-driven quality
collapse wey you avoid, both of dem far more expensive pass di framework
instrumentation cost. Activity-only metric set fit look excellent for one or two year
right until di human cost catch up at once, at which point di cost to replace lost
expertise and rebuild team health pass far any productivity gain wey di narrow metric
set ever appear to show.

Di total cost of ownership include survey infrastructure (topik 3.7) and di discipline
to review all five dimension together instead of to default to whichever easiest. Dat
cost truly worth to pay: di enterprise eksampol above show real, discoverable pattern,
high activity wey cover high attrition risk, wey narrower metric set go never surface
until di damage don already happen.

## Bad habit and trap dem

- **To adopt SPACE only for name while you remain activity-dominated for practice:** di
  most common way e dey fail, and e spoil di framework whole purpose.
- **To apply SPACE dimension to individual scorecard:** e misapply framework wey dem
  validate for team and system-level insight.
- **To review dimension alone instead of to watch for cross-dimensional trade-off:** e
  miss di pattern SPACE dem design specifically to catch.
- **To force every dimension onto di same measurement schedule:** waste effort on
  dimension wey change slow and under-measure ones wey change quick.
- **To treat one satisfaction survey score as enough without objective data:** e lose
  di balance between subjective and objective source wey di framework call for.
- **To ignore worsening trend for one dimension because anoda look good:** di exact
  failure di framework cross-dimensional discipline dey to prevent.

## Maturity model

- **Level 1, Initiate:** Productivity dem measure through activity metric alone, wit no
  satisfaction, collaboration, or efficiency data wey dem collect.
- **Level 2, Develop:** Some extra dimension dem measure informally, but no consistent
  cross-dimensional review and no minimum-composition standard.
- **Level 3, Standardize:** Balanced metric set wey draw from at least three SPACE
  dimension dem apply consistently at team level across di organization.
- **Level 4, Manage:** All five dimension dem review together on regular schedule,
  cross-dimensional trade-off dem actively investigate, and di framework inform real
  staffing and process decision.
- **Level 5, Orchestrate:** SPACE data direct shape workforce planning and retention
  investment, and di organization fit point to specific intervention, wey
  cross-dimensional pattern inform, wey measurably improve both delivery and developer
  well-being together.

## Tin to yarn about

1. Which SPACE dimension we under-measure pass for our current metric set?
2. We don ever see team activity rise while satisfaction quietly drop?
3. How we go catch team wey dey trade long-term sustainability for short-term output today?
4. Any SPACE-side data currently dem use to evaluate individual instead of team?
5. How truly balanced productivity dashboard go look for us, for real?

## Main tin to carry go

- SPACE span five dimension, **Satisfaction and well-being, Performance, Activity,
  Communication and collaboration, and Efficiency and flow**, and none of dem by
  imself dey trustworthy.
- Build metric set from **at least three dimension**, wey mix objective and
  subjective data source.
- Treat **activity metric as context**, never as di headline productivity signal
  (topik 3.4).
- Apply SPACE at **team and system level**, no be as individual scorecard.
- Review dimension together, watch for **cross-dimensional trade-off**, no be only
  movement inside any single one.

## Reference and more tin to read

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021): di original SPACE framework paper.
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (di research foundashon wey e share wit di DORA
  metrics).
- *Peopleware: Productive Projects and Teams*, by Tom DeMarco and Timothy
  Lister (di classic case to treat developer productivity as human kweshon, no
  be purely mechanical one).
- *Drive: The Surprising Truth About What Motivates Us*, by Daniel H. Pink
  (motivation research wey relevant to satisfaction and well-being measurement).
