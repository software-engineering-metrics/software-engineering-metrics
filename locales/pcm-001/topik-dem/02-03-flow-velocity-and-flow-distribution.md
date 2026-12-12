# 2.3 Flow velocity and flow distribution

## Overview and why e matter

**Flow velocity** na di number of flow item (topik 2.2) wey dem complete over one
period, di Flow Framework measure of [throughput](https://en.wikipedia.org/wiki/Throughput). **Flow distribution** na di
proportion of each flow item type, feature, defect, risk, and debt, among di item
wey dem complete for di same period. Dem design di two metric to read together:
velocity alone ansa "how much we ship," and distribution alone ansa "wetin kind
work e be," but none of di two kweshon mean much without di oda. Team fit raise
im velocity while im distribution quietly shift away from feature toward defect
rework, wey look like acceleration on velocity chart but na actually symptom of
quality wey dey drop.

Dis pairing na di same discipline wey topik 1.2 ask of every metric family for
dis book: never report speed number without di guardrail wey show wetin dat speed
cost. Flow velocity na dis part most direct generalization of throughput metric,
for spirit e near deployment frequency (topik 2.10) pass any oda single number
for dis book, but e sabi item type for way wey deployment frequency never sabi.
Deployment frequency tell you how often code reach production; flow velocity,
paired wit distribution, tell you how often value reach production and wetin kind
value e be.

For big team wey run plenty value stream at once, dis pairing dey expose pattern
wey single throughput number dey hide completely: value stream wey velocity look
healthy while im distribution don quietly drift toward almost pure feature work,
silently starving di debt and risk capacity wey topik 2.2 warn say need deliberate
protection. Enterprise organization wey dey compare throughput across product
line, and gofament agency wey dey report delivery output to oversight body, both
need dis pairing to avoid to mistake raw output for real, sustainable progress.

## Main prinsipol dem

- **Velocity without distribution dey hide wetin really ship.** Rising item count
  talk notin about whether dat count healthy, gamed, or quietly skewed toward di
  easiest work wey dey.
- **Distribution without velocity dey hide scale.** Percentage split wey look
  healthy mean small if you no also know how much total work e represent.
- **Di two metric must dey report together, always.** Dis na direct application
  of topik 1.2 guardrail-pairing prinsipol to flow data specifically.
- **Velocity dey exposed to di same substitution gaming like any item-count
  metric.** To split hard work into plenty small, easy item puff up di count
  without deliver matching more value.
- **Healthy distribution depend on context, no be fixed target.** Topik 2.2
  cover dis deep; velocity and distribution suppose always dey interpret against
  di target wey dat context imply.

## Wetin we advise

### Report flow velocity as trend line, never as single-period number

One period item count noisy and easy to misread. Plot flow velocity across
several consecutive period and look di trend, no be any one data point, di same
discipline wey topik 1.6 advise for any time-series metric wey dey prone to
natural variation.

### Never present flow velocity without im distribution beside am

Treat dis as hard rule for any dashboard or report, no be nice-to-have. Velocity
chart wey dem show alone invite exactly di misreading wey dis topik open wit:
rising throughput wey actually be rising share of rework or easy feature work wey
dey push out debt and risk capacity. Put both on di same view, always.

### Weight velocity by size or complexity wen item size differ well well

Raw item count treat one-line configuration change and one multi-week architecture
migration as di same, wey invite di same substitution gaming dis book don already
name for deployment frequency (topik 2.10): to split hard work into plenty small
item puff up di count without deliver matching more. Where item size differ well
well, weight velocity by rough size or complexity estimate, or track average item
size beside di raw count, so shrinking average size next to rising count go dey
visible instead of hidden.

### Watch flow distribution for drift, no be only im current snapshot

Di most useful signal for flow distribution rarely be dis period exact
percentage; na di direction of change over several period. Steady drift, feature
dey climb while debt and risk dey quietly shrink, worth to raise wit stakeholder
well before e turn di kind quality or security problem wey topik 2.2 warn say dey
pile up invisibly under feature factory pattern.

### Compare flow velocity across value stream only wit real care

Two value stream wit different item size, different team size, or different
product phase no direct comparable on raw velocity alone, di same fairness problem
wey topik 2.10 name for deployment frequency across team. Use velocity for one
value stream own trend first, and only try cross-value-stream comparison after you
confirm item definition and size truly comparable.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Raw item-count velocity alone | Simple to compute and explain | Exposed to substitution gaming; e hide wetin kind value ship |
| Velocity paired wit distribution | Show both scale and value mix together | E need disciplined flow-item classification (topik 2.2) to get meaning |
| Size-weighted velocity | Resist substitution gaming from item-size splitting | E need consistent, agreed sizing method across di team |
| Cross-value-stream velocity comparison | Useful for portfolio-level investment decision | Easy to turn unfair without confirm truly comparable item definition |

Di main tension na **simplicity versus resistance to gaming**. Raw item count na di
easiest number to compute and explain, but e also dey di easiest to puff up by to
split hard work into plenty small piece. Solve am by to keep di primary metric
simple, raw velocity paired wit distribution, and keep size-weighting for value
stream where item size differ well well enough say di simple count don turn
actively misleading.

## Kweshon to discuss wit your team

1. **Wen we report flow velocity, flow distribution always dey beside am, or
   velocity sometimes stand alone?** Velocity number without distribution na
   incomplete picture by dis topik own central prinsipol. Check your real
   dashboard and report for dis gap.

2. **Our average item size don change alongside rising velocity, and we go know if
   e change?** Shrinking average size next to climbing count na di specific sign
   of substitution gaming on flow item. Pull di real data instead of to assume say
   di pattern no dey.

3. **We don ever compare our velocity wit anoda team own without confirm say our
   item definition and size really match?** Unfair comparison here fit pressure
   team toward gaming im own number just to look comparable, di same risk wey dis
   book don already name for deployment frequency.

4. **Our flow distribution don drift for one direction over di last few period, and
   person decide dat on purpose?** Slow drift easy to miss period by period. Plot
   several period together and look honestly for trend before you assume say di
   current split stable.

5. **If person wan puff up our flow velocity without do more real work, wetin be di
   easiest way dem fit do am, and our current report go catch am?** Waka through
   di specific mechanics of splitting hard item into easy ones, and discuss
   whether your dashboard go truly show dat pattern.

6. **Our velocity and distribution number ever reach business stakeholder together,
   or na only di velocity headline dey travel up?** Di pairing prinsipol only
   protect against misreading if di pipol wey dey make decision from di data see
   both half.

## How e be for different sector

**Startup.** Flow velocity usually easy to track informally for dis size, since di
whole team already get rough sense of throughput. Di useful discipline na to pair
am wit distribution even informally, so founder no go mistake rising ticket-closure
count for real feature progress when di count actually full wit early-stage bug
fixing.

**Small business.** Track velocity and distribution together from any light tool
you already dey use for flow-item classification (topik 2.2); no special
analytics platform need for dis size. Di habit to always view dem side by side
matter pass any tooling sophistication.

**Enterprise.** Cross-value-stream velocity comparison dey tempting for dis size for
portfolio-level prioritization, and na also where di fairness risk biggest, since
different product line legitimately get very different item size. Invest to confirm
comparable definition before you use velocity comparison to justify investment
decision between team.

**Gofament.** Flow velocity paired wit distribution give public-sector technology
leader far stronger evidence base to report delivery output to oversight body pass
raw throughput alone, because e fit show no be only how much ship but say di mix
reflect deliberate, defendable allocation across new functionality, defect fix,
and risk management.

## Eksampol dem

**Enterprise.** One software vendor platform team report flow velocity wey dey rise
steady for three consecutive quarter, trend wey leadership celebrate as delivery
dey accelerate. Closer look at flow distribution, wey dem request only after
customer escalation about recurring bug, show say di "feature" share of dat rising
velocity actually don drop from 70% to 45% over di same period, wit defect-fix
item dey fill di gap. Di team don dey ship more item, but shrinking proportion of
dem be new value; di rest na rework wey di velocity chart alone don hide
completely.

**Gofament.** One national statistics agency data platform team track flow velocity
as im primary delivery metric for annual report to im oversight board. Wen one board
member ask wetin proportion of dat velocity represent new public-facing capability,
di team discover say dem never break di number down by flow-item type and no fit
ansa direct. Di agency later adopt paired velocity-and-distribution reporting, wey
show say risk and compliance work, wey one new data-protection regulation drive,
don legitimately chop growing share of capacity, defendable allocation wey di board
accept quick once dem show am clear instead of to leave am hidden inside one
unexplained velocity drop.

## Business case: why, ROI, and TCO

Di return to pair velocity wit distribution na more honest, more defendable account
of delivery output pass either number give alone. Di software vendor eksampol above,
to discover say rising velocity actually reflect falling feature output, na exactly
di kind misreading wey dis pairing prevent, and to catch dat pattern early cheap far
pass to discover am only after customer-facing quality problem force di kweshon.

Di total cost of ownership small once flow-item classification (topik 2.2) dey in
place: distribution na straightforward aggregation of already-classified item, and
di discipline to show both metric together na reporting convention, no be technical
investment. Most of di cost of dis topik advice dem don already pay wen di
organization adopt honest flow-item classification for di first place.

## Bad habit and trap dem

- **To report flow velocity without distribution:** di gaming vector wey dey di
  heart of dis topik. Team under delivery pressure fit raise item count by to prefer
  small, easy feature work and avoid harder debt, risk, or defect item, or by to
  split big item into plenty small ones, and velocity chart wey dem show alone go
  read as acceleration instead of di real shift for wetin dem deliver. Di guardrail
  na di same pairing discipline topik 1.2 ask for throughout dis book: never show
  velocity without distribution, and from time to time check average item size
  beside di count to catch splitting specifically.
- **To compare velocity across value stream wit different item size:** e produce
  unfair, misleading comparison.
- **To treat one period distribution as stable:** e miss slow, meaningful drift wey
  only trend view dey show.
- **To let only di velocity headline reach business stakeholder:** e lose di whole
  protective value of di pairing prinsipol.
- **To ignore average item size while you dey celebrate rising velocity:** e miss di
  specific sign of substitution gaming.
- **To set velocity target wit no reference to distribution:** e invite exactly di
  gaming wey dis topik warn against by name.

## Maturity model

- **Level 1, Initiate:** Flow velocity, if dem dey track am, dem report am alone wit
  no distribution data, and nobody don check for substitution gaming.
- **Level 2, Develop:** Some team dey track distribution, but e no dey consistently
  paired wit velocity for report or reviewed as trend.
- **Level 3, Standardize:** Velocity and distribution always dey report together,
  viewed as trend, wit average item size monitored to catch substitution gaming.
- **Level 4, Manage:** Dem dey investigate distribution drift early before e turn
  quality or security problem, and cross-value-stream velocity comparison dem only
  make after dem confirm truly comparable item definition.
- **Level 5, Orchestrate:** Velocity and distribution direct inform portfolio-level
  investment decision, and di organization fit point to specific case where dem
  catch and correct distribution drift before e cause visible failure.

## Tin to yarn about

1. Our flow velocity report always include distribution, or we don ever show one without di oda?
2. Our average flow-item size don shift alongside change in velocity recently?
3. We go know if our flow distribution don drift steadily over di last few quarter?
4. Wetin e go take for person to puff up our velocity without deliver more real value, and we go notice?

## Main tin to carry go

- **Flow velocity** measure throughput; **flow distribution** measure wetin kind
  work dat throughput represent. Report dem together, always.
- Dis pairing na direct application of topik 1.2 **guardrail prinsipol**: never
  show speed number without di context of wetin e cost.
- Di topik central gaming vector na **to report velocity alone**, wey fit hide shift
  toward easy feature work or item-splitting wey puff up count without deliver
  matching value.
- **Distribution drift** dey show pass as trend across several period, no be for any
  one period snapshot.
- **Cross-value-stream velocity comparison** need truly comparable item definition to
  be fair; without dat one, dem mislead pass dem inform.

## Reference and more tin to read

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age
  of Digital Disruption with the Flow Framework*. IT Revolution Press,
  2018.
- Forsgren, Nicole, Jez Humble, and Gene Kim. *Accelerate: The Science of
  Lean Software and DevOps*. IT Revolution Press, 2018.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*.
  Actionable Agile Press, 2015.
