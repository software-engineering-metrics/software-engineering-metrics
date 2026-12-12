# 1.3 Outcome pass output: how to choose wetin to measure

## Overview and why e matter

Every engineering metric fall into one of three category, and to confuse dem
na di second most common failure mode for dis book, after to ignore
[Goodhart's law](https://en.wikipedia.org/wiki/Goodhart%27s_law) completely.
**Input metric** dey measure effort wey dem spend: engineer hour, dollar wey
dem deploy, story point wey dem commit. **Output metric** dey measure wetin di
system produce: feature wey ship, pull request wey merge, ticket wey close.
**Outcome metric** dey measure di change wey really matter: revenue wey dem
keep, incident wey dem avoid, time wey user save. Team dey lean towards input
and output because dem easy to count and dey fully inside team control. Di
value, almost always, dey inside outcome, wey slow to appear, noisy to
measure, and harder to attribute to any one team work.

Dis topik na about to resist dat pull on purpose. Dashboard wey dem build
only from input and output fit look busy in impressive way while e dey
produce no real value at all: team fit ship plenty feature wey nobody use,
close hondreds of ticket wey reopen one week later, or hit every story-point
estimate while di product actual outcome, retention, satisfaction, revenue,
remain flat or dey go down. None of dat busyness dey show as problem for
output-only dashboard, because output-only dashboard dem no build am to see
am.

For enterprise and gofament scale, dis difference dey decide whether
leadership fit tell between team wey dey productive and team wey just dey
active. Division fit post excellent output number for years, feature wey
ship, sprint wey close, while di outcome wey funder or lawmaker really care
about, revenue wey dem keep, citizen wait time wey reduce, dey quietly wear
away underneath. "We deliver di roadmap" no be di same claim as "di roadmap
make tin better," and only metric set wey give outcome more weight fit tell
di two apart.

## Main prinsipol dem

- **Input and output na proxy; outcome na di tin itself.** Give outcome more
  weight for your metric set anywhere you fit reach am.
- **Say e easy to measure no be reason to measure am.** Di tins wey easiest
  to count usually na input and output, no be because dem matter pass but
  because dem mechanically simple to capture.
- **Attribution dey hard pass as you move go outcome.** Accept dat trade-off
  on purpose instead of to run back go output because outcome hard to
  attribute.
- **Team fit control im input and output but only fit influence outcome.**
  Design accountability like dat: hold team responsible for wetin dem fit
  really control, and track outcome as shared, cross-team signal.
- **One north-star outcome, wit small set of driver, beta pass wall of output
  tile.** Coverage suppose come from structure, no be from sheer dashboard
  volume.

## Wetin we advise

### Classify every metric before you adopt am

For any candidate metric, ask which of di three category e fall into. "Pull
request wey merge per week" na output. "Percentage of merged pull request wey
cause production incident inside one week" dey closer to outcome, because e
measure consequence instead of volume. Dis classification dey take thirty
second and suppose be must before dem add metric to any team or organization
dashboard, because na di fastest way to catch dashboard wey quietly dey fill
up wit easy-to-count output while e believe say e measure value.

### Build metric tree under one single outcome

No track flat list. Arrange metric as **metric tree** (sometimes dem call am
KPI tree): top outcome metric wey dem break down into di driver wey cause or
mathematically feed am, go down to di operational output and input measure
wey individual team actually own. Wen di top outcome move, di tree tell you
which lower-level driver to investigate, turning "di number don drop" into
"dis particular step for di pipeline na di cause." Name one single
**north-star metric** at di top anywhere your domain support am: di measure
wey best capture value wey dem deliver, deployment frequency wey pair wit
change failure rate for platform team, or weekly active use of core feature
for product team.

### Give outcome weight for review, no be only for dashboard

Metric tree good only like how dem use am for practice. For sprint review,
quarterly business review, and leadership update, start wit di outcome-level
number and use di output and input metric under am only to explain movement,
no be to replace am. Team wey report "we close 40 ticket dis sprint" without
any outcome context don tell you notin about whether di work matter; team wey
report "escaped defect drop 30% and here be di testing investment wey drive
am" don tell you somtin real.

### Accept slower feedback for outcome metric, and pair dem wit faster leading indicator

Outcome metric often dey lag: dem confirm result after enough time don pass to
be sure. Dat lag na real cost, since e delay learning. Pair every outcome
metric wit at least one leading indicator, metric wey move earlier and predict
di outcome, so team fit steer before di slow, authoritative number land.
Deployment frequency na leading indicator for delivery outcome; rising
defect-escape trend na leading indicator for reliability outcome wey dey
come. Use leading indicator to act early and lagging outcome metric to
confirm say you correct.

## Trade-off: di good and di bad

| Category | Good side | Bad side |
| --- | --- | --- |
| Input metric | Fully inside team control, easy to count | Weakest link to real value; easy to game by volume |
| Output metric | Easy to count, ownership clear, fast feedback | Reward activity pass impact; fit rise while value dey drop |
| Outcome metric | Directly show wetin matter; hard to game cheap | Slow, noisy, and hard to attribute to one team |
| Metric tree structure | Connect daily work to strategic value; help diagnosis | E need real analytical work to build and maintain correct |

Di main tension na **controllability versus value**. Input and output dey
fully inside team control, and dat make pipol wan hold team accountable for
dem; outcome carry di value but only partly inside any one team influence,
since good feature fit still fail for reason wey no concern engineering at
all. Solve am by to hold team accountable for di input and output wey dem
fully control, while you track outcome as shared signal wey di whole
organization own together, connected through explicit metric tree instead of
to leave am as gap wey nobody explain between "we do di work" and "e help."

## Kweshon to discuss wit your team

1. **For each metric for our current dashboard, na input, output, or outcome,
   and di balance across di three dey tell honest story?** Most dashboard, wen
   you audit dem honestly, turn out to be almost completely input and output,
   because na dat tooling dey report by default. Classify every tile and count
   di split; dashboard wey no get any outcome tile at all dey measure activity
   and present am as performance.

2. **Wetin be our single north-star outcome metric, and we fit trace am go
   down through metric tree to somtin wey each team actually own?** Without
   dis connecting structure, moving top-line number no give clue where to
   look, and team no fit see how dia daily output metric connect to anytin wey
   matter. Bring your current top-line metric, if you get one, and try build
   di tree live.

3. **Where we dey hold team accountable for outcome wey e only fit
   influence, no be control?** Dis na common source of frustration and quiet
   gaming, because team wey dem punish for outcome wey factor outside im
   control shape get every reason to protect imself instead of to improve di
   real system. Identify dis mismatch and either adjust di accountability or
   add di lever wey dey miss.

4. **Which leading indicator we get for each of our lagging outcome metric,
   and how far ahead e dey predict dem?** Pure lagging metric set mean say you
   only find out say you wrong after e too late to change course cheap. Bring
   your outcome metric and check whether real leading indicator dey for each,
   abi you dey fly blind between report period.

5. **How much of wetin we dey celebrate for review and retrospective na output
   ("we ship X") versus outcome ("X change Y for beta")?** Di language wey team
   dey use celebrate work dey shape wetin dem optimize for over time, often
   pass di dashboard. Listen to your own review meeting for one sprint and
   count di split honestly.

6. **If our top output metric double overnight, our outcome metric go surely
   improve, or dem fit get worse?** Dis thought experiment dey expose output
   metric wey don cut from, or even dey actively oppose, di outcome dem
   suppose serve, like feature volume wey dey increase maintenance burden
   faster pass e increase adoption.

## How e be for different sector

**Startup.** Pick one outcome, usually proxy for whether customer still dey
get value, like weekly retention or activation, and treat am as your
north-star from day one. Resist di pull towards output vanity metric like
cumulative feature count, wey dey tempting to report give investor but e no
tell you anytin about whether di product actually work for anybody.

**Small business.** Your existing tool, point-of-sale, support desk,
analytics, usually already report one number wey close to outcome, repeat
purchase rate, ticket reopen rate. Use dose ones instead of to build custom
outcome instrumentation wey you no get capacity to maintain, and resist di
temptation to fall back on raw activity count just because dem be di default
view.

**Enterprise.** Di main failure mode na portfolio of team wey each dey
optimize local output metric wey no add up to any coherent organization
outcome. Build di metric tree on purpose, standardize outcome definition
across business unit, and require every major initiative to state im outcome
hypothesis before funding, no be only im output plan.

**Gofament.** Oversight body and di public dey sabi more and more di
difference between "dem deliver di statement of work" and "dem improve di
outcome," and output-only report dey invite exactly dat scrutiny. Define
success as outcome wey face citizen (wait time, error rate, satisfaction)
anywhere e dey legally and practically possible, and talk clear wen only
output metric dey available and why.

## Eksampol dem

**Enterprise.** One logistics company engineering division report count of
"feature wey ship per quarter" wey dey rise steady for two years, while di
company core customer satisfaction score quietly flatten. New VP of
engineering build metric tree wey root for on-time delivery rate, di real
business outcome, break am down through hub dwell time and last-mile success
reach team-level engineering output. Inside one report cycle e clear say
several high-output team dey ship feature for area wey no get any measurable
effect on di north-star metric, and investment shift towards di driver wey di
tree show say dem really matter.

**Gofament.** One national health service digital team don dey report "module
wey dem deliver against di statement of work" for one multi-year patient
records modernization programme. Oversight committee ask different kweshon:
clinician dey spend less time on administrative data entry. Di team retrofit
outcome metric, median minute of administrative time per patient encounter,
and find say early module actually increase dis time because of workflow
friction, even though dem hit every delivery milestone. Later module dem
redesign around di outcome metric directly, and di programme public report
shift from delivery checklist to before-and-after outcome comparison.

## Business case: why, ROI, and TCO

Di return for outcome weighting na waste wey you avoid: organization wey fit
see, almost in real time, say one stream of output no dey move any outcome fit
redirect dat investment before one full budget cycle waste to find out di hard
way. Di main hidden cost for big engineering organization no be
underinvestment, na work wey dem execute well wey never suppose get funding
because e cut from any real outcome, and output-only dashboard no fit see dat
disconnection at all.

Di total cost of ownership of outcome measurement high pass output
measurement, because outcome really hard to define, attribute, and
instrument, and to build real metric tree need deliberate analytical effort
instead of to accept whatever tool export by default. Dat cost worth to pay
for any initiative wey pass modest size, because di alternative, to discover
after di fact say one year of output wey dem report wit confidence produce no
real value, cost far pass di up-front analysis.

## Bad habit and trap dem

- **Dashboard wey be output tile only:** e measure activity and present am as
  performance.
- **To hold team fully accountable for outcome wey e no fit control:** e breed
  frustration and invite gaming to protect against unfair blame.
- **No leading indicator for lagging outcome:** di team learn say e wrong only
  after e too expensive to fix.
- **To celebrate output language for review while you claim say you value
  outcome:** di priority wey dem talk and di incentive wey dey live separate,
  and di one wey dey live dey win.
- **Flat list of metric wit no tree structure:** moving top-line number no give
  clue where to look.
- **To treat outcome measurement as too hard to try:** e push organization
  permanently back to easy-to-count input and output.

## Maturity model

- **Level 1, Initiate:** Metric na almost all input and output; nobody fit
  name di organization outcome metric or draw line go dem.
- **Level 2, Develop:** Some team don identify outcome metric informally, but
  no shared metric tree and no consistent leading indicator.
- **Level 3, Standardize:** Documented metric tree connect shared north-star
  outcome go down to output wey team own, wey dem apply the same way across di
  organization.
- **Level 4, Manage:** Dem dey track and review both leading and lagging
  indicator together; dem hold team accountable only for wetin dem control,
  and dem resource outcome measurement actively.
- **Level 5, Orchestrate:** Outcome measurement dey inside funding and
  priority decision directly; di organization dey regularly redirect investment
  away from high-output, low-outcome work before one full budget cycle pass.

## Tin to yarn about

1. Name our organization single most important outcome metric. Everybody fit gree on am?
2. Wetin be our biggest current investment for output wey we never fit trace to any outcome?
3. Where our accountability structure dey punish team for outcome wey e no fit control?
4. How our dashboard go look if we delete every pure output tile?
5. How long e dey take us currently to learn whether feature wey we ship actually help?

## Main tin to carry go

- Classify every metric as **input, output, or outcome**, and lean your set
  towards outcome on purpose.
- Build **metric tree** under one single **north-star metric** so moving
  top-line number point to cause.
- Hold team accountable for wetin dem **control** (input, output); track
  outcome as shared signal wey di whole organization influence together.
- Pair every lagging **outcome metric** wit faster **leading indicator** so you
  fit steer before di slow number confirm say you wrong.
- Output-only dashboard dey measure activity and call am performance; take dat
  one as warning sign, no be comfort.

## Reference and more tin to read

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (outcome-based delivery measurement).
- *Lean Analytics*, by Alistair Croll and Benjamin Yoskovitz (di One Metric
  That Matters and di input/output/outcome difference for startup context).
- *Measure What Matters*, by John Doerr (outcome-oriented goal setting and di
  OKR framework emphasis on result pass activity).
- *The Lean Startup*, by Eric Ries (actionable versus vanity metric and outcome
  validation).
- *Key Performance Indicators*, by David Parmenter (how to build KPI or metric
  tree structure under north-star measure).
