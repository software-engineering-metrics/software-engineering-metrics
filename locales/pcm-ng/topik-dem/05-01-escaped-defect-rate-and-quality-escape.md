# 5.1 Escaped defect rate and quality escapes

## Overview and why e matter

**Escaped defect rate** measure di defect wey reach production and affect real user,
different from di defect wey dem catch earlier through testing, code review, or
static analysis, all of dem covered for Part 4 of dis book. Di difference matter
plenty: defect wey dem catch for code review cost minutes to fix and no user ever
see am; di same defect, if e escape go production, fit cost hours of incident
response, real customer harm, and measurable dent for trust. Dis metric na, for
real sense, di final scorecard for everytin Part 4 cover, since rising escaped
defect rate even though internal quality metric strong (complexity, coverage,
static analysis) usually mean say dose internal signal no really dey catch di
failure mode wey matter to real user.

Dis topik treat escaped defect wit di seriousness wey dia cost deserve while e
resist di temptation to treat di raw count as simple scoreboard. No all defect
equal: typo for help text wey pipol rarely see and data-corruption bug for financial
transaction system both, technically, na escaped defect, and to treat dem di same
way produce metric wey either too noisy to act on or, worse, actively misleading
about where di real risk dey live. Dis topik core advice, severity-weighted tracking
wit careful attention to how defect dey classified, aim direct at dat problem.

For big team, escaped defect rate na one of di clearest bridge between dis book
internal engineering metric and di customer-facing world wey Part 5 as a whole
concern wit. Enterprise organization use am to justify investment for di testing and
review practice from Part 4; gofament organization, where escaped defect fit mean
wrong benefit calculation or failed public service interaction, treat am as direct
measure of public trust and legal exposure, no be merely internal engineering
statistic.

## Main prinsipol dem

- **Escaped defect rate na di final scorecard for internal quality practice.**
  Rising rate even though Part 4 metric strong mean say dose metric no dey catch
  wetin matter.
- **Severity matter pass raw count.** Weight defect by real customer or business
  impact, no be by to treat every escape di same.
- **Classification consistency essential.** Two team wey classify severity different
  produce number wey no fit compare fair.
- **Dis metric dey exposed to definition gaming**, exactly like change failure rate
  (topik 2.10): to narrow wetin count as "defect" flatter di number without reduce
  real customer harm.
- **Root-cause categorization turn count into diagnosis tool.** To know *why*
  defect escape more actionable pass to know only how many escape.

## Wetin we advise

### Weight escaped defect by severity, using consistent, documented scale

Classify every escaped defect using fixed severity scale (commonly critical, major,
minor, or numbered equivalent) based on real customer or business impact: data loss
or corruption, security exposure, and complete feature unavailability sit for di
top; cosmetic matter wit no functional impact sit for di bottom. Track
severity-weighted trend, no be only raw count, so spike for minor matter no go
visually swamp smaller but far more serious increase for critical ones.

### Standardize classification criteria across team

Different team wey dem leave to classify severity on dia own go drift toward
different standard, some strict, some lenient, make cross-team comparison
meaningless and, worse, create incentive to classify generously downward to keep
team own number looking beta (one version of topik 1.2 definition gaming). Publish
clear, example-based classification criteria, and from time to time audit sample of
classification across team to check consistency.

### Track [root cause](https://en.wikipedia.org/wiki/Root_cause_analysis), no be only count and severity

For every escaped defect, record why e escape: testing gap, missed edge case for
requirement, environment difference between staging and production, review wey miss
di matter. Join dis root-cause data over time to find systematic pattern, if one
specific category (make we say, environment-difference defect) dominate your escape,
e point direct to specific, fixable process gap instead of vague general call to
"test more."

### Connect escaped defect back to dia original internal quality signal

Where possible, trace escaped defect back to di code area e come from and check
whether dat area show warning sign for Part 4 metric: e be complexity hotspot
(topik 4.1, topik 4.3), e get low mutation-kill rate (topik 4.2), static analysis
flag anytin nearby (topik 4.4). Dis connection na wetin validate whether your
internal quality metric really predict real customer-facing defect, or whether dem
dey measure somtin wey, for your specific context, no correlate wit wetin customer
really experience.

### Guard against defect classification turn blame exercise

Frame defect root-cause analysis clear as system kweshon, per topik 1.1 diagnostic
framing, no be individual-blame exercise. Team wey fear blame for escaped defect get
strong incentive to under-report, misclassify downward, or resist thorough
root-cause analysis, all of dem spoil di very data wey dis topik depend on.
Blameless postmortem practice, wey topik 6.2 cover deeper, apply direct here.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Raw escaped defect count | Simple to report | Treat typo and data-corruption bug di same; noisy and misleading |
| Severity-weighted tracking | Reflect real customer impact more correct | Need consistent, disciplined classification |
| Team-independent classification standard | Flexible, low coordination overhead | Produce number across team wey no fit compare; invite lenient drift |
| Standardized, audited classification | Fair, comparable, resist gaming | Need ongoing governance and periodic audit effort |

Di main tension na **local flexibility versus cross-team comparability**. To let each
team classify defect severity any way wey suit dia own context simpler to implement
but produce number wey no fit compare fair or join at organization level, and create
quiet incentive for team to classify generously to protect dia own metric. Solve am
by to invest for standardized, documented classification criteria and periodic
cross-team audit, treat dis as governance work (topik 1.4) worth di investment given
how direct dis metric connect to real customer impact.

## Kweshon to discuss wit your team

1. **We track escaped defect by severity, or raw count dey treat small cosmetic matter
   di same as critical data problem?** Pull your real dashboard and check; if severity
   weighting never dey, dis na di single highest-value change wey dis topik advise.

2. **Two different team go classify di same defect severity di same way, or
   classification don drift apart across di organization?** Pick real, unclear past
   defect and make representative from two different team classify am separately;
   compare di result honestly.

3. **Wetin be our most common root cause for escaped defect, and our current process
   really address am, or we just dey respond to individual incident as dem happen?**
   Join your root-cause data over di last several months and look for di dominant
   pattern.

4. **Our escaped defect don trace back to area wey our internal quality metric
   (complexity, coverage, static analysis) don already flag as risky?** Dis connection
   validate whether your Part 4 metric truly predictive for your specific context, or
   whether dem dey miss di failure mode wey really matter.

5. **Our defect classification process feel safe, or engineer fear blame wen dem
   report or classify defect wey dem connect to?** Blame-prone culture systematically
   spoil dis data through under-reporting and lenient classification; be honest about
   your current culture here.

6. **Our escaped defect rate don ever improve suspiciously quick wit no matching change
   for testing or review practice?** Like change failure rate (topik 2.10), dis na di
   clearest sign say classification criteria, no be real risk, move.

## How e be for different sector

**Startup.** Formal severity classification often no necessary wit small volume of
defect and small team wey fit discuss each one direct. Di habit worth to adopt early
na just to track defect consistently from di start, even informally, so di historical
data dey once di team grow big enough to need more formal analysis.

**Small business.** Simple, shared severity scale, even three level (critical, major,
minor), wey whoever handle support and bug triage apply consistently, capture most of
dis topik value without need sophisticated tooling or special quality function.

**Enterprise.** Cross-team classification consistency na di highest-leverage investment
here, since inconsistent standard across dozens of team make organization-wide quality
comparison meaningless. Invest for documented, example-based classification criteria and
periodic auditing, and connect escaped defect systematically back to Part 4 internal
quality signal to validate which of dose signal really predictive for your
organization.

**Gofament.** Escaped defect for public-facing or benefits-calculation system carry legal
and public-trust weight pass im engineering cost. Treat severity classification wit
especial seriousness for defect wey affect citizen-facing service, and be ready make
classification decision face outside scrutiny, wey be strong argument for documented,
audited, consistent criteria instead of ad hoc judgement.

## Eksampol dem

**Enterprise.** One subscription software company escaped defect count don dey rise for
two quarter, and first concern focus on di raw number. Severity-weighted analysis show
say di increase almost entirely for minor, cosmetic matter, wey happen di same time as
recent UI redesign, while critical and major defect actually drop small over di same
period. Root-cause analysis of di minor-matter spike point to gap for
visual-regression testing specifically for di new UI component, targeted, cheap fix wey
for don miss entirely if di team don react to di raw, unweighted count as one quality
crisis wey no get parts.

**Gofament.** One state unemployment agency benefits-calculation system get escaped defect
wey wrongly deny small percentage of claim wey otherwise eligible for several months
before dem detect am. Root-cause investigation find say di defect start for code area wey
one internal quality review don flag as complexity hotspot (topik 4.1, topik 4.3)
eighteen months earlier, but dem never prioritize di hotspot for fix because no defect
never happen to make di risk solid. Di agency revised process now give clear higher weight
to hotspot-flagged area for testing and review priority specifically because of dis shown,
validated connection between internal complexity signal and real escaped-defect risk.

## Business case: why, ROI, and TCO

Di return to track escaped defect rate seriously, wit severity weighting and root-cause
analysis, na di ability to direct quality investment where e go really reduce
customer-facing harm, instead of to react to count wey no get parts wey mix trivial and
serious matter anyhow. Di subscription software eksampol above show dis clear: raw-count
reaction for don trigger broad, unfocused quality initiative, while di severity-weighted,
root-cause-informed response identify specific, cheap, targeted fix.

Di total cost of ownership include di classification discipline (consistent criteria,
periodic audit) and di root-cause tracking effort, both of dem mainly process investment
instead of tooling cost. Dat investment pay for imself direct for di cost of customer harm
and incident response wey you avoid by to direct quality effort toward di real, validated
source of escaped-defect risk.

## Bad habit and trap dem

- **To treat raw defect count as di metric:** e join trivial and serious matter and hide
  di real signal.
- **Inconsistent severity classification across team:** e make cross-team comparison
  meaningless and invite lenient classification drift.
- **No root-cause tracking:** e turn count into number wit no diagnosis value, leave
  systematic pattern invisible.
- **Blame-prone reporting culture:** e spoil data through under-reporting and lenient
  classification, exactly di incentive-exposure risk topik 1.2 warn about.
- **Never to connect escaped defect back to internal quality signal:** e miss di chance to
  validate, or disprove, Part 4 predictive metric against real outcome.
- **Suspiciously quick improvement wit no process change behind am:** di clearest sign
  say classification criteria, no be real risk, shift.

## Maturity model

- **Level 1, Initiate:** Escaped defect dem track, if at all, as raw count wit no severity
  weighting or root-cause analysis.
- **Level 2, Develop:** Some severity classification dey, but standard differ across team
  and root-cause tracking no consistent.
- **Level 3, Standardize:** Severity classification dem standardize and document across di
  organization, wit root-cause categorization wey dem apply consistently.
- **Level 4, Manage:** Escaped defect dem systematically trace back to internal quality
  signal to validate dia predictive value, and classification dem audit from time to time
  for consistency.
- **Level 5, Orchestrate:** Di organization fit point to specific, measurable reduction for
  escaped defect rate wey trace to targeted, root-cause-informed quality investment,
  validated against internal quality signal.

## Tin to yarn about

1. Our top escaped defect from last quarter go dey classified di same way by different team?
2. Wetin be our most common root cause for escaped defect, and we really dey address am?
3. Escaped defect don ever trace back to area wey our internal metric don already flag?
4. Our team feel safe to report and honestly classify defect wey dem cause?
5. Wetin severity-weighted view of our current defect count go show wey raw count dey hide?

## Main tin to carry go

- Escaped defect rate na di **final scorecard** for internal quality practice; rising rate
  even though Part 4 metric strong mean say dose metric no dey catch wetin matter.
- **Weight by severity**, using consistent, documented, audited classification scale, never
  raw count alone.
- Track **root cause**, no be only count and severity, to turn di metric into real diagnosis
  tool.
- **Connect escaped defect back to internal quality signal** (complexity, coverage, static
  analysis) to validate whether dose signal really predictive.
- Guard against **blame-prone culture** wey spoil reporting and classification through
  under-reporting and lenient drift.

## Reference and more tin to read

- *Site Reliability Engineering*, by Betsy Beyer, Chris Jones, Jennifer Petoff, and Niall
  Richard Murphy, eds. (blameless postmortem practice wey apply to defect root-cause
  analysis).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren, Jez Humble,
  and Gene Kim (di relationship between delivery practice and quality outcome).
- *Code Complete*, by Steve McConnell (defect classification and root-cause analysis
  practice).
- *The Field Guide to Understanding Human Error*, by Sidney Dekker (di system-level,
  blameless framing of failure investigation).
