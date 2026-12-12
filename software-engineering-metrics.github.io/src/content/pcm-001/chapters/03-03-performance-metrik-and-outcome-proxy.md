# 3.3 Performance metrics and outcome proxies

## Overview and why e matter

**Performance**, di P for SPACE (topik 3.1), na di dimension wey pipol most often mix
up wit activity, and dat confusion na exactly wetin dis topik dey to prevent.
Performance dey ask whether engineer or team work really produce good [outcome](https://en.wikipedia.org/wiki/Outcome_(probability)):
feature wey ship and work, system wey remain reliable, change wey move business or
user metric for di correct direction. Activity (topik 3.4) only dey ask how much
movement happen. Team fit dey very active and low performing, dey ship constant small
change wey never move outcome, and di reverse also possible: team wey dey ship rarely
but whose change reliably land exactly correct.

Di difficulty wit dis dimension na say outcome often no fit attribute to one pesin or
even one team; software outcome dey come out from collaboration, from decision wey
pipol make months earlier wey don since move to oda project, from market condition wey
no engineer control. SPACE researcher clear about dis: performance suppose dey measure
at system or team level using plenty, converging signal, no be reduced to one number
and certainly no be attributed to individual engineer alone. Dis topik take dat
guidance serious and treat individual performance attribution as trap to avoid on
purpose, no be shortcut to take wen e convenient.

For big team, to get performance measurement right na wetin separate metrics programme
wey really improve outcome from one wey just reward visible busyness. Enterprise
organization wey dey compare performance across many team need signal wey resist
gaming through raw output volume; gofament organization wey dey justify technology
investment to oversight body need to show say engineering effort produce real outcome,
no be just delivered artefact, wey be precisely topik 1.3 outcomes-over-output
prinsipol wey apply to dis specific dimension.

## Main prinsipol dem

- **Performance measure whether work produce good outcome, no be how much work
  happen.** Dis na di core difference from di activity dimension.
- **Use plenty, converging signal, never one performance number.** No individual proxy
  reliable enough to stand alone.
- **Measure at team or system level.** Individual outcome attribution usually
  unreliable and e invite exactly di gaming wey dis book warn against everywhere.
- **Quality na part of performance, no be separate matter.** Work wey ship but break
  somtin else no really perform well.
- **Performance signal wit no decision join am na decoration**, exactly per topik 1.1
  general prinsipol wey apply to dis dimension.

## Wetin we advise

### Combine several converging signal instead of one performance score

Draw performance evidence from plenty source: change failure rate (topik 2.10) and
defect-escape rate (topik 5.1) for quality, deployment outcome wey tie to real
feature adoption (topik 5.2) for whether di work matter, and qualitative peer or
manager assessment of team contribution to strategic goal for context wey pure metric
no fit capture. None of dis reliable alone; together, wen dem converge on di same
conclusion, dem far more trustworthy pass any one number fit be.

### Measure at team level, resist individual attribution

Software outcome rarely be di product of one pesin work alone; dem come out from
design decision, review feedback, earlier work by pipol wey fit don since leave di
team, and collaboration across boundary. To attribute outcome to one engineer usually
be false precision wey ignore dis reality and create strong incentive for individual
to protect credit instead of to collaborate freely, exactly di kind incentive
distortion wey topik 1.2 warn against.

### Fold quality inside di definition of performance direct

Feature wey ship on time but cause wave of production incident no perform well, even
though naive output-only view go count am as delivered. Build change failure rate,
defect-escape rate, and post-release incident data direct inside how you assess
performance, instead of to treat quality as separate, disconnected matter wey dem only
measure for Part 4 and Part 6 of dis book.

### Use performance data to inform investment and process decision, no be individual ranking

Di productive use of performance data na to decide where to invest more (team wey
consistently deliver strong outcome deserve more resource and autonomy) and where to
investigate (team whose work consistently no dey land deserve help, no be blame, per
topik 1.1 diagnostic framing). To rank individual or team competitively against each
oda on performance data invite exactly di gaming and morale damage wey dis book warn
against and rarely produce beta outcome pass wetin di diagnostic use do.

### Be honest about attribution limit, especially for platform and enabling team

Team wey build shared infrastructure, internal tool, or platform capability (di
sibling `software-engineering-guide` book platform engineering topik cover dis
direct) often get dia contribution to outcome several step away from any single
customer-facing metric. Measure dis team performance through dia effect on di team dem
enable, adoption of dia platform, friction reduction wey consuming team report,
instead of to force direct-outcome metric wey no fit onto work wey inherently
indirect.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| One performance score per team | Simple to present and compare | False precision; e hide which signal under am really drive di score |
| Plenty converging signal | More trustworthy, resist single-metric gaming | Harder to summarize inside one number; need more context to interpret |
| Team-level performance measurement | Match how software outcome really dey come out | No fit direct ansa kweshon about individual contribution |
| Individual-level performance attribution | Feel more direct actionable for review | Usually false precision; strong gaming and credit-protection risk |

Di main tension na **precision versus honesty**. One performance number per team, or
worse, per individual, easy to compare and rank, but dat precision usually false, e
hide real uncertainty about attribution and quality behind clean-looking figure.
Solve am by to accept less tidy, multi-signal picture as di honest one, and by to
resist pressure from leadership or performance-review process to collapse am back into
one falsely precise score.

## Kweshon to discuss wit your team

1. **Our current performance measurement combine plenty converging signal, or e depend
   on one number wey feel more precise pass as e really be?** Audit anytin you
   currently call "performance metric" and check how many independent, converging
   signal really feed inside am.

2. **We don ever attribute team or individual performance without account for di
   collaborative, cross-team nature of how di outcome really happen?** Pick recent
   success story and trace how much of am depend on pipol, decision, or earlier work
   outside di credited team or individual.

3. **Our performance measurement include quality, or only delivery speed and output
   volume?** Shipped feature wey later cause serious production incident no suppose
   score as high performance; check whether your current measurement go really catch
   dis case.

4. **How we dey measure di performance of platform or enabling team whose contribution
   to outcome indirect?** If di honest ansa be "we no dey do am well," dat gap worth
   to name and address direct instead of to leave dose team effectively unmeasured or
   unfairly measured against customer-facing outcome metric wey no fit dia work.

5. **Performance data don ever dem use to rank individual competitively against each
   oda, formally or informally?** Dis drift, like di satisfaction-data risk for topik
   3.2, damage both di data honesty and di team willingness to collaborate openly.

6. **Wen our converging signal disagree, high delivery speed but rising defect rate,
   for eksampol, wetin we conclude, and our process handle dat disagreement well?**
   Disagreement between signal na valuable information by imself; discuss whether your
   team currently treat am as noise to ignore or as real finding worth to investigate.

## How e be for different sector

**Startup.** Performance usually visible direct: di feature work, customer adopt am,
di metric move. Formal multi-signal measurement often no necessary for dis size; di
risk instead na to attribute success or failure too quick to one pesin for
fast-moving, very collaborative small team where credit and blame rarely belong to
just one individual.

**Small business.** Combine any delivery and quality data wey you already get (topik
2.10, topik 5.1) wit direct, honest talk about whether recent work really help di
business, instead of to build formal multi-signal instrumentation wey you no get
capacity to maintain.

**Enterprise.** Na here di discipline of team-level, multi-signal measurement earn im
investment, since di pressure to reduce performance to one comparable number across
dozens of team strongest here, and di damage from false precision compound across di
whole organization resourcing decision. Resist dat pressure clear and build di
multi-signal case for why e matter.

**Gofament.** To show say engineering investment produce real outcome, no be just
delivered artefact, often be di central kweshon oversight body dey ask. Multi-signal
performance measurement, wey tie clear to outcome metric (topik 5.3) instead of
delivery-only proxy, give far stronger, more defendable ansa pass activity or delivery
count alone.

## Eksampol dem

**Enterprise.** One retail technology company leadership don dey informally rank
engineering team by story point wey dem complete per sprint, treat am as performance
proxy. After dem adopt multi-signal approach, wey combine delivery data, change failure
rate, and post-release feature adoption, leadership find say di team wit di highest
story-point completion rate get di lowest feature-adoption rate for di company: dem
dey ship fast but dey build tin wey customer no use. To reallocate dat team roadmap
priority based on di fuller performance picture, instead of di misleading
single-number ranking, redirect big engineering capacity toward higher-impact work
inside one quarter.

**Gofament.** One national tax agency engineering programme need to show oversight
committee say one major systems investment don improve performance, no be only deliver
di contracted scope. Instead of to report story-point or milestone completion alone, di
programme present converging set of signal: reduced processing error rate, reduced
median processing time, and higher successful self-service completion rate, all tied
to di specific system component wey dem deliver. Di multi-signal, outcome-tied
presentation satisfy di committee scrutiny for way wey simple "delivered on schedule"
report from earlier programme don fail to do di year before.

## Business case: why, ROI, and TCO

Di return to measure performance through converging, outcome-tied signal instead of
false-precision single number na beta resourcing decision: organization wey fit see
which team work truly move outcome fit invest more where e matter and investigate
where e no matter, instead of to reward whichever team happen to look busiest. Di
retail eksampol above dey typical: misleading single-number ranking don dey direct
investment attention away from where e for really help.

Di total cost of ownership higher pass single-metric approach, because e need to
combine data from plenty source (delivery, quality, outcome) and resist organization
pressure to collapse di picture back into one comparable number. Dat cost worth to pay
because di alternative, falsely precise single score, actively mislead di resourcing
decision wey performance data suppose inform.

## Bad habit and trap dem

- **To mix up activity wit performance:** di most common error wey dis dimension dem
  design specifically to prevent.
- **Individual performance attribution for collaborative, cross-team outcome:** usually
  false precision wey discourage collaboration.
- **To commot quality from di definition of performance:** e reward work wey ship but
  break somtin else.
- **To force direct-outcome metric onto platform or enabling team:** e measure di wrong
  tin for work wey inherently indirect.
- **To collapse plenty converging signal back into one falsely precise number under
  organization pressure:** e lose di honesty wey di multi-signal approach dem build to
  give.
- **To use performance data to rank individual competitively:** e damage both data
  honesty and team collaboration.

## Maturity model

- **Level 1, Initiate:** Performance dem mix up wit activity or output volume, measured
  wit one number wey nobody examine.
- **Level 2, Develop:** Some quality signal dem consider beside output, but no
  consistent multi-signal approach and individual attribution still dey happen
  informally.
- **Level 3, Standardize:** Performance dem measure at team level using plenty,
  converging signal including quality, consistently across di organization.
- **Level 4, Manage:** Disagreement between converging signal dem actively investigate;
  platform and enabling team get proper indirect performance measure wey suit dia real
  work.
- **Level 5, Orchestrate:** Performance data direct inform resourcing and investment
  decision, and di organization fit point to specific reallocation decision wey
  multi-signal view allow and single-number view go miss.

## Tin to yarn about

1. Which one number we dey currently use as performance proxy wey we suppose retire for converging set?
2. We don ever credit outcome to di wrong team or pesin because attribution no clear?
3. How we currently measure di performance of platform or enabling team?
4. How e go look if our converging signal disagree wit each oda next quarter?
5. Where story-point or delivery-count ranking don misdirect our investment attention?

## Main tin to carry go

- Performance measure whether work produce **good outcome**, no be how much movement
  happen; no mix am up wit activity (topik 3.4).
- Use **plenty, converging signal**, never one performance number, and dey suspect
  false precision.
- Measure at **team or system level**; individual outcome attribution usually
  unreliable and damage collaboration.
- **Quality na part of performance**, no be separate, disconnected matter.
- Give platform and enabling team **proper indirect** performance measure instead of to
  force direct-outcome metric wey no fit onto dia work.

## Reference and more tin to read

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (outcome-based performance measurement).
- *Team Topologies*, by Matthew Skelton and Manuel Pais (platform and enabling
  team structure and how to measure dia contribution).
- *Measuring and Managing Performance in Organizations*, by Robert D. Austin
  (di risk of false-precision performance metric).
