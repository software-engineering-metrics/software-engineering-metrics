# 6.1 Service level indicators, objectives, and error budgets

## Overview and why e matter

**[Site reliability engineering](https://en.wikipedia.org/wiki/Site_reliability_engineering) (SRE)**, di discipline wey Google pioneer and
document for di *Site Reliability Engineering* book, give vocabulary wey dis topik
build on direct: **service level indicator (SLI)** na direct measured signal of
service health, request latency, error rate, availability. **Service level
objective (SLO)** na di target range for dat indicator, 99.9% of request succeed
inside 200 milliseconds, for eksampol. And **error budget** na di allowed
shortfall, di 0.1% of request wey dem permit to fail, wey dem treat no be as defect
to remove but as spendable resource wey you fit use on purpose to take risk: to
ship risky change, to run experiment, or just to accept say perfect reliability no
possible and, pass certain point, no worth im cost.

Dis last idea, di error budget as spendable resource instead of number to minimize
toward zero, na di single most important idea for dis topik and maybe for dis whole
part. E solve tension wey dey disturb many organization: engineering want ship
feature and take reasonable risk; operations want maximum stability. Without shared,
quantified error budget, dis turn endless, politically charged bargain. Wit one, e
turn simple, objective rule: spend freely while budget remain, slow down and
prioritize stability work automatically once e finish. Dis turn one philosophical
disagreement into arithmetic one.

For big team, SLO and error budget na wetin make reliability measurable and
negotiable instead of unreachable, unstated absolute wey every team dey quietly fail
to meet while dem feel small guilty about am. Enterprise organization use SLO to set
clear, contract expectation between team and wit customer; gofament organization wey
dey run critical public infrastructure use am to set defendable, publicly
justifiable reliability target instead of impossible standard of perfection wey no
real system fit sustain.

## Main prinsipol dem

- **100% reliability na di wrong target for almost any system.** E usually no
  possible, and to chase am pass certain point actively trade velocity away for no
  meaningful user benefit.
- **SLO suppose reflect wetin user really notice and care about**, no be any round
  number wey dem choose because e sound reassuring.
- **Di error budget turn reliability into spendable resource**, give both
  engineering and operations shared, objective rule for wen to ship fast and wen to
  slow down.
- **SLI must dey measured from user real experience** wherever possible, no be only
  from internal system self-reported health.
- **Wen error budget finish, e trigger response wey dem don decide and agree
  ahead**, no be ad hoc argument every time e happen.

## Wetin we advise

### Choose SLI wey reflect real user experience

Select indicator wey dem measure as close to real user experience as possible:
request success rate and latency measured at di edge or load balancer, no be only
internal service health check wey fit report "healthy" while user dey experience real
problem. SLI wey measure somtin wey user never really notice, internal component wey
technically dey up while di overall request still dey fail, dey measure di wrong tin
no matter how easy e be to instrument.

### Set SLO target based on wetin user really need, no be any round number

Resist di reflex to set target like "99.99% uptime" just because e sound impressively
serious. Instead, research which reliability level user truly notice and care about,
informed by historical incident data, user research, and di shown cost to achieve each
extra step of reliability, since to move from 99.9% to 99.99% often cost far more
engineering effort pass wetin to move from 99% to 99.9% cost, for benefit wey dey
shrink and eventually user no fit notice.

### Treat error budget as spendable resource wit pre-agreed response wen e finish

Calculate di error budget direct from di SLO (99.9% availability target over 30 days
permit about 43 minutes of allowed downtime) and track spending against am
continuously. Gree, ahead and before any specific incident, wetin go happen wen di
budget finish: common, effective policy be say feature work pause and di team
priority shift automatically to reliability work until di budget recover. Dis
pre-agreed rule commot di need to re-argue di trade-off under pressure during every
individual incident.

### Use error budget to make deliberate, informed risk decision

Healthy error budget wey never spend no be somtin to hoard; na permission to take
reasonable risk, ship change wit high but acceptable risk, run chaos engineering
experiment (di sibling `software-engineering-guide` book chaos engineering topik
cover dis direct), or accept riskier architecture change, because di budget dey
specifically to spend on purpose instead of to keep untouched. Error budget wey never
spend suggest either too conservative team or SLO wey dem set too loose compare to
real achieved reliability, both worth to investigate.

### Review and change SLO from time to time, based on evidence, no be habit

SLO wey dem set years ago fit no longer reflect current user expectation, system
architecture, or business priority. Review SLO on regular schedule, check historical
achieved reliability, user feedback, and whether di target still represent meaningful
trade-off point instead of either target wey too easy to meet wey fit tighten to allow
more velocity somewhere else, or unrealistic one wey di team don practically give up
on to meet.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| No formal SLO (hidden "as reliable as possible") | No overhead to set up | Endless, ungrounded bargain between velocity and stability; no shared rule |
| Aspirational, very high SLO (99.99%+) | Signal seriousness about reliability | Often unnecessary cost; diminishing return pass wetin user really notice |
| Evidence-based SLO wey grounded in user experience | Reflect real value; defendable and achievable | Need real data and analysis to set correct |
| Error budget wit pre-agreed finish response | Commot ad hoc bargain; objective, quick decision-making | Need organization buy-in and discipline to really honour di pre-agreed rule |

Di main tension na **aspiration versus achievability**. High, aspirational SLO feel
like e signal seriousness about quality, but to chase reliability pass wetin user
really notice trade real velocity away for no real benefit, and unrealistic target
wey di team never really meet teach everybody to stop to take di SLO serious at all.
Solve am by to ground di SLO in real evidence, wetin user notice, wetin di system don
historically achieve, wetin each extra step cost, instead of aspiration or wish to
look serious for scorecard.

## Kweshon to discuss wit your team

1. **Our current SLO grounded in evidence about wetin user really notice, or dem set
   am by aspiration because high number feel properly serious?** Trace di origin of
   your current target, if you fit, and assess honestly whether e reflect real user
   research or engineering intuition alone.

2. **We get pre-agreed response to error-budget finish, or di trade-off dey
   re-argued every time e happen?** If di honest ansa na di second one, dat gap worth
   to close before di next incident force di argument under pressure.

3. **Our error budget ever dey spent on purpose, on calculated-risk change or
   experiment, or e only dey get chopped by accident through incident?** Budget wey
   never spend on purpose fit show too careful team wey dey miss legitimate chance wey
   di budget dey to allow.

4. **Our SLI measured from real user experience, or from internal system health wey
   fit no reflect wetin user really meet?** Check your current instrumentation against
   dis specific difference; na common gap even for otherwise mature reliability
   programme.

5. **When we last review our SLO against current evidence, and anytin don change,
   user expectation, system architecture, business priority, wey justify to change
   am?** If you no fit remember recent review, dat absence dey worth to discuss by
   imself.

6. **Wetin e go cost us, in engineering effort, to move our current SLO up by one
   extra "nine" of reliability, and dat cost justified by any real user benefit?** Dis
   solid cost-benefit framing help ground di aspiration-versus-achievability tension
   in real number instead of abstract preference.

## How e be for different sector

**Startup.** Formal SLO often no necessary very early, wen di team fit respond to
reliability problem direct and informally. Adopt at least rough, informal SLO once you
get real paying customer wey depend on uptime, since di discipline of clear target,
even one wey dem loosely track, help prioritize reliability work against feature
pressure earlier pass wetin most young company think to do.

**Small business.** Most modern hosting and observability platform report basic uptime
and latency data wit minimal setup; use dis to set simple, achievable SLO instead of
aspirational one wey you no fit realistically track or act on wit limited operations
capacity.

**Enterprise.** SLO for dis size often dey under contract service level agreement wit
real money consequence, wey make evidence-based target setting and disciplined
error-budget management especially important. Invest for real
user-experience-grounded SLI instead of convenient internal health check, and set di
pre-agreed finish-response policy formally, wit executive buy-in, before you need am
under pressure.

**Gofament.** Public-sector reliability target for critical infrastructure sometimes
carry legal or regulatory weight, and unrealistic, unmet target wey dem discover
during audit or public incident damage institutional credibility well. Set target
based on real, documented user and mission need, and be transparent in public about di
deliberate trade-off wey error budget represent, instead of to imply unreachable
standard of perfection.

## Eksampol dem

**Enterprise.** One cloud storage company don, for years, target "maximum uptime"
without formal SLO, wey lead to chronic, unresolved tension between di product team
(wey want ship feature quick) and di infrastructure team (wey want maximum caution),
wey dem re-argue fresh for every release planning meeting. To adopt formal 99.95%
availability SLO wit clear error budget and pre-agreed policy, feature work pause
automatically wen di budget finish, resolve di repeating bargain entirely: both team
fit see di same number and gree on di same rule, and di company report measurable
increase for shipped feature during period of healthy budget beside measurable,
deliberate slowdown during di two period over di next year wen di budget truly finish,
exactly as di policy intend.

**Gofament.** One national weather service public alert system don operate for years
under informal expectation of "always available," wit no documented target and big,
unaddressed operations stress on di on-call team wey dey try meet unstated, practically
impossible standard. Newly adopted formal SLO, 99.9% availability wit clearly
communicated public error budget explanation, give di operations team clear,
defendable permission to schedule planned maintenance window inside di budget, somtin
wey di previous unstated "always available" expectation don make politically hard to do
even wen truly necessary for long-term system health. Public communication wey explain
di error budget idea direct, instead of to hide am, dem receive well as sign of
honest, mature operations practice instead of weakening of commitment to service
quality.

## Business case: why, ROI, and TCO

Di return to adopt SLO and error budget formally na to resolve otherwise endless,
politically costly bargain between velocity and stability wit one single, shared,
objective rule. Di cloud storage eksampol above show dis for real: years of repeating,
unresolved tension between two team dem resolve wit one single formal target and
pre-agreed policy, free big organization energy wey before dey go to re-argue di same
trade-off again and again.

Di total cost of ownership include di analysis effort to set evidence-based target
correct and di discipline to honour di pre-agreed finish response even under pressure
to ship particularly wanted feature anyway. Dat discipline cost real, but e far lower
pass di ongoing cost of unresolved, chronic bargain wey dey chop organization energy
for every planning cycle forever.

## Bad habit and trap dem

- **To set aspirational SLO wit no evidence behind am:** e produce unrealistic target
  wey di team stop to take serious, or unnecessarily expensive one wey dey chase
  benefit user no notice.
- **No pre-agreed response to error-budget finish:** e force di same hard trade-off
  argument under pressure every time e happen.
- **To measure SLI from internal system health instead of real user experience:** fit
  report "healthy" while user dey experience real problem.
- **Never to actually spend healthy error budget on purpose:** fit indicate too much
  caution and missed legitimate chance.
- **To set target once and never revisit am:** SLO fit turn stale as user expectation,
  architecture, and priority change.
- **To treat error budget policy as optional under pressure:** pre-agreed rule wey dem
  override whenever e no convenient give no real decision-making value.

## Maturity model

- **Level 1, Initiate:** Reliability target hidden or aspirational, wit no formal SLO,
  SLI, or error budget wey dem define.
- **Level 2, Develop:** Some service get informal SLO, but SLI fit no reflect real user
  experience and no pre-agreed finish policy dey.
- **Level 3, Standardize:** Evidence-based SLO wit real user-experience SLI and
  pre-agreed error-budget finish policy dem set consistently across critical service.
- **Level 4, Manage:** Error budget dem actively and deliberately spend on calculated
  risk-taking, and SLO dem review and change on regular, evidence-based schedule.
- **Level 5, Orchestrate:** SLO and error budget dem integrate across di organization as
  di shared, objective system to balance velocity and stability, and di organization fit
  point to specific decision wey di framework allow wey ungrounded bargain for no
  resolve as effectively.

## Tin to yarn about

1. Our current SLO grounded in evidence, or in aspiration?
2. We get pre-agreed response to error-budget finish wey we go really honour under pressure?
3. When we last spend healthy error budget on purpose on calculated risk?
4. Our SLI dey measure real user experience or convenient internal health check?
5. Wetin e go cost us to raise our SLO by one extra "nine," and dat cost go dey justified?

## Main tin to carry go

- **Service level indicator (SLI)** measure real user experience; **service level
  objective (SLO)** na im evidence-based target; **error budget** na di allowed
  shortfall wey you fit spend on purpose.
- **100% reliability usually na di wrong target**; ground your SLO in wetin user really
  notice and wetin each extra step truly cost.
- Treat di error budget as **spendable resource wit pre-agreed finish response**, wey
  commot di need to re-argue velocity-versus-stability under pressure every time.
- Measure SLI from **real user experience**, no be only convenient internal health
  check.
- **Review and change SLO from time to time**, based on evidence, since stale target lose
  im usefulness as di system and im user change.

## Reference and more tin to read

- *Site Reliability Engineering: How Google Runs Production Systems*, by Betsy Beyer,
  Chris Jones, Jennifer Petoff, and Niall Richard Murphy, eds. (di foundashon text wey
  define SLI, SLO, and error budget).
- *The Site Reliability Workbook*, by Betsy Beyer, Niall Richard Murphy, David K.
  Rensin, Kent Kawahara, and Stephen Thorne, eds. (practical guidance on how to
  implement SLO and error budget).
- *Implementing Service Level Objectives*, by Alex Hidalgo (comprehensive,
  practitioner-focused guide to design and operate SLO).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren, Jez Humble,
  and Gene Kim (di relationship between reliability practice and delivery performance).
