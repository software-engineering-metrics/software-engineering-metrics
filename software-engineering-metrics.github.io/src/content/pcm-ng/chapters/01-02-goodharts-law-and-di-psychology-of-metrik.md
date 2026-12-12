# 1.2 Goodhart's law and di psychology of metrics

## Overview and why e matter

[Goodhart's law](https://en.wikipedia.org/wiki/Goodhart%27s_law), wey dem
name after economist Charles Goodhart, dem dey usually talk am like dis:
wen measure turn target, e no be good measure again. Goodhart original 1975
observation na about monetary policy, but anthropologist Marilyn Strathern
later way to talk am na di version wey software team really need, and na di
sentence wey dis whole book stand on. Every metric for every later topik,
deployment frequency, test coverage, satisfaction score, carry dis risk, and
every advice for dis book na, one way or anoda, strategy to manage am.

Di way e work no be mystery. Pipol dey respond to incentive, and metric wey
dem attach to reward, review, or reputation na incentive whether anybody
mean am like dat or not. Once team know say dem dey watch "deployment
frequency", di cheapest way to move dat number no always be di one wey dem
intend: split one meaningful change into five small small deploy, and di
number go up while notin real don improve. Dis one no be story about bad
pipol. Ordinary engineer wey mean well dey respond exactly like dis to
incentive wey dem design bad, because na di incentive, no be di intention
behind am, dey shape behaviour wen pressure dey.

For big organization di stake high pass because distance between pesin wey
design di metric and pesin wey behaviour e dey shape dey grow wit size. Team
lead wey build metric for im own eight-pesin team fit watch for gaming
directly and correct course quick. Metric wey dem roll out across
six-hondred-pesin division, or publish for gofament performance report wey
lawmaker dey read, dey travel through layer of pipol wey never meet im author
and get every reason to treat di letter of di metric as di goal. Di twisting
dey pile up wit distance, and na exactly why dis topik, no be later one, na
where di book put im weight.

## Main prinsipol dem

- **Take am say every incentivized metric go get gaming.** Design against am
  from di first version, no be after you discover di twisting.
- **Di gaming dey rational, no be wickedness.** Pipol dey respond sensibly
  to di incentive wey you build; to blame dem no go fix anytin.
- **Distance from di metric owner dey increase di risk of twisting.** As
  number travel far from pesin wey understand im purpose, e dey turn letter
  of di rule pass di spirit.
- **Ratio and range dey resist gaming pass raw count.** Raw count dey reward
  volume; ratio wey you choose well dey reward di real behaviour wey you
  want.
- **Guardrail no be optional for incentivized metric.** Every metric wey you
  attach reward to need one paired counter-metric wey no must spoil.

## Wetin we advise

### Classify every metric by how e expose to incentive

Before you publish metric anywhere wey pipol go see, ask direct: anybody
reward, review, reputation, or budget depend on dis number to move one
direction? If yes, na incentivized metric and e need guardrail (below)
before e go live. If no, na diagnosis metric (topik 1.1) and e carry lower
gaming risk, even though e never be zero, because pipol fit still shape
number wey dem just expect say dem go judge dem on am later even wen no
formal incentive attach today.

### Prefer ratio, rate, and cohort pass raw count

Raw count like "ticket dem close" fit game by doing more of somtin wey get
low value. Ratio like "percentage of ticket wey dem resolve on first
contact" dey reward di behaviour under am instead of volume. **Cohort**, one
group wey get shared starting point like all deploy for one particular week,
dey stop bad recent trend from hiding inside sweet long-run aggregate.
Wherever you dey choose between count and rate wey capture di same
behaviour, choose di rate.

### Pair every incentivized metric wit guardrail

**Guardrail metric** na paired counter-metric wey no must spoil while di
main metric dey improve. Deployment frequency pair wit change failure rate;
lead time pair wit defect escape rate; support team handle time pair wit
customer satisfaction. Di guardrail na wetin make cheap gaming turn
expensive for everybody to see: team wey improve di incentivized number by
spoiling di guardrail go get catch by di pairing, no be by luck. Design di
guardrail at di same time as di main metric, never as afterthought after you
don already discover gaming.

### Watch for di four classic gaming pattern

Twisting under Goodhart's law dey usually fall into small number of shape
wey you fit recognize. **Threshold gaming** dey optimize reach one target
then stop (95% test-coverage target dey produce yeye test to reach exactly
95%, no be real coverage). **Definition gaming** dey change wetin count
instead of wetin happen (to redefine "resolved" make e commot di hard case).
**Timing gaming** dey shift wen dem record work instead of wen e happen (to
batch deploy just before report window close). **Substitution gaming** dey
deliver di letter of di metric while e abandon im purpose (to split one real
change into plenty small ones to puff up deployment frequency). To call dis
pattern name for your team, clear, make am far easier to spot wen dem appear
for your own number.

### Separate measurement from reward anywhere wey you fit

Di strongest guardrail of all na structure: cut di metric from individual
reward. Metric wey dem use only to understand system, wit no pesin pay,
rating, or standing wey depend on di direction, face far weaker gaming
pressure pass one wey tie to evaluation. Na why topik 1.1
diagnosis-versus-evaluation difference matter well well for practice: to
keep metric diagnostic often cheap pass and work pass any amount of
guardrail engineering wey you apply after di fact.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Raw count | Easy to compute and explain | E easy well well to game am by volume |
| Ratio and rate | Reward di right behaviour, resist volume gaming | Fit hide shrinking denominator problem |
| Guardrail pairing | Make cheap gaming turn expensive for everybody to see | Double di metric to define, own, and maintain |
| Diagnosis only (no individual reward) | Gaming pressure lowest pass any option | Weaker direct motivation lever for leadership to pull |
| Metric wey get heavy incentive | Strong, fast behaviour response | High risk of twisting, often inside one report cycle |

Di main tension na **motivation power versus twisting risk**. Di metric wey
dey move behaviour fastest, to tie number directly to reward, na exactly di
ones wey Goodhart's law expose pass. Solve di tension by to keep strong
incentive for outcome metric wey really hard to game cheap, and by to pair
anytin wey you incentivize wit guardrail wey you design at di same time, no
be one you nail on after di first twisting show.

## Kweshon to discuss wit your team

1. **For each metric wey anybody reward depend on, wetin be di cheapest way
   to game am, and we go catch dat gaming today?** Sit down and design di
   exploit on purpose for every incentivized number for your dashboard: how
   rational, well-meaning team go make dis look good without to do di real
   work? If you no fit call one way wey you go catch dat gaming, you never
   ready to incentivize di metric. Dis exercise no dey comfortable and dat
   discomfort na di point.

2. **Which of our current metric don already drift into one of di four gaming
   pattern, threshold, definition, timing, or substitution gaming, without
   anybody call am out?** Twisting rarely dey announce imself; e dey show as
   number wey look great while di complaint, incident, or customer feedback
   under am dey tell anoda story. Waka your dashboard against each pattern by
   name and tell di truth about matches.

3. **Every incentivized metric for our dashboard get paired guardrail, and
   dat guardrail dem design am at di same time as di metric?** Guardrail wey
   dem add only after dem discover gaming na repair, no be design choice, and
   e usually arrive too late to stop di first round of damage to trust. Audit
   your incentivized metric specifically for dis pairing.

4. **How far dis metric dey travel from pesin wey understand im purpose
   before e reach pesin wey behaviour e shape?** Metric wey platform team
   build and three management layer away dey consume, or wey dem publish for
   public report wey pipol wey never see di instrumentation dey read, dey far
   more exposed to letter-no-be-spirit gaming pass one wey team design for
   imself. Map dat distance for your most consequential metric dem.

5. **We don ever remove incentive from metric after we discover say dem dey
   game am, and how much trust e cost us to fix?** Organization often
   discover Goodhart's law di hard way, after one quarter or one year of
   twisted behaviour, and di repair cost pass wetin prevention for cost.
   Bring real incident, if you get one, and draw di lesson out clear instead
   of to just move on quietly.

6. **Where we don assume say gaming na problem of personal integrity instead
   of rational response to incentive wey dem design bad?** To blame
   individual because dem respond predictably to incentive wey you build
   rarely fix anytin and often damage trust more. Reframe every gaming
   incident wey you fit remember as design problem for di metric, no be
   character problem for di pesin, and ask wetin redesign for don prevent am.

## How e be for different sector

**Startup.** Wit tiny team, di fastest guardrail na direct yarn: everybody
fit see number and immediately ask "wait, why dat one jump." Di real risk na
founder wey attach metric to fundraising story (growth by all means) without
paired guardrail, because outside investor dey apply exactly di kind distant,
high-stake pressure wey make gaming attractive.

**Small business.** Off-the-shelf tool often come wit default dashboard wey
build around count (ticket wey close, call wey dem handle) because count easy
to compute. Turn dis ones to rate anywhere di tool allow, and resist to tie
any single number to bonus or review without first identify im guardrail.

**Enterprise.** Distance na di main risk: metric wey platform team design for
internal diagnosis dem go pick am up three layer of management later and turn
am to KPI wey nobody wey build am go recognize. Govern dis one clear (topik
1.4): require documented guardrail before any metric get approval for use
inside performance review or executive scorecard.

**Gofament.** Published performance measure face di strongest gaming pressure
of any category for dis book, because missed target fit carry budget or
political consequence. Audit di definition itself for fixed schedule, no be
only di number, since di classic public-sector gaming pattern na to quietly
redefine who count (waiting list "resolved" by to reclassify who dey wait)
instead of to improve di service under am.

## Eksampol dem

**Enterprise.** One retail technology company set target of 99% automated
test coverage across all service, wey tie to team-level quality score wey dem
use for quarterly review. Inside two quarter, coverage reach 99%, and
incident rate go up. Audit find team wey dey write yeye test, wey just assert
say function return without throwing, only to satisfy di coverage tool, while
real edge-case testing no improve at all. Di fix replace di raw coverage
target wit paired metric: coverage plus mutation-testing score (topik 4.2)
wey measure whether test really catch injected fault, and e hard well well to
game cheap.

**Gofament.** One state unemployment-insurance agency dem dey measure on
median day to first payment, wey dem publish give im legislature. Under
pressure to hit target, one regional office start to quietly reclassify claim
wey hard to process as "incomplete" and commot dem from di denominator, and
dat make di published median look excellent while some claimant dey wait far
longer pass wetin di report suggest. Independent audit of di definition
itself, no be only di number, uncover di practice. Di agency fix freeze di
definition, publish di exclusion criteria for public, and add guardrail
metric wey dey track di incomplete-claims rate itself, so spike for
reclassification go now visible instead of hidden.

## Business case: why, ROI, and TCO

Di return for to take Goodhart's law serious na rework wey you avoid.
Organization wey design guardrail up front dey spend small extra effort to
define second metric beside di first. Organization wey skip dis step often
spend full quarter or more of misdirected effort before di twisting show,
followed by di far harder cost of to undo gamed behaviour and rebuild trust
for di number afterwards. Di retail eksampol above dey typical: cheap to
prevent, expensive to repair.

Di total cost of ownership of guardrail no be free: na second metric to
define, instrument, and review. But dat cost small and fixed compare to di
unbounded cost of incentive wey dey quietly reward di wrong behaviour for
months before anybody notice. Every topik after dis one dey price dat
trade-off inside, and na why guardrail pairing dey appear as advice everywhere
for di rest of dis book instead of only here.

## Bad habit and trap dem

- **To publish incentivized metric wit no guardrail:** di single most common
  root cause of twisted dashboard for dis book.
- **To treat gaming as personal failing:** e blame individual for rational
  response to incentive wey dem design bad, and e fix notin.
- **To audit di number but never di definition:** di classic public-sector
  failure mode, where di metric look fine because who count don quietly
  change.
- **To assume say metric wey work as diagnostic go remain safe once e turn
  evaluation:** di exposure change di moment reward attach, even if nothing
  else about di metric change.
- **To design di guardrail only after di first gaming incident:** repair wey
  arrive after di damage to trust don already happen.
- **To ignore distance:** to assume say pipol go read metric di way im
  designer mean am once e travel several management layer or public report
  away from dem.

## Maturity model

- **Level 1, Initiate:** Dem dey incentivize metric ad hoc, wit no thought
  about gaming risk, and dem discover twisting only after quality or trust
  don visibly suffer.
- **Level 2, Develop:** Some team dey recognize gaming after di fact and
  adjust informally, but no consistent practice to design guardrail for
  advance.
- **Level 3, Standardize:** Every incentivized metric across di organization
  require documented guardrail before approval, and di four gaming pattern get
  name and dem dey teach dem.
- **Level 4, Manage:** Dem dey monitor gaming risk actively: definition dey
  get periodic audit, dem dey review guardrail pair to see whether e still
  catch twisting, and dem dey track gaming incident as metric by im own.
- **Level 5, Orchestrate:** Di organization treat Goodhart's law as standing
  design constraint, wey dem review automatic anytime person propose new
  metric, and e fit point to specific redesign wey prevent twisting before e
  happen instead of only after.

## Tin to yarn about

1. Wetin be di most consequential metric for our organization wey no get guardrail today?
2. We don ever see number improve while di reality under am get worse?
3. Who go notice if definition behind one of our public metric change quietly?
4. Which of di four gaming pattern (threshold, definition, timing, substitution) our organization dey most prone to?
5. Wetin e go cost us, for trust, to discover say dem don dey game one major metric for one year?

## Main tin to carry go

- **Goodhart's law:** measure wey turn target no be good measure again, and
  dis one dey control every metric for dis book.
- Gaming na **rational response to incentive**, no be character fault; fix di
  incentive design, no be di pipol.
- Prefer **ratio, rate, and cohort** pass raw count anywhere dem capture di
  same behaviour.
- Every incentivized metric need **guardrail**, wey you design at di same
  time, no be add after you discover twisting.
- Watch for di four gaming pattern by name: **threshold, definition, timing,
  and substitution gaming**.
- **Distance** between metric designer and pesin wey behaviour e shape dey
  increase twisting risk; keep dat distance short anywhere you fit.

## Reference and more tin to read

- Goodhart, C. A. E., "Problems of Monetary Management: The UK Experience"
  (1975): where Goodhart's law come from.
- Strathern, Marilyn, "'Improving Ratings': Audit in the British University
  System" (1997): di restatement wey pipol dey quote well well, "when a
  measure becomes a target, it ceases to be a good measure."
- *Seeing Like a State*, by James C. Scott (how legible metric dey twist di
  system wey dem measure, for di scale of nation).
- *The Tyranny of Metrics*, by Jerry Z. Muller (book-length treatment of metric
  fixation and im cost across plenty profession).
- *Lean Analytics*, by Alistair Croll and Benjamin Yoskovitz (vanity versus
  actionable metric, and guardrail design for startup context).
- U.S. Government Accountability Office (GAO) guidance on performance
  measurement and di GPRA Modernization Act: public-sector performance report
  and gaming risk.
