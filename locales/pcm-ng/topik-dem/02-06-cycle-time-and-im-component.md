# 2.6 Cycle time and its components

## Overview and why e matter

**Cycle time** na di internal breakdown of change flow time (topik 2.4) into im
engineering stage: coding time, review time, testing time, and deploy time,
sometimes dem split am further into pickup time (how long change wait before
anybody start to work on am) and active time (how long e take once person start).
Where flow time give you one number for how long change take end to end through
di whole value stream, [cycle time](https://en.wikipedia.org/wiki/Cycle_time) tell you where dat time actually go once e reach
engineering, na di diagnosis layer wey topik 2.4 promise say dey under im own
summary number.

Dis difference matter because "lead time too long" no fit drive action by imself.
Team wey lead time dominated by coding time need different intervention from team
wey lead time dominated by three-day review queue, wey need different intervention
again from team wey dey lose most of im time to flaky, slow test suite. Without
cycle-time decomposition, team tend to guess di bottleneck, and di guess wrong
often enough say to fix di wrong stage waste real effort while di real constraint
remain untouched.

For big team, cycle-time decomposition na wetin turn organization-wide lead-time
regression from mystery into specific, addressable problem. Wen dozens of team
share common infrastructure, shared review bottleneck or shared slow CI pipeline
fit dey drag every team lead time down di same way, and only cross-team
cycle-time comparison dey show dat shared root cause, instead of each team to
guess im own local explanation independently.

## Main prinsipol dem

- **Cycle time dey explain lead time; e no replace am.** Report both together, wit
  cycle time as di diagnosis and lead time as di summary.
- **Wait time usually dominate active time.** Most delay for software delivery
  come from work wey sit idle for queue, no be from active effort (topik 2.5 cover
  dis direct through flow efficiency).
- **Break down by stage before you propose fix.** Fix wey dem aim at di wrong
  stage waste effort and fit demoralize team wey dem ask to "work faster" wen di
  real bottleneck dey somewhere else.
- **Shared bottleneck across plenty team na platform investment opportunity,** no
  be just series of individual team problem.
- **Cycle-time data dey exposed to di same gaming risk like flow time** (topik
  2.4): watch for stage boundary wey quietly shift to flatter number.

## Wetin we advise

### Instrument every stage boundary clear

Break change journey into named stage wit clear, instrumentable boundary: coding
(first commit to pull request open), pickup (pull request open to first review),
review (first review to approval), and deploy (approval to production). Capture
timestamp for every transition automatically from version control and CI/CD
event, no be from self-reported stage tracking, apply di same
instrumentation-over-self-report prinsipol from topik 1.5.

### Separate wait time from active time inside each stage

Inside review, for eksampol, separate di time pull request sit untouched dey wait
for reviewer to start (wait time) from di time active review conversation take
once e begin (active time). Dis difference usually show say di main cost na
queueing, no be effort, wey point to very different fix (more reviewer capacity,
beta notification, smaller pull request to review) from fix wey dem aim at to
make review conversation itself faster.

### Look for shared bottleneck before you diagnose team by team

Wen plenty team show di same stage as dia main delay, slow shared CI pipeline,
overloaded shared review pool, shared release train wey no dey run often, dat
shared cause na platform-level investment opportunity, no be series of unrelated
local problem. Join cycle-time data across team specifically to look for dis
pattern before you assume say each team bottleneck unique to dat team.

### Use cycle time to set realistic, stage-specific improvement target

Instead of one single "reduce lead time by 20%" target, wey no give team any
guidance on where to focus, use cycle-time decomposition to set stage-specific
target: "reduce median review wait time from two days to four hour." Specific,
stage-targeted goal both easier for team to act on and easier to verify say dem
truly achieve am through real process change instead of unrelated shift somewhere
else.

### Watch for stage-boundary gaming

Just like flow time start and end point fit drift (topik 2.4), individual
cycle-time stage boundary fit shift for way wey flatter one particular stage
number without any real improvement, for eksampol, to mark review "started" di
moment dem assign reviewer instead of wen dem actually begin read di change. From
time to time audit stage-boundary instrumentation against im documented
definition.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Coarse-grained cycle time (two or three stage) | Simple to instrument and explain | Fit no pinpoint di real bottleneck precise enough to act on |
| Fine-grained cycle time (plenty stage, wait vs. active split) | Precise diagnosis, actionable stage-specific target | More instrumentation effort; more number to maintain and explain |
| Team-by-team cycle-time review | Tailored to each team real workflow | Fit miss shared, cross-team bottleneck wey hide behind similar local number |
| Cross-team aggregated cycle-time review | Show shared platform-level bottleneck | Need standardized stage definition across team to get meaning |

Di main tension na **diagnosis precision versus instrumentation cost**.
Finer-grained cycle-time tracking give more actionable diagnosis but e cost more
to build and maintain, and add more number wey team gats understand and trust.
Solve am by to start coarse (coding, review, deploy) and add finer split, wait
versus active time inside one specific stage, only once you don confirm say dat
stage na real, repeated bottleneck wey worth di extra instrumentation
investment.

## Kweshon to discuss wit your team

1. **If lead time regress today, we fit talk inside one hour which specific stage
   cause am, using data instead of guess?** Dis na di core test of whether your
   cycle-time instrumentation really dey serve im diagnosis purpose. If di honest
   ansa be no, dat gap worth to close before di next regression happen.

2. **Inside our main bottleneck stage, how much of di delay na wait time versus
   active time?** Most team assume say active effort na di constraint before dem
   check, wen queueing usually be di bigger cost. Pull di real split for your
   slowest stage and see if di assumption hold.

3. **Plenty team share di same main bottleneck stage, wey suggest platform-level
   fix instead of team-level one?** Join your cycle-time data across team and look
   clearly for dis pattern before you assume say every team slowness na local
   cause.

4. **We don set stage-specific improvement target, or only one overall lead-time
   target wit no guidance on where to focus?** Vague target leave team dey guess
   where to invest effort; stage-specific one no do dat. Check your current goal
   against dis difference.

5. **Any cycle-time stage boundary for our instrumentation don drift from im
   documented definition over time?** Stage boundary dey exposed to di same
   definition drift like flow time itself (topik 2.4). Audit sample of recent
   stage-transition event against di written definition.

6. **How review-heavy culture versus trust-heavy culture dey show differently for
   our cycle-time data?** Team wit very thorough, multi-round review go show
   longer review-stage time pass team wey trust single-approval merge; discuss
   whether your current balance reflect deliberate choice or default wey nobody
   examine.

## How e be for different sector

**Startup.** Cycle time usually dominated by coding time pass review or deploy
stage, just because process small. As di team grow pass handful of engineer,
start to watch review wait time specifically, since na usually di first stage to
slow down as more pipol work need pass through fewer available reviewer.

**Small business.** Basic version-control platform analytics usually show enough
stage-level timing (time to first review, time to merge) without custom
instrumentation. Focus on di review stage first, since na di most common early
bottleneck and easiest to fix wit small process change like reviewer rotation.

**Enterprise.** Shared bottleneck across dozens of team common and e high-leverage
to find am: one overloaded shared CI queue or mandatory central review step fit
quietly tax lead time across di whole organization. Invest specifically for
cross-team cycle-time aggregation to surface dis shared constraint instead of to
leave each team to diagnose independently.

**Gofament.** Cycle-time data na strong, solid tool to justify process
modernization to stakeholder wey dey doubt, since "review wait time average four
days because of one bottlenecked approval role" na far more persuasive, specific
case for investment pass abstract claim say "our process slow."

## Eksampol dem

**Enterprise.** One cloud infrastructure company engineering leadership notice say
lead time dey creep up across nearly every team at once. Cross-team cycle-time
aggregation show say review wait time, no be active review time, na di main and
shared cause: small, centralized security-review team don turn bottleneck as di
number of team wey need dia sign-off grow faster pass di team itself. To expand
and train wider pool of security-certified reviewer, instead of to ask individual
team to somehow code or test faster, solve di shared bottleneck and bring lead
time back down across board inside one quarter.

**Gofament.** One state gofament digital services team dey under pressure to reduce
lead time, and first respond by to ask engineer to work faster, natural but in di
end unhelpful instinct. Cycle-time decomposition show say active coding time
barely change year over year; almost all di regression come from growing queue for
one mandatory architecture-review stage wey dem introduce eighteen months earlier
as compliance measure. Di team redesign dat review into lighter, risk-tiered
process for low-risk change, and cut review wait time well well while dem keep
full review rigour for truly high-risk change.

## Business case: why, ROI, and TCO

Di return for cycle-time decomposition na targeted, effective investment:
organization wey know exactly which stage be di bottleneck fit fix dat specific
stage instead of to spread effort thin across di whole process wit hope say
somtin go help. Di security-review eksampol above dey typical: precisely targeted
fix, to expand one specific bottlenecked resource, solve organization-wide problem
far cheaper pass wetin broad, unfocused "make delivery faster" initiative for cost.

Di total cost of ownership na di instrumentation effort to capture stage-level
timestamp reliably and di ongoing discipline to audit stage boundary for drift from
time to time. Dat cost worth am because di alternative, to guess bottleneck and fix
di wrong stage, waste far more engineering effort over time pass wetin di
instrumentation itself cost.

## Bad habit and trap dem

- **To react to lead-time regression without cycle-time diagnosis:** often lead to
  fix di wrong stage.
- **To assume say active effort, no be wait time, na di main cost:** usually wrong;
  queueing dominate for most real delivery pipeline (topik 2.5).
- **To miss shared, cross-team bottleneck by to review cycle time team by team
  only:** e leave high-leverage platform fix undiscovered.
- **To set vague overall lead-time target wit no stage-specific guidance:** leave
  team dey guess where to focus effort.
- **Stage-boundary definition drift:** flatter one particular stage number without
  real improvement.
- **To instrument every possible fine-grained stage before you confirm any of dem
  na real bottleneck:** waste instrumentation effort on detail wey never inform
  any decision.

## Maturity model

- **Level 1, Initiate:** Cycle time no dey broken down at all; team guess
  bottleneck wen lead time regress.
- **Level 2, Develop:** Some team track coarse-grained stage timing informally,
  but no consistent instrumentation or cross-team comparison.
- **Level 3, Standardize:** Stage boundary dem instrument consistently across di
  organization, wit wait time separate from active time for di main bottleneck
  stage.
- **Level 4, Manage:** Cross-team cycle-time aggregation dey actively surface
  shared bottleneck; stage-specific improvement target don replace vague overall
  lead-time goal.
- **Level 5, Orchestrate:** Cycle-time data direct drive platform investment
  priority, and di organization fit point to specific, targeted fix, expanded
  review pool, faster shared pipeline, wey measurably improve lead time across
  plenty team at once.

## Tin to yarn about

1. Wetin be our current main bottleneck stage, and how sure we dey about dat ansa?
2. How much of dat bottleneck stage time na wait time versus active time?
3. Any of our team share di same bottleneck, wey suggest platform-level fix?
4. When we last set stage-specific, instead of overall, delivery improvement target?
5. Stage-boundary definition for our tooling don ever change without documentation?

## Main tin to carry go

- Cycle time **dey break flow time down** into engineering stage, coding, review,
  testing, deploy, and na di diagnosis layer under dat summary number.
- Separate **wait time from active time** inside each stage; queueing usually
  dominate active effort (topik 2.5).
- Look for **shared bottleneck across team** before you assume say slowdown na one
  team own; shared cause often be platform investment opportunity.
- Set **stage-specific improvement target**, no be vague overall goal, so team know
  exactly where to focus.
- Stage boundary dey exposed to di same **definition drift** risk like flow time
  itself; audit dem from time to time.
- Topik 2.7 give di mathematics under am, Little's law, for why work in process
  and cycle time dey move together.

## Reference and more tin to read

- *The Principles of Product Development Flow*, by Donald G. Reinertsen
  (queueing theory and batch-size reasoning wey dey under cycle-time analysis).
- *Actionable Agile Metrics for Predictability*, by Daniel S. Vacanti
  (cycle-time and flow-based measurement for software delivery).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (lead time and im relationship to delivery
  performance).
- *The Goal*, by Eliyahu M. Goldratt (theory of constraints, and di prinsipol to
  find and fix di real bottleneck instead of to optimize everywhere).
