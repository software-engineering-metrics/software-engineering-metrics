# 4.3 Code churn and hotspot analysis

## Overview and why e matter

**Code churn** measure how often one file or module dey change over time, line wey
dem add, change, and delete across commit wey follow each oda. By imself, churn na
fairly weak signal: some file dey change often because dem dey under active,
healthy development, and some rarely change because dem stable and correct, no be
because nobody care. Di real diagnosis power of dis topik approach come from to
combine churn wit complexity (topik 4.1): file wey both often changed and very
complex, **hotspot**, far more likely to be source of defect and drag on team
velocity, and empirical research confirm dis consistently across many codebase and
organization.

**Hotspot analysis**, wey Adam Tornhill work on software analytics make popular,
specifically valuable because e need no manual survey or subjective judgement to
find im target. [Version control](https://en.wikipedia.org/wiki/Version_control) history already get everytin wey need to compute both
churn and, wen you combine am wit static analysis tooling, complexity, for every
file for codebase automatically. Dis let team or organization identify, wit real
evidence instead of story or di loudest complaint for retrospective, exactly which
small part of di codebase deserve refactoring attention first.

For big team, hotspot analysis solve real sharing problem: codebase wit hundreds of
thousands of line get far more code pass wetin any team fit afford to refactor
completely, and intuition about where di worst problem dey live often wrong, e lean
toward whoever complain last or whichever file senior engineer happen to dislike.
Enterprise and gofament organization wey dey manage big, long-lived codebase depend
on dis data-driven prioritization to direct truly scarce refactoring budget toward
code wey go produce di biggest return.

## Main prinsipol dem

- **Churn alone na weak signal; churn combined wit complexity strong.** Di
  combination, no be either metric alone, na wetin identify real hotspot.
- **Hotspot analysis need no manual survey.** Version control history already get
  everytin wey need to compute am automatically.
- **Hotspot na prioritization signal, no be automatic verdict.** Human judgement
  still need to decide wetin action one specific hotspot warrant.
- **Frequent change no dey bad by nature.** Some churn reflect healthy, active
  development instead of quality problem.
- **Dis analysis scale exactly where intuition fail**: for big codebase wey too big
  for any individual to survey and prioritize by feel alone.

## Wetin we advise

### Compute churn and complexity together, and rank by dia combination

Extract change frequency per file from version control history over meaningful
window, usually six months to one year, and pair am wit complexity measure (topik
4.1) for di same file. Rank file by di combination, commonly di product of churn
and complexity, instead of by either metric alone, since dis combination na wetin
di research under am consistently connect wit higher defect rate and maintenance
cost.

### Investigate di top hotspot wit human judgement before you act

Ranked hotspot list identify candidate for attention, no be automatic action list.
For each of your top hotspot, investigate wit human eye: dis na truly poorly
designed code wey need refactoring, or na file wey legitimately need to change often
because e sit for di centre of active, changing business logic, in which case di
priority fit be beta test or clearer documentation instead of structural rewrite.
Dis mirror topik 4.1 essential-versus-accidental complexity difference, apply here
to di combined churn-complexity signal.

### Cross-reference hotspot against incident and defect data

Where e dey available, check whether your identified hotspot correlate wit real
production incident (topik 6.2) or defect-escape data (topik 5.1). Strong
correlation validate di hotspot analysis as truly predictive for your specific
codebase and strengthen di business case to act on am; weak or absent correlation
suggest either data-quality matter or say churn and complexity no be, for your
particular context, di correct combination of signal to prioritize by.

### Track hotspot trend over successive analysis, no be only one snapshot

Run hotspot analysis again from time to time, quarterly common, and track whether
previously identified hotspot dey improve, worsen, or don resolve, and whether new
ones dey come out. Hotspot wey persist across several analysis cycle even though dem
flag am again and again show say either dem never really apply fix or previous fix
attempt no address di real problem under am.

### Use hotspot data to inform, no be to replace, team-level prioritization talk

Present hotspot analysis as evidence for prioritization discussion, no be as
automatic order wey override team own context judgement about wetin matter pass right
now. Team fit get good, legitimate reason to put one known hotspot aside for now,
planned rewrite wey dey come make incremental refactoring wasted effort, for
eksampol, and di analysis suppose inform dat talk, no be to replace am.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Intuition-based prioritization | Quick, no tooling needed, use team context knowledge | Lean toward recency, personal preference, and whoever complain loudest |
| Churn alone | Simple to compute | Weak signal by imself; frequent change no bad by nature |
| Churn combined wit complexity (hotspot analysis) | Strong, evidence-based, automatic from existing data | Need to combine two data source and interpret result wit judgement |
| Hotspot analysis cross-referenced wit incident data | Validated, strongest evidence for prioritization | Need reliable incident-to-code link, wey no every organization get |

Di main tension na **evidence versus context**. Hotspot analysis give objective,
scalable evidence wey intuition-based prioritization no fit match for di size of big,
unfamiliar, or long-lived codebase, but e no get di context judgement wey team get
about why one hotspot matter, or no matter, right now. Solve am by to treat hotspot
analysis as di evidence base for prioritization talk, combine wit, never replace, di
team own context judgement about timing and trade-off.

## Kweshon to discuss wit your team

1. **Wetin be our top five hotspot, ranked by churn and complexity combined, and dat
   ranking go match our team intuition about where our worst problem dey live?** Run di
   analysis and compare di result against wetin your team for guess before dem see di
   data; difference often be di most valuable finding.

2. **Our identified hotspot correlate wit real production incident or defect-escape
   data?** If you get di data to check dis, do am direct; if you no get am, dat gap dey
   worth to name as somtin to build toward.

3. **For our top hotspot right now, di problem under am na essential complexity wey
   legitimately need frequent change, or accidental complexity wey refactor fit truly
   fix?** Waka through di file together and make dis judgement clear instead of to
   assume either ansa.

4. **Previously identified hotspot don persist across several analysis cycle even though
   dem flag am?** If e be so, investigate honestly why: dem never really try fix am, or
   previous attempt no address di real cause.

5. **We currently prioritize refactoring work based on evidence, or based on whoever
   complain last or loudest?** Be honest about your team real current prioritization
   process and how e compare to wetin evidence-based hotspot analysis for suggest.

6. **Wetin e go cost us, in defect rate or delivery slowdown, to leave our current top
   hotspot unaddressed for another year?** Dis kweshon force solid cost estimate wey fit
   anchor prioritization decision, instead of to leave di hotspot as abstract,
   easy-to-push-aside matter.

## How e be for different sector

**Startup.** Formal hotspot analysis usually no necessary wit small, young codebase wey
di whole team still hold for dia head together. Di technique turn valuable specifically
once di codebase don grow pass di size where any individual fit reliably identify di
worst area from memory alone, often somewhere for di first one or two year of steady
growth.

**Small business.** Free or cheap tooling fit extract churn data direct from your
existing version control history wit minimal setup; combine am wit any complexity data
wey your existing linter or static analysis tool already report, instead of to invest for
special commercial hotspot-analysis software for dis size.

**Enterprise.** Hotspot analysis na where evidence-based prioritization earn di most
return, since intuition truly fail for size of codebase wey span hundreds of service and
thousands of file. Invest to run dis analysis regularly across di whole codebase and
cross-reference am against incident data to build validated, defendable case for
refactoring investment.

**Gofament.** Long-lived system, sometimes decades old, na natural fit for hotspot
analysis, since di piled-up version control history give rich, long-term signal about
which part of di system don truly prove troublesome over time. Dis evidence-based
approach also be persuasive, solid tool to justify modernization investment to
stakeholder wey need more pass engineer informal opinion to approve funding.

## Eksampol dem

**Enterprise.** One insurance company claims-processing platform, wey span over two
million line of code across dozens of service, don pile up years of informal complaint
about "di claims-validation module" wey dey troublesome, but no formal prioritization
ever follow from dat complaint. Hotspot analysis wey combine six months of churn data
wit complexity score identify completely different file, one shared currency-conversion
utility wey bury deep inside dependency wey pipol rarely discuss, as di real top
hotspot, one wey never come up for any retrospective complaint. Cross-reference against
incident data confirm say dis utility dey involved for bigger share of
financial-calculation defect over di previous year, and targeted refactor of dat
specific utility, instead of di module wey everybody dey informally blame, produce
measurable reduction for related incident inside di next quarter.

**Gofament.** One state motor vehicle agency licensing system wey don old for decades
undergo hotspot analysis as part of modernization business case. Di analysis identify
small cluster of file, wey represent under 3% of di total codebase, wey responsible for
bigger share of both churn and complexity, and cross-reference against di agency
incident log show say dis same cluster account for almost 40% of all reported system
defect over di previous three years. Dis solid, evidence-based finding, far more
persuasive pass general claim say "di system old and need modernization," become di
centrepiece of successful budget request for targeted, incremental modernization effort
wey focus specifically on dat cluster instead of far more expensive full system
replacement.

## Business case: why, ROI, and TCO

Di return for hotspot analysis na targeted, evidence-based investment: both eksampol
above show case where formal analysis redirect refactoring attention away from where
informal complaint don focus am and toward where di data actually show di problem dey
live, produce measurably beta return pass wetin untargeted or intuition-driven
investment for do.

Di total cost of ownership low, since churn data come direct from existing version
control history and complexity data usually already dey available from static analysis
tooling (topik 4.4); di main investment na di periodic analysis effort and di human
judgement time to interpret result and decide wetin action each identified hotspot
warrant.

## Bad habit and trap dem

- **To use churn alone without complexity:** weak signal by imself wey fit flag
  healthy, actively developed code as false positive.
- **To treat hotspot ranking as automatic action list wit no human judgement:** e miss
  di essential-versus-accidental difference wey decide di correct response.
- **To prioritize refactoring based on di loudest complaint instead of evidence:** often
  misdirect effort away from where di data actually show di problem dey live.
- **Never to cross-reference hotspot against incident or defect data:** e miss di
  validation step wey strengthen di case to act on di analysis.
- **To run di analysis once and never repeat am:** e miss whether fix effort really dey
  work over time.
- **To ignore persistently flagged hotspot without investigate why fix never stick:** e
  waste di diagnosis value of repeated analysis.

## Maturity model

- **Level 1, Initiate:** Refactoring priority dem set by intuition or complaint volume,
  wit no churn or complexity data wey inform di decision.
- **Level 2, Develop:** Some team informally check churn or complexity data, but no
  consistent, organization-wide hotspot analysis practice.
- **Level 3, Standardize:** Hotspot analysis wey combine churn and complexity run
  regularly and consistently inform refactoring prioritization across di organization.
- **Level 4, Manage:** Hotspot dem cross-reference against incident and defect data to
  validate di analysis, and trend across successive cycle dem actively track.
- **Level 5, Orchestrate:** Di organization fit point to specific, measurable
  defect-rate or delivery improvement from hotspot-informed refactoring investment, and
  di analysis na routine, trusted input to engineering investment decision.

## Tin to yarn about

1. How our top hotspot list go look if we run dis analysis today?
2. Dat list go match, or go against, our team current informal sense of our worst problem area?
3. We get data to cross-reference hotspot against real incident?
4. One known problem area don persist even though dem don try fix am before, and why?
5. Wetin e go cost us to leave our current top hotspot unaddressed for another year?

## Main tin to carry go

- **Churn combined wit complexity** identify real hotspot far more reliably pass either
  metric alone.
- Hotspot analysis need **no manual survey**; e fit compute automatically from existing
  version control and static analysis data.
- Treat hotspot ranking as **evidence for prioritization**, no be automatic verdict;
  human judgement still need.
- **Cross-reference hotspot against incident and defect data** to validate di analysis
  and strengthen di case to act on am.
- Track hotspot **across successive analysis cycle** to confirm say fix really dey work,
  no be only once as snapshot.

## Reference and more tin to read

- *Your Code as a Crime Scene*, by Adam Tornhill (di foundashon text on hotspot analysis
  wey combine churn and complexity from version control data).
- *Software Design X-Rays*, by Adam Tornhill (more technique for behaviour-based code
  analysis using version control history).
- Nagappan, Nachiappan, and Thomas Ball, "Use of Relative Code Churn Measures to Predict
  System Defect Density," *ICSE* (2005): empirical research on di relationship between
  churn and defect density.
- *Refactoring: Improving the Design of Existing Code*, by Martin Fowler (technique to
  address accidental complexity once you identify am).
