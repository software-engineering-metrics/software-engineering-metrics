# 2.10 The DORA metrics framework

## Overview and why e matter

Di **[DORA metrics](https://dora.dev/guides/dora-metrics/)** come from di [DevOps](https://en.wikipedia.org/wiki/DevOps) Research and Assessment
programme, multi-year research effort, wey dem later publish as di book
*Accelerate* by Nicole Forsgren, Jez Humble, and Gene Kim, wey survey tens of
thousands of engineering professional to find which delivery practice correlate
wit organization performance. Di result na four metric, paired two and two:
deployment frequency and lead time for changes measure speed; change failure rate
and failed deployment recovery time, wey dem often shorten to mean time to
recovery (MTTR), measure stability. Di research finding wey make di framework
significant be say elite performer dey fast and stable at di same time, wey turn
over di assumption say speed and safety dey trade against each oda, and dat finding
still be di clearest worked eksampol wey dis book get of topik 1.2
guardrail-pairing prinsipol: incentivized speed metric, paired wit stability
guardrail, na wetin di best-performing organization really dey do.

Dis book cover DORA last for dis part, on purpose, instead of as di part organizing
framework. Dat placement no be rejection of di research, wey remain truly rigorous
and worth to use. E reflect specific, real limit: DORA measure how fast and how safe
pipeline dey move, but e silent on wetin dey move through di pipeline. Team fit post
excellent DORA number while im real output don quietly drift toward defect rework or
don starve technical debt and security work of capacity, pattern wey topik 2.1 to
2.4 Flow Framework dem build specifically to surface and DORA no fit see. Use DORA
as dis topik present am: well-validated, narrower reference measure of pipeline
mechanics, no be di whole picture of delivery health.

For big team, DORA remaining, real value na comparability. Metric wey dem compute
consistently from pipeline and incident data let organization compare delivery
capability across many team wey dey work for different domain without di
apples-to-oranges problem wey dey plague most cross-team comparison. Enterprise
organization still use am to prioritize platform investment; gofament organization
still use am to show, wit evidence, say modernization programme measurably improve
delivery mechanics. Treat dat as DORA proper, limited job, and use di Flow Framework
topik earlier for dis part for di wider kweshon of whether dem dey deliver di
correct tin at all.

## Main prinsipol dem

- **DORA measure di pipeline, no be di value wey dey flow through am.** Topik 2.1
  name dis gap direct; use flow distribution (topik 2.3) to see wetin DORA no fit.
- **Speed and stability dem measure together, never separately.** DORA-informed
  dashboard without both half no really dey use di framework.
- **Consistency of definition matter pass di raw number.** Team wey move from
  "medium" to "high" performance on consistently defined metric na real signal; to
  compare two team wey compute different no be.
- **DORA measure di system, no be individual.** To apply dis metric to individual
  engineer break di framework statistical basis and invite exactly di gaming topik
  1.2 warn against.
- **All four metric na proxy, no be goal.** Dem correlate wit organization
  performance; to chase di number itself, wey don detach from real delivery
  improvement, spoil di framework purpose.

## Wetin we advise

### Instrument deployment frequency from di pipeline, count only production release

**Deployment frequency** measure how often team successfully release to production.
Count only successful production deployment, instrumented automatically from CI/CD
pipeline data, never self-reported. Watch specifically for substitution gaming, to
split one meaningful change into several small-small deploy just to puff up di
count, by to track deploy size beside frequency: shrinking average size next to
rising count na di clearest sign say dis dey happen.

### Instrument lead time for changes from first commit to production

**Lead time for changes** measure di time from code change first commit to im
successful deployment for production. Report both di median and high percentile,
no be only mean, follow topik 1.6 guidance on skewed time-based data, and watch for
definition drift at either end, wey flatter di number without any real improvement.

### Define change failure rate in writing before you compare across team

**Change failure rate** measure di percentage of deployment wey cause failure wey
need remediation, rollback, hotfix, or incident. Dis na di hardest of di four to
define consistently, because "failure" no be objective by imself. Gree on written
definition before you compare team; without am, comparison wey look fair fit
mislead badly. Watch for suspiciously quick improvement wit no process change behind
am, di clearest sign of definition gaming instead of real progress.

### Measure recovery time from detection, no be from di deploy event

**Failed deployment recovery time** measure how long e take to restore service once
deployment cause failure. Start di clock at detection, no be at di deploy event
itself, so di number reflect real recovery delay instead of monitoring gap. Invest
for automated rollback capability specifically, di single most common lever to
improve dis metric for real instead of to declare incident resolved too early.

### Use flow metric, no be DORA, to diagnose why number move

Wen DORA metric shift, di four number alone rarely explain why. Use cycle time
breakdown (topik 2.6), flow load (topik 2.4), and flow distribution (topik 2.3) as
di diagnosis layer under DORA summary number, and never use DORA metric for
individual performance review, di single most damaging misuse dis framework dey
exposed to.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Full DORA framework, all four metric paired | Research-validated, resist gaming through pairing, allow fair cross-team comparison | Silent on wetin kind value dem dey deliver; need di Flow Framework beside am for dat picture |
| DORA as dis part only organizing metric set | Simple, familiar to most engineering leader | Miss di value-mix kweshon entirely, dis book reason to put am down for priority here |
| DORA plus Flow Framework together | Pipeline mechanics and value mix both visible | Need to maintain two metric vocabulary instead of one |
| DORA wey dem apply at individual level | Feel like direct action to some manager | Break di framework statistical validity; strong Goodhart law exposure |

Di main tension na **mechanical rigour versus business legibility**. DORA four
metric precisely defined and research-validated, wey make dem excellent to compare
pipeline performance across team, but dat same precision dey scoped narrow to di
pipeline itself and talk notin about whether di correct work dey flow through am.
Solve am by to keep DORA as reference layer for pipeline health, topik 2.10 proper
place for dis book structure, while you use di Flow Framework topik earlier for dis
part for di business-facing kweshon of value mix, instead of to try make DORA ansa
kweshon wey dem never design am to ansa.

## Kweshon to discuss wit your team

1. **We dey instrument all four DORA metric from di pipeline, or some of dem na
   self-reported estimate?** Framework wey dem build on objective, research-validated
   measurement lose much of im value di moment number turn best guess. Audit each
   metric real data source (topik 1.5).

2. **All di team we compare using DORA metric share di same definition of
   deployment, change, and failure?** Comparison between team wey use different
   definition no really be comparison, and e fit produce unfair judgement about
   relative performance.

3. **Anybody for our organization don use DORA metric for individual performance
   review, formally or informally?** Dis na di single most damaging misuse of di
   framework and e often happen quietly. Ask direct and be ready for uncomfortable
   but necessary ansa.

4. **Our DORA number fit dey excellent while our flow distribution (topik 2.3) don
   quietly drift toward rework or away from feature?** Dis na precisely di gap wey
   DORA alone no fit see. Pull both set of number together and check whether dem tell
   consistent story.

5. **Wen one of our DORA metric move, we get di flow-metric diagnosis to explain
   why?** DORA number alone tell you say somtin change, no be wetin. Check whether
   your team fit ansa "why lead time increase dis month" wit data, or only wit guess.

6. **How our four DORA number go change if we deliberately try to game each one, and
   we go notice?** Waka through deployment frequency, lead time, change failure rate,
   and recovery time one by one, di practical application of topik 1.2 core
   discipline to dis specific framework.

## How e be for different sector

**Startup.** DORA speed metric usually come natural to small team wey already dey
deploy often; di harder discipline na to instrument change failure rate and recovery
time honestly instead of to assume say e stable because notin don break bad yet. To
pair DORA wit even informal flow-item split (topik 2.2) early avoid to build false
sense of delivery health around pipeline speed alone.

**Small business.** Most modern CI/CD and version control platform export deployment
frequency and lead time data wit minimal setup; to link deploy to incident for change
failure rate typically need more manual effort. Start wit di two speed metric and add
stability tracking as soon as informal incident log dey to link against.

**Enterprise.** DORA biggest remaining value for dis size na fair, consistent
cross-team comparison for platform investment decision. Standardize definition across
di organization (topik 1.4), automate instrumentation centrally, and pair every DORA
report wit flow distribution view so leadership see both pipeline speed and value mix
together, no be one without di oda.

**Gofament.** DORA metric still give modernization programme defendable,
research-backed way to show delivery-mechanics improvement to oversight body. Report
all four metric together, never cherry-pick di sweet half, and pair dem wit flow
distribution so di report also ansa di harder, more important kweshon of wetin di
faster pipeline really dey deliver.

## Eksampol dem

**Enterprise.** One big telecommunications company platform modernization programme
instrument all four DORA metric consistently across forty product team and show real
movement from low-performer to high-performer band over eighteen months, deployment
frequency up about ten times, lead time down from weeks to days, change failure rate
hold flat. One board member, wey dey review di presentation, ask kweshon wey di DORA
number alone no fit ansa: how much of dat faster delivery na new customer value versus
rework. Di engineering organization no get ansa until e adopt flow-item classification
di next quarter, wey show say feature work actually don drop as share of total output
even as DORA speed number improve, finding wey reshape di programme next-year
priority.

**Gofament.** One state gofament IT modernization office adopt DORA metric as contract
condition to compare di delivery capability of several competing vendor team,
effective use of di framework comparability. One vendor high deployment frequency,
once dem require change failure rate beside am, show say e correlate wit failure rate
almost three times higher pass im peer, information wey direct inform di office
contract renewal decision. Di office later add flow-distribution requirement to di same
contract after dem discover say di vendor wit di best DORA number also be di one wey
dey spend di smallest share of capacity on di security remediation work wey di contract
specifically require.

## Business case: why, ROI, and TCO

Di return to adopt DORA well, inside im proper scope, na defendable, evidence-based
ansa to "our delivery pipeline dey get faster and safer," wey remain one of di more
manageable kweshon for engineering to ansa wit confidence. Dat ansa justify platform
and tooling investment wit real number, and let leadership compare competing
investment on fair, consistent basis, exactly as e always do.

Di total cost of ownership na di integration work wey link deploy event to incident
record for change failure rate and recovery time, no small across big, mixed tooling
landscape. Di extra cost to pair DORA wit di Flow Framework topik earlier for dis part
small by comparison, since flow-item classification na reporting convention wey dem
layer on existing work, no be parallel measurement system, and di return, to catch
exactly di value-mix blind spot wey di telecommunications eksampol above show, well
worth dat small extra investment.

## Bad habit and trap dem

- **To treat DORA as di whole picture of delivery health:** di gaming vector wey dis
  topik placement dem design to counter. Organization fit present truly excellent DORA
  number, fast, frequent, stable deployment, while im real delivered value don quietly
  shift toward rework or away from feature, and DORA four metric alone go never show
  dat shift because dem never design dem to measure am. Di guardrail na to pair every
  DORA report wit flow distribution (topik 2.3), so fast, stable pipeline wey dey
  deliver di wrong mix of work dey visible instead of to mistake am for real delivery
  health.
- **To report only di speed half of DORA:** e spoil di framework central finding say
  speed and stability move together for high performer.
- **To use DORA metric for individual performance review:** e break di framework
  statistical validity and invite strong gaming.
- **To compare team wit inconsistent definition:** e produce comparison wey look fair
  but no be.
- **Self-reported DORA number instead of pipeline-instrumented ones:** e bring in
  exactly di bias wey di framework dem design to remove.
- **To treat DORA as diagnosis instead of summary:** e leave team no fit explain why
  number move without di flow-metric layer under am.

## Maturity model

- **Level 1, Initiate:** DORA metric, if dem track dem at all, na self-reported,
  inconsistently defined, and never paired wit flow data.
- **Level 2, Develop:** Some team instrument DORA from di pipeline, but definition
  differ and no flow-distribution partner to check against.
- **Level 3, Standardize:** All four DORA metric dem instrument consistently from
  pipeline and incident data, wit shared definition, and dem routinely show dem beside
  flow distribution.
- **Level 4, Manage:** DORA and flow metric dem review together as standard pairing at
  every level of di organization, and DORA dem never use for individual evaluation.
- **Level 5, Orchestrate:** Di organization fit point to specific case where flow
  distribution catch value-mix problem wey excellent DORA number alone don hide, and
  e use both framework on purpose for di different kweshon each one ansa.

## Tin to yarn about

1. Where our four DORA metric currently put us on di performance-tier spectrum, honestly?
2. Our DORA number fit look excellent while our flow distribution don quietly drift? We don ever check?
3. Anybody don ever use DORA number to judge individual, even informally?
4. If competitor publish im DORA number, our own go compare well, and dat comparison go really tell us who dey deliver more real value?

## Main tin to carry go

- DORA four metric, **deployment frequency, lead time, change failure rate, and
  recovery time**, pair speed wit stability by design and remain truly
  research-validated.
- Dis book put DORA **last for dis part** because e measure di pipeline, no be di value
  wey dey flow through am; pair am wit flow distribution (topik 2.3) for di fuller
  picture.
- Di topik central gaming vector na **to mistake excellent DORA number for complete
  delivery health**; di guardrail na always to report DORA beside flow distribution.
- **Never use DORA metric for individual performance review**; di framework validity
  depend on system-level, no be individual, measurement.
- Use **flow metric as di diagnosis layer** under DORA summary number wen one of dem
  move.

## Reference and more tin to read

- Forsgren, Nicole, Jez Humble, and Gene Kim. *Accelerate: The Science of
  Lean Software and DevOps*. IT Revolution Press, 2018.
- Google Cloud. DevOps Research and Assessment programme.
  [dora.dev](https://dora.dev/).
- Kim, Gene, Kevin Behr, and George Spafford. *The Phoenix Project*. IT
  Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois, and John Willis. *The DevOps
  Handbook*. IT Revolution Press, 2016.
- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age
  of Digital Disruption with the Flow Framework*. IT Revolution Press,
  2018.
