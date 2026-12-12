# 7.3 Metric inflation and quality dilution risks

## Overview and why e matter

Dis topik name, direct and specifically, di two failure mode wey topik 7.1 warn say dis
book whole framework gats guard against as AI-assisted development turn standard
practice: **metric inflation**, number wey dey rise without matching real value, and
**quality dilution**, slow erosion for code quality wey dey outrun di industry current
ability to detect am through existing review and testing practice. Dis no be new risk
category wey dis book never name, metric inflation na topik 1.2 Goodhart's law and topik
1.2 substitution gaming apply for scale, and quality dilution na topik 4.2
coverage-effectiveness gap and topik 5.1 escaped-defect concern, both don grow. Wetin new
na di speed and scale wey generative AI fit produce both failure mode at di same time,
faster pass wetin most organization existing guardrail dem design to catch.

Di specific mechanism wey dis topik concern dey subtle: AI-generated code very often look
correct. E follow familiar idiom, use variable name wey look correct, and pass surface
read far more reliably pass truly careless human-written code typically do, precisely
because dem train am on big body of code wey look correct. Dis make AI-generated defect
harder for human reviewer to catch through di kind of pattern-matching,
does-dis-look-right review wey catch many human-introduced bug, because di AI-generated
version dey specifically optimized, in statistics sense, to look right whether or not e
actually be.

For big team, dis topik risk compound wit scale for way wey suppose concern enterprise
and gofament organization specifically: metric inflation across dozens of team at di same
time fit produce organization-wide false signal of better productivity wey take big time
and analysis to undo, exactly as topik 7.1 financial technology eksampol show. Quality
dilution wey outrun detection capability even more serious in regulated, safety-critical,
or public-trust context, where di cost of undetected defect wey reach production carry
consequence well pass di immediate engineering concern.

## Main prinsipol dem

- **Metric inflation and quality dilution na bigger version of risk wey dis book don
  already name**, no be entirely new category; di existing guardrail still apply, but e
  need work harder.
- **AI-generated code "look correct" quality make am specifically harder for human
  pattern-matching review to catch subtle defect.** Dis na different risk from ordinary
  human error.
- **Di speed of dis shift fit outrun organization ability to adapt im guardrail**, wey
  create real, time-limited exposure window.
- **Existing quality metric (Part 4) remain valuable but fit need recalibration**, no be
  replacement, for light of dis new risk profile.
- **Detection capability imself need deliberate investment**, since di review and testing
  practice wey dis book cover dem design before dis specific risk dey for dis scale.

## Wetin we advise

### Recalibrate change failure rate and escaped defect threshold for AI-heavy work

Where team or code area don adopt AI assistance heavily, apply topik 2.10 and topik 5.1
severity-weighted tracking wit extra sensitivity, at least until your organization don
build enough evidence (topik 7.2) to sabi whether di historical relationship between dis
metric and real risk still hold unchanged for AI-assisted work specifically. Treat dis
recalibration as temporary, evidence-gathering posture, no be permanent, unexamined
assumption for either direction.

### Invest specifically for detection capability wey resist di "look correct" problem

Traditional code review, wey rely heavy on reviewer pattern recognition for wetin look
right, specifically weak against AI-generated code wey look correct but subtly wrong.
Invest correspondingly more for detection method wey no rely on visual pattern-matching:
[mutation testing](https://en.wikipedia.org/wiki/Mutation_testing) (topik 4.2), wey test real behaviour instead of appearance, and
property-based or invariant-based testing, wey verify logical correctness instead of
surface plausibility, both turn far more valuable specifically because of dis shift.

### Watch for metric inflation across di whole delivery pipeline, no be only where code dey generate

Metric inflation from AI-assisted development no dey limited to di coding stage; e fit
spread through di whole cycle-time chain (topik 2.6): bigger volume of AI-generated pull
request fit puff up pull request throughput metric (topik 2.9) even while di useful
signal wey dat metric dem design to capture originally, real team throughput, stay flat
or even drop once you properly account for review burden and correction cost. Audit your
full metric set for dis spread pattern, no be only di most obvious, direct
AI-adjacent metric.

### Build clear, time-limited recalibration plan instead of permanent suspicion posture

Di extra scrutiny wey dis topik advise proper during active period of adoption and
uncertainty, but e no suppose turn permanent, unexamined tax on AI-assisted work forever.
As your organization build real evidence through topik 7.2 measurement discipline, change
threshold and guardrail based on wetin dat evidence really show, tighten more where risk
dey confirmed, relax where e no dey, instead of either to ignore di risk entirely or
treat every piece of AI-assisted code wit permanent, undifferentiated suspicion no matter
di evidence wey dey gather.

### Communicate dis risk openly instead of to treat am as reason to resist AI adoption

Frame dis topik guidance as risk management for truly valuable new capability, no be as
argument against AI-assisted development generally. Organization wey communicate dis
specific, named risk clearly and build matching guardrail against dem, exactly as dis
book advise for every oda metric and technique wey e cover, adopt AI assistance more
safely and more sustainably pass one wey either ignore di risk or treat am as reason for
blanket resistance to truly useful set of tool.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| No recalibration, treat AI-assisted work same as human-written code | Simple, no process change | Miss specific, evidence-suggested higher risk profile |
| Blanket, permanent extra scrutiny of all AI-assisted code | Maximize short-term risk reduction | Unsustainable tax on truly valuable capability; ignore evidence wey dey gather |
| Time-limited, evidence-driven recalibration | Balance risk management wit sustainable adoption | Need ongoing measurement discipline (topik 7.2) to sabi wen to relax scrutiny |
| Investment for detection method wey resist "look correct" defect | Address di specific new risk direct and durably | Need up-front investment for mutation and property-based testing infrastructure |

Di main tension na **caution versus adoption speed**. Too much, permanent caution waste
much of AI-assisted development real value; not enough caution risk di metric inflation
and quality dilution wey dis topik name, possibly for big scale before detection. Solve
am through di time-limited, evidence-driven approach wey dis topik advise: extra scrutiny
now, calibrated down or up as real evidence from topik 7.2 measurement discipline gather,
instead of either permanent blanket policy or unexamined assumption say notin don change.

## Kweshon to discuss wit your team

1. **We don recalibrate our change failure rate or escaped defect threshold for AI-heavy
   work, or we dey apply pre-AI-era threshold unchanged?** If e unchanged, discuss whether
   dat reflect deliberate, evidence-based decision or just absence of attention to di
   kweshon.

2. **We get detection method, like mutation testing, wey no rely on reviewer visual
   pattern-matching, or our review process entirely depend on human eye to assess whether
   code "look right"?** Dis na di specific weakness wey dis topik identify; assess your
   current detection capability against am honest.

3. **Metric inflation don spread pass di coding stage into our pull request or deployment
   metric, and we go currently notice if e happen?** Waka through your full cycle-time
   chain dey look for dis spread pattern, no be only di most obvious point of origin.

4. **Our current extra scrutiny of AI-assisted code, if any, based on evidence wey don
   gather, or na unexamined, endless default wey nobody ever reconsider?** Discuss wetin
   evidence go need to gather before you consider to relax or tighten current guardrail
   more.

5. **How we dey communicate dis topik risk inside: as reason for caution and matching
   guardrail, or as hidden argument against AI adoption generally?** Be honest about how
   dis conversation really dey land wit your team, since message wey dem receive as
   blanket resistance rarely produce di matching, evidence-based response wey dis topik
   advise.

6. **How e go look if our organization discover, only after big scale, say both metric
   inflation and quality dilution don dey happen at di same time and nobody detect am?**
   Dis solid, small uncomfortable scenario worth to name clear as di specific failure wey
   dis topik guardrail dem build to prevent.

## How e be for different sector

**Startup.** Quick adoption wit limited review capacity make dis topik risk especially
sharp for small team; di "look correct" detection problem harder to catch wit fewer, less
specialized reviewer. Invest early for at least light mutation testing on your most
critical code path, even if full coverage no dey possible yet.

**Small business.** Formal recalibration process likely no necessary for dis size, but
simple, clear awareness say AI-generated code deserve small more doubting read pass
usual, specifically because e tend to look more confidently correct pass wetin e really
be, cost notin and direct address dis topik core concern.

**Enterprise.** Metric inflation and quality dilution both compound well for scale, since
false signal or undetected quality problem across dozens of team at di same time far more
serious and far harder to undo pass di same issue on one team. Invest deliberately for
organization-wide detection capability upgrade (mutation testing infrastructure,
property-based testing adoption) and for di time-limited recalibration discipline wey dis
topik advise, tracked centrally.

**Gofament.** Di consequence of undetected quality dilution especially serious in
regulated, safety-critical, or public-trust context wey common for gofament system. Apply
extra, evidence-driven scrutiny specifically to AI-assisted change for high-consequence
code path (topik 6.4 exposure-and-exploitability weighting logic apply similarly here),
and be ready to show, to auditor or oversight body, exactly which detection capability
dey against dis specific risk.

## Eksampol dem

**Enterprise.** One insurance company claims-processing engineering team adopt AI coding
assistance widely and, six months later, notice slow but measurable rise for escaped
defect specifically for complex conditional logic, di kind of code where subtly wrong
edge-case handling both easiest for AI tool to generate in correct-looking way and hardest
for reviewer to catch by inspection alone. Investigation confirm di "look correct" pattern
wey dis topik describe: di defective code don consistently use idiomatic, familiar-looking
pattern wey pass review without to trigger di kind of scrutiny wey obviously unusual or
awkward human-written code for receive. Di team response target mutation testing
specifically at complex conditional logic company-wide, detection method wey resist di
surface-plausibility problem, and measure big reduction for dis specific defect category
inside two quarter.

**Gofament.** One tax authority wey dey pilot AI-assisted development for some of im
calculation-engine maintenance work build in di time-limited recalibration discipline wey
dis topik advise from di start, set clear six-month evidence-gathering period wit higher
review requirement for AI-assisted change to calculation logic specifically. Di evidence
wey dem gather show no statistically meaningful difference in defect rate for
well-scoped, narrow change, but e confirm higher risk for broader, more architecturally
significant AI-assisted change. Di agency policy wey result relax di extra scrutiny for di
narrow-change category while e keep and even strengthen am for architecturally
significant change, matching, evidence-based outcome wey neither di "no recalibration" nor
di "blanket permanent scrutiny" extreme for produce.

## Business case: why, ROI, and TCO

Di return to guard against metric inflation and quality dilution deliberately na to avoid
exactly di scenario wey di insurance company eksampol above show: undetected, slowly
compounding quality problem wey cost far more to discover and fix after di fact pass wetin
di detection investment, mutation testing infrastructure specifically target at di
highest-risk code, for cost early.

Di total cost of ownership include di detection-capability investment wey dis topik advise
and di ongoing discipline of evidence-based recalibration instead of either extreme,
permanent suspicion or permanent inattention. Dat cost small and time-limited compare to
di risk of big, scaled quality problem wey go undetected specifically because dem
engineer am, by di nature of how dis tool generate code, to look correct to di review
process wey organization already get.

## Bad habit and trap dem

- **To apply pre-AI-era threshold and detection method unchanged:** miss specific,
  evidence-suggested higher risk profile.
- **To rely entirely on human pattern-matching review for AI-generated code:** specifically
  weak to di "look correct" problem wey dis topik identify.
- **To miss metric inflation wey spread pass where code dey generate:** false signal fit
  spread through di whole delivery pipeline undetected.
- **Permanent, unexamined blanket scrutiny wit no evidence-based recalibration:** waste
  much of AI-assisted development real value for unsustainable way.
- **To communicate dis topik risk as blanket resistance to AI adoption instead of matching
  risk management:** undermine both safety and adoption.
- **No detection-capability investment specifically target at dis new risk profile:** leave
  di organization depend on review method wey dis topik don show specifically weak against
  am.

## Maturity model

- **Level 1, Initiate:** No awareness of metric inflation or quality dilution risk wey
  specific to AI-assisted development; existing guardrail and detection method dem apply
  unchanged.
- **Level 2, Develop:** Some awareness dey, but recalibration ad hoc and no
  detection-capability investment specific to dis risk dem don make.
- **Level 3, Standardize:** Recalibrated threshold and detection method wey resist di "look
  correct" problem (mutation and property-based testing) dem apply consistently to
  AI-assisted work.
- **Level 4, Manage:** Time-limited, evidence-driven recalibration discipline actively
  adjust scrutiny based on data wey don gather, and metric inflation spread dem actively
  monitor across di full pipeline.
- **Level 5, Orchestrate:** Di organization get mature, matching, continuously evolving
  risk-management posture toward AI-assisted development, communicated openly, wey neither
  waste im value through too much caution nor expose di organization to undetected quality
  dilution.

## Tin to yarn about

1. We don see any early evidence of di "look correct" defect pattern for our own AI-assisted code?
2. Which detection method go most direct address dis topik specific risk for us?
3. Metric inflation from AI assistance don spread enter any of our downstream pipeline metric?
4. Our current scrutiny of AI-assisted code evidence-based or na unexamined default?
5. How our team really dey receive dis topik guidance: as risk management or as resistance to AI adoption?

## Main tin to carry go

- Metric inflation and quality dilution na **bigger version of risk wey dis book don
  already name**, wey require existing guardrail to work harder, no be entirely new
  framework.
- AI-generated code tendency to **"look correct"** specifically weaken traditional,
  pattern-matching human code review.
- Invest for **detection method wey resist surface plausibility**, especially mutation and
  property-based testing.
- Apply **time-limited, evidence-driven recalibration** posture, no be permanent blanket
  suspicion or permanent unexamined trust.
- **Communicate dis risk as matching risk management**, no be as argument against AI
  adoption, to support both safety and sustainable use.

## Reference and more tin to read

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren, Jez Humble,
  and Gene Kim (di paired speed-and-stability discipline wey dis topik apply to new risk
  category).
- Jia, Yue, and Mark Harman, "An Analysis and Survey of the Development of Mutation
  Testing," *IEEE Transactions on Software Engineering* (2011): di detection method wey dis
  topik argue turn far more valuable.
- GitHub's research on AI pair programming and developer productivity (industry data on
  AI-assisted development outcome and risk).
- *The Tyranny of Metrics*, by Jerry Z. Muller (metric fixation and gaming risk, direct
  relevant to di metric inflation concern wey dis topik name).
