# 2.7 Queueing theory

## Overview and why e matter

**[Queueing theory](https://en.wikipedia.org/wiki/Queueing_theory)** na di mathematics study of waiting line. E sound like
strange fit for book about software engineering metrics until you notice how
much of delivery pipeline really be queue: pull request wey dey wait for
reviewer, commit wey dey wait for CI runner, ticket wey dey wait make person
pick am, customer support message wey dey wait for response. Topik 2.4 don
introduce flow load and flow time and show say to overload value stream make
delivery slow down sharp, and topik 2.5 and 2.6 show say most delivery time na
wait time, no be work time. Queueing theory na di mathematics under am wey
explain why all dat one true, no be just pattern wey pipol observe.

Di single most useful result na **[Little's law](https://en.wikipedia.org/wiki/Little%27s_law)**, theorem wey operations researcher
John Little prove for 1961: di average number of item for stable system equal di
average rate wey item dey arrive, multiply by di average time each item spend
inside di system. Topik 2.4 don already use dis result under di Flow Framework
own name, flow load equal arrival rate times flow time. For dis book wider
vocabulary e also read as work in process (topik 2.5) equal di arrival rate of
new work multiply by cycle time (topik 2.6). Dis no be rule of thumb or
correlation wey some study observe. Na proof wey hold for any stable queue, no
matter wetin di queue dey process or how e dey decide wetin to work on next.

For big team, dat generality na di whole point. Little's law give you sanity check
wey work di same way whether di queue na kanban board, message broker, or shared
CI pipeline. If your measured work in process, arrival rate, and cycle time no
roughly satisfy di equation, one of your three number wrong, usually because of
inconsistent definition of wetin count as "in progress" or "arrived." Enterprise
and gofament organization dey run dozens of such queue at once, shared code
review pool, shared test environment, shared approval board, and Little's law na
di cheapest tool wey dey to catch bad metric definition before e drive bad
staffing or process decision.

## Main prinsipol dem

- **Little's law na proof, no be heuristic.** Work in process equal arrival rate
  times cycle time, for any stable queue, and e be quick check whether your
  delivery metric consistent inside demsef.
- **Utilization no dey scale in straight line wit wait time.** As shared resource
  near full utilization, queueing delay grow sharp, no be small small. Resource
  wey dey run at 95% busy often dey wait many time longer pass one wey run at
  80%, no be just "small worse."
- **Queue average dey hide im worst case.** To report only di mean wait time hide
  di long, painful tail near capacity, exactly wetin topik 1.6 warn against wen
  e come to use percentile instead of average.
- **How you define queue fit dey gamed as easy as any oda metric.** Whether somtin
  count as "arrived," "in progress," or "served" na choice, and person fit tune am
  to flatter dashboard without change wetin really happen to di work.
- **Pipeline usually be queue of queue.** Delivery pipeline chain several stage
  together, and di slowest stage set di pace for di whole chain no matter how
  fast di oda dey run.

## Wetin we advise

### Use Little's law to check your own number before you trust dem

Take your team measured average work in process, im average arrival rate of new
item per week, and im average cycle time, and check whether work in process
roughly equal arrival rate multiply by cycle time. Wen e no equal, no assume say
di theory wrong. Look for di real cause: stage boundary wey dem count
inconsistently, work wey sit "blocked" but dem still count as in process, or
arrival rate wey dem measure over different window pass cycle time. Dis single
check dey catch more bad instrumentation pass most team find by any oda way.

### Track utilization direct for every shared, capacity-limited resource

Identify di resource wey your delivery pipeline share across many team, code
review pool, CI cluster, staging environment, and measure how busy each one dey
run as proportion of im available capacity, before you plan to run am near im
limit. Shared reviewer group wey run near full capacity produce review-queue wait
time wey grow far faster pass di small increase in demand wey cause am, exactly
di dynamic behind topik 2.9 advice to watch time-to-first-review as leading
indicator.

### Separate arrival rate, success rate, failure rate, and skip rate

No collapse everytin wey commot from queue into one "throughput" or "service
rate" number. Track four tin separately: how fast work dey arrive, how much of am
finish successfully, how much fail and need rework, and how much dem abandon or
quietly drop before anybody finish am. Pipeline wey look fast because im skip
rate quietly climb no really dey deliver more, and only to track dis four rate
separately go show you dat one.

### Model multi-stage pipeline as queue of queue

Treat delivery pipeline, or any multi-stage process, incident lifecycle, hiring
pipeline, as chain of queue instead of one "time" blob wey no get parts. Di
overall arrival rate dem set by di first stage, di overall completion rate by di
last stage, and di pipeline total error and skip count na di sum of every stage
own. Dis framing tell you quick which stage worth to invest inside: di one wit di
worst combination of high utilization and high failure or skip rate, no be di one
wey easiest to instrument.

### Set staffing and WIP limit wit utilization for mind, no be only throughput

Wen you decide how many reviewer or CI runner team need, no size capacity to
match di average arrival rate exactly. Queue wey run at 100% utilization on
average practically get wait time wey no dey end, because real arrival no dey
even, no be perfectly smooth. Plan for headroom on purpose, and treat "our
reviewer dey almost always busy" as warning sign about wait time wey dey come, no
be as evidence of efficient resourcing.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| No formal queueing model, gut-feel staffing | Quick to start; no new vocabulary for di team | Consistently underestimate how wait time dey explode near full capacity |
| Little's law as sanity check on existing metric | Cheap, need no new tooling, catch bad definition quick | Only check consistency, e no diagnose di cause by imself |
| Full queueing simulation (arrival distribution, multiple server) | Most accurate prediction of wait-time behaviour under load | Need real statistics skill and maintenance wey most team no go sustain |
| Utilization tracking on shared resource without deeper modelling | Simple, actionable, catch di single biggest cause of runaway wait time | Talk notin about why utilization high or wetin to do about di cause under am |

Di main tension na **rigour versus adoption**. Full queueing simulation give di
most accurate ansa, but almost no engineering team go build and maintain one, and
model wey nobody trust or update worse pass no model. Little's law and basic
utilization tracking give up some precision but dem need no special statistics
skill and dem fit direct into metric wey team don already dey collect for topik
2.4 to 2.6. Default to dose cheap, adoptable check, and keep full simulation for
di rare case where one shared resource, big CI fleet, specialized review pool,
dey expensive enough to justify di investment.

## Kweshon to discuss wit your team

1. **Our measured work in process, arrival rate, and cycle time really satisfy
   Little's law, and if no, why not?** Dis na di fastest diagnosis wey dey for bad
   metric definition. Waka through di real number together, and if di equation no
   roughly hold, trace di mismatch to one specific definition inconsistency instead
   of to dismiss di check.

2. **Which shared resource for our delivery pipeline dey run near full
   utilization, and we really know dia utilization number?** Most team fit name
   resource wey "always feel busy" but dem never measure im utilization direct.
   Identify di two or three most limited shared resource and get real number for
   each.

3. **We dey blend success, failure, and skip into one throughput number, and wetin
   we go see if we split dem apart?** One single "item wey complete" count fit rise
   even while quality dey drop or work dey quietly abandon. Recompute one recent
   period throughput as three separate number and discuss wetin di split reveal
   wey di blended number hide.

4. **Where for our pipeline be di true bottleneck, di slowest stage wey set di pace
   for everytin downstream of am?** Team often invest to speed up di stage wey
   easiest to improve instead of di one wey really dey limit total throughput.
   Identify di stage wit di worst combination of high utilization and high failure
   or skip rate.

5. **If we add capacity to our most limited shared resource, wait time go really
   improve, or demand go just expand to fill am?** Dis kweshon separate real
   capacity shortfall from demand problem, and di ansa change whether di correct
   fix na more headcount, WIP limit, or change to how work dey prioritize before e
   enter di queue.

6. **We don ever redefine wetin count as "in progress" or "arrived" for way wey
   make dashboard look beta without change wetin really happen to di work?** Dis
   worth to ask honestly and specifically, wit real eksampol from di last year,
   instead of to treat am as just maybe concern.

## How e be for different sector

**Startup.** Wit handful of engineer, most queue short enough say formal queueing
analysis na overkill. Di useful habit smaller: notice wen one pesin, often di most
senior engineer, don turn de facto shared resource wey everytin else dey wait on,
and treat dat one as utilization problem wey worth to call even without any formal
model behind am.

**Small business.** Small business team rarely need anytin more sophisticated pass
to track utilization on im one or two truly shared resource, often one reviewer or
one deploy pipeline, and to watch for di point where "usually available" quietly
turn "usually di bottleneck." Spreadsheet reach; special tooling no necessary for
dis size.

**Enterprise.** Shared resource dey multiply quick at enterprise size: central
platform team, shared security review board, shared CI fleet wey serve dozens of
product team. Dis na exactly di resource where utilization tracking dey earn im
keep, because one overloaded shared resource fit quietly spoil delivery time for
every team wey depend on am, and no individual team own metric go show cause wey
live outside dia own pipeline.

**Gofament.** Multi-agency and multi-vendor delivery programme often route work
through shared approval board, shared security accreditation process, and shared
testing environment wey no single team control or fit resize by imself. Queueing
analysis of dis shared gate, arrival rate, capacity, utilization, often be di
clearest evidence wey dey for business case to add capacity or to change how work
dey batch before e reach di gate.

## Eksampol dem

**Enterprise.** One cloud infrastructure provider internal platform team notice say
lead time for change (topik 2.10) don creep up across every product team wey depend
on im shared CI fleet, even though no individual team don change how e dey work.
Utilization analysis find say di fleet dey run above 90% busy during core hours,
far pass di point where queueing theory predict say wait time grow sharp instead of
small small. Di platform team add CI capacity and introduce fair-share scheduling
policy so no single team burst of activity fit monopolize di queue. Median CI wait
time drop pass half inside one month, evidence say di bottleneck na shared, hidden
queue all along.

**Gofament.** One national permitting agency digital service team track application
processing as one single "case wey close per week" throughput number for two years,
and di number look stable. Closer analysis, wey split dat number into case wey dem
approve, reject, and wey applicant abandon after long delay, find say di
abandonment rate don nearly triple over di same period while approval stay flat.
Little's law, wey dem apply to di caseworker queue, show say work in process don
grow far pass wetin di team stated average processing time imply, wey mean say case
dey quietly pile up for one status wey dem no count as "dey wait." Di agency
restructure im case-tracking definition to count every open case honestly and add
caseworker capacity wey size to keep utilization below 85%, now tracked as standing
operational target beside di throughput number.

## Business case: why, ROI, and TCO

Di return to apply basic queueing analysis be say e turn "di pipeline feel slow"
into specific, defendable decision, add headroom to dis shared resource, split dis
blended metric into im real parts, instead of vague push to "work faster" wey miss
di real cause. Di cloud infrastructure eksampol above, wait time wey reduce by half
from capacity and scheduling fix instead of any change to individual team
behaviour, na di pattern dis analysis reliably produce: di fix almost always
cheaper pass to ask every downstream team to move faster around bottleneck wey dem
no fit see.

Di total cost to adopt truly low. Little's law and utilization tracking need no new
tooling pass wetin topik 2.4 to 2.6 don already ask you to collect: arrival rate,
work in process, and cycle time. Di investment mostly analytical discipline, to
check di number against each oda and review utilization on shared resource from time
to time before dem turn di organization next unexplained lead-time regression.

## Bad habit and trap dem

- **To size shared resource capacity to match im average arrival rate exactly:**
  e guarantee high utilization and runaway wait time whenever demand even briefly
  no even.
- **To report only mean wait time, never percentile:** e hide di long tail wey
  matter most to di pipol wey dey wait inside am.
- **To blend success, failure, and skip into one throughput number:** di gaming
  vector wey dey di heart of dis topik. Team under pressure fit make throughput
  look healthy by to quietly let di skip rate rise, ticket wey dem abandon, request
  wey dem quietly drop, work wey dem never count as failure. Di guardrail na to
  track arrival, success, failure, and skip rate as four separate, visible number,
  di same discipline topik 1.2 ask for wit every metric for dis book, so rising
  skip rate no fit hide behind flat throughput chart.
- **To treat "our pipol dey always busy" as compliment:** na symptom of high
  utilization, di leading cause of long, unpredictable wait time.
- **To redefine "in progress" to quietly shrink work in process:** e move work into
  state wey dem no count, "blocked," "on hold," without change how long e take to
  finish, and e break di Little's law check wey for don catch am.
- **To assume say queueing model need no maintenance once you build am:** arrival
  pattern and capacity dey change all di time, and stale model produce prediction
  wey confident but wrong.

## Maturity model

- **Level 1, Initiate:** No queue dem measure clear; wait time dem discuss by story
  as "tins feel slow."
- **Level 2, Develop:** Arrival rate, work in process, and cycle time dem track for
  at least one pipeline, but never check against Little's law or against
  utilization on shared resource.
- **Level 3, Standardize:** Little's law na routine consistency check across
  delivery pipeline, and utilization dem track clear for di most significant shared
  resource.
- **Level 4, Manage:** Success, failure, and skip rate dem track separately for
  every significant queue, and capacity decision use utilization target, no be only
  average demand.
- **Level 5, Orchestrate:** Di organization model im major pipeline as queue of
  queue, identify true bottleneck systematically, and fit point to specific capacity
  or process change wey dem make because of queueing analysis, wit measured
  wait-time improvement to show for am.

## Tin to yarn about

1. Pick one of our delivery pipeline and check whether im number satisfy Little's law today.
2. Name di single shared resource for our organization wey most pipol go gree say "e dey always busy," and find im real utilization number.
3. How our throughput chart go look if we split am into success, failure, and skip rate for di last quarter?
4. If we gats add capacity to exactly one shared resource dis year, which one, and wetin evidence go justify am?

## Main tin to carry go

- **Little's law**, work in process equal arrival rate times cycle time, na proof,
  no be heuristic, and na di cheapest check wey dey for whether your delivery
  metric consistent inside demsef.
- **Wait time grow sharp, no be small small, as utilization near full capacity.**
  Treat "always busy" as warning sign, no be compliment.
- Track **arrival rate, success rate, failure rate, and skip rate** separately; to
  blend dem into one throughput number na dis topik central gaming vector.
- Model multi-stage pipeline as **queue of queue**, and invest for di stage wit di
  worst combination of high utilization and high failure or skip rate, no be di
  stage wey easiest to improve.
- Prefer cheap, adoptable check, **Little's law and utilization tracking**, over full
  queueing simulation wey few team go sustain.

## Reference and more tin to read

- Little, John D. C. "A Proof for the Queuing Formula: L = λW." *Operations
  Research*, 1961.
- Kleinrock, Leonard. *Queueing Systems, Volume 1: Theory*.
  Wiley-Interscience, 1975.
- Wescott, Bob. *The Every Computer Performance Book: How to Avoid and
  Solve Performance Problems on the Computer Systems You Work With*.
  CreateSpace Independent Publishing Platform, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow:
  Second Generation Lean Product Development*. Celeritas Publishing, 2009.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*.
  Actionable Agile Press, 2015.
