# 8.2 Tooling landscape: build versus buy

## Overview and why e matter

Every organization wey dey implement dis book guidance eventually face one practical
infrastructure decision: build metrics tooling inside, buy commercial engineering analytics
platform, or, most common for practice, some mix of both. Dis topik treat dat decision wit
di same rigour wey topik 5.5 apply to any oda engineering investment: honest cost-benefit
analysis wey specific to your organization size, existing data source, and di specific
metric from dis book wey you really intend to track, instead of default ansa wey apply di
same way no matter context.

Di commercial engineering analytics tooling market don mature well, and many platform now
offer solid, mostly automated instrumentation for di DORA metric (Part 2), pull request and
review data (topik 2.9), and more and more, developer experience survey infrastructure
(topik 3.7). Dis maturity don shift di calculation for many organization toward to buy at
least di foundashon layer, but e never commot di build option real advantage for specific,
customized need, especially around di outcome telemetry wey topik 7.4 argue say now be di
necessary centre of metrics programme, wey often be di least standardized, most
organization-specific category of measurement wey dis book cover.

For big team, dis decision get real, ongoing budget and engineering capacity consequence.
Enterprise organization often need integrate metrics tooling across truly mixed landscape of
old and modern system, wey shape di build-versus-buy calculation well; gofament organization
often face procurement constraint and data sovereignty or security requirement wey
materially affect which commercial option even possible, sometimes tilt di decision toward
building or toward specific, vetted vendor no matter wetin pure cost-benefit analysis alone
for suggest.

## Main prinsipol dem

- **Dis rarely be all-or-nothing decision.** Most mature metrics programme combine bought
  tooling for well-standardized metric wit built tooling for organization-specific outcome
  telemetry.
- **Buy for well-standardized, widely needed metric; build for truly organization-specific
  ones.** DORA metric and pull request analytics na commodity territory; your specific
  business-outcome correlation (topik 5.3) usually no be.
- **Data ownership and portability matter as much as feature comparison.** Tool wey lock your
  metrics data inside na lasting risk, no be only inconvenience.
- **Integration cost often dey underestimated** for build-versus-buy analysis, for both
  option.
- **Procurement, security, and data sovereignty constraint fit override pure cost-benefit
  calculation**, especially for gofament organization.

## Wetin we advise

### Buy for di commodity layer: DORA, review, and survey infrastructure

For metric family wit mature, widely available commercial tooling, DORA metric
instrumentation (Part 2), pull request and code review analytics (topik 2.9), and developer
experience survey platform (topik 3.7), to buy usually be di better economics choice for
most organization below certain size, since to build equivalent infrastructure duplicate
engineering effort wey many vendor don already invest heavily inside, wit small real
difference you fit get from to build your own version.

### Build for truly organization-specific outcome telemetry

For di outcome metric wey topik 7.4 argue suppose be your metrics programme centre of
gravity, business outcome correlation (topik 5.3), feature adoption wey tie to your specific
product (topik 5.2), unit economics wey tie to your specific cost structure (topik 5.4),
commercial tooling far less standardized and often no fit capture your organization specific
business logic and data model without long, expensive customization wey fit end up cost pass
to build equivalent capability inside wit full control over di result.

### Check data ownership and portability before you commit to vendor

Before you sign commercial contract, confirm say you fit export your full historical metrics
data for usable, standard format, and understand wetin happen to dat data and im history if
you switch vendor or stop di service. Vendor relationship wey turn hard to leave because of
data [lock-in](https://en.wikipedia.org/wiki/Vendor_lock-in) na lasting organization risk, no be only inconvenience, and dis evaluation
deserve di same seriousness as any oda big, multi-year infrastructure commitment.

### Budget realistically for integration cost on both side of di decision

Whether you build or buy, integration cost, to connect di tool to your real version control,
CI/CD, incident tracking, and business system, often dey underestimated for first planning
for either path. Budget clearly for dis integration effort as separate, big line item for
your build-versus-buy analysis, instead of to assume say commercial tool go work out of di
box wit small setup, or say home-grown solution integration cost na small addition to im
development cost.

### Account for procurement, security, and sovereignty constraint clearly and early

For gofament and regulated enterprise organization, data sovereignty requirement, security
certification need, and procurement process fit materially narrow or commot certain
commercial option no matter dia feature quality, sometimes tilt di decision toward building
or toward smaller set of specifically vetted vendor. Identify dis constraint clearly and
early for di evaluation process, instead of to discover dem only after big evaluation effort
don already go into option wey turn out no possible for reason wey no relate to im real
capability.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Buy commercial tooling | Quick to deploy, mature feature set, vendor maintain am | Less customizable for organization-specific outcome metric; possible lock-in |
| Build internal tooling | Fully customized, full data ownership and control | Big, ongoing engineering investment; duplicate effort for commodity metric |
| Hybrid: buy commodity layer, build outcome layer | Balance cost efficiency wit real customization where e matter pass | Need integration work to connect bought and built part well |
| Buy everytin, including outcome telemetry, through heavy vendor customization | One vendor relationship, possibly simpler procurement | Fit turn as expensive as building, wit less final control over di result |

Di main tension na **customization need versus development cost**. Di metric wey benefit
pass from customization, outcome telemetry wey tie specifically to your business, also be di
most expensive to build well; di metric wey cheapest to buy, DORA and review analytics, also
be di ones where real customization matter least. Solve am by to match di decision to dis
pattern direct: buy where standardization serve you well, build where your specific context
truly need am, and budget integration cost realistically on both side of dat split.

## Kweshon to discuss wit your team

1. **For each metric family wey dis book cover, we go truly benefit from customization, or
   standardized commercial tool go serve us just as well?** Waka through Part 2 through 6
   clearly and sort each metric family into buy or build column based on dis specific test.

2. **We don check our current or prospective vendor data export and portability option, or we
   dey assume say we fit leave easily if we need?** Check dis direct instead of to assume;
   data lock-in often dey discovered only wen organization really try to switch.

3. **Our original build-versus-buy analysis account realistically for integration cost, or e
   focus mainly on licensing fee versus development hour?** Revisit recent tooling decision
   and check whether integration cost dem truly estimate or badly underestimate.

4. **We face procurement, security, or data sovereignty constraint wey go commot certain
   commercial option no matter dia feature quality?** Identify dis constraint clearly before,
   no be after, you invest big evaluation effort for option wey fit turn out no possible.

5. **Our current tooling landscape na deliberate hybrid, wey match build and buy to where each
   make sense, or e pile up through ad hoc, individually reasonable decision over time?** Be
   honest about which pattern really describe your current situation.

6. **Wetin e go cost us, for effort and risk, to switch our current metrics tooling vendor
   today if we need?** Dis solid kweshon test your real current exposure to data lock-in risk,
   pass wetin di vendor contract term promise on paper.

## How e be for different sector

**Startup.** Buy commodity tooling by default for dis size; to build custom metrics
infrastructure rarely be good use of scarce early engineering capacity wen mature, cheap
commercial option dey for DORA and review metric specifically. Keep any build effort for di
single outcome metric (topik 5.3) wey most direct reflect your product core value.

**Small business.** Most commercial tooling option scale down reasonably well and dia price
accessible for smaller organization; to buy di commodity layer almost always be di right
choice, and to build anytin custom rarely justified until your organization don grow well and
develop truly specific need.

**Enterprise.** Di hybrid approach wey dis topik advise earn im complexity here: buy di
commodity layer for scale (often wit meaningful bargaining power for favourable term), and
invest deliberately to build di organization-specific outcome telemetry layer, since your
business logic and data model complexity for dis size usually pass wetin generic commercial
tooling fit accommodate without long, expensive customization.

**Gofament.** Procurement process, security certification requirement, and data sovereignty
constraint often dominate dis decision pass wetin pure feature or cost comparison for suggest.
Engage procurement and security stakeholder early for di evaluation process, and be ready say
di build option fit truly be more attractive here pass for comparable private-sector context,
specifically because of dis constraint no be because building naturally better.

## Eksampol dem

**Enterprise.** One software company first try build fully custom metrics platform wey cover
every metric family from Part 2 through Part 6, multi-year effort wey chop big engineering
capacity and still dey behind mature commercial offering for di standardized DORA and review
metric specifically. Revised strategy adopt commercial platform for dis commodity metric, free
di inside platform team to focus only on to build di business-outcome correlation and
unit-economics telemetry (topik 5.3, 5.4) truly specific to di company business model, wey no
commercial tool for fit provide out of di box. Dis hybrid approach deliver more complete, more
truly useful metrics programme inside one year pass wetin di all-build strategy don reach
after two.

**Gofament.** One federal agency first evaluation of commercial engineering analytics
platform find say none of di available vendor fit meet di agency data sovereignty
requirement, wey require say all engineering metrics data remain inside specific, certified
gofament data centre. Instead of to abandon di buy option completely, di agency identify
smaller group of vendor wey offer gofament-certified, sovereign-cloud deployment option, wit
small cost premium over standard commercial price, and successfully deploy hybrid programme:
bought tooling for di commodity metric layer inside di required sovereignty boundary, and
build inside tooling for di agency specific citizen-outcome telemetry need, wey no available
commercial vendor address no matter sovereignty matter.

## Business case: why, ROI, and TCO

Di return for deliberate, hybrid build-versus-buy strategy na to avoid both failure mode wey
dis topik eksampol show: di wasted, multi-year engineering investment to build commodity
capability wey already dey cheap for di market, and di frustration and eventual customization
cost to force truly organization-specific need into commercial tool wey no fit am. Di
enterprise eksampol above show dis solid: di hybrid approach deliver more real value in one
year pass wetin di all-build strategy do in two.

Di total cost of ownership for either path include integration cost, often underestimated,
and, for bought tooling specifically, di ongoing risk cost of possible vendor lock-in unless
data portability dem confirm and protect by contract from di start. To budget for both of dis
realistically, instead of to focus narrowly on licensing fee or development hour alone,
produce far more correct total cost picture for either option.

## Bad habit and trap dem

- **To build custom tooling for well-standardized, commodity metric:** duplicate engineering
  effort wey many vendor don already invest heavily inside.
- **To buy commercial tooling for truly organization-specific outcome telemetry without check
  fit first:** risk expensive, badly-fitting customization or unmet need.
- **No evaluation of data export and portability before to commit to vendor:** risk lasting,
  expensive lock-in wey you discover only wen you try leave.
- **To underestimate integration cost on either side of di decision:** produce wrong total
  cost comparison and unrealistic timeline.
- **To ignore procurement, security, or sovereignty constraint until late for di evaluation
  process:** waste evaluation effort on option wey turn out no possible for reason wey no
  relate to capability.
- **To treat dis as one single, all-or-nothing decision:** miss di hybrid approach wey best
  match most organization real, mixed need.

## Maturity model

- **Level 1, Initiate:** Tooling decision dem make ad hoc, wit no deliberate build-versus-buy
  analysis or consideration of data portability.
- **Level 2, Develop:** Some analysis happen, but integration cost routinely underestimated
  and di hybrid approach dem no consider deliberately.
- **Level 3, Standardize:** Deliberate, hybrid build-versus-buy strategy match commodity
  metric to bought tooling and organization-specific outcome telemetry to built tooling,
  consistently.
- **Level 4, Manage:** Data portability dem confirm and protect by contract for all bought
  tooling, and procurement, security, and sovereignty constraint dem account for clearly and
  early.
- **Level 5, Orchestrate:** Di organization tooling landscape reflect mature, deliberate hybrid
  strategy, review from time to time as commercial offering and organization need change, wit
  shown value from both di bought and built part.

## Tin to yarn about

1. Which of our current metric go benefit pass from customization wey we no dey currently get?
2. We don confirm say we fit export our full historical metrics data if we need switch vendor?
3. Our last tooling decision account realistically for integration cost?
4. Which procurement, security, or sovereignty constraint we fit dey underestimate?
5. How deliberate hybrid strategy go look for our specific metric set?

## Main tin to carry go

- Dis rarely be all-or-nothing; most mature programme **combine bought tooling for commodity
  metric wit built tooling for organization-specific outcome telemetry**.
- **Buy for standardized metric** (DORA, review analytics, survey infrastructure); **build for
  truly organization-specific** outcome measurement.
- Check **data ownership and portability** before you commit to vendor; lock-in na lasting
  risk, no be only inconvenience.
- **Budget realistically for integration cost** on both side of di decision; e often dey
  underestimated.
- **Procurement, security, and sovereignty constraint** fit override pure cost-benefit
  calculation, especially for gofament organization.

## Reference and more tin to read

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren, Jez Humble, and
  Gene Kim (di metric family wey dis topik build-versus-buy analysis apply to).
- *Cloud FinOps*, by J.R. Storment and Mike Fuller (cost analysis prinsipol wey apply to
  tooling investment decision).
- The FinOps Foundation's FinOps Framework, [finops.org](https://www.finops.org/) (practitioner
  guidance on how to evaluate and manage cloud and SaaS tooling cost).
- U.S. Federal Risk and Authorization Management Program (FedRAMP) documentation:
  authoritative guidance on gofament cloud tooling security and sovereignty requirement.
