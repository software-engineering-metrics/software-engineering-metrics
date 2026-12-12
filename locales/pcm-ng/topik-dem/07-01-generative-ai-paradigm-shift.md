# 7.1 The generative AI paradigm shift

## Overview and why e matter

For most of software engineering history, to write code slow and hard enough dat raw
output volume, line wey dem write, commit wey dem make, feature wey dem ship,
correlate at least loosely wit real effort and, imperfectly, wit real value. Dat
correlation never perfect, topik 3.4 give whole topik to why activity metric mislead
even for world before AI, but e strong enough dat many organization build metrics
programme on di hidden assumption say more code wey dem produce generally mean more
work don be done. [Generative AI](https://en.wikipedia.org/wiki/Generative_artificial_intelligence) coding assistant don break dat assumption
completely: tool fit now produce big volume of code wey look correct inside seconds,
at small fraction of di old cost, and dat volume tell you almost notin by imself about
whether di code wey result work, dey maintainable, or serve any real purpose.

Dis topik core claim be say dis na paradigm shift, no be small tooling change.
Paradigm shift change wetin your existing instrument actually measure, no be only
wetin value dem report. Speedometer still measure speed after you change motor engine;
several of dis book metric no survive dis transition so clean. Deployment frequency
(topik 2.10) fit rise because AI speed up truly valuable work, or because AI make am
too easy to generate many small, low-value change; di number alone no fit separate di
two again, di way e mostly fit, wit proper care, before. Di same logic apply wit even
more force to raw commit count, lines of code, and pull request volume, all of which
topik 3.4 don already warn against as individual metric, now dem amplify am into risk
wey relevant for team and organization level too.

For big team, dis shift arrive faster pass wetin most organization measurement
practice fit adapt, and di gap between adoption speed and measurement adaptation na
where di real risk for dis part dey live. Enterprise organization wey continue to
report pre-AI-era activity metric without adjustment risk to celebrate metric wey don
quietly stop to correlate wit value; gofament organization wey dey evaluate AI tooling
investment need clear understanding of exactly which metric remain trustworthy and
which no longer be, before dem commit to procurement or policy decision wey dem build
on old measurement assumption.

## Main prinsipol dem

- **Dis na paradigm shift for wetin metric measure, no be small change.** Some existing
  metric don quietly stop to mean wetin dem use to mean.
- **Output volume never be reliable proxy for value, and e don turn actively
  unreliable now.** Topik 3.4 warning always correct; dis shift make am far more
  costly to ignore am.
- **Di gap between AI adoption speed and measurement adaptation speed na di real
  risk.** Organization adopt di tooling faster pass dem reconsider dia metric.
- **No be every metric for dis book dey affected di same.** Outcome metric (Part 5) far
  more resilient to dis shift pass activity and raw output metric.
- **Dis shift dey across di whole industry and dey continue, no be one-time
  adjustment.** Expect continued change as di tooling and im adoption pattern dey
  continue to evolve.

## Wetin we advise

### Audit your existing metric set clearly for AI-era validity

Go through your current dashboard and, for each metric, ask direct: team wey dey use
AI assistance heavily but dey produce no more real value pass before go show better
reading on dis metric. Activity count, commit frequency, and raw deployment frequency
(without paired stability guardrail, topik 2.10) dey most exposed. Outcome metric from
Part 5, escaped defect rate, feature adoption, business outcome, comparatively
resilient, since dem measure di real result instead of di volume of activity wey
produce am.

### Re-examine deployment frequency and lead time specifically, wit extra guardrail attention

Topik 2.10 don already warn about substitution gaming, to split meaningful work into
trivial deploy to puff up di count. Generative AI make dis specific gaming pattern
dramatically cheaper and easier to produce, even by accident, since AI-assisted trivial
change now almost free to generate. Tighten your change-failure-rate guardrail (topik
2.10) specifically by proportion to how heavily one team don adopt AI-assisted
development, and watch deploy size trend even more closely pass before.

### Treat code review capacity as new, critical bottleneck

If AI assistance dramatically increase di volume of code wey pipol propose for review,
di review stage (topik 2.9), wey often don be di biggest wait-time contributor for di
delivery pipeline, turn even sharper constraint. Reviewer wey dem ask to evaluate far
higher volume of AI-generated code at di same pace as before go inevitably either slow
down di pipeline or reduce review depth, di exact rubber-stamp risk wey topik 2.9 don
already warn about, now under much greater pressure. Monitor review depth and quality
guardrail wit extra attention as AI-generated code volume rise.

### No assume say AI-generated code carry di same defect profile as human-written code

Early evidence and practitioner experience suggest say AI-generated code fit get
different defect profile pass human-written code: logic wey look correct but subtly
wrong, edge-case handling wey dem generate wit confidence but e incorrect, or code wey
pass surface review because e look idiomatic and reasonable, but nobody truly reason am
through wit real understanding of di system specific context. Treat dis as hypothesis
worth to actively test against your own escaped-defect data (topik 5.1), tag defect by
whether di code wey cause am mostly AI-generated, instead of to assume say di
historical defect-rate relationship wey your organization build im quality practice
around still hold unchanged.

### Update your metrics charter and governance process clearly for dis shift

Follow topik 1.4 governance discipline, no let dis shift happen to your metrics
programme passively. Clearly revisit your metrics charter, name which metric need new
guardrail, which need to retire, and which remain trustworthy, as deliberate governance
decision instead of unexamined drift. Document di reasoning, since dis na exactly di
kind of definition and context shift wey topik 1.4 warn say fit happen silently and dem
go discover am only much later.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Continue to report pre-AI metric unchanged | No disruption, familiar reporting | Risk to celebrate metric wey don quietly stop to correlate wit value |
| Full metric-set audit and deliberate revision | Restore trustworthy measurement | Need real analytical effort and organization change management |
| Abandon activity and output metric entirely | Commot di most exposed risk direct | Lose some legitimately useful context signal (topik 3.4 caveat) |
| Tighten guardrail without full audit | Quicker to implement | Fit miss metric whose exposure less obvious pass di clearest case |

Di main tension na **measurement continuity versus measurement validity**.
Organization understandably prefer to continue to report familiar metric for familiar
way, since to change metrics programme get real organization cost and disruption. But to
continue to report metric wey don quietly stop to measure wetin e use to measure dey
worse pass disruption, na active misdirection. Solve am by to treat dis as exactly di
kind of deliberate, documented governance change wey topik 1.4 describe, disruptive for
short term but necessary to keep di organization metric honest.

## Kweshon to discuss wit your team

1. **For each metric on our dashboard, team wey dey use AI assistance heavily but dey
   produce no more real value go show better reading?** Waka through your metric
   clearly wit dis test; dose wey fail am na your highest-priority candidate for revised
   guardrail or retirement.

2. **Our deployment frequency or commit volume don rise since we adopt AI coding
   assistance, and we check whether change failure rate or defect rate move too?** Pull
   di real paired data instead of to assume either positive or negative outcome.

3. **Our code review capacity dey keep up wit any increase for AI-assisted code volume,
   or review depth dey quietly spoil under increased pressure?** Check review-stage
   metric (topik 2.9) specifically for sign say rubber-stamp risk dey grow.

4. **We tag defect by whether di code wey cause am mostly AI-generated, and if so, wetin
   dat data show so far?** If you no currently tag dis, discuss wetin e go take to
   start, since dis data direct relevant to whether your historical quality assumption
   still hold.

5. **We don deliberately revisit our metrics charter (topik 1.4) for light of dis shift,
   or our measurement practice just continue unchanged?** If di honest ansa na di second
   one, dat gap na exactly wetin dis topik advise to close first.

6. **How e go look if our organization get caught unprepared by dis shift, dey celebrate
   metric wey don already stop to mean wetin we think e mean?** Dis solid, small
   uncomfortable thought experiment help motivate di audit wey dis topik advise before,
   instead of after, dat scenario actually happen.

## How e be for different sector

**Startup.** Quick AI tool adoption common and often na real competitive advantage, but
di same speed wey make adoption attractive make unexamined metric drift more likely.
Build di habit to check outcome metric (Part 5) beside any efficiency gain you report
from AI adoption, instead of to report velocity improvement alone.

**Small business.** AI coding assistance fit meaningfully extend small team capacity,
but resist di temptation to report raw output increase as clear success without check
quality guardrail; small team get less capacity to absorb undetected quality problem
pass bigger organization wey get more redundancy.

**Enterprise.** Di size of dis risk compound well here, since AI adoption across dozens
or hundreds of team at di same time fit shift metric validity across di organization
before any single team notice di pattern locally. Run di metric-set audit wey dis topik
advise at organization level, no be only team by team, and update governance (topik 1.4)
centrally and clearly.

**Gofament.** Public-sector organization often adopt new technology more carefully, but
di metric and benchmark wey dem use to evaluate gofament technology programme often
come from or dey compare against private-sector industry data wey imself dey shift
under dis same pressure. Understand clearly which industry benchmark wey you compare
against dis shift don affect before you use dem to set expectation or evaluate
performance.

## Eksampol dem

**Enterprise.** One financial technology company engineering leadership notice say
deployment frequency don rise almost 40% inside di two quarter after broad AI coding
assistant adoption, and first report dis as straight productivity win for board
presentation. More careful follow-up analysis, wey one doubting board member kweshon
about whether dem check quality push, find say change failure rate don rise almost in
step wit deployment frequency, cancel di apparent gain completely once dem actually
examine di paired stability metric. Di company revised reporting now clearly present
deployment frequency and change failure rate together anytime dem make AI-assisted
productivity claim, avoid di earlier, almost public, misleading claim.

**Gofament.** One state gofament IT department wey dey pilot AI coding assistance for
some of im engineering team find say raw code output per engineer don increase well,
figure wey dem first cite favourably for internal pilot review. Closer analysis, wey dis
book guidance push after dem put am inside di department evaluation framework, examine
escaped defect rate for AI-assisted versus non-AI-assisted work specifically and find
small higher defect rate for di AI-assisted group, concentrate for edge-case handling
for unusual citizen circumstance wey di AI tooling never see during training. Dis
finding no stop di pilot but e lead to specific, targeted increase for review rigour for
AI-assisted change wey touch eligibility edge-case logic, address di real risk wey di
raw output metric alone for never show.

## Business case: why, ROI, and TCO

Di return to run dis audit early na to avoid public or board-level embarrassment from to
report metric wey turn out, under scrutiny, don measure notin real, exactly di scenario
wey di financial technology eksampol above almost produce. Organization wey get ahead of
dis shift keep im credibility wit im stakeholder; one wey dem catch dey report empty
metric pay real, and mostly avoidable, reputation cost.

Di total cost of ownership na di analytical effort to audit di existing metric set,
tighten guardrail, and update governance documentation, one-time, moderate investment
compare to di ongoing risk to continue to report metric wey don quietly stop to measure
wetin dem claim to measure. Dis cost also dey repeat at lower level, since dis shift dey
continue, no be one-time event, and periodic re-audit as tooling and adoption pattern
continue to evolve na reasonable, permanent addition to metrics governance schedule.

## Bad habit and trap dem

- **To continue to report pre-AI-era activity metric unchanged and without check:** risk
  to celebrate metric wey don quietly stop to correlate wit real value.
- **To report deployment frequency or output volume increase without di paired stability
  guardrail:** repeat topik 2.10 warning wit much higher stakes under AI-assisted
  development.
- **To assume say AI-generated code carry di same defect profile as human-written code
  without check:** untested assumption wey fit be actively wrong.
- **To let review depth spoil silently under increased AI-generated code volume:** di
  rubber-stamp risk from topik 2.9, wey don grow.
- **To treat dis shift as one-time adjustment instead of ongoing concern:** di tooling and
  im adoption pattern continue to evolve, and measurement practice need keep pace.
- **To compare against industry benchmark without understand whether dose benchmark
  demsef don shift under di same pressure:** risk false sense of relative performance.

## Maturity model

- **Level 1, Initiate:** Pre-AI-era metric dem report unchanged, wit no awareness say AI
  adoption fit don affect dia validity.
- **Level 2, Develop:** Some awareness of di shift dey, but no systematic audit of di
  existing metric set dem don run.
- **Level 3, Standardize:** Full metric-set audit dem don run, wit guardrail tighten and
  metric wey dem document as affected or resilient, across di organization.
- **Level 4, Manage:** Defect and quality outcome dem actively tag and track by
  AI-assistance level to test, no be to assume, whether di organization historical
  quality relationship still hold.
- **Level 5, Orchestrate:** Di organization get mature, ongoing practice to re-examine im
  metric as AI tooling and adoption pattern continue to evolve, and fit point to specific
  governance decision wey dem make early in response to dis shift instead of late after
  problem show.

## Tin to yarn about

1. Which of our current metric go flatter team wey dey use AI assistance heavily but dey produce no more real value pass?
2. Our deployment frequency don rise since AI adoption, and change failure rate don move wit am?
3. We tag quality outcome by AI-assistance level, and wetin dat data go show?
4. Our review capacity dey keep up wit any increase for AI-generated code volume?
5. Which industry benchmark we currently compare ourself against, and e don shift imself under dis pressure?

## Main tin to carry go

- Generative AI na **paradigm shift for wetin several existing metric measure**, no be
  small tooling change; some metric don quietly stop to mean wetin dem use to mean.
- **Activity and raw output metric dey most exposed**; outcome metric (Part 5)
  comparatively resilient.
- **Tighten guardrail, especially change failure rate**, by proportion to AI-assisted
  development adoption.
- **Test, no assume, whether AI-generated code carry different defect profile** pass
  human-written code, using tagged escaped-defect data.
- Treat dis as **ongoing, no be one-time, governance concern** (topik 1.4), since di
  tooling and im adoption pattern continue to evolve.

## Reference and more tin to read

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren, Jez Humble,
  and Gene Kim (di outcome-based measurement foundashon wey dis topik argue turn more, no
  be less, important under dis shift).
- GitHub's research on AI pair programming and developer productivity (industry research
  on AI-assisted development measurable effect).
- Google Cloud's DevOps Research and Assessment programme, [dora.dev](https://dora.dev/) (ongoing
  State of DevOps research wey don include AI-adoption finding for recent year).
- *The Tyranny of Metrics*, by Jerry Z. Muller (di general case for doubt toward
  volume-based metric, direct relevant as output volume dey cheap).
