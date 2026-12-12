# 8.5 An incremental adoption roadmap

## Overview and why e matter

Dis topik close Part 8, and dis book main content, wit di kweshon wey every reader wey don
reach here likely dey ask: given everytin wey dis book cover, forty-seven topik wey span
delivery, developer experience, code quality, business outcome, reliability, security, and
di AI-era shift, where organization really start. Di honest ansa wey dis topik give na: no be
everywhere at once. [Big-bang](https://en.wikipedia.org/wiki/Big_bang_adoption) rollout of dis book full scope, wey dem try all at
once, violate topik 8.3 core guidance direct, since sweeping, comprehensive metrics programme
wey dem introduce overnight na exactly di kind of change wey provoke fear and gaming instead
of trust.

Dis topik give solid, phased order instead, wey dem build on one simple, consistent
prinsipol wey dis book repeat throughout: start wit foundashon, prove value for narrow scope,
then expand deliberately, never skip di governance and culture-trust work wey topik 1.4 and
topik 8.3 cover for favour of to jump straight to sophisticated, comprehensive metric. Dis
order no be random; e follow di dependency structure wey dis book own part set, Part 1
foundashon truly gats come first, because every later part assume di governance,
outcome-orientation, and statistics literacy wey topik 1.1 through topik 1.6 set.

For big team, phased roadmap na wetin make dis book full scope possible instead of too much.
Enterprise organization fit use dis topik order to plan truly multi-quarter or multi-year
metrics programme rollout wit realistic milestone; gofament organization, often need justify
metrics investment to budget or oversight process small small instead of as one big request,
fit use dis topik phase as natural checkpoint to show value and ask for continued
investment.

## Main prinsipol dem

- **Foundashon first, always.** Governance (topik 1.4), outcome orientation (topik 1.3), and
  culture trust-building (topik 8.3) no fit skip for favour of to jump straight to
  sophisticated metric.
- **Prove value for narrow scope before you expand.** One team or one metric family, do well
  and trusted, na stronger foundashon pass comprehensive rollout wey dem do poorly.
- **Order by dependency, no be by di importance wey pipol think.** Some metric family for dis
  book depend on groundwork wey oda topik set first.
- **Each phase suppose produce shown, reportable result** wey justify continued investment
  for di next phase.
- **Dis na roadmap to adapt, no be stiff, universal prescription.** Your organization specific
  starting point and priority suppose shape di real pace.

## Wetin we advise

### Phase 1: Foundations and governance (Part 1)

Before you instrument even one metric family, set di governance discipline wey topik 1.4
describe: metrics charter template, clear diagnostic-versus-evaluative policy (topik 1.1),
and di statistics literacy basics from topik 1.6 wey dem share across whoever go interpret di
data. Dis phase produce no dashboard yet; e produce di organization groundwork wey every
later phase depend on. To skip dis phase so you go move faster na di single most common way
wey dis book guidance dey get spoiled for practice, since every later metric inherit whatever
governance quality, or lack of am, dis phase set.

### Phase 2: A single pilot team, DORA metrics, diagnostic only (Part 2)

Select one team, ideally willing, engaged one instead of one wey dem force, and instrument di
DORA metric from Part 2, using automated instrumentation (topik 1.5) instead of self-report,
for pure diagnosis mode follow topik 8.3 trust-building guidance direct. Run dis for at least
one full quarter before you expand, and use am as proving ground for your governance charter
template and your dashboard design approach (topik 8.1) before you commit to either for wider
scale.

### Phase 3: Expand delivery metrics organization-wide, add developer experience (Parts 2, 3)

Once di pilot don show real value and, most important, sustained trust (no misuse incident,
or one wey dem handle well per topik 8.3 guidance), expand DORA instrumentation to more team,
and introduce di first developer experience survey (topik 3.7) across di organization. Dis
phase na where di diagnostic-versus-evaluative discipline face im first real test for scale,
and to keep am carefully here set di tone for everytin wey follow.

### Phase 4: Code quality and outcome metrics (Parts 4, 5)

Wit delivery and developer-experience foundashon set and trusted, add di code quality metric
from Part 4, prioritize hotspot analysis (topik 4.3) and technical debt tracking (topik 4.5)
as di highest-leverage starting point, and start to build di outcome telemetry
infrastructure wey topik 7.4 argue suppose eventually be your programme centre of gravity,
start wit escaped defect rate (topik 5.1) and feature adoption (topik 5.2) as di easiest
outcome metric to instrument first.

### Phase 5: Reliability, security, and AI-era recalibration (Parts 6, 7)

Set formal SLO and error budget (topik 6.1) for your most critical service, build blameless
incident metrics practice (topik 6.2), and run di AI-era metric audit wey topik 7.1 advise if
your organization don adopt, or dey adopt, AI-assisted development tooling. Dis phase often
run partly side by side wit Phase 4 instead of strictly one after anoda, since reliability and
security work often get im own separate urgency.

### Ongoing: consolidated maturity assessment and continuous investment

Once di core phase dey set, adopt topik 8.4 gathered maturity assessment as repeating, yearly
practice, using im finding to direct ongoing investment instead of to treat di roadmap as
complete once dem don technically touch every phase. Metrics programme na sustained
organization capability, no be project wit defined end date, and dis ongoing phase reflect dat
reality direct.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Big-bang, comprehensive rollout | Quick, full coverage from di start | High risk to provoke fear and gaming (topik 8.3); no proven governance foundashon |
| Phased rollout, foundations first | Build trust and governance before expanding scope; each phase prove imself | Slower to reach full coverage; need sustained, multi-quarter commitment |
| Phased rollout, metrics-first (skip governance) | Quicker first dashboard result | Inherit weak governance into every later phase; higher long-term risk |
| Ad hoc, opportunistic adoption wit no roadmap | Flexible, respond to immediate need | Produce inconsistent, hard-to-govern coverage and repeat mistake phase by phase |

Di main tension na **speed to comprehensive coverage versus foundashon-first order**.
Organization wey dey under pressure to show result quick dey tempted to skip Phase 1
governance work and jump direct to instrument metric, but dis book combined argument, from
topik 1.4 governance discipline through topik 8.3 trust-building guidance, be say to skip di
foundashon produce quicker but fundamentally weaker programme. Solve am by to commit to di
phased order, and by to use each phase shown result (topik 8.5 main advice) to justify
continued investment instead of to try show comprehensive result before di foundashon fit
support dem.

## Kweshon to discuss wit your team

1. **Where our organization really dey for dis phased order right now, honestly assessed?**
   Map your current state against di five phase direct; many organization, wey dem assess
   honest, find say dem instrument metric from later phase without to truly complete di
   foundashon earlier ones.

2. **We skip Phase 1 governance foundashon for favour of to move direct to instrumentation,
   and if so, wetin dat don cost us?** Dis connect direct to topik 8.4 maturity assessment;
   weak governance foundashon wey dem discover late dear to add later.

3. **How real, willing pilot team go look like for us, if we never run one yet?** Identify
   specific, real candidate team instead of to leave am abstract, and discuss wetin go make
   dem good candidate specifically.

4. **Which shown result each phase wey we don complete really produce, and we use am to
   justify di next phase investment?** If you no fit point to specific, communicated result
   from completed phase, dat gap worth to name.

5. **Phase 4 and Phase 5 dey run for proper parallel for us, or one dey neglected for favour
   of di oda?** Discuss whether your organization specific risk profile, more delivery-focused
   or more reliability-focused, suppose shape dis parallel order differently from di default
   wey dis topik describe.

6. **We don set di ongoing, repeating maturity assessment practice from topik 8.4, or our
   roadmap practically end once di first phase technically complete?** Roadmap without dis
   ongoing phase risk to treat di metrics programme as finished project instead of di
   sustained capability wey dis book argue say e need to be.

## How e be for different sector

**Startup.** Dis full, multi-phase roadmap likely fit compress well, since small organization
fit move through foundashon governance and pilot phase inside weeks instead of quarter. No
skip Phase 1 completely even for small size, since di governance habit wey dem set early far
easier to sustain pass to add later as di organization grow.

**Small business.** Pace di roadmap to your real capacity instead of to try every phase for di
order wey dis topik describe; small business fit reasonably stop after Phase 2 or 3, wit
delivery and developer-experience metric, and postpone di more sophisticated outcome and
reliability work for Part 4 through 6 until di organization don grow enough to truly need and
support am.

**Enterprise.** Plan dis roadmap clearly as multi-quarter or multi-year programme wit
realistic milestone, and use each phase shown result as formal checkpoint to secure continued
executive sponsorship and budget, instead of to try justify di whole scope up front inside one
single business case.

**Gofament.** Use dis topik phase as natural, small-small checkpoint for budget or
oversight-body reporting, ask for continued investment at each phase boundary based on di
previous phase shown, documented result instead of as one single big up-front request wey fit
face more doubt or procurement difficulty.

## Eksampol dem

**Enterprise.** One healthcare technology company adopt dis roadmap clearly as im metrics
programme structure framework, complete Phase 1 governance foundashon over six weeks, run
one-team DORA pilot for one full quarter, and only then expand to full organization
delivery-metrics coverage for Phase 3, about five months after dem start. By to deliberately
pace di rollout dis way, di company avoid di fear-driven gaming pattern wey topik 8.3 describe
as risk of quicker, less disciplined rollout, and im Phase 2 pilot team specifically turn
informal inside advocate for di programme expansion, because dem experience by demsef say di
diagnosis-only commitment dem truly honour throughout dia pilot quarter.

**Gofament.** One state gofament technology agency use dis topik phased structure clearly to
order budget request to im oversight committee, ask funding for Phase 1 and Phase 2 as first,
modest pilot investment, then return to di committee wit Phase 2 documented result, better
deployment frequency and stable change failure rate for di pilot team, as solid evidence to
support bigger Phase 3 and Phase 4 funding request for di next budget cycle. Dis small-small,
evidence-based funding approach succeed where earlier, more comprehensive up-front request for
di agency whole metrics programme scope dem don previously reject as too big and no justified
enough by shown result.

## Business case: why, ROI, and TCO

Di return for phased, foundashon-first roadmap na metrics programme wey really work,
trustworthy, well-governed, truly used to make decision, instead of comprehensive-looking but
fear-spoiled or poorly governed programme wey quicker rollout risk to produce. Di healthcare
technology eksampol above show dis direct: di deliberate pace produce real trust and inside
support wey quicker rollout likely for spoil.

Di total cost of ownership na time: dis roadmap truly take longer to reach full scope pass
big-bang rollout for do. Dat time cost na di direct, necessary price of di trust and
governance foundashon wey dis whole book don argue for from im opening topik, and di gofament
eksampol above show real, practical second benefit: small-small, evidence-based phase often
easier to fund and justify pass one single, big, unproven up-front request.

## Bad habit and trap dem

- **Big-bang, comprehensive rollout wey dem try all at once:** violate topik 8.3 core guidance
  and risk to provoke fear and gaming from di start.
- **To skip Phase 1 governance foundashon to move faster:** inherit weak governance into every
  later phase, dear to add later.
- **To select unwilling or forced pilot team for Phase 2:** undermine di trust-building purpose
  wey real pilot suppose serve.
- **To fail to produce or communicate shown result from each phase:** lose di evidence base wey
  you need to justify continued investment for di next phase.
- **To treat di roadmap as complete once dem technically touch every phase:** miss di ongoing,
  repeating maturity-assessment practice wey topik 8.4 advise as permanent, no be one-time,
  discipline.
- **To follow dis topik default order stiffly no matter your organization real risk profile:**
  dis roadmap suppose dey adapted, no be applied like machine without judgement.

## Maturity model

- **Level 1, Initiate:** No roadmap dey; metrics adoption, where e happen at all, ad hoc and no
  dey ordered.
- **Level 2, Develop:** Some phase dem don try, but foundashon governance work dem skip or no
  complete, and phase result dem no document systematically.
- **Level 3, Standardize:** Phased roadmap wey follow dis topik foundashon-first order dem
  document and actively follow, wit each phase producing shown result.
- **Level 4, Manage:** Phase result dem use systematically to justify continued investment, and
  di roadmap dem adapt deliberately to di organization specific risk profile and priority.
- **Level 5, Orchestrate:** Di organization don complete di full roadmap and keep di ongoing
  maturity-assessment practice from topik 8.4 as permanent capability, wit shown, multi-year
  track record of phased, trust-building metrics investment.

## Tin to yarn about

1. Where our organization really dey for dis phased order right now?
2. We skip or cut short di foundashon governance phase, and wetin dat don cost us?
3. How real, willing pilot team go look for our next expansion?
4. Which shown result from our most recent phase fit justify our next investment request?
5. We don set di ongoing maturity-assessment practice, or our roadmap practically end?

## Main tin to carry go

- Adopt dis book guidance **in phase, foundashon first**, never as big-bang rollout wey risk to
  provoke fear and gaming.
- **Phase 1 (governance) no fit skip**; every later phase inherit whatever governance quality
  dis phase set.
- Use **real, willing pilot team** to prove value and build trust before you expand scope
  across di organization.
- Each phase suppose produce **shown, reportable result** wey justify continued investment for
  di next phase.
- Treat di roadmap completion as di start of **ongoing, sustained practice** (topik 8.4
  repeating maturity assessment), no be finished project.

## Reference and more tin to read

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren, Jez Humble, and
  Gene Kim (di evidence base for di metric family wey dis roadmap order).
- *Leading Change*, by John P. Kotter (organization change management prinsipol wey apply to
  phased metrics programme rollout).
- *The Lean Startup*, by Eric Ries (di build-measure-learn cycle wey dis topik phased,
  prove-value-then-expand approach draw on).
- U.S. Government Accountability Office (GAO) guidance on performance measurement and di GPRA
  Modernization Act: small-small, evidence-based public-sector programme funding practice.
