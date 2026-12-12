# 2.2 Flow items: features, defects, risks, and debt

## Overview and why e matter

**Flow item** na di Flow Framework unit of work, and every flow item belong to
exactly one of four type: **feature**, new business value or capability wey dem
deliver to customer; **defect**, quality fix for bug wey user or testing find;
**risk**, security, compliance, privacy, and governance work wey protect di
business; and **debt**,
[technical debt](https://en.wikipedia.org/wiki/Technical_debt), architecture improvement, and infrastructure work wey make future
speed possible. Topik 2.1 introduce di framework wey dis four category belong to;
dis topik go deep on di taxonomy itself, because di category dem only deliver
value if team classify im work into dem honestly and consistently.

Di main property of flow item be say allocation across di four type na
**zero-sum game**: fixed amount of engineering capacity dey in any period, and
every hour wey you spend on feature na hour wey you no spend on debt, risk, or
defect work. Dis no be new fact about software delivery, every engineering leader
already know say capacity get limit, but most organization no get consistent,
honest way to see di real split. Sprint velocity dey count story point no matter
di type; backlog wey dem burn down look di same whether di work behind am na new
checkout flow or three month of security remediation wey nobody clap for. Flow
item dey specifically to make dat hidden split visible.

For big team, dis visibility change di nature of resourcing talk. Instead of
engineering leader to make argument wey no get number say "we need more time for
technical debt," flow-item classification dey produce real number, debt chop 30%
of last quarter capacity, wey you fit discuss, defend, and adjust on purpose wit
business stakeholder. Enterprise organization wey run plenty product line at
once and gofament agency wey dey balance new citizen-facing functionality against
legacy system risk both depend on dis kind defendable, quantified trade-off far
pass private, informal feeling say "we dey spend too much time on maintenance."

## Main prinsipol dem

- **Every flow item belong to exactly one type.** To force one single
  classification, instead of to allow mixed or unclear one, na wetin make di
  taxonomy usable for aggregate report.
- **Allocation na zero-sum, no be additive.** More capacity for feature necessary
  mean less capacity for defect, risk, and debt for di same period.
- **No universally healthy distribution dey.** Young product for growth phase
  suppose legitimately lean toward feature; mature system wey carry real technical
  risk suppose legitimately lean toward debt and risk work.
- **Debt and risk work dey chronically under-reported without dis discipline.** E
  tend to happen quietly, swallow into generic "engineering task," until flow-item
  classification force am come out.
- **Classification quality dey decide di taxonomy whole value.** Taxonomy wey dem
  apply inconsistently or game after di fact produce number wey dey actively
  mislead instead of inform.

## Wetin we advise

### Classify every item at intake, using written definition for each type

Gree on short, written definition for wetin count as feature, defect, risk, and
debt for your own context, and require say every new work dem classify am against
dat definition di moment e enter di value stream, no be after e don complete.
Definition wey you gree for advance dey resist di temptation to classify after di
fact based on how one work turn out, wey be exactly di gaming risk dis topik name
direct below.

### Report flow distribution as trend, no be single snapshot

One period distribution tell you less pass di trend across several period. Steady
drift towards one item type, feature dey climb while debt dey quietly shrink
quarter after quarter, na far stronger signal pass any one period number, and e
usually be di pattern wey worth to raise wit stakeholder before e turn crisis
instead of after.

### Set deliberate target distribution wit business stakeholder, no be only engineering

Decide, together wit product and business leadership, how healthy distribution
suppose look for your value stream current phase, and revisit dat target from time
to time instead of to let am drift by default. Young, growth-phase product and
mature, stability-phase system get legitimately different healthy target, and di
target itself suppose be negotiated business decision, no be somtin engineering
decide quietly alone.

### Cross-check flow-item classification against independent evidence

From time to time compare your flow distribution against metric wey no depend on
self-classification: escaped defect rate (topik 5.1), technical debt measurement
(topik 4.5), and vulnerability management metric (topik 6.4). If defect or
vulnerability dey rise while di "defect" and "risk" flow item share stay flat or
shrink, dat mismatch na di clearest signal wey dey say classification don drift
from reality.

### Watch for di feature factory pattern specifically

Wen flow distribution show say feature dey consistently swallow almost all
capacity, quarter after quarter, wit debt and risk work never rise pass token
share, dat pattern (sometimes dem call am "feature factory") usually mean say dem
dey starve debt and risk of capacity, no be say di system truly no need
maintenance. Dis pattern comfortable for short term and expensive later, e show
eventually as quality or security crisis wey arrive without warning for di
flow-distribution chart, because di underlying pile-up never visible.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| No formal classification (generic backlog) | No process overhead | Debt, risk, and defect work stay invisible; hard to defend resourcing decision |
| Four-type flow-item classification | Make capacity allocation visible and negotiable wit stakeholder | Need intake-time discipline and written, agreed definition per type |
| Finer-grained classification (plenty subtype) | More diagnostic detail | More classification effort; more number to explain to stakeholder |
| Retroactive classification | Easier to apply, no upfront process change | Very exposed to gaming; classification drift towards anytin look beta |

Di main tension na **classification discipline versus process overhead**. Four-type
taxonomy na coarse on purpose, coarse enough say to classify item take second, no
be debate, but dat coarseness only hold if di discipline to classify at intake,
against written definition, dem truly sustain am. Solve am by to keep di taxonomy
exactly dis simple, four type, no more, and put any extra rigour into di audit
step (cross-checking against independent evidence) instead of into more
complicated classification scheme wey dey wear away under real workload.

## Kweshon to discuss wit your team

1. **If we classify everytin wey our team ship last quarter, wetin di real split
   across feature, defect, risk, and debt go look like, and e go surprise our
   stakeholder?** Most team never do dis exercise honestly. Try am wit real data
   before you assume say you already know di ansa.

2. **We get written, agreed definition for wetin count as feature versus debt
   versus risk for our context, or classification depend on whoever dey label di
   ticket?** Informal, inconsistent definition dey produce number wey look precise
   but no really comparable period after period.

3. **Our flow distribution don ever drift steady toward one item type without
   anybody decide dat on purpose?** Slow drift easy to miss period by period but
   obvious once you plot am as trend. Pull several period of data, if you get am,
   and look honestly for dis pattern.

4. **How healthy flow distribution suppose look for our product current phase, and
   we really gree on dat target wit business stakeholder?** Most organization never
   make dis target clear, wey mean say no shared basis to notice wen di real
   distribution drift away from am.

5. **Our flow distribution dey match independent evidence, like escaped defect rate
   or open vulnerability count, or mismatch dey wey worth to investigate?**
   Mismatch here na di clearest sign wey dey say classification don drift from
   wetin di work really be.

6. **Person for our team fit quietly relabel debt or risk item as feature under
   delivery pressure, and we go currently notice if dem do am?** Dis na di topik
   central gaming risk talk direct. Discuss whether your current process go truly
   catch dis, no be only whether anybody go do am on purpose.

## How e be for different sector

**Startup.** Formal classification often feel like overhead when di whole team
already know wetin everybody dey work on. Di useful minimum for dis size na just to
call di four category name loud during planning, so debt and risk work no go dey
quietly pushed back every time feature deadline bring pressure, pattern wey dey
compound badly once codebase and team both grow.

**Small business.** One custom field or label for your existing tracking tool
reach to capture flow-item type without any special tooling investment. Di
discipline to classify consistently at intake matter far pass any tooling
sophistication.

**Enterprise.** Flow-item classification na where dis framework earn im value at
scale, because big organization wey run plenty value stream at once no get any oda
reliable, aggregate way to see how capacity really split across feature, defect,
risk, and debt. Invest for tool-integrated classification and periodic cross-check
against independent evidence; manual, ad hoc classification no go survive real
organization scale.

**Gofament.** Flow distribution give public-sector technology leader defendable,
quantified ansa wen dem ask why more new citizen-facing feature no dey ship, when
di honest ansa be say legacy system risk and debt burden dey chop real,
justifiable share of capacity. To make dat trade-off clear and negotiated, instead
of to swallow am quietly, tend to build more trust wit oversight body pass
unquantified appeal to "technical necessity."

## Eksampol dem

**Enterprise.** One large retail company e-commerce platform team believe, based
on sprint velocity, say e dey deliver steady feature output. First honest
flow-item classification exercise find say "feature" actually make only 40% of
completed work, wit debt, much of am tie to one old checkout system, dey chop
almost one third of capacity without anybody ever call am dat name for any
previous report. To present dis split to product leadership, alongside rising
escaped defect rate wey confirm di debt burden, secure dedicated modernization
budget wey di team don request for two years without success using only
qualitative argument.

**Gofament.** One state motor vehicle agency digital licensing team classify im
backlog for di first time after public outage draw scrutiny to di underlying
system stability. Di exercise show say "risk" work, mainly security patching wey
dem don repeatedly push back in favour of visible citizen-facing feature, don
shrink to under 5% of capacity over di previous year, pattern wey never visible
for di team standard report. Di agency leadership use di finding to mandate
minimum risk-work allocation going forward, backed by di flow-distribution data
instead of general policy statement alone.

## Business case: why, ROI, and TCO

Di return for flow-item classification na defendable, quantified basis for
resourcing decision wey before dem argue am qualitatively and often lose to
whatever work dey most visible to stakeholder. Di retail eksampol above, to secure
modernization budget wit real capacity data instead of general appeal, na di
pattern dis discipline reliably produce: specific number far harder to dismiss
pass general feeling say "we need more time for maintenance."

Di total cost of ownership low once dem gree on di taxonomy and im definition:
classification add second to intake, no be meaningful process burden, and di
tooling integration wey need track am usually na one custom field or label. Di
real, ongoing cost na di discipline to sustain honest classification under delivery
pressure, na why periodic cross-check against independent evidence matter like di
first adoption.

## Bad habit and trap dem

- **To classify work after di fact, once di outcome known:** di gaming vector wey
  dey di heart of dis topik. Under delivery pressure, team fit quietly label debt
  or risk work as feature after di fact, or round unclear item toward anyone type
  wey look beta for di distribution chart, without any single decision ever look
  dishonest by im own. Di guardrail na intake-time classification against written
  definition, combined wit periodic audit wey compare flow distribution against
  independent evidence like escaped defect rate (topik 5.1) and vulnerability
  metric (topik 6.4), di same audit-against-independent-evidence discipline topik
  1.2 ask for wit every metric for dis book.
- **To let feature consistently swallow almost all capacity (di feature factory
  pattern):** e starve debt and risk work quietly until e show as crisis.
- **To treat one period distribution as di whole picture:** e miss di slow,
  cumulative drift wey trend view show clearly.
- **To set target distribution without business stakeholder:** e lose di framework
  main value, shared, negotiated understanding of di trade-off.
- **To use inconsistent or undocumented definition per type:** e produce number
  wey look precise but no really comparable over time.
- **To over-engineer di taxonomy wit plenty subtype:** e add classification
  overhead wey wear away discipline without add matching insight.

## Maturity model

- **Level 1, Initiate:** Dem track work generically, wit no flow-item
  classification; debt and risk work invisible for report.
- **Level 2, Develop:** Some team classify flow item informally, but definition
  dey inconsistent and classification often happen after di fact.
- **Level 3, Standardize:** All team classify at intake against shared, written
  definition, and flow distribution dem track as trend.
- **Level 4, Manage:** Flow distribution dem cross-check from time to time against
  independent evidence, and target distribution dem set on purpose wit business
  stakeholder.
- **Level 5, Orchestrate:** Flow-item data dey direct inform resourcing and
  investment decision across di organization, and leadership fit point to specific
  decision wey dem make because classification make one hidden trade-off clear.

## Tin to yarn about

1. Wetin honest flow-item split of last quarter work go show, and e go surprise anybody?
2. We get written definition for each of di four flow item type, or classification depend on who dey label di work?
3. Our flow distribution don ever drift toward one item type without deliberate decision behind am?
4. Which independent evidence we fit cross-check our flow distribution against today?

## Main tin to carry go

- **Flow item** belong to exactly one of four type, feature, defect, risk, or
  debt, and capacity allocation across dem na **zero-sum**.
- **No universally healthy distribution** dey; di right mix depend on product phase
  and suppose be deliberate, negotiated target wit business stakeholder.
- Di topik central gaming vector na **retroactive classification**, to quietly
  relabel debt or risk work as feature after di fact; di guardrail na intake-time
  classification plus periodic audit against independent evidence.
- Watch specifically for di **feature factory pattern**, feature wey consistently
  swallow almost all capacity, wey starve debt and risk work until e show as
  crisis.
- Flow distribution valuable pass as **trend**, and im biggest payoff dey come from
  to share am direct wit business stakeholder.

## Reference and more tin to read

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age
  of Digital Disruption with the Flow Framework*. IT Revolution Press,
  2018.
- Kim, Gene, Kevin Behr, and George Spafford. *The Phoenix Project*. IT
  Revolution Press, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow:
  Second Generation Lean Product Development*. Celeritas Publishing, 2009.
