# 1.4 Metric governance and ownership

## Overview and why e matter

Metric wey no get owner na quarrel wey dey wait to happen. Two team compute
"active user" differently and waste one meeting dey reconcile number instead
of to manage di trend; dashboard tile wey nobody maintain quietly go stale for
months before anybody notice; metric wey dem first build for one team
diagnosis, anoda team carry am go use for purpose wey im original definition
dem never design to support. None of dis na measurement problem for
statistics sense. Na governance problem, and you fit solve am wit di same
discipline wey organization already dey apply to code: clear ownership,
documented [source of truth](https://en.wikipedia.org/wiki/Single_source_of_truth), and review process.

Governance no be bureaucracy for im own sake. Na wetin dey make metric
programme survive wen organization size touch am. One team fit keep im metric
definition for somebody head and correct drift through daily yarn.
Organization wey get plenty team, wey each dey produce and consume metric, no
fit. Without governance, definition dey drift quietly, metric dey multiply
without anybody prune dem, and by di time leadership notice say two report no
agree, di cost to reconcile dem don already pay many times over for wasted
meeting and trust wey wear.

For enterprise and gofament organization, governance carry extra weight
because metric dey more and more feed decision wey get real consequence,
budget sharing, public performance report, vendor contract, wey go live pass
any one pesin wey build di original dashboard. Metric charter wey survive staff
turnover, wey any new team member fit read and understand, na wetin dey keep
organization number mean di same tin five years from now like dem mean today.

## Main prinsipol dem

- **Every metric get exactly one owner.** Shared ownership na no ownership;
  wen everybody own definition, nobody dey maintain am.
- **Metric get one source of truth.** Two system wey compute di same metric
  differently na governance failure wey dey wait to show.
- **Governance dem write down, no be tribal knowledge.** Metric charter wey
  live only for somebody memory no go survive wen dem leave.
- **Retirement important like adoption.** Healthy metric programme dey prune
  on purpose as e dey grow.
- **Governance dey scale wit consequence, no be wit number of metric.** Metric
  wey dey feed public report need heavier governance pass one wey single team
  dey use debug im own sprint.

## Wetin we advise

### Write metric charter for every metric set wey cross team boundary

**Metrics charter** na short, living document wey state one metric set
purpose, im clear non-goal (topik 1.1 diagnosis-versus-evaluation difference
belong here), each metric owner and source of truth, and review schedule. Keep
am to one page. Di [metrics-charter-example.md](../eksampol-dem/metrics-charter-example.md) file for dis book
companion repository show di shape. Charter wey short like dis pipol go read;
charter wey spread turn policy document pipol no go read.

### Assign named owner to every metric, no be team

"Di platform team own dis metric" dey spread responsibility until nobody
really maintain am. Call name of one pesin or one specific, accountable role.
Dat owner responsible to make di metric definition stay correct, im
instrumentation stay healthy, and to ansa di kweshon "why dis number look
wrong" wen e come, as e must. Ownership fit and suppose rotate as pipol change
role, but di charter must always name current owner, never leave di field
empty.

### Set one source of truth per metric and ban parallel computation

Wen two system compute metric wey get same name differently, for eksampol one
team "active user" dey count login and anoda dey count API call, di
disagreement wey result cost far more for reconciliation meeting pass wetin e
for cost to gree on one source of truth up front. Name di authoritative system
for each metric inside di charter, and treat any oda computation of di same
metric as either bug to fix or metric wit different name to rename.

### Build retirement review into di governance schedule

Metric programme wey only dey add metric dey pile dashboard bush wey nobody
fit act on (topik 1.1). For every governance review, alongside to propose new
metric, ask which existing ones never inform decision for di last two cycle and
dem be candidate for retirement. Retirement no be failure; na di same
discipline wey healthy codebase dey apply to dead code.

### Scale governance strictness to consequence, no be to volume

No be every metric need di same process. Metric wey one team invent to debug im
own sprint need almost no governance pass say di team know wetin e mean. Metric
wey dey feed executive scorecard, public performance report, or individual
compensation need documented definition, named owner, audit trail, and sign-off
before e go live. Match di weight of your process to di consequence if di
metric wrong, no be to how many metric dey exist.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| No formal governance | Fast, small overhead for small team | Definition drift; ownership spread; dashboard grow anyhow |
| Light charter per metric set | Cheap, easy to read, dey scale wit organization | Need discipline to keep am current; fit skip under deadline pressure |
| Heavy central metric governance board | Strong consistency, strong audit trail | Slow to approve new metric; fit turn bottleneck wey team waka round |
| Governance wey scale to consequence | Match effort to real risk | Need judgement to classify consequence correct; fit game by to reduce di stake |

Di main tension na **consistency versus speed**. Heavy central governance dey
produce trustworthy, consistent metric but e slow team down exactly wen e wan
instrument somtin quick to ansa urgent kweshon. Solve am by to scale
governance weight to consequence: make team instrument freely for dia own
diagnosis use, and require full charter, ownership, and sign-off discipline
only once metric cross team boundary or feed evaluation or public use.

## Kweshon to discuss wit your team

1. **Every metric wey cross team boundary get named owner, and dat owner go
   see imself as accountable if person ask today?** "Di platform team own am"
   no be ansa; one specific pesin or role na ansa. Audit your cross-team metric
   and check whether di named owner, if e even dey, really know say e hold dat
   responsibility.

2. **Where we dey currently compute metric wit same name two different way, and
   how much time we don spend to reconcile di disagreement?** Dis na one of di
   most expensive and most common governance failure for big organization, and
   documented single source of truth fit prevent am completely. Bring real
   eksampol if you get one and trace im cost.

3. **When we last retire metric, and wetin trigger dat decision?** Organization
   wey only fit describe how e dey add metric, never how e dey remove dem, dey
   pile dashboard debt. If you no fit remember any retirement, dat absence na
   di ansa to dis kweshon.

4. **Our governance process dey proportional to consequence, or every metric
   dey pass di same weight of review no matter di stake?** Governance wey too
   heavy on low-stake team metric slow work for no safety benefit; governance
   wey too light on metric wey feed public report or compensation decision na
   real risk. Map your current metric by consequence and check di process
   weight against am honestly.

5. **Wetin happen to metric ownership wen pesin wey build am change role or
   leave?** Metric charter wey dey only for one pesin head go disappear wit
   dem. Test am by to pick one metric and ask whether new hire fit, from
   written documentation alone, understand im definition, source of truth, and
   purpose.

6. **How we go know if metric definition don change quietly?** Change to how
   dem compute number, without change to im name or note for im history, e
   almost invisible until somebody compare old and new data and find
   discontinuity wey dem no fit explain. Discuss whether your metric carry any
   kind change log today.

## How e be for different sector

**Startup.** Formal governance usually too much for five-pesin team where
everybody already know wetin every number mean. Di one discipline wey worth to
adopt early anyway na to name one single owner per metric for writing, because
e cost almost notin and prevent confusion as di first few hire join and start
to ask wetin number mean.

**Small business.** Governance here mostly mean to choose, and stick wit, one
tool as source of truth for each metric instead of to let spreadsheet and
platform built-in dashboard quietly diverge. Write di charter as one shared
document, even informal one, so new employee fit find out wetin number mean
without ask around.

**Enterprise.** Na here governance dey earn im keep. Standardize definition
across business unit, require charter for anytin wey dey feed executive
scorecard, and build retirement review into recurring governance schedule,
because dashboard bush for dis size dey turn expensive fast, both for
maintenance cost and for di loss of credibility wen two division report
contradicting number for di same tin.

**Gofament.** Governance here often get law or audit side: published
performance measure fit need satisfy statutory reporting requirement, and
change to definition fit get real political consequence. Document method
publicly, freeze definition across reporting period unless di change itself
get public justification, and treat independent audit of di metric definition,
no be only im current value, as standing governance practice.

## Eksampol dem

**Enterprise.** One multinational software company discover, during
post-acquisition integration, say im two biggest business unit define
"deployment frequency" differently: one dey count every push to staging
environment, di oda dey count only production release. Leadership don dey
compare di two unit delivery performance for pass one year wit number wey no
really comparable. Di fix na company-wide metric governance board wey publish
one glossary of metric definition (dis book topik 9.2 mirror am), require every
team to certify say dem comply, and retire di confusing local definition inside
one quarter.

**Gofament.** One national statistics office wey responsible to publish
digital-service performance dashboard find say change for how dem calculate
"resolved within SLA", wey engineering team make quietly to fix wetin dem see
as bug, don shift one headline compliance figure by several percentage point
with no public documentation of di change. Di office set formal change-control
process for any metric definition wey feed public report: proposed change need
documented reason, before-and-after comparison wey dem publish alongside di
change, and sign-off from named accountable official, to close di gap wey let
di earlier change pass without anybody notice.

## Business case: why, ROI, and TCO

Di return for governance na reconciliation cost wey you avoid. Every hour wey
dem spend for meeting where two team dey argue whose number correct na hour
wey disciplined governance, one source of truth, named owner, for prevent
completely. For enterprise scale, dis cost dey pile across plenty team and fit
chop one really serious share of leadership attention on problem wey one-page
charter per metric set for don avoid.

Di total cost of ownership of light governance practice, charter, named owner,
periodic review, small and mostly upfront. Di alternative, to discover one year
into major initiative say di number wey leadership don dey trust never
comparable, cost far more, both for wasted analysis and di damage to
credibility wen you dey correct public or internal record after di fact.

## Bad habit and trap dem

- **Team ownership instead of named-pesin ownership:** e spread accountability
  until nobody really maintain di definition.
- **Parallel computation of metric wit same name:** e guarantee say dem go
  disagree and reconciliation go expensive.
- **Charter wey dey only for pesin head:** e disappear di moment dat pesin
  change role.
- **Metric programme wey only dey add, never dey retire:** e produce dashboard
  bush wey nobody fit act on.
- **Same governance weight no matter di consequence:** e slow low-stake work
  and at di same time no protect high-stake public or compensation-linked metric
  enough.
- **Quiet definition change:** metric meaning shift wit no change log, and
  historical comparison quietly turn invalid.

## Maturity model

- **Level 1, Initiate:** Metric no get formal owner; definition dey live for
  individual memory and drift quietly across team.
- **Level 2, Develop:** Some team write informal documentation for dia own
  metric, but no shared charter format or cross-team consistency.
- **Level 3, Standardize:** Every metric wey cross team boundary get documented
  charter, named owner, and one agreed source of truth, wey dem enforce across
  di organization.
- **Level 4, Manage:** Recurring governance schedule dey review metric for
  whether e still relevant, retire di ones wey no dey earn dia keep, and track
  definition change wit visible history.
- **Level 5, Orchestrate:** Governance dey proportional to consequence,
  automated where possible (metric catalogue wey dey flag undocumented or
  unowned metric), and di organization fit show, anytime dem ask, di full
  provenance of any published number.

## Tin to yarn about

1. New hire fit find out, from documentation alone, wetin our three most important metric really mean?
2. Which of our metric two different system dey currently compute differently?
3. When we last retire metric, and how we decide to?
4. Our governance process heavy pass where consequence high pass, or e be di same everywhere?
5. Who own our organization single most consequential public-facing metric, by name?

## Main tin to carry go

- Every metric need **one named owner**, no be team, and **one source of
  truth**, no be parallel computation.
- Write short, living **metrics charter** for any metric set wey cross team
  boundary, wey state purpose, non-goal, ownership, and review schedule.
- **Retirement** important as governance discipline like adoption; prune on
  purpose.
- Scale governance strictness to **consequence**, no be number of metric:
  heavier process for public, evaluation, or compensation-linked metric.
- Metric definition fit drift quietly; track change wit visible history so
  trust for number fit survive staff turnover.

## Reference and more tin to read

- *Data Governance: How to Design, Deploy, and Sustain an Effective Data
  Governance Program*, by John Ladley (governance structure wey fit apply to
  metric programme).
- *Measuring and Managing Performance in Organizations*, by Robert D. Austin
  (organizational wahala around metric ownership and use).
- *Key Performance Indicators*, by David Parmenter (metric ownership,
  definition discipline, and review schedule).
- U.S. Government Accountability Office (GAO) guidance on performance
  measurement and di GPRA Modernization Act: public-sector metric governance
  and change control.
