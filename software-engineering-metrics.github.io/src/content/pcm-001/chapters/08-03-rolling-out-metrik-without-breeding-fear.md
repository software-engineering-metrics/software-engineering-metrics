# 8.3 Rolling out metrics without breeding fear

## Overview and why e matter

Dis topik na, for real sense, di practical peak of everytin wey dis book don argue since
topik 1.2 introduce Goodhart's law: metrics programme wey dem roll out badly, for way wey
provoke fear instead of trust, guarantee di exact gaming behaviour wey every later topik
don warn against, no matter how carefully dem design each individual metric. Organization
fit get every technical detail right, honest visualization, guardrail pairing, careful
governance, and still produce spoiled, untrustworthy metrics programme if di rollout itself
teach engineer say dis number dem dey to judge dem instead of to help dem.

Di mechanism here simple and well documented across di organization-behaviour research wey
dis book don cite throughout: pipol wey fear say metric go dey used against dem, wey spoil
[psychological safety](https://en.wikipedia.org/wiki/Psychological_safety), respond exactly as topik 1.2 predict, dem optimize di number instead
of di underlying reality, because di incentive to protect demsef immediate and personal while
di harm to organization learning spread and delayed. Dis no be failure of individual
character; na rational response to real threat, and di only lasting fix na to commot di
threat, no be to ask pipol to behave more honest despite am.

For big team, dis topik guidance matter most sharply for di moment of first rollout, wen
trust never dey established either way and early impression set lasting expectation.
Enterprise organization wey dey introduce new, organization-wide metrics programme risk one
single badly handled early incident, one team metric used to punish, to poison trust across
di whole rollout; gofament organization, often dey introduce metrics programme inside context
of existing union protection, civil service culture, or historical mistrust of measurement
initiative, need dis topik guidance apply wit particular care and patience.

## Main prinsipol dem

- **Fear spoil data faster and more completely pass any technical fault for metric design.**
  Perfectly designed metric wey dem roll out badly still dey get gamed.
- **Trust dey build through shown, consistent non-punitive use, no be through policy
  statement alone.** Action over plenty cycle build trust; word alone no dey.
- **Early rollout incident set lasting expectation.** Di first few time wey metric touch
  somtin consequential decide how pipol go see di whole programme going forward.
- **Openness about purpose and process reduce fear pass reassurance alone.** Pipol trust
  wetin dem fit see and understand, no be only wetin dem tell dem.
- **Dis na sustained organization discipline, no be one-time rollout announcement.** Fear fit
  creep back in small small even after truly trustworthy start.

## Wetin we advise

### Communicate purpose and non-goals clearly, before rollout, no be after concern show

Follow topik 1.4 metrics charter discipline, communicate new metrics programme purpose and,
most important, im clear non-goals (never used for individual performance evaluation without
separately, clearly disclosed policy, per topik 1.1) before launch, no be reactively after
engineer don already start to worry. Early, up-front openness about wetin metric no be for
stop di anxious speculation wey otherwise fill di empty space and shape early, hard-to-reverse
impression.

### Involve di pipol wey dem dey measure inside di design process

Engineer wey help design di metric wey go describe dia own work far less likely to fear or
vex about dose metric pass ones wey system dem force on top without dia input. Involve team
representative direct for choosing which metric to track, how dem go visualize dem, and which
guardrail apply, follow dis book consistent emphasis on team-level ownership (topik 1.4)
instead of purely top-down order.

### Start wit diagnosis-only use and prove am over plenty cycle before any evaluative use even dey consider

Follow topik 1.1 diagnostic-versus-evaluative difference direct: begin new metrics programme
for pure diagnosis mode, use only to understand and improve system, wit no connection at all
to individual or team evaluation, and keep dat discipline visibly over several reporting cycle
before any talk about broader use even begin. Trust wey dem build dis way, through shown
restraint over time, far more lasting pass trust wey dem claim through policy document alone.

### Respond to di first badly handled incident immediately and visibly

If dem misuse metric to punish, even once, even informally, address am immediately, visibly, and
direct, instead of to let am pass quiet. Organization response to im first mishandling incident
get important pass proportion to shape di whole team or organization trust for di whole
programme going forward; quick, open correction signal real commitment to di stated
non-punitive purpose, while silence or quiet, unaddressed exception confirm di exact fear wey
dey drive gaming behaviour for di first place.

### Make gaming risk imself shared, open talk, no be hidden management concern

Instead of to treat gaming risk as somtin wey leadership worry about for private, share topik
1.2 guardrail-pairing logic openly wit di team wey dem measure: explain direct why specific
guardrail dey, which gaming pattern e dem design to catch, and invite di team own input on
whether di guardrail well designed. Dis openness, wey frame di whole team as partner to prevent
gaming instead of person wey dem dey watch for am, build fundamentally different relationship
wit di metrics programme pass system wey dey quietly police gaming from above without ever
discuss di risk openly.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Top-down order wit small team involvement | Quick to roll out, consistent design | High risk of fear-driven gaming and low trust from di start |
| Team-involved, co-designed rollout | Build real trust and buy-in, lower gaming risk | Slower to roll out, need more coordination effort |
| Immediate evaluative use from day one | E feel efficient, connect metric to consequence quick | Provoke maximum fear and gaming risk before any trust don establish |
| Long diagnosis-only proving period before any evaluative use | Build lasting, evidence-based trust | Slower to reach any evaluative use case wey leadership fit eventually want |

Di main tension na **rollout speed versus trust-building**. Quick, top-down rollout get metrics
programme running quick but at real risk to provoke exactly di fear and gaming wey dis book
don warn against from im opening topik; slower, team-involved, diagnosis-first rollout take
longer but build di lasting trust wey make di data wey result really worth to collect for di
first place. Solve di tension firmly for favour of trust-building, since metrics programme wey
launch quick but produce gamed, untrustworthy data don, for real sense, achieve notin wey dis
book don argue for, no matter how quick dem deploy am.

## Kweshon to discuss wit your team

1. **Our current metrics programme purpose and clear non-goals dem communicate before rollout,
   or engineer first learn about am and only later hear reassurance about how dem go use am?**
   If reassurance come reactively instead of early, dat order imself fit don already shape early
   trust for negative way, worth to name honest.

2. **Di pipol wey dem dey measure dem involve for design di metric wey describe dia own work,
   or dem force di system on top without input?** Assess your real rollout process against dis
   specific test, since involvement matter no matter how good di metric design wey result
   turn out.

3. **Our metrics programme don sustain truly diagnosis-only use over plenty reporting cycle,
   or evaluative use don creep in earlier pass wetin trust-building rollout go advise?** Trace
   di real history honest; drift here often happen slowly and informally instead of through one
   single clear policy change.

4. **Dem don ever misuse metric to punish, even once, even informally, and how di organization
   respond?** If dis don happen, assess honest whether di response quick and visible or quiet
   and unaddressed, since dat response shape trust for di whole programme far pass di original
   incident imself.

5. **Di team wey dem measure understand why each guardrail dey, or gaming-prevention logic
   remain private management concern wey dem never tell dem direct?** Discuss whether your
   organization guardrail reasoning (topik 1.2) dem really share openly or e remain unstated,
   behind-di-scene design consideration.

6. **If we start our metrics rollout again from scratch today, apply dis topik guidance fully,
   how different di process go look from wetin actually happen?** Dis look-back thought
   experiment often show specific, nameable place where dem cut trust-building short under time
   pressure, worth to learn from even if dem no fit undo di original rollout.

## How e be for different sector

**Startup.** Trust often easier to set for dis size, since direct daily talk naturally give di
openness wey dis topik advise. Di risk na to skip di deliberate communication of purpose and
non-goals just because e feel no necessary for small, close team, assumption wey fit quietly
break down as di team grow and new hire join without di same shared context.

**Small business.** Simple, direct talk about why dem dey introduce new metric and wetin dem go
and no go use am for, wey dem hold before rollout instead of after concern show, capture most of
dis topik value without need formal process for dis size.

**Enterprise.** Di size and impersonal nature of big organization make dis topik guidance both
harder to do well and more critical to get right, since one single badly handled incident fit
poison trust across dozens of team wey hear about am second-hand instead of to experience am
direct. Invest deliberately for di long, diagnosis-first proving period wey dis topik advise,
and set clear, quick, visible response protocol for any metric-misuse incident before one
happen.

**Gofament.** Public-sector organization often introduce metrics programme into context of
existing union protection, established civil service culture, and, in some case, historical
mistrust of measurement initiative wey tie to past performance-management controversy. Apply
dis topik guidance wit particular patience and formality, possibly involve union or staff
representative input direct for di design process, and expect say di trust-building time go
truly long pass for typical private-sector context.

## Eksampol dem

**Enterprise.** One software company first rollout of comprehensive engineering metrics
dashboard, wey one central platform team design entirely wit no team-level input, meet
widespread, quiet resistance: engineer across di organization start to informally game dia own
reported number inside weeks, exactly as topik 1.2 predict for mistrusted, top-down metrics
system. Relaunch six months later, dis time involve team representative direct for metric
selection and guardrail design, and clearly commit to and then really keep six-month
diagnosis-only period before any talk about broader use, produce measurably more trustworthy
data inside one year: inside audit wey compare self-reported and pipeline-instrumented
deployment count find say di gap between di two don close well compare to di early months of di
first rollout.

**Gofament.** One state gofament agency first try to introduce engineering metrics dem don
abandon completely two years earlier after one single incident where manager don informally
refer to person activity data for performance talk, one isolated but unaddressed incident wey
don poison trust for di whole initiative agency-wide for years after, wit staff still dey refer
to "di metrics tin" wit clear doubt long after di original programme don quietly shelve. New,
deliberately relaunched programme clearly address dis history direct and publicly, accept di
past mishandling, commit to specific, published non-punitive-use policy wit named accountable
executive sponsor, and set quick, open response protocol for any future misuse concern. Dis
clear acknowledgement of past failure, instead of just to relaunch as if di history never
happen, staff representative specifically credit as di reason di second try earn real trust
where di first no do.

## Business case: why, ROI, and TCO

Di return for trust-building, fear-avoiding rollout na, simply, trustworthy data, without which
every oda topik for dis book careful metric design work produce notin of real value. Di
enterprise eksampol above show dis solid and measurably: di relaunched programme data clearly
more correct pass wetin di original, fear-driven rollout data be, direct, quantifiable return on
di extra trust-building investment.

Di total cost of ownership mostly time and organization patience: di long diagnosis-first
proving period, di team-involvement effort for design, and di sustained discipline to respond
quick and visibly to any misuse incident. Dat cost big but na di necessary, unavoidable price of
di trustworthy data wey every oda topik for dis book depend on; quick rollout wey skip dis
investment produce metrics programme wey look complete but quietly useless, spoiled by exactly di
gaming wey dis book don warn against from im very first main topik.

## Bad habit and trap dem

- **Top-down rollout wit no team involvement for metric design:** provoke fear and gaming from
  di start, no matter how well di metric demsef dem design.
- **Reactive instead of early communication of purpose and non-goals:** let anxious speculation
  fill di empty space and shape early, hard-to-reverse impression.
- **To rush into evaluative use before real diagnosis-only trust period don pass:** di single
  most common way new metrics programme provoke gaming behaviour immediately.
- **Quiet, unaddressed response to metric-misuse incident:** confirm di exact fear wey dey drive
  gaming and do lasting damage to trust for di whole programme.
- **To keep guardrail-and-gaming-prevention logic as private management concern:** miss di
  trust-building chance of open, shared reasoning wit di team wey dem measure.
- **To relaunch metrics programme wey dem previously handle badly without acknowledge di past
  failure direct:** repeat di original mistake of not enough openness, dis time make worse by
  unaddressed history.

## Maturity model

- **Level 1, Initiate:** Metric dem roll out top-down wit no team involvement, and purpose and
  non-goals dem communicate reactively, if at all.
- **Level 2, Develop:** Some communication and team involvement happen, but no sustained
  diagnosis-only proving period and no clear misuse-response protocol.
- **Level 3, Standardize:** New metrics programme dem consistently roll out wit early
  communication, team involvement for design, and committed diagnosis-only proving period across
  di organization.
- **Level 4, Manage:** Quick, open, tested misuse-response protocol dey and dem don use am, and
  guardrail reasoning dem share openly wit measured team as standard practice.
- **Level 5, Orchestrate:** Di organization get shown, sustained track record of trustworthy,
  low-gaming metrics data, wey come direct from disciplined, trust-building rollout practice,
  and dis track record dem actively protect and strengthen wit every new metric dem introduce.

## Tin to yarn about

1. Our current metrics programme purpose dem communicate before or after concern show?
2. Di pipol wey dem measure truly involve for design our metric, or dem force di system?
3. Our organization don ever handle metric badly in punishing way, and how we respond?
4. Measured team understand why our guardrail dey, or dat reasoning remain private?
5. If we relaunch our metrics programme today wit full attention to dis topik, wetin we go do different?

## Main tin to carry go

- **Fear spoil data faster and more completely pass any technical fault** for metric design;
  perfectly designed metric wey dem roll out badly still dey get gamed.
- **Involve measured team direct for metric design**, and communicate purpose and clear
  non-goals early, before rollout.
- **Start diagnosis-only and prove am over plenty cycle** before any evaluative use even dey
  consider.
- **Respond to di first badly handled incident immediately and visibly**; silence confirm di
  exact fear wey dey drive gaming behaviour.
- **Share guardrail and gaming-prevention reasoning openly** wit measured team, build
  partnership instead of police relationship.

## Reference and more tin to read

- *Drive: The Surprising Truth About What Motivates Us*, by Daniel H. Pink (intrinsic versus
  extrinsic motivation, direct relevant to why fear spoil metric-driven behaviour).
- *The Tyranny of Metrics*, by Jerry Z. Muller (organization and culture cost of badly
  implemented metrics programme).
- *Site Reliability Engineering: How Google Runs Production Systems*, by Betsy Beyer, Chris
  Jones, Jennifer Petoff, and Niall Richard Murphy, eds. (blameless culture prinsipol wey dis
  topik extend from incident response to metrics programme rollout generally).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren, Jez Humble, and Gene
  Kim (di organization-culture research wey dey under trustworthy, high-performing engineering
  metrics practice).
