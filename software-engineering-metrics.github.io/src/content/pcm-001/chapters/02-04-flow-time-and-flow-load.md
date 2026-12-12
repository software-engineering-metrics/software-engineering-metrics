# 2.4 Flow time and flow load

## Overview and why e matter

**Flow time** na di total time wey pass from wen flow item (topik 2.2) enter di
value stream to wen dem deliver am, e measure responsiveness across di whole path
from wen dem identify business need to wen customer receive value. **Flow load**
na di total number of flow item wey currently dey active or dey wait for di value
stream at any moment, di Flow Framework name for wetin topik 2.5 call work in
process. Together dis na di two Flow Framework metric wey connect pass to di
mathematics of queueing, because flow load no just correlate wit flow time, e dey
mathematically control am.

Dat relationship na **[Little's law](https://en.wikipedia.org/wiki/Little%27s_law)**, proof from queueing theory (topik 2.7
cover am complete) wey state say di average number of item for stable system equal
di average arrival rate multiply by di average time each item spend inside di
system. Apply am here: flow load equal arrival rate multiply by flow time. Dis na
di single most useful fact for dis topik, because e turn argument wey before be
qualitative, "we don overload, tins dey take too long," into provable,
quantitative one wey business leader no fit easy dismiss: if flow load dey keep
rise while arrival rate stay flat, flow time mathematically must rise too, no be
just likely.

For big team, dis often be di single most persuasive number for di whole framework.
Business leader wey resist di idea to say no to new work, because every request feel
justified on im own, often go accept say to overload value stream provably slow
every item wey already dey inside am, once you track flow load and show di
relationship to flow time direct instead of to argue am abstract. Enterprise
organization wey dey juggle plenty strategic initiative at once and gofament
programme wey run many parallel workstream both depend on dis proof, no be only di
intuition behind am, to justify to say no to start more work at once.

## Main prinsipol dem

- **Flow load mathematically control flow time, via Little's law.** Dis no be
  correlation; na proof wey hold for any stable value stream.
- **Flow time span di whole value stream, no be only engineering.** E start wen dem
  identify business need, no be wen engineering pick up di work, wey topik 2.6 cycle
  time dey break down further.
- **Rising flow load na di earliest warning sign of rising flow time.** Because di
  relationship provable, you fit watch flow load as leading indicator, no be only
  discover am after flow time don already spoil.
- **Di value stream entry point must dey fixed and documented.** Where di flow-time
  clock start na choice of definition wey exposed to di same gaming risk like any
  oda metric boundary for dis book.
- **Business leader fit act on flow load direct.** Different from flow time, wey be
  lagging measurement, flow load na lever: to say no to start new work na action wey
  dey available today.

## Wetin we advise

### Fix and document di value stream entry point before you measure flow time

Decide clear whether flow time start wen dem first identify business need, wen dem
formally approve am, or wen engineering begin work, and document dat choice di same
way topik 1.4 advise for any metrics charter. Dis one decision dey determine
whether flow time measure real end-to-end responsiveness or only di narrower slice
wey engineering control, and to change di definition later without disclosure na
dis topik central gaming risk.

### Track flow load continuously, no be from time to time

Because flow load na leading indicator, via Little's law, of flow time wey still dey
come, track am as live, continuously updated number instead of periodic snapshot.
Flow load wey don climb for weeks before anybody check am don already dey quietly
stretch flow time for just as long, invisibly, before di metric catch up.

### Use Little's law clear wen you dey argue for WIP limit or capacity increase

Wen you dey make case to start less work at once, or to add capacity, present di
real equation, no be only di advice: flow load equal arrival rate times flow time,
so if arrival rate roughly fixed, to reduce flow load mathematically guaranteed to
reduce flow time. Dis na far stronger argument to stakeholder wey doubt pass claim
wey no get number say "we too busy," because e provable instead of just claimed.

### Separate flow time from flow load underlying cause before you propose fix

Wen flow load high, investigate which flow item type (topik 2.2) actually dey drive
am: too many feature wey start at once, backlog of defect wey nobody address, or
risk work wey dey wait for shared approval. Each cause imply different fix, and to
treat "flow load high" as one problem wey no get parts tend to produce generic,
ineffective response.

### Cross-check flow time against cycle time to find where delay really happen

Since flow time span di whole value stream and cycle time (topik 2.6) cover only di
engineering part of am, compare di two direct. Big gap between flow time and cycle
time mean say most of di delay happen before engineering ever see di work, inside
approval queue, prioritization backlog, or handoff between team, wey point to very
different fix pass gap wey concentrate inside engineering itself.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| To measure flow time from engineering pickup only | Simple, match existing cycle-time instrumentation | Miss delay before engineering, understate real responsiveness |
| To measure flow time from real business-need identification | Capture true end-to-end responsiveness | Need to instrument stage wey engineering no direct control |
| Periodic flow-load snapshot | Cheap to compute once in a while | Miss di leading-indicator value; rising load dey pass without notice too long |
| Continuous flow-load tracking | Live, actionable leading indicator | Need ongoing tool integration, no be just occasional report |

Di main tension na **scope versus instrumentation reach**. To measure flow time
only from engineering pickup far easier to instrument, since e reuse cycle-time data
wey topik 2.6 already collect, but e quietly understate real responsiveness by to
ignore everytin wey happen before engineering see di work. Solve am by to start wit
di narrower, engineering-scoped measurement if na all you fit instrument today, but
treat to extend flow time start point upstream, into business-need identification
and prioritization, as near-term priority instead of permanent limit.

## Kweshon to discuss wit your team

1. **Where our flow time clock really start today, and everybody for di
   organization gree say na di correct starting point?** Mismatch between where
   stakeholder assume di clock start and where e actually start na common, quiet
   source of distrust for di metric. Confirm say di documented definition match di
   shared understanding.

2. **We don ever check whether our measured flow load, arrival rate, and flow time
   really satisfy Little's law?** If dem no roughly balance, one of di three number
   dey measure inconsistently. Waka through di real number together instead of to
   assume say di check go pass.

3. **Flow load dey track continuously, or steady rise go pass without notice for
   weeks before anybody check?** Leading indicator only protect you if person really
   dey watch am near real time, no be only review am inside quarterly report.

4. **Wen flow load rise, we fit talk which flow item type actually dey drive am, or
   e read as one number wey no get parts?** Generic "we don overload" diagnosis
   produce generic, often ineffective response. Check whether your current
   instrumentation fit truly attribute rising load to specific cause.

5. **How big be di gap between our flow time and our cycle time, and dat gap
   suggest say most delay happen before or after engineering see di work?** Dis
   comparison often show say di biggest chance for improvement sit entirely outside
   engineering own control.

6. **Anybody don ever quietly narrow our flow-time starting point to make di number
   look beta, without document or disclose dat change?** Dis na di topik central
   gaming risk talk direct. Ask honestly whether your definition don ever drift dis
   way.

## How e be for different sector

**Startup.** Flow load usually low just because pipol no plenty enough to start much
work at once, but di same mathematical relationship still apply di moment founder or
lead engineer turn personal bottleneck for plenty initiative at once. Track flow
load informally even without special tooling, since Little's law hold no matter
size.

**Small business.** Simple, shared list of everytin wey currently active usually
reach to compute flow load without special value stream management software. Di
useful habit na to check am regular enough so you catch rising number early, no be
only discover am once flow time don already visibly spoil.

**Enterprise.** Na here Little's law dey earn im keep as argument, no be only
metric: big organization wey dey juggle dozens of strategic initiative at once fit
use di provable relationship between flow load and flow time to make evidence-based
case to sequence work, somtin wey purely qualitative "we too busy" argument rarely
achieve against strong stakeholder pressure.

**Gofament.** Multi-year programme dey routinely pile up big, hidden flow load across
many workstream, each justified on im own, wit no organization-wide visibility into
di total. To present Little's law direct, to show say di programme own flow-time
growth dey mathematically explained by im own rising flow load, often be di clearest
and most persuasive evidence wey dey to sequence workstream instead of to run dem
all in parallel forever.

## Eksampol dem

**Enterprise.** One media technology company platform organization dey run
twenty-two strategic initiative at once wit capacity wey realistic for only about
twelve, mismatch wey nobody don put number on until new VP of engineering ask for
flow load direct. Flow time for di median initiative don grow by 40% over di
previous year, trend wey leadership don put on "di work dey get harder." To present
Little's law beside di real flow load and arrival rate number show say di growth
fully explain by rising flow load alone, without any change for di underlying work
difficulty to account for am. Di organization sequence initiative down to
sustainable flow load, and median flow time drop by almost one third inside two
quarter.

**Gofament.** One federal grant management agency modernization programme don pile up
flow load across dozens of parallel workstream without any single tracked total,
each workstream sponsor dey believe say im own initiative dey properly resourced by
imself. Programme office analysis wey use Little's law show say di programme
aggregate flow time, di time from workstream approval to delivery, fit predict almost
exactly from im aggregate flow load alone, finding wey convince sponsor wey don
resist deprioritization argument for over one year. Di programme adopt clear
flow-load ceiling, and new workstream now dey enter queue instead of to start
immediately no matter di current load.

## Business case: why, ROI, and TCO

Di return to track flow load and flow time together na provable, no be merely
persuasive, case to sequence work instead of to run everytin in parallel. Di media
technology eksampol above, to explain whole flow-time regression through flow load
alone, na di pattern dis combination reliably produce: specific, quantitative
argument succeed where qualitative appeal say "we too busy" previously fail against
real organization pressure to start more work.

Di total cost of ownership low compare to im persuasive power: flow load only need
live count of active and waiting item, and flow time need to instrument di value
stream entry point, work wey pay for imself di first time e prevent organization from
commit to more initiative at once pass im real capacity fit support.

## Bad habit and trap dem

- **To quietly narrow di flow-time starting point to make di number look sweet:** di
  gaming vector wey dey di heart of dis topik. To move di clock start from real
  business-need identification to later point, engineering pickup, formal approval,
  shrink flow time without change real responsiveness at all, and fit happen
  gradual enough say no single change look like deliberate manipulation. Di
  guardrail na to document di entry point clear inside metrics charter (topik 1.4)
  and audit am from time to time against di documented definition, di same
  discipline dis book ask of every metric boundary.
- **To measure flow load only from time to time:** e lose im value as leading
  indicator, since steady rise fit pass without notice for weeks.
- **To treat flow load as one number wey no get parts:** e miss which flow item type
  actually dey drive di overload, and produce generic instead of targeted response.
- **To ignore di gap between flow time and cycle time:** e miss whether delay
  concentrate before or after engineering, wey imply very different fix.
- **To argue for less work at once without present Little's law clear:** qualitative
  appeal far easier for stakeholder to dismiss pass quantitative, provable
  relationship.
- **To assume say Little's law only apply for big scale:** e hold for any stable
  system no matter size, including one single overloaded pesin.

## Maturity model

- **Level 1, Initiate:** Neither flow time nor flow load dem track; delay dem discuss
  by story wit no supporting data.
- **Level 2, Develop:** Flow time dem track from engineering pickup only, and flow
  load dem check from time to time instead of continuously.
- **Level 3, Standardize:** Flow time dem measure from documented,
  organization-wide value stream entry point, and flow load dem track continuously as
  leading indicator.
- **Level 4, Manage:** Little's law dem use clear to justify capacity and sequencing
  decision, and rising flow load dem attribute to specific flow item type before dem
  propose fix.
- **Level 5, Orchestrate:** Di organization set clear flow-load ceiling across im
  value stream, and fit point to specific sequencing decision, backed by Little's
  law, wey measurably improve flow time.

## Tin to yarn about

1. Where our flow time clock actually start, and dat definition don ever drift without documentation?
2. Our measured flow load, arrival rate, and flow time roughly satisfy Little's law?
3. Flow load dey track continuously enough say steady rise go catch inside days, no be months?
4. Wetin be di gap between our flow time and our cycle time, and wetin dat gap tell us about where delay really happen?

## Main tin to carry go

- **Flow load mathematically control flow time**, via Little's law: flow load equal
  arrival rate times flow time, for any stable value stream.
- **Flow time span di whole value stream**, from business-need identification to
  delivery, wider pass cycle time engineering-only scope (topik 2.6).
- Di topik central gaming vector na **to quietly narrow di flow-time starting
  point**; di guardrail na documented, audited entry-point definition.
- **Track flow load continuously**, no be from time to time, so e dey work as real
  leading indicator instead of lagging discovery.
- Use Little's law **clearly**, no be only as intuition, wen you dey argue for WIP
  limit, capacity increase, or to sequence work wey dey run at once.

## Reference and more tin to read

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age
  of Digital Disruption with the Flow Framework*. IT Revolution Press,
  2018.
- Little, John D. C. "A Proof for the Queuing Formula: L = λW." *Operations
  Research*, 1961.
- Reinertsen, Donald G. *The Principles of Product Development Flow:
  Second Generation Lean Product Development*. Celeritas Publishing, 2009.
