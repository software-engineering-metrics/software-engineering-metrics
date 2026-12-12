# 5.4 Cost and unit economics of engineering

## Overview and why e matter

Dis topik turn Part 5 clearly financial: how to express engineering cost in terms
wey finance stakeholder fit use direct, and how to build **unit economics**, cost
wey you express per meaningful unit of output or usage, instead of opaque, total
department budget line. Engineering cost usually be di biggest controllable expense
line for software-driven organization, and yet e often be di least well-understood
by di finance function, reported as one big number wit small visibility into wetin
drive am or how e scale wit growth. Dis topik dey to close dat gap, because
engineering leader wey no fit ansa "wetin e cost us to run dis system" or "how our
cost dey scale as we grow" in solid money terms dey for real disadvantage for every
budget talk.

Di specific discipline wey dis topik advise, unit economics, mean to express cost per
deployment, per customer wey dem serve, per transaction wey dem process, or anoda
unit wey really matter to di business, instead of only total headcount cost or total
cloud spend. Dis reframing connect direct to topik 1.3 outcomes-over-output
prinsipol: falling total cost number no automatically dey good if e come from to
serve fewer customer, and rising total cost number no automatically dey bad if e
come from to serve many more by proportion. Unit economics na wetin make cost trend
possible to interpret instead of just visible.

For big team, dis topik discipline na wetin turn engineering finance from black box
into readable, manageable system. Enterprise organization use unit economics to
compare cost-efficiency of different product, platform, or team fair; gofament
organization use di same discipline to show fiscal responsibility and to make
evidence-based case for infrastructure investment wey go reduce cost per citizen
wey dem serve over time.

## Main prinsipol dem

- **Total cost alone no fit interpret without denominator.** Unit economics, cost
  per meaningful unit, turn opaque number into actionable trend.
- **Choose unit wey reflect real business or mission value,** no be any unit or one
  wey easy to game.
- **Cost get plenty part: pipol, infrastructure, and tooling.** Track dem
  separately, since each get different cost driver and different lever to pull.
- **FinOps practice bring di same rigour to cloud cost wey dis book bring to
  delivery and quality metric.** Treat cost as measurable and manageable, no be as
  opaque fixed tin you no fit avoid.
- **Falling total cost no automatically dey good, and rising one no automatically
  dey bad,** without check wetin happen to di unit measure at di same time.

## Wetin we advise

### Choose unit wey reflect real value wey dem deliver, no be any denominator

Pick unit for your unit economics calculation wey truly track business or mission
value: cost per customer served, cost per transaction processed, cost per
deployment, or cost per citizen interaction handled for public-sector service. Avoid
denominator wey too easy to puff up to flatter di ratio, like internal, mostly
discretionary count wey no match any real external unit of value wey dem deliver.

### Separate pipol, infrastructure, and tooling cost

Engineering cost get at least three different part wit different driver and lever:
pipol cost (salary, benefit, mostly fixed for short term), infrastructure cost
(cloud spend, mostly variable wit usage and fit optimize direct through engineering
practice), and tooling and licence cost (often fixed per seat or per usage tier).
Track dem separately instead of one blended total, since rising total cost wey
infrastructure wey dey scale wit real growth drive need very different response from
di same total rise wey unmanaged tooling spread drive.

### Apply FinOps discipline to cloud infrastructure cost specifically

**[FinOps](https://en.wikipedia.org/wiki/FinOps)** na di discipline to bring money accountability to variable cloud spend
through cross-functional collaboration between engineering, finance, and business
team. Apply im core practice direct: tag cloud resource by team and service for cost
attribution, review spend against budget on regular schedule, and treat
infrastructure cost efficiency (cost per unit of real usage) as engineering metric
worth to optimize on purpose, no be fixed overhead wey you no fit avoid and just
accept.

### Track unit cost trend over time, and investigate movement clear

One unit-cost snapshot less useful pass im trend: cost per customer served dey fall
as di platform mature and scale (sign of real efficiency gain), or dey rise (sign of
piling inefficiency, technical debt wey drive higher maintenance cost, or change for
mix of customer wey dem serve toward more resource-heavy segment). Investigate
significant unit-cost trend change clear instead of to report di number without
explanation.

### Connect cost data to di technical debt and quality metric somewhere else for dis book

Rising infrastructure or maintenance cost per unit sometimes be direct, measurable
result of piled-up technical debt (topik 4.5) or spread of complexity hotspot (topik
4.1, topik 4.3): inefficient code path, duplicate infrastructure, and poorly
optimized query all show up eventually as higher unit cost. Use rising unit cost as
one input, beside di churn and complexity signal from Part 4, inside your debt
prioritization talk, since debt item wit shown, measurable cost impact make stronger
case for fix investment pass unquantified quality complaint alone.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| To report total cost only | Simple, match how budget usually dey shared | No fit interpret without denominator; hide efficiency trend |
| Unit economics wit well-chosen denominator | Possible to interpret, actionable, comparable across time and team | Need care to choose truly meaningful, hard-to-game unit |
| Blended cost reporting (pipol, infrastructure, tooling combined) | Simple one number | Cover which specific cost driver really dey change and why |
| Separated cost part | Show di correct lever to pull for given cost trend | Need more detailed cost attribution and tracking infrastructure |

Di main tension na **simplicity versus actionability**. One total cost number easy to
report and match how many organization already dey share budget, but e cover both
wetin drive cost change and whether dose change reflect real efficiency or real
growth. Solve am by to invest for di somewhat more complex unit-economics and
component-separated reporting wey dis topik advise, since di actionability wey result,
to know exactly which lever to pull wen cost move, worth di small extra tracking effort
for any organization pass di smallest size.

## Kweshon to discuss wit your team

1. **We track engineering cost per meaningful unit (customer, transaction,
   deployment), or only as opaque total?** If only total dey, identify which unit go
   make your cost trend truly possible to interpret and discuss wetin e go take to
   start to track am.

2. **We fit separate our current cost into pipol, infrastructure, and tooling part,
   and we know which one dey drive any recent change?** Pull your real cost breakdown,
   if one dey, and check whether e detailed enough to ansa dis kweshon wit confidence.

3. **We don apply FinOps tagging and attribution practice to our cloud infrastructure
   cost, or e be one unattributed line item?** If spend no fit attribute to specific
   team or service, discuss how di first step toward real attribution go look.

4. **Our unit cost trend don move well in either direction recently, and we know why?**
   Investigate one real, recent movement, if one dey, and see whether you fit explain am
   wit confidence or whether e remain mystery.

5. **Our current infrastructure cost trend correlate wit any of our technical debt or
   complexity hotspot signal from Part 4?** Cross-reference dis data source clear and see
   whether connection come out wey fit strengthen debt-fix business case.

6. **If finance stakeholder ask tomorrow "wetin e cost us to serve one more customer,"
   we fit ansa wit confidence?** Dis solid, practical kweshon test whether your unit
   economics really dem build and ready, or na just theory wish.

## How e be for different sector

**Startup.** Unit economics matter well well early, since investor and founder both need
to know whether di cost to serve each extra customer dey trend toward sustainability or
toward business model wey no fit scale. Track dis from very early, even wit rough
estimate, instead of to wait until di company big enough to justify formal FinOps
tooling.

**Small business.** Cloud provider billing dashboard usually give enough basic cost
visibility without special FinOps tooling; di main discipline na to choose sensible unit
(cost per customer or cost per transaction) and check di trend from time to time, instead
of only to look di total bill alone.

**Enterprise.** FinOps practice and separated cost-part tracking essential for dis size,
where cloud spend fit represent very big, often under-checked budget line wey spread
across plenty team. Invest for proper cost attribution tagging and dedicated cost-review
schedule, and use unit economics to compare cost-efficiency fair across different product
line or platform.

**Gofament.** Fiscal responsibility and cost efficiency wey you fit show direct relevant
to budget justification and public accountability. Unit economics wey you express as cost
per citizen served, or cost per transaction processed, often be far more persuasive and
interpretable metric for budget committee pass raw total spend figure, and e direct
support di business case for infrastructure investment wey reduce cost per unit over
time.

## Eksampol dem

**Enterprise.** One software-as-a-service company finance team don dey alarmed by rising
total cloud infrastructure spend for several consecutive quarter, and first assume
inefficiency or waste. Unit-economics analysis, cost per active customer, show say di unit
cost actually don dey fall steady even as total spend rise, because customer count dey grow
faster pass infrastructure cost, real efficiency improvement wey to look total spend alone
cover. Dis reframing shift di finance talk from "why engineering dey spend more" to "how we
sustain dis efficient scaling," materially more productive talk wey avoid unnecessary and
possibly damaging cost-cutting order wey for target truly healthy growth-driven spend.

**Gofament.** One state gofament digital services agency dem ask to justify continued cloud
infrastructure investment to budget committee wey compare cost against di old on-premises
system wey e dey replace. Unit-economics analysis, cost per citizen transaction processed,
show say di new cloud-based system unit cost well lower pass di old system own, despite
higher nominal total spend, because di new system handle far higher transaction volume wit
di same or lower total infrastructure budget. Dis unit-cost comparison, instead of
harder-to-interpret total-spend comparison, become di central evidence for successful case
for continued and bigger cloud investment.

## Business case: why, ROI, and TCO

Di return for rigorous unit economics na defendable, interpretable ansa to di kweshon wey
every finance stakeholder go ask eventually: dis spending efficient, and e dey scale
sustainably. Di enterprise eksampol above show di risk to get dis wrong: total-spend-only
view almost trigger unnecessary and counterproductive cost-cutting order against spending
wey, on unit basis, dey turn more efficient, no be less.

Di total cost of ownership include cost-attribution tooling (FinOps tagging practice) and di
analytical discipline to separate cost part and track unit trend over time. Dat investment
small compare to di risk to make big budget decision, to cut spend wey actually efficient,
or to fail to catch spend wey truly dey turn inefficient, based on under-informed
total-cost view alone.

## Bad habit and trap dem

- **To report total cost wit no denominator:** no fit interpret and hide whether cost dey
  scale efficiently or inefficiently.
- **To choose easy-to-game or any unit for cost calculation:** e produce ratio wey flatter
  instead of inform.
- **To blend pipol, infrastructure, and tooling cost into one number:** e cover which
  specific driver really dey change and which lever address am.
- **No cloud cost attribution (FinOps tagging):** leave infrastructure spend practically
  unmanaged and nobody accountable at team or service level.
- **To react to total cost change without check di unit trend:** fit trigger unnecessary
  cost-cutting order against truly efficient, growth-driven spend.
- **Never to connect cost trend to technical debt or complexity data:** miss quantified,
  stronger case for debt fix investment.

## Maturity model

- **Level 1, Initiate:** Engineering cost dem report only as opaque total, wit no unit
  economics or part separation.
- **Level 2, Develop:** Some cost breakdown dey, but unit economics no consistent and cloud
  cost attribution mostly no dey.
- **Level 3, Standardize:** Unit economics wit well-chosen denominator dem track
  consistently, wit cost separated into pipol, infrastructure, and tooling part across di
  organization.
- **Level 4, Manage:** FinOps attribution and review practice dey established, and unit cost
  trend dem actively investigate and connect to technical debt and quality signal.
- **Level 5, Orchestrate:** Di organization fit ansa detailed unit-cost kweshon from finance
  stakeholder wit confidence, and cost data direct inform both engineering investment
  decision and budget justification for di highest level.

## Tin to yarn about

1. Which unit go make our cost trend truly possible to interpret, and we dey track am?
2. We fit separate recent cost change into im pipol, infrastructure, and tooling part?
3. Any part of our infrastructure spend currently unattributed to specific team or service?
4. Our unit cost trend don move recently, and we know why?
5. Where rising unit cost fit be symptom of unaddressed technical debt?

## Main tin to carry go

- **Unit economics**, cost per meaningful unit of value, turn opaque total cost number into
  interpretable, actionable trend.
- Choose unit wey reflect **real business or mission value**, and avoid easy-to-game or any
  denominator.
- Separate cost into **pipol, infrastructure, and tooling** part, since each get different
  driver and different lever.
- Apply **FinOps discipline** to cloud infrastructure cost specifically, including
  attribution tagging and regular review.
- Falling total cost **no automatically dey good**, and rising one **no automatically dey
  bad**, without check di unit trend beside am.

## Reference and more tin to read

- *Cloud FinOps*, by J.R. Storment and Mike Fuller (di foundashon text on FinOps practice for
  cloud cost management).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren, Jez Humble, and
  Gene Kim (di relationship between delivery efficiency and cost).
- *Site Reliability Engineering*, by Betsy Beyer, Chris Jones, Jennifer Petoff, and Niall
  Richard Murphy, eds. (cost as clear reliability-engineering trade-off).
- The FinOps Foundation's FinOps Framework, [finops.org](https://www.finops.org/) (practitioner
  guidance and maturity model for cloud financial management).
