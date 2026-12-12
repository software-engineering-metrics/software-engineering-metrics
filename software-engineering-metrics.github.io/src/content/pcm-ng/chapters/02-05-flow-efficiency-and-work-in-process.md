# 2.5 Flow efficiency and work in process

## Overview and why e matter

**Flow efficiency** na di ratio of active time to total time for one work: if
change spend ten hour wey dem dey actively code, review, and test am, but e sit
idle for queue for ninety hour in total across im whole journey, flow efficiency
na 10%. Most software delivery pipeline, wen you measure am honestly, land
somewhere between 10% and 25% flow efficiency, and dat one surprise pipol wey
expect effort to dominate. Di main cost for most delivery system no be how long
work take to do, na how long work wait to start.

**[Work in process](https://en.wikipedia.org/wiki/Work_in_process)** (WIP) na di count of item wey dem dey actively work on at any one
time, across team or system, di same quantity wey topik 2.4 call "flow load."
Di finding behind dis topik wey go against wetin pipol expect, wey get back up
from decades of research for operations management and wey dem formalize for
software delivery through kanban and queueing theory, be say to limit WIP tend
to *increase* throughput, no be to reduce am, because less work wey dey fly at
once mean less context switching, shorter queue, and faster completion per item,
even though e feel like say to do less work at once suppose produce less output
overall.

For big team, to understand flow efficiency reframe almost every delivery
problem from "pipol gats work faster" to "work gats wait less." Dat reframe
matter because di first framing dey invite pressure on individual, exactly di
trap wey topik 2.6 warn against, while di second invite investigation into
queueing structure, review capacity, and how much work dem start at once, na
where di real, sustainable improvement usually live. Enterprise organization wey
dey juggle plenty initiative at once across shared team dey especially prone to
high WIP and low flow efficiency, because to start new work always feel like
progress even wen e dey quietly slow down everytin wey already dey fly.

## Main prinsipol dem

- **Wait time, no be active effort, dey dominate most delivery pipeline.** Flow
  efficiency under 25% na normal, no be sign of broken team.
- **To limit work in process tend to increase throughput,** no be to reduce am,
  by to reduce context switching and shorten queue.
- **To start new work feel like progress; to finish work na wetin actually
  deliver value.** Dis two no be di same, and organization dey routinely mix
  dem up.
- **High WIP often invisible until you measure am.** Team fit dey juggle far more
  work at once pass wetin any one pesin realize.
- **Dis na system-level metric, no be individual one.** To apply WIP limit to
  punish individual na to misread di whole point of di technique.

## Wetin we advise

### Measure flow efficiency before you assume say effort na di bottleneck

Calculate di ratio of active time to total elapsed time for representative
sample of recent change, use di cycle-time stage data from topik 2.6. Most team
wey measure dis for di first time dey surprise how low di number be, and dat
surprise itself valuable: e redirect attention from "work harder" toward "reduce
queueing," wey almost always be di more productive lever.

### Set clear work-in-process limit and enforce am for everybody to see

Cap di number of item team or individual fit get actively in progress at once,
visible on shared board (physical or digital kanban board na di classic
implementation). Wen dem reach di limit, di team next action na to help finish
somtin wey already dey fly, no be to start somtin new. Dis single practice, wey
dem borrow from lean manufacturing and formalize for kanban, na one of di most
consistently effective flow improvement wey software team get, and e cost almost
notin to implement.

### Treat WIP limit as system constraint, no be individual quota

WIP limit govern how much work di *system* (team, shared review queue, shared
environment) get dey fly at once, no be how much any one pesin fit touch. To
apply di limit as individual performance quota, "you fit only get two ticket
open," na misapply di technique and e risk exactly di kind individual-level
gaming wey dis book warn against everywhere. Di limit dey to protect flow through
di whole system, and di enforcement suppose be team norm, no be personal ceiling.

### Investigate why work sit idle, no be only how long

Wen flow efficiency analysis show long wait time, ask specifically why: work dey
wait because reviewer no dey, because shared test environment dey booked, because
dependency on anoda team never land. Each of dis get different fix. Generic
"reduce wait time" directive without dis specific investigation tend to produce
generic, ineffective response.

### Watch for WIP to creep back up after first improvement

Team wey successfully adopt WIP limit often see am wear away over time as
pressure to start new initiative return, "just dis once, we gats start dis urgent
tin too." Treat every WIP-limit exception as deliberate, visible decision wit
stated reason, no be quiet, routine override, so di limit discipline no go quietly
decay back to im original state.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| No WIP limit | Feel flexible; no friction wen you start new work | Context switching and queueing dey quietly slow everytin down |
| Team-level WIP limit | Improve throughput and flow efficiency measurably | Need discipline to enforce, especially under deadline pressure |
| Individual-level WIP quota | Simple to talk | E misapply di technique; risk individual gaming |
| Strict WIP limit wey no bend | Maximum flow-efficiency benefit | Fit feel rigid for truly urgent, exceptional situation |

Di main tension na **flexibility versus flow**. To start new work whenever e seem
urgent feel responsive, but di flow-efficiency and WIP research consistently show
say dis flexibility come at di cost of to finish anytin quick, since more work at
once mean longer queue and more context switching for everytin wey already dey
fly. Solve am by to adopt team-level WIP limit as default, wit deliberate,
visible, and rare exception process for real emergency, instead of rigid,
no-exception rule or unlimited, flexible free-for-all.

## Kweshon to discuss wit your team

1. **Wetin be our real flow efficiency, measured from real cycle-time data, and
   dat number surprise us?** Most team never calculate dis and assume say e high
   far pass wetin e turn out. Pull sample of recent change and compute di ratio
   honestly before you discuss anytin else for dis topik.

2. **How much work in process we really get right now, across di whole team, and
   anybody know dat number before dem count?** High WIP often invisible until you
   measure am clear, because each individual only see im own slice. Count
   everytin wey currently dey in progress, including work wey nobody dey actively
   touch today.

3. **If we adopt WIP limit, wetin go need change about how we dey respond to new
   urgent request?** Dis kweshon dey expose di real organization habit, to start
   new work by reflex, wey WIP limit dem design to interrupt, and e worth to
   discuss am before, no be after, you try to enforce limit.

4. **Wen work sit idle for our pipeline, wetin be di specific reason, and na di
   same reason every time?** General feeling say "tins dey wait around" no useful
   like specific, repeated cause: reviewer wey no dey, booked shared environment,
   cross-team dependency. Call di real pattern from real recent eksampol.

5. **We don ever adopt WIP limit and then watch am quietly wear away through
   exception?** Dis common well well and worth to discuss honestly: wetin pressure
   cause di first exception, and di exception turn di new normal without anybody
   decide am clear.

6. **WIP limit for our context need apply at individual, team, or shared-resource
   level (like review queue or test environment)?** Different bottleneck need
   limit for different level, and to apply limit for di wrong level, individual
   quota instead of shared-queue cap, fit misapply di whole technique.

## How e be for different sector

**Startup.** Wit few pipol, WIP often naturally low just because engineer no
plenty enough to start much work at once. Di risk na di opposite: founder or lead
engineer wey personally dey juggle far more initiative at once pass wetin dem
realize, wey worth to measure even without formal kanban tooling.

**Small business.** Simple visible board, physical or basic digital tool, wit
clear column limit reach to get most of di benefit without invest for
sophisticated flow-metrics tooling. Start wit generous limit and tighten am
small small as di team get comfortable wit di discipline.

**Enterprise.** High WIP especially common and especially costly here, because
plenty strategic initiative dey compete for di same shared engineering capacity,
and to start new one always look like progress to whoever sponsor am. Make WIP
visible at portfolio level, no be only team level, so leadership fit see di cost
to start yet anoda initiative before dem finish di current ones.

**Gofament.** Multi-year programme often pile up huge hidden WIP across plenty
workstream, each justified on im own, wit no organization-wide visibility into di
total. To introduce portfolio-level WIP visibility, even informally, often be di
single most persuasive argument to sequence work instead of to run everytin in
parallel, since di flow-efficiency cost of high WIP dey pile up visibly once you
measure am.

## Eksampol dem

**Enterprise.** One financial services company platform team dey juggle eighteen
initiative at once wit only twelve engineer, WIP-to-capacity ratio wey nobody
don actually calculate until new engineering director ask for am direct. Flow
efficiency across di team work measure under 12%. Di team adopt clear WIP limit of
one active initiative per two engineer, deliberately pause several lower-priority
initiative instead of to continue to spread capacity thin. Throughput, wey dem
measure as initiative wey truly complete per quarter, pass double inside two
quarter, even though di team visibly "dey do less" at any moment.

**Gofament.** One national infrastructure agency digital transformation programme
don pile up over forty workstream at once across im portfolio, each wit im own
sponsor and im own justification, wit no single view of total work in process.
Programme-level flow-efficiency review find say di median workstream spend less
than 15% of im elapsed time for active development, di rest dey wait for shared
resource: one small central architecture-review team, shared testing environment,
and cross-agency sign-off. Di programme introduce clear portfolio-level WIP limit,
sequence workstream instead of to run all forty in parallel, and di agency own
tracking show measurably faster completion for di workstream wey remain active,
even as di total number wey dey run at once drop sharply.

## Business case: why, ROI, and TCO

Di return to manage flow efficiency and WIP on purpose dey against wetin pipol
expect but well documented: throughput tend to rise, no be fall, wen
organization do less at once, because less context switching and shorter queue
mean each individual work finish faster. Di financial services eksampol above,
throughput wey double from to reduce work at once on purpose, na common pattern
once organization really measure and act on flow efficiency instead of to assume
say more parallel work always mean more progress.

Di total cost to adopt dis discipline mostly organizational, no be technical: one
visible board, agreed WIP limit, and di discipline to say no to start new work
wen dem reach di limit. Dat discipline harder to sustain pass to adopt, na why di
"watch for WIP to creep back up" advice above matter like di first adoption
itself.

## Bad habit and trap dem

- **To assume say active effort dominate delivery time without measure flow
  efficiency:** usually wrong, and e misdirect improvement effort toward di wrong
  lever.
- **To apply WIP limit as individual quota instead of system constraint:**
  misapply di technique and risk individual gaming.
- **To start new work by reflex because e feel like progress:** di core habit wey
  flow efficiency and WIP limit dem design to interrupt.
- **To let WIP-limit exception turn routine and invisible:** e wear di discipline
  back to im original state without anybody decide am on purpose.
- **To measure WIP only at team level, miss portfolio-level overload:** common for
  big organization wey dey run plenty strategic initiative at once.
- **To treat low flow-efficiency number as sign of bad team:** na normal for most
  delivery pipeline and na starting point for investigation, no be verdict.

## Maturity model

- **Level 1, Initiate:** Work in process no dey tracked; team start new work by
  reflex wit no visibility into total load at once.
- **Level 2, Develop:** Some team use informal board, but WIP limit no dey enforce
  consistently and flow efficiency never calculate.
- **Level 3, Standardize:** Team get clear, visible WIP limit at system level, and
  flow efficiency dem measure from time to time from real cycle-time data.
- **Level 4, Manage:** WIP-limit exception dem track as deliberate, visible
  decision; flow efficiency dem monitor for erosion over time and investigate wen
  e drop.
- **Level 5, Orchestrate:** WIP visible and managed at portfolio level, no be only
  team level, and di organization fit point to specific throughput improvement wey
  come from to reduce work at once on purpose.

## Tin to yarn about

1. Wetin be our real flow efficiency, calculate honestly from real data?
2. How much work in process we currently get wey nobody count before dis talk?
3. Wetin we go gats say no to in order to enforce real WIP limit?
4. Wetin be di single most common reason work sit idle for our pipeline?
5. Where for our organization portfolio-level WIP invisible and probably too high?

## Main tin to carry go

- **Flow efficiency**, di ratio of active time to total time, usually under 25%
  for real delivery pipeline; wait time, no be effort, dey dominate.
- **To limit work in process tend to increase throughput**, no be to reduce am,
  by to reduce context switching and shorten queue.
- Apply **WIP limit as system constraint**, never as individual quota.
- Investigate di **specific reason** work sit idle instead of to issue generic
  "reduce wait time" directive.
- Watch for WIP limit wey **dey wear away through routine exception**; treat every
  exception as deliberate, visible decision.
- Topik 2.4 name dis quantity **flow load** and topik 2.7 formalize di
  relationship as Little's law: work in process equal arrival rate times cycle
  time, for any stable queue.

## Reference and more tin to read

- *The Principles of Product Development Flow*, by Donald G. Reinertsen
  (queueing theory, batch size, and WIP limit for product development).
- *Kanban: Successful Evolutionary Change for Your Technology Business*, by
  David J. Anderson (di foundashon text on WIP limit and flow for software team).
- *Actionable Agile Metrics for Predictability*, by Daniel S. Vacanti (flow
  efficiency measurement and flow-based forecasting).
- *The Goal*, by Eliyahu M. Goldratt (theory of constraints and di relationship
  between local busyness and system throughput wey go against wetin pipol
  expect).
