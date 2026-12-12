# 1.1 Why measure software engineering

## Overview and why e matter

Software engineering no gree make pipol measure am di way manufacturing
dey gree. Factory line dey produce unit wey be di same, so to count dem tell
you real tin. Software work dey produce one-of-one tins under requirement
wey dey change everytime, so simple count, of commit, of line, of ticket wey
dem close, tell you almost notin about value wey dem deliver. Dat gap
between how hard e be to measure software work and di real need to know
whether e dey go well na where dis whole book dey live. Dis topik na about
to close dat gap honestly: no be to pretend say software work fit count like
widget, but to talk clear wetin measurement fit and no fit do for
engineering organization.

Measurement dey exist to ansa kweshon wey organization no fit ansa wit
confidence any oda way: our delivery dey fast or slow pass before, quality
dey improve or dey spoil, engineer dem dey burn out, dis investment dey pay.
Without metric, di person wey talk wit confidence pass for room go ansa di
kweshon, usually di most senior or di one wey sabi convince pipol, and dat
ansa dey wrong well well. [Software engineering](https://en.wikipedia.org/wiki/Software_engineering)
team wey skip measurement no dey avoid judgement about dia own performance.
Dem just dey make di judgement wit vibes, story, and wetin happen last
instead of evidence.

For big team, dis one no be nice-to-have again, e don turn structural. Team
of six fit share one picture of how tins dey go through daily yarn.
Department of six hondred, wey spread across time zone and business unit, no
fit. For dat level, one shared set of number wey pipol trust na di only
practical tin wey fit replace di informal awareness wey small team dey get
free. Enterprise leadership need metric to share investment across plenty
team wey dey fight for di same budget. Gofament engineering organization
need metric to show lawmaker and di public say di money wey dem approve
produce real capability, no be only activity. For both place, "we work hard"
no be evidence; number wey you fit defend na evidence.

## Main prinsipol dem

- **Measure to learn, no be to judge.** Di main purpose of engineering
  metric na to inform decision, no be to score person or team.
- **Number wey no get decision attached na decoration.** If no reading of
  metric go change wetin you do next, e no belong for dashboard.
- **Measurement na means, no be di goal.** Di goal na beta software, wey
  sustainable team dey deliver more reliably. Metric dey only to serve dat
  goal.
- **Every metric get cost.** Instrumentation, review time, and di risk say
  e go twist behaviour wey topik 1.2 cover all dey cost somtin. Metric gats
  earn dat cost back.
- **Silence sef na decision.** To choose say you no go measure somtin na
  choice wey get consequence, no be neutral default.

## Wetin we advise

### Start from di decision, no be from dashboard

Before you instrument anytin, call di name of di decision wey di metric go
inform. "We wan know whether our new deployment pipeline reduce incident
rate" na kweshon wey get decision shape; "make we track everytin wey di tool
fit export" no be am. To work backwards from decision dey keep di metric set
small and dey keep every tile defendable wen person ask why e dey there. If
you no fit call di decision wey metric go inform, no build am yet. Topik 1.3
go deep pass on di outcome-pass-output version of dis discipline.

### Separate diagnosis use from evaluation use

Metric wey dem use to diagnose system problem (why our lead time dey creep
up) dey behave completely different from di same metric wey dem use to judge
person or team (whose lead time bad pass). Di first one dey invite
investigation and improvement. Di second one dey invite hiding and gaming,
because now di number get reputation or money consequence attached. Decide
clear, for writing, which use metric dey for, and never let diagnosis metric
slide into evaluation use without you sit down reconsider di risk. Dis
difference dey come up again and again for dis book and dem formalize am
inside di non-goals section of di metric charter wey topik 1.4 describe.

### Treat measurement as hypothesis, no be fact

Metric na proxy for somtin wey you really care about, no be di tin itself.
Deployment frequency na proxy for delivery capability, no be delivery
capability itself. Treat every metric as hypothesis wey dey under test all
di time: dis number still dey follow di tin we care about, abi di world don
move leave di proxy behind? Revisit dat kweshon for fixed schedule instead
of to assume say metric wey dem choose well two years ago still be good
choice today, especially as tooling, team structure, or (see Part 7) di
nature of di work itself dey change.

### Make di absence of measurement visible

For big organization, di riskiest gap no be bad metric, na area wey nobody
dey measure at all because e hard to instrument: developer experience,
cross-team dependency friction, how institutional knowledge dey wash away.
Call dis gaps name clear for your metric charter instead of to let dem stay
invisible by default. Organization wey know wetin e no dey measure, and why,
dey far stronger pass one wey don quietly forget say dat area dey.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Heavy instrumentation, plenty metric | Wide visibility, blind spot small | Dashboard tire pipol, more room for gaming, maintenance cost high |
| Small, decision-driven metric | Focus, overhead low, every metric defendable | Risk say you go miss problem wey dey outside di set wey you choose |
| Metric for diagnosis only | E encourage honest report and investigation | Leadership fit still use dem informally to judge |
| Metric wey tie to individual evaluation | E feel accountable, easy to explain to executive | Strong reason to game; e damage trust; usually e measure di wrong tin |

Di main tension na **coverage versus focus**, and **diagnosis versus
judgement** dey sharpen am. If metric too small you go get blind spot wey go
show only as crisis; if e too plenty nobody fit act on any of dem, while
every one wey you attach evaluation weight to dey invite twisting. Solve am
like dis: start small and decision-driven, add metric only wen one specific,
named decision need am, and defend di diagnosis-only boundary clear inside
di governance work of topik 1.4 instead of to let am wear away by default.

## Kweshon to discuss wit your team

1. **For each metric for our current dashboard, which decision good reading
   and bad reading go each trigger?** If both reading lead to di same
   action, or to no action at all, di metric na decoration. Waka your
   dashboard tile by tile and force honest ansa for each one. Dis exercise
   dey often cut bloated dashboard into half for one sitting, because most
   of di bush dey gather from metric wey nobody ever remove instead of
   metric wey person add on purpose for reason wey still hold.

2. **Which of our metric we dey use for diagnosis, and which one don quietly
   turn evaluation?** Metric wey dem build to understand system constraint
   fit drift into tin dem dey use rank team or individual without anybody
   decide am on purpose, often through one side comment for review meeting
   wey turn habit. Once dat drift happen, di number no be trustworthy again,
   because pipol now get reason to make am look good instead of make am
   correct. Write every metric intended use down and check wetin dey happen
   now against am.

3. **Wetin we no dey measure because e hard to instrument, and wetin dat gap
   dey cost us?** Di most dangerous blind spot na di ones wey never reach
   dashboard exactly because dem no gree easy measurement: cross-team
   dependency friction, how institutional knowledge dey wash away, or how
   fragile workaround dey quietly pile up. Bring list of tins wey everybody
   dey worry about for private but nobody dey track, and tell di truth why.

4. **If we delete dis metric tomorrow, who go notice, and wetin dem go
   lose?** Metric wey nobody go miss na metric wey no dey inform any
   decision. Dis kweshon dey expose vanity tile wey survive just because of
   inertia. For big organization wey get plenty team dashboard, dis pruning
   discipline matter as much as di discipline of to add new metric in di
   first place.

5. **How much each metric for our dashboard really cost to produce and
   maintain, including engineering time behind di instrumentation?** Metric
   no be free. Pipeline, dashboard, and di review time wey dem spend discuss
   number all carry cost wey dey repeat, and e easy to underestimate am
   because e spread across many small task instead of one line wey you fit
   see. Bring your real instrumentation and maintenance effort and weigh am
   against di decision value from kweshon 1.

6. **Where measurement don turn replacement for judgement, and where
   judgement don turn replacement for measurement?** Both failure dey real.
   Team wey hand every decision give dashboard go lose di context judgement
   wey dey catch wetin di number miss; team wey ignore di data wey dey
   because of di loudest voice for room go repeat di same problem wey dis
   topik open wit. Di goal na metric wey inform judgement, no be metric wey
   replace am.

## How e be for different sector

**Startup.** Wit handful of engineer, most of wetin dis topik warn about,
drift go evaluation use, blind spot, dashboard wey bloat, easy to avoid
because everybody dey talk every day. Di risk na di opposite one: to skip
measurement completely because e feel like overhead wey di team no fit
afford. Pick two or three decision-shaped kweshon (we dey ship fast enough,
quality dey hold) and instrument only dose ones.

**Small business.** If you no get platform or data team, lean on wetin your
existing tool dem already dey report instead of to build custom
instrumentation. Payment processor dashboard, support tool response metric,
and your CI provider build history usually cover di decision dem wey matter
pass. No let temptation carry you buy special engineering analytics platform
before you don prove say you go act on wetin e tell you.

**Enterprise.** Di main risk na metric wey drift quietly from diagnosis to
evaluation use as dem roll up through management layer, and dashboard wey
dey grow anyhow because nobody own di job of to prune am. Governance (topik
1.4) no be optional for dis size. Standardize definition across business
unit, and build regular retirement review inside di metric programme itself.

**Gofament.** Metric here often carry law or budget weight, and dat one
raise both di value of to get am right and di cost of to get am wrong. Number
wey you report to lawmaker or oversight body need documented method, stable
definition across reporting period, and honesty about wetin e no fit do.
Treat "we no dey measure dis one currently" as ansa wey you fit need defend,
no be private failure wey you go hide.

## Eksampol dem

**Enterprise.** One global insurance company engineering organization don
grow pass sixty scrum team, each wit im own informal dashboard, none fit
compare wit any oda one. Leadership no fit ansa basic kweshon: which of our
ten strategic platform investment dey actually deliver faster software. Di
fix no be more metric, na fewer, beta one: di organization define one
shared, decision-driven core of DORA metric (topik 2.10) wey dem compute di
same way everywhere from di same pipeline data, retire forty team-specific
dashboard, and finally fit compare investment area on common basis inside two
quarter.

**Gofament.** One national tax agency digital service team get request from
oversight committee to show di return on one multi-year modernization
programme. Di team existing metric all dey internal and activity-based:
story point wey dem complete, sprint wey dem close. None of am ansa di
committee real kweshon. Di team build small set of outcome metric instead,
median time to resolve citizen filing issue, digital channel adoption rate,
and escaped defect rate for di new system, and dem report dem every quarter
wit documented method. Di committee kweshon shift from "prove say you dey
work" go "how we go copy dis for di next agency," and dat na di outcome wey
metric set wey dem choose well suppose produce.

## Business case: why, ROI, and TCO

Di return for deliberate measurement na decision quality. Organization wey
fit talk, wit evidence, "our lead time improve 30% after di platform
investment" fit defend dat investment, repeat wetin work, and stop wetin no
work. Organization wey dey rely on story no fit do any of dat wit
confidence, and e go end up argue di same matter every budget cycle because
nobody fit point to number wey both side trust.

Di cost of measurement no be di dashboard. Na di discipline wey no dey end:
instrumentation, definition maintenance, and di periodic pruning wey dis
topik advise. Dat total cost of ownership real but e small compare to di
cost of di alternative, wey be big organization wey dey make
multi-million-dollar technology decision based on who argue most sweet for
room. Di return on metric programme no be di metric dem; na di decision wey
dem make beta because of dem.

## Bad habit and trap dem

- **To measure everytin wey di tool export:** e turn dashboard into noise and
  invite gaming for big surface wey no get matching decision value.
- **Metric wey no get named decision:** decoration wey cost maintenance
  effort and no tell anybody anytin wey dem fit act on.
- **Quiet drift from diagnosis use to evaluation use:** di fastest way to
  destroy trust for number.
- **To treat metric as fact instead of hypothesis:** proxy wey correct two
  years ago fit wrong today, and nobody dey check.
- **To confuse absence of bad number wit presence of good one:** metric wey
  you never look no fit tell you say anytin wrong.
- **To build measurement capability before you decide wetin to decide:**
  instrumentation wey dey find kweshon dey waste real engineering time.

## Maturity model

- **Level 1, Initiate:** Metric, if e dey at all, na ad hoc, personal to who
  build am, and nobody fit talk which decision any of dem inform.
- **Level 2, Develop:** Basic set of metric dey for some team, mostly copied
  from framework or tool default, without clear link back to decision.
- **Level 3, Standardize:** Every metric wey dem track get documented purpose
  and clear diagnosis-versus-evaluation classification, wey dem apply the
  same way across di organization.
- **Level 4, Manage:** Dem dey review metric for fixed schedule against di
  decision wey dem inform; dem retire metric wey no dey earn im keep again,
  and dem measure di whole set for cost as well as value.
- **Level 5, Orchestrate:** Measurement na living capability: di organization
  dey find im own blind spot regularly, test whether im proxy still follow
  reality, and treat di metric programme itself as somtin to improve, no be
  only to maintain.

## Tin to yarn about

1. Which metric for our dashboard we go struggle pass to justify if person ask today?
2. Which decision we don make for di last quarter wit metric, instead of opinion?
3. Where for our organization diagnosis metric don quietly turn evaluation?
4. Wetin we dey fear to measure, and why?
5. If our metric programme disappear tomorrow, which decision go worse?

## Main tin to carry go

- Measurement dey exist to serve **decision**, no be to exist for im own
  sake; metric wey no get decision attached na decoration.
- Keep **diagnosis** use separate from **evaluation** use, for writing, and
  watch for quiet drift between dem.
- Treat every metric as **hypothesis** about wetin e represent, no be settled
  fact, and revisit dat hypothesis for schedule.
- Silence, to choose not to measure somtin, sef na decision wey get
  consequence; make blind spot visible instead of to let dem stay invisible
  by default.
- Di total cost of metric programme real; weigh am clear against di decision
  value wey each metric dey give.

## Reference and more tin to read

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (di research foundashon for outcome-based
  engineering measurement).
- *How to Measure Anything*, by Douglas W. Hubbard (general framework to
  quantify tins wey look like dem no fit measure).
- *Measuring and Managing Performance in Organizations*, by Robert D. Austin
  (di foundashon analysis of di dysfunction wey measurement fit bring enter
  organization).
- *Thinking, Fast and Slow*, by Daniel Kahneman (di mind bias wey make
  judgement wey nobody help be unreliable replacement for measurement).
- Google DevOps Research and Assessment (DORA) programme, [dora.dev](https://dora.dev/) (di
  State of DevOps research wey still dey go, wey dis book dey draw from
  everywhere).
