# 2.8 Lean value stream metrics

## Overview and why e matter

Every metric wey dis part don cover so far, flow time, flow load, cycle time,
utilization, come from far older toolkit: di five baseline measurement of
classical **[Lean](https://en.wikipedia.org/wiki/Lean_manufacturing)** value stream mapping, wey dem develop for Toyota and spread go
manufacturing, operations, and service delivery long before software adopt dem.
**Lead time (LT)** na di total clock time from wen dem request work to wen dem
deliver am. **Process time (PT)** na di real hands-on time wey dem spend to work
on one unit. **Cycle time (CT)** na di average time to complete one node or phase
inside di stream. **Percent complete and accurate (%C/A)** na di percentage of
unit wey downstream team fit process without need rework. **Takt time** na di
maximum acceptable time to complete one unit to match customer demand clean.

Dis topik dey because software engineering no invent dis idea, e borrow dem, and
di borrowing sometimes reuse di same word for tin wey differ small. Dis book own
cycle time (topik 2.6) measure change engineering stage specifically, coding,
review, test, deploy, while Lean classical CT na di more general "average time per
node" wey apply to any process. Flow time (topik 2.4) na dis book name for wetin
Lean call lead time. To know di mapping matter because reader wey come from Lean
Six Sigma background, common for manufacturing, logistics, healthcare, and
gofament operations, go use dis exact term wit dia original meaning, and software
team wey no speak di same language lose easy, evidence-backed bridge to colleague
outside engineering.

For big team, %C/A na dis topik most underused metric. E capture somtin wey di flow
metric for topik 2.3 and 2.4 no capture: how much of wetin one stage produce really
usable by di next stage without make dem send am back. Roll am up across
multi-stage value stream, idea wey manufacturing call **rolled throughput yield**,
%C/A show how rework dey pile up invisibly across handoff, pattern wey enterprise
organization wit long, multi-team pipeline and gofament programme wit plenty
approval gate dey especially prone to and rarely measure direct.

## Main prinsipol dem

- **Dis five metric old pass software and dem apply beyond am.** Dem be di common
  vocabulary wey stakeholder wey get Lean Six Sigma training, common for big
  enterprise and gofament operations, already speak fluent.
- **Clash of terminology real and worth to call name clear.** Dis book cycle time
  (topik 2.6) and Lean classical CT related but no be identical; document di mapping
  so cross-functional talk no go quietly pass each oda.
- **%C/A must dey rolled up across every stage, no be measured once at di end.**
  Rework wey enter early for stream and dem catch late invisible to metric wey dem
  measure only at final delivery.
- **Takt time reframe capacity planning around demand, no be effort.** Di kweshon
  shift from "how fast we fit go" to "how fast we need to go," wey connect direct to
  utilization (topik 2.7) and flow load (topik 2.4).
- **Dis na diagnosis metric, no be vanity metric.** Each one dey to ansa specific
  operational kweshon, no be to produce impressive number for dashboard.

## Wetin we advise

### Map your value stream wit all five Lean metric before you adopt software-specific framework

Compute lead time, process time, cycle time, %C/A, and takt time for
representative sample of work wey dey move through your value stream before you
put di Flow Framework own metric (topik 2.3 and 2.4) on top. Dis give you baseline
wey any Lean Six Sigma-literate stakeholder fit understand quick, and e often
surface di same wait-time dominance wey topik 2.5 describe, for vocabulary wey old
pass and go last pass any particular software framework.

### Roll up percent complete and accurate by multiplication across every stage

Measure %C/A for each stage separately, then multiply di stage-level percentage
together to get di value stream rolled throughput yield. Three stage wey each run
at 90% complete and accurate compound to about 73% overall, number wey no look
anytin like any single stage own report and usually be di more honest one. Dis
single calculation na di fastest way to show how much rework multi-stage pipeline
really dey absorb.

### Set takt time clear from real customer demand data, no be from capacity

Calculate takt time as available working time divide by customer demand over dat
period, on purpose independent of how fast your team fit work today. Compare your
measured process time and cycle time against dis number: process time comfortably
below takt time show healthy slack, while cycle time wey pass takt time na solid,
quantified evidence of capacity shortfall, no be just feeling say tins dey behind.

### Document di mapping between Lean term and dis book own vocabulary

Where your organization already run Lean Six Sigma programme outside software, or
where engineering dey report to leadership wey fluent for dat vocabulary, write di
mapping down clear for your metrics charter (topik 1.4): dis book flow time na Lean
lead time, dis book cycle time (topik 2.6) na specific application of Lean more
general CT, and dis book active time (topik 2.5) na Lean process time. Dis single
document prevent repeated, low-value argument about whose number "real."

### Use %C/A as guardrail beside flow velocity, no be as replacement

Pair rolled throughput yield wit flow velocity (topik 2.3) di same way dis book
pair every speed metric wit stability guardrail. Rising item count wit falling
rolled %C/A mean say di value stream dey deliver more unit wey increasingly need
rework later, exactly di kind speed-without-quality pattern wey topik 1.2 warn
every metric family to guard against.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Classical Lean metric only (LT, PT, CT, %C/A, takt time) | Universal vocabulary; e work across software and non-software team | No be software-specific; need translation for engineering-specific stage |
| Flow Framework metric only (topik 2.3, 2.4) | Purpose-built for software value stream and item-type visibility | Strange to Lean Six Sigma-trained stakeholder outside engineering |
| Both, wit clear mapping documented | Speak both vocabulary; strongest cross-functional bridge | Need di up-front discipline to write di mapping down and keep am current |
| %C/A measured only at final delivery | Simple, one number | E hide rework wey enter and dem catch earlier for di stream |

Di main tension na **universality versus specificity**. Classical Lean metric clear
instantly to anybody wit manufacturing, operations, or Six Sigma experience, but
dem no design dem wit software specific stage, code review, automated testing,
deployment approval, for mind. Solve am by to use di Lean metric as di shared
baseline vocabulary for cross-functional and executive talk, and di Flow Framework
own metric (topik 2.3 and 2.4) for di software-specific diagnosis work wey
engineering team dey do day to day.

## Kweshon to discuss wit your team

1. **We fit compute all five classical Lean metric for our value stream today, or we
   only get some of dem?** Most software team get flow time and cycle time
   equivalent but never calculate process time, %C/A, or takt time clear. Identify
   which of di five truly dey miss before you assume say di gap small.

2. **We don ever roll up %C/A across every stage of our value stream, or only measure
   am at final delivery?** One single end-of-stream measurement hide exactly di
   compounding rework wey dis topik rolled throughput yield calculation dem design to
   show. Try di roll-up calculation wit real data.

3. **We know our takt time, calculated from real customer demand, and how our
   measured cycle time compare to am?** Most team never make dis comparison clear,
   wey mean say capacity talk remain story instead of number.

4. **If Lean Six Sigma-trained stakeholder from outside engineering ask about our
   cycle time, we go dey sure say we mean di same tin like dem?** Dis book cycle
   time (topik 2.6) and Lean classical CT related but no be identical. Discuss
   whether dat difference don ever cause real misunderstanding for your
   organization.

5. **Our rolled throughput yield don ever be meaningfully lower pass any single
   stage own reported %C/A?** If you never calculate di roll-up, discuss wetin you
   expect to find and then check am against real data.

6. **Our organization already dey run Lean or Six Sigma programme outside software
   wey we fit align wit instead of to maintain separate, disconnected vocabulary?**
   Many enterprise and gofament agency already get dis infrastructure; check whether
   engineering don ever really connect to am.

## How e be for different sector

**Startup.** Full Lean value stream mapping rarely worth di ceremony for dis size,
but takt time worth to understand informally: to know roughly how fast di team truly
need to move to match real customer demand, instead of arbitrary internal pace,
prevent both to overbuild capacity too early and to underbuild am once growth
arrive.

**Small business.** %C/A na di most immediately useful of di five metric here, since
e direct ansa "how much of wetin we ship gats redo," kweshon wey owner and small
team dey feel sharp without always get number join am. Track am informally for your
one or two critical process before you invest in anytin more elaborate.

**Enterprise.** Na here di classical Lean vocabulary dey earn im keep, because big
enterprise very often already run Lean Six Sigma programme for operations,
manufacturing-side division, or shared service, and engineering wey speak di same
language gain immediate, credible bridge to dose function instead of to justify
separate, software-only metric set from scratch.

**Gofament.** Gofament agency, especially dose wit root for regulatory,
manufacturing-side, or logistics function, often get existing Lean or
process-improvement mandate. To frame digital service value stream in di same
classical term, lead time, process time, %C/A, takt time, wey agency
process-improvement office already dey use often be di fastest way to secure real
institutional support for software modernization effort.

## Eksampol dem

**Enterprise.** One manufacturing company internal software division don struggle
for years to make operations leadership team wey fluent for Lean Six Sigma from di
factory floor take im engineering metric serious. To reframe di division delivery
pipeline using di same five classical metric, computing lead time, process time,
cycle time, %C/A, and takt time for im software value stream, immediately make di
division number clear to operations leadership for di first time. Rolled
throughput yield calculation across di pipeline four stage show real %C/A of 61%,
far below any individual stage own reported number, wey turn di evidence base for
rework-reduction initiative wey operations leadership fund inside di same quarter.

**Gofament.** One state transportation department digital permitting team, wey dey
report into agency wit long-standing Lean process-improvement office, never engage
dat office because im own metric use software-specific language wey di office no
sabi. After dem translate di permitting value stream into lead time, process time,
and %C/A, di process-improvement office identify say di team real limit no be
engineering speed but one downstream legal review stage wey dey run far below im
own effective takt time compare to permit demand, finding wey di office get di tools
to act on quick because e dey framed in familiar term.

## Business case: why, ROI, and TCO

Di return to adopt classical Lean vocabulary beside dis book software-specific metric
na credible, immediate bridge to process-improvement expertise and funding wey often
already dey somewhere else for big organization. Di manufacturing company eksampol
above, to secure rework-reduction funding di same quarter wey di reframing make di
case clear, na di pattern dis topik approach reliably produce: di insight no new, but
di vocabulary wey make am actionable for di correct audience new.

Di total cost of ownership low: dis five metric need no new instrumentation pass
wetin topik 2.4 to 2.6 don already collect, plus %C/A rework classification wey
usually be simple addition to existing defect and flow-item tracking (topik 2.2). Di
main investment na translation, to write down di mapping between dis book term and
Lean classical ones, wey pay for imself di first time e prevent cross-functional
misunderstanding.

## Bad habit and trap dem

- **To measure %C/A only at final delivery:** di gaming vector wey dey di heart of
  dis topik. Team fit report high final-stage %C/A while earlier stage quietly
  produce rework wey dem fix before anybody measure am, make di whole value stream
  look healthier pass as e be. Di guardrail na to roll %C/A up by multiplication
  across every stage, di rolled throughput yield calculation, and to audit each
  stage definition of "complete and accurate" from time to time so e no fit narrow
  quietly over time.
- **To assume say dis book cycle time and Lean classical CT mean exactly di same
  tin:** produce real cross-functional confusion wen di two vocabulary meet without
  documented mapping.
- **To set takt time from current capacity instead of real customer demand:** e spoil
  di purpose of di metric, wey na to show gap between demand and capacity, no be to
  confirm whatever pace already dey.
- **To treat classical Lean metric as old school once software-specific framework
  dem adopt:** e throway credible, evidence-backed bridge to process-improvement
  expertise wey fit already dey for di organization.
- **To ignore existing Lean Six Sigma programme somewhere else for di
  organization:** e lose funding, expertise, and institutional credibility wey to
  reframe delivery metric in shared language fit unlock.
- **To report %C/A without pair am against flow velocity:** e let rising throughput
  number hide falling rework rate, di same guardrail gap dis book warn against
  everywhere.

## Maturity model

- **Level 1, Initiate:** None of di five classical Lean metric dem compute; delivery
  dem discuss without reference to lead time, process time, or %C/A.
- **Level 2, Develop:** Lead time and cycle time dem track informally, but process
  time, %C/A, and takt time dem no calculate, and no mapping to dis book own
  vocabulary dey.
- **Level 3, Standardize:** All five classical metric dem compute consistently, and
  di mapping to dis book flow and cycle-time vocabulary dey documented for shared
  metrics charter.
- **Level 4, Manage:** Rolled throughput yield dem calculate across every stage of
  di value stream, and takt time dem compare against measured cycle time to quantify
  capacity gap clear.
- **Level 5, Orchestrate:** Di organization don connect im software delivery metric
  to existing Lean or Six Sigma programme somewhere else for di business, and fit
  point to specific investment or process decision wey dem make because di shared
  vocabulary make insight actionable to non-engineering audience.

## Tin to yarn about

1. We fit compute lead time, process time, cycle time, %C/A, and takt time for our value stream today?
2. Wetin our rolled throughput yield go be if we multiply every stage %C/A together?
3. Our organization already dey run Lean or Six Sigma programme wey we never connect engineering metric to?
4. How our measured cycle time compare to our takt time, calculated from real customer demand?

## Main tin to carry go

- Di five classical Lean metric, **lead time, process time, cycle time, percent
  complete and accurate, and takt time**, old pass software and dem remain di common
  vocabulary of Lean Six Sigma-trained stakeholder.
- Dis book own **flow time and cycle time map onto, but no be identical to**, Lean
  lead time and classical CT; document di mapping clear to avoid cross-functional
  confusion.
- Di topik central gaming vector na **to measure %C/A only at final delivery**; di
  guardrail na to roll am up by multiplication across every stage as rolled
  throughput yield.
- **Takt time reframe capacity around real customer demand**, no be existing pace,
  and e pair direct wit utilization (topik 2.7) and flow load (topik 2.4).
- To reframe software delivery in classical Lean term often be di fastest way to
  connect wit **existing process-improvement expertise and funding** wey already dey
  for big organization.

## Reference and more tin to read

- Rother, Mike, and John Shook. *Learning to See: Value Stream Mapping to
  Create Value and Eliminate Muda*. Lean Enterprise Institute, 1999.
- Womack, James P., and Daniel T. Jones. *Lean Thinking: Banish Waste and
  Create Wealth in Your Corporation*. Free Press, 1996.
- Womack, James P., Daniel T. Jones, and Daniel Roos. *The Machine That
  Changed the World*. Free Press, 1990.
- George, Michael L. *Lean Six Sigma for Service: How to Use Lean Speed and
  Six Sigma Quality to Improve Services and Transactions*. McGraw-Hill,
  2003.
- Ohno, Taiichi. *Toyota Production System: Beyond Large-Scale Production*.
  Productivity Press, 1988.
