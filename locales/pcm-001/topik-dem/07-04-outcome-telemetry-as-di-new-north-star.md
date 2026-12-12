# 7.4 Outcome telemetry as the new north star

## Overview and why e matter

Dis topik close Part 7, and for real sense close di argument wey dis whole book don dey
build since topik 1.3, wit one single, direct claim: as generative AI make raw output
cheap, **outcome [telemetry](https://en.wikipedia.org/wiki/Telemetry)**, continuous, instrumented measurement of real
outcome instead of activity or output, stop to be one good practice among several and
turn di organizing prinsipol wey metrics programme gats build around. Dis no be new idea
wey dem introduce for di first time here. Na di idea wey topik 1.3 introduce for dis book
opening part, now dem present am as di necessary, no be only preferred, response to
technology shift wey don make every oda option more dangerous pass before.

Di logic direct. Before generative AI, output volume na imperfect but no useless proxy
for effort and, loosely, for value; team wey ship more feature don, at least, do more
work, even if dat work no always be di right work. Generative AI cut even dat loose
connection: output volume no longer reliably show effort, since tool fit generate am
inside seconds, and e certainly no show value, since topik 7.3 show say puffed output fit
dey together wit quality wey dey spoil. Di metric wey survive dis shift intact na
precisely di ones wey dis book don stress to build toward from im opening topik: escaped
defect rate (topik 5.1), feature adoption (topik 5.2), customer and business outcome
(topik 5.3), reliability (Part 6), and developer well-being (Part 3). None of dis depend on
how dem produce di underlying code; all of dem measure wetin really happen as result.

For big team, dis topik argument get direct, practical consequence for how metrics
programme suppose dey built and rebuilt going forward. Enterprise organization wey dey
redesign dia engineering dashboard for light of AI adoption suppose weight investment
specifically toward di outcome-telemetry infrastructure wey dis topik describe; gofament
organization, wey dey evaluate both AI tooling and di wider technology programme wey e
dey inside, suppose hold both to di same outcome-telemetry standard wey dis topik advise
as di baseline for any credible, future-proof evaluation.

## Main prinsipol dem

- **Outcome telemetry turn necessary, no be only preferred, once output cheap.** Dis na
  topik 1.3 founding prinsipol, now urgent instead of wish.
- **Di metric wey survive dis shift na di ones wey dis book don build toward
  throughout**: escaped defect, adoption, business outcome, reliability, and well-being.
- **Metrics programme wey dem build mainly around output metric now na liability, no be
  only less-than-best choice.** Output metric fit puff up cheap and quick for scale.
- **Outcome telemetry need real investment**, instrumentation, patience for slower
  signal, and organization discipline to resist di pull toward quicker, cheaper, but now
  unreliable output metric.
- **Dis prinsipol go last pass any specific AI tool or vendor.** Na lasting response to
  lasting shift for wetin output mean, no be temporary adjustment to passing trend.

## Wetin we advise

### Audit your metrics investment ratio: outcome telemetry versus output tracking

Calculate roughly which share of your current metrics infrastructure, instrumentation
effort, dashboard space, review-meeting time, dey go toward outcome metric (Part 5, Part
6, developer well-being from Part 3) versus output and activity metric (deployment count,
commit volume, pull request throughput). If output tracking dominate, dat ratio imself
now na liability given dis topik argument, and to rebalance am na di single
highest-leverage change wey dis topik advise.

### Invest for outcome telemetry infrastructure deliberately, as first-class engineering investment

Outcome measurement, feature adoption tracking, business outcome correlation (topik 5.3),
reliability instrumentation (Part 6), need real, ongoing engineering investment wey many
organization don historically under-resource compare to di relatively cheap and easy
output metric wey dominate many dashboard today. Treat dis infrastructure investment wit
di same seriousness wey dis book apply to any oda big engineering capability, no be as
secondary concern behind di AI tooling investment imself.

### Accept and communicate say outcome telemetry slower, and build patience for dat inside your organization expectation

Outcome metric, almost by dia nature, late more and noisy more pass output metric (topik
1.3 leading-versus-lagging difference, topik 1.6 statistics caution). Organization wey don
use to di quick, satisfying feedback of to watch output number rise need build real
patience for di slower, more honest signal wey outcome telemetry give, and leadership
need actively communicate and show dat patience instead of to quickly reach for di
quicker, now-unreliable option under pressure to show fast result.

### Use dis shift as chance to retire truly obsolete output metric, no be only to add outcome metric beside dem

Follow topik 1.1 discipline to retire metric wey no longer earn im keep, use dis moment as
deliberate chance to commot output and activity metric wey dis shift don specifically
spoil, instead of to just add outcome metric on top of unchanged existing dashboard.
Dashboard wey keep every old output metric while e attach new outcome ones turn bloated
instead of truly better.

### Treat outcome telemetry investment as lasting, independent of any specific AI tool or vendor relationship

Build outcome-telemetry infrastructure as permanent organization capability, no be as
reaction wey specific to whichever AI tool your organization happen to dey use dis year.
Dis prinsipol, and di infrastructure wey e call for, go last pass any specific vendor
relationship or tooling generation, and to build am as lasting capability protect your
metrics programme against di next technology shift as much as di current one.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Dashboard wey output metric dominate | Quick, cheap feedback; familiar to most organization | Now actively unreliable given generative AI effect on output cost |
| Dashboard wey outcome telemetry dominate | Resilient to dis shift; measure wetin really matter | Slower, noisy signal; need real instrumentation investment |
| Adding outcome metric beside unchanged output metric | Small small, less disruptive | Produce dashboard bloat instead of real improvement |
| Full, deliberate rebalancing toward outcome telemetry | Address di shift direct and completely | Need di biggest organization and investment change |

Di main tension, for real sense, na di same one wey dis book open wit for topik 1.3, now
sharpened to im most urgent form: **quick, familiar feedback versus slower, honest
signal**. Output metric don always be easier and quicker to produce; dis topik argument be
say generative AI don move dat trade-off from only less than best to actively dangerous.
Solve am di way dis book don advise from im opening topik: weight decisively toward
outcome, accept di slower feedback wey follow real value measurement, and treat di
discomfort of dat slower feedback as di honest cost to measure somtin real instead of
somtin only convenient.

## Kweshon to discuss wit your team

1. **Which share of our current metrics infrastructure and dashboard attention dey go
   toward outcome metric versus output and activity metric?** Calculate dis ratio honest;
   most organization, wey dem assess for di first time, find say e weigh toward output
   pass wetin dem for guess.

2. **Which specific outcome-telemetry infrastructure investment we don dey postpone for
   favour of quicker, cheaper output tracking?** Name solid eksampol, feature adoption
   instrumentation, business outcome correlation tooling, and discuss wetin e go take to
   really build am.

3. **Our organization don build real patience for outcome telemetry slower feedback, or
   pressure for quick result dey keep pull us back toward quicker but now-unreliable
   output metric?** Be honest about dis pattern for your own recent reporting and review
   meeting.

4. **Which output or activity metric on our current dashboard na real candidate to retire,
   now wey dis topik argument apply to am specifically?** Identify at least one, and
   discuss wetin go need replace am instead of to just leave gap.

5. **If our AI tooling vendor or di current generation of AI coding assistant change
   dramatically next year, our metrics programme go still hold up?** Dis test whether
   your outcome-telemetry investment truly lasting, wey dem build as permanent
   capability, or only reaction wey specific to your current tooling situation.

6. **How e go look for our organization to fully commit to dis topik argument, rebalance
   our metrics investment decisively toward outcome instead of small small?** Sketch dis
   solid instead of to leave am abstract; di gap between di current state and dis vision
   na your organization real roadmap to respond to dis shift.

## How e be for different sector

**Startup.** To build outcome telemetry early, before output metric don get chance to turn
deep organization habit, truly easier pass to add am later. Young company wey adopt AI
coding assistance from di start get real chance to build im metrics programme
outcome-first instead of to need undo existing culture wey output metric dominate.

**Small business.** Focus outcome-telemetry investment on di single outcome metric wey most
direct reflect survival and growth (topik 5.3), instead of to try comprehensive
instrumentation across every outcome category wey dis book cover. Modest, focused
outcome-telemetry investment beat comprehensive output-metric dashboard wey dis topik
argument don now specifically spoil.

**Enterprise.** Di rebalancing wey dis topik advise na real, big organization change for
dis size, wey likely need executive sponsorship and multi-quarter investment plan. Treat
am wit di same seriousness like any oda big infrastructure investment wey dis book cover,
and use di specific, solid eksampol from topik 7.1 and topik 7.3, metric inflation and
quality dilution wey rebalanced dashboard for catch earlier, to build di inside case for
di investment.

**Gofament.** Gofament technology programme wey dem evaluate mainly on delivery and output
metric (feature wey ship, on schedule) dey more and more weak to exactly di doubt wey
topik 5.3 describe, and dis topik argument make dat weakness sharper as AI tooling adoption
spread through di wider industry wey gofament agency recruit from and dey compare
against. Build outcome telemetry as di main basis for public reporting and budget
justification, and put your organization ahead of, instead of behind, dis shift.

## Eksampol dem

**Enterprise.** One software company engineering leadership, wey di metric-inflation
near-miss wey topik 7.1 financial technology eksampol describe push direct, run full audit
of im metrics investment ratio and find say almost 70% of im dashboard space and
instrumentation effort dey go output and activity metric, wit only modest, inconsistent
investment for outcome telemetry. Over di next year, di company deliberately rebalance dis
ratio, retire several output metric wey topik 7.1 audit don flag as most exposed and
invest di freed capacity for feature adoption and business outcome instrumentation (topik
5.2, 5.3). Di dashboard wey result, wey dem present for di next year board meeting, di
same previously doubting board member clearly credit am as meaningfully more trustworthy
basis to evaluate engineering investment pass di output-heavy version wey e replace.

**Gofament.** One national digital services agency, wey dey build new engineering metrics
programme from scratch specifically because im previous, output-metric-dominant dashboard
don draw steady legislative doubt, adopt dis topik prinsipol clearly as im founding design
decision: outcome telemetry, citizen wait time, service completion rate, escaped defect
rate, go be di main basis for all public reporting, wit output and delivery metric kept
only as inside diagnosis tool, never as di headline evidence wey dem present outside. Dis
outcome-first design, wey dem build deliberately for light of di generative AI shift wey
dis part describe, give di agency reporting lasting quality and credibility wit im
oversight committee wey di old programme, wey dem build around earlier generation
output-metric assumption, never reach.

## Business case: why, ROI, and TCO

Di return to commit decisively to outcome telemetry na metrics programme wey remain
trustworthy and credible through di current technology shift and wetin come after am,
instead of one wey need anoda big overhaul di next time output cheap through future
technology change. Di software company eksampol above show dis solid: di rebalanced
dashboard direct repair credibility wey di earlier, output-heavy version don put at real
risk.

Di total cost of ownership na di outcome-telemetry infrastructure investment wey dis topik
advise, truly big, multi-quarter work for big organization, weighed against di lasting,
long-term risk of metrics programme wey dey turn less and less trustworthy as output
continue to cheap. Dis no be cost wey dis book ask you to accept lightly; na di direct,
necessary consequence of to take topik 1.3 founding argument as serious as dis final part
of di book ask you to.

## Bad habit and trap dem

- **To treat dis shift as needing only small adjustment instead of real rebalancing:**
  underestimate di size of change wey generative AI don bring to wetin output metric mean.
- **To add outcome metric beside unchanged, still-dominant set of output metric:** produce
  dashboard bloat instead of di real rebalancing wey dis topik argue for.
- **To build outcome-telemetry investment as reaction to specific current AI tool instead of
  as lasting capability:** leave di organization exposed to di next technology shift for di
  same way.
- **To fail to build organization patience for outcome telemetry slower feedback:** risk to
  go back to quicker, but now-unreliable, output metric under pressure for quick result.
- **To retire output metric without real outcome-telemetry replacement:** leave measurement
  gap instead of real improvement.
- **To present dis shift to stakeholder as only response to AI tooling instead of as
  fulfilment of dis book founding prinsipol:** understate di argument lasting and general
  nature.

## Maturity model

- **Level 1, Initiate:** Di dashboard remain output-metric-dominant, wit no deliberate
  response to di shift wey dis part describe.
- **Level 2, Develop:** Some outcome metric dem don add, but di overall investment ratio
  remain output-heavy and no metric dem don deliberately retire.
- **Level 3, Standardize:** Deliberate audit and rebalancing toward outcome telemetry dem
  don run, wit truly obsolete output metric retired, across di organization.
- **Level 4, Manage:** Outcome-telemetry infrastructure dem treat as first-class, ongoing
  engineering investment, and organization patience for im slower feedback dem actively
  grow and protect.
- **Level 5, Orchestrate:** Di organization metrics programme dey led by outcome telemetry
  as lasting, permanent design prinsipol, proven resilient through di current technology
  shift and clearly built to remain resilient through wetin come next.

## Tin to yarn about

1. Wetin be our real current ratio of outcome-metric to output-metric investment?
2. Which single output metric we suppose retire dis quarter, and which outcome metric suppose replace am?
3. Where organization impatience don pull us back toward quicker but less trustworthy output metric recently?
4. Our outcome-telemetry investment lasting, or e tie specifically to our current AI tooling situation?
5. Wetin e go take to fully commit to dis topik argument, instead of to adjust small small?

## Main tin to carry go

- Outcome telemetry turn **necessary, no be only preferred**, once generative AI make output
  cheap; dis na topik 1.3 founding prinsipol, now urgent.
- Di metric wey **survive dis shift** na di ones wey dis book build toward throughout:
  escaped defect, adoption, business outcome, reliability, and well-being.
- **Audit and rebalance your metrics investment ratio** deliberately, and retire truly
  obsolete output metric instead of only to add outcome metric beside dem.
- Build organization **patience for outcome telemetry slower feedback**, and resist di pull
  back toward quicker but now-unreliable output metric under pressure.
- Build dis investment as **lasting capability**, independent of any specific AI tool or
  vendor, wey protect your metrics programme against future technology shift and also di
  current one.

## Reference and more tin to read

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren, Jez Humble,
  and Gene Kim (di outcome-based measurement foundashon wey dis whole book, and dis closing
  topik of Part 7, build on).
- *Lean Analytics*, by Alistair Croll and Benjamin Yoskovitz (di actionable-versus-vanity
  metric difference wey dis topik argument extend to di AI era).
- *The Innovator's Dilemma*, by Clayton M. Christensen (di general pattern of established
  metric and practice wey turn liability under disruptive technology shift).
- *Measure What Matters*, by John Doerr (outcome-oriented goal setting as organizing
  prinsipol for metrics programme, di model wey dis topik argue suppose now be di default,
  no be exception).
