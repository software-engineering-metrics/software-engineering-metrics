# 2.1 The Flow Framework

## Overview and why e matter

Di **Flow Framework** na managerial and structural model wey Mik Kersten
create and publish for im 2018 book *Project to Product*. E dey to ansa one
kweshon wey pure pipeline metric no fit: no be only how fast and how safe code
dey move from commit to production, but wetin kind value dey move through di
pipeline at all, and whether dat mix reflect di business real strategy. Di
framework treat software delivery as **[value stream](https://en.wikipedia.org/wiki/Value_stream)**, di end-to-end line of activity
wey turn idea into value wey customer receive, borrowing direct from di value
stream mapping tradition of lean manufacturing.

Dis book use di Flow Framework as Part 2 organizing structure. Topik 2.2
introduce im four flow item, topik 2.3 and 2.4 introduce im five flow metric,
topik 2.8 trace dose metric back to dia origin for classical Lean value stream
mapping, and topik 2.10 cover DORA metric as narrower, pipeline-focused
reference framework wey dis part no dey lead wit again. Dat na choice on
purpose, no be to dismiss DORA research. DORA dey measure system throughput and
stability wit real statistics rigour, but e silent on di kweshon wey business
leader really care about pass: of everytin di engineering organization ship dis
quarter, how much na new customer value, and how much fixing defect, managing
risk, or paying down debt quietly chop. Di Flow Framework dey specifically to
make dat mix visible.

For big team, dis difference no be academic. Platform organization wey run
plenty value stream fit get excellent DORA number, fast, frequent, stable
deployment, while im real product output don quietly drift toward almost pure
maintenance work, pattern wey invisible to dashboard wey only measure pipeline
mechanics. Enterprise and gofament organization, wey gats justify engineering
investment to stakeholder wey think in business word, no be pipeline word, need
vocabulary wey connect delivery activity to strategic intention. Na dat one dis
framework dey give.

## Main prinsipol dem

- **Value stream na di unit of measurement, no be team or pipeline.** E span
  from customer or business need go di delivered outcome, crossing any team
  boundary wey di work really cross.
- **Flow item make di "wetin" visible, no be only di "how fast."** Topik 2.2
  four category, feature, defect, risk, and debt, turn hidden priority decision
  into clear one wey you fit measure.
- **Capacity sharing across flow item na zero-sum.** More capacity wey you spend
  on one item type na less capacity for di odas; di framework make dat
  trade-off visible instead of to leave am hidden.
- **Di five flow metric ansa business kweshon, no be only engineering one.** Dem
  design dem to present give non-technical stakeholder, no be to keep inside
  engineering team.
- **Value stream management suppose dey continuous, no be one-time mapping
  exercise.** Static value stream map dey go stale; di framework dem build to
  instrument from di tool wey team already dey use.

## Wetin we advise

### Map your value stream before you instrument anytin

Before you adopt any flow metric, waka di real path wey one work dey take from
when dem identify business need go when customer receive value, call every stage
and every handoff between team. Dis na di classic [value stream mapping](https://en.wikipedia.org/wiki/Value_stream_mapping)
exercise, wey dem adapt from lean manufacturing, and to skip am na di most common
reason Flow Framework adoption dey produce number wey nobody trust: metric wey
dem compute against process wey nobody examine, wey dem only understand
informally, rarely match wetin dey really happen.

### Connect flow metric to di tool wey your team already dey use

Dem build di Flow Framework for continuous, automated value stream management, no
be periodic manual mapping exercise. Join flow-item tracking direct into di tool
wey work already dey flow through, Jira, Azure DevOps, GitHub, instead of to
build parallel tracking system wey team gats update by hand. Flow item state
suppose update imself as di underlying ticket or pull request move, di same
instrumentation-over-self-report discipline wey topik 1.5 advise for every metric
for dis book.

### Present flow distribution to business stakeholder direct, no be only engineering leadership

Di single biggest chance wey pipol dey miss wit dis framework na to treat am as
internal engineering tool. Flow distribution, di proportion of work wey go to
feature versus defect, risk, and debt (topik 2.3), dem specifically design am to
be conversation you get wit product and business leadership, because e make
hidden priority decision, how much capacity go to new value versus to keep light
on, clear and negotiable instead of assumed.

### Treat di four flow item as real taxonomy, no be formality

Require say every unit of work get classification into exactly one of di four
flow item type at intake, no be after. Classification wey you apply after di
fact, or apply loose because "e be like feature," dey wear away di whole value of
di taxonomy, because di whole point na honest, consistent record of where
capacity really go.

### Revisit your value stream map wen di organization change, no be on fixed schedule

Value stream map dey go stale di moment team boundary, tooling, or di product
itself change in real way, no be on some arbitrary yearly schedule. Treat
reorganization, major tooling migration, or significant product pivot as trigger
to waka di value stream again, because flow metric wey dem compute against stale
map dey quietly measure di wrong tin.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Pipeline metric only (DORA, topik 2.10) | Simple, well-validated, cheap to instrument from existing CI/CD data | Silent on wetin kind value you dey deliver |
| Full Flow Framework adoption | Connect delivery to business strategy; make value mix visible and negotiable | Need honest value stream map and consistent flow-item classification discipline |
| Static, one-time value stream mapping | Cheap, quick to run as workshop exercise | E go stale quick; e produce snapshot, no be live metric |
| Continuous, tool-integrated value stream management | Live, always-current data; dey scale across plenty value stream | Need real tooling integration work up front |

Di main tension na **business legibility versus instrumentation effort**. Pipeline
metric cheap because di pipeline already dey produce di data; value stream metric
need honest map of di whole process and disciplined, intake-time classification
habit wey pipeline metric never demand. Solve am by to start wit one value
stream, no be di whole organization at once, map am properly, and only then
integrate flow-item tracking into existing tool, instead of to try big-bang
rollout across every team at di same time.

## Kweshon to discuss wit your team

1. **We fit draw correct value stream map for our most important product right
   now, abi we go dey guess several of di handoff?** Most organization never
   really waka dis path end to end. Try di exercise honestly and note every place
   where di group no agree about wetin really happen, because dat disagreement
   sef na diagnosis.

2. **If we classify everytin wey our team ship last quarter into feature, defect,
   risk, and debt, di result go surprise our product leadership?** Most team never
   make dis split clear, and di ansa often show maintenance burden or debt problem
   wey before dey invisible inside simple "story point wey dem deliver" count.

3. **We get real, tool-integrated way to track flow item, or dis one go need
   person to classify and reclassify work by hand?** Manual system dey decay quick
   under real workload; tool-integrated one no dey decay like dat. Assess honestly
   which one you really ready to sustain.

4. **When our value stream map last change, and we don update our metric to
   reflect am?** Reorganization and tooling migration dey quietly invalidate value
   stream map, and few organization remember to revisit am when dat happen.

5. **We ever present our flow metric direct to business or product stakeholder, or
   dem stay inside engineering?** Di framework biggest advantage over pipeline-only
   metric na exactly dis conversation, and to skip am na to lose most of di
   framework value.

6. **Wetin e go take for person to game our flow-item classification without doing
   anytin wey dishonest on paper?** Waka through how team under delivery pressure
   fit quietly relabel debt or risk work as feature to look more productive, and
   discuss whether you go currently notice am.

## How e be for different sector

**Startup.** Full value stream map usually too much for five-pesin team where
everybody already know di whole process by heart. Di useful habit for dis size na
just to call di four flow item type name loud for planning talk, so debt and risk
work no go quietly disappear from view di moment feature deadline dey loom.

**Small business.** Adopt flow-item classification inside any light tracking tool
wey you already dey use, one labelled column or custom field, instead of any
special value stream management product. Di discipline of consistent
classification matter far pass di sophistication of di tooling behind am.

**Enterprise.** Na here di framework dey earn im keep, because big organization
wey dey run plenty value stream across plenty product line no get any oda reliable
way to see, for one place, how engineering capacity dem really share across
feature, defect, risk, and debt. Invest for di tooling integration; di manual
alternative no go survive real scale.

**Gofament.** Flow distribution give public-sector engineering organization
defendable, business-legible ansa to "why more new functionality no dey ship," when
di honest ansa na growing share of capacity wey dey go security remediation or
legacy debt. To make dat trade-off visible and clear, instead of to dey swallow di
pressure quietly, often be di single most useful tin dis framework offer gofament
technology leader.

## Eksampol dem

**Enterprise.** One large insurance carrier claims platform organization believe
say e dey mainly ship new feature, based on im sprint velocity report. First value
stream mapping and flow-item classification exercise show say debt and risk work,
much of am undocumented technical debt from one ten-year-old core system, actually
dey chop close to half of total engineering capacity, fact wey no previous report
don surface because dem always fold dat work into generic "engineering task." To
present dis split to di executive committee secure dedicated debt-reduction budget
for di first time for di platform history, instead of debt work to continue to
compete quietly against every feature request.

**Gofament.** One national tax authority digital service division use value stream
mapping to diagnose why one flagship citizen-facing feature don "dey progress" for
over one year even though sprint dey complete steady. Di map show say di value
stream actually span five separate team wit three handoff wey di organization
chart no reflect, and flow-item classification show say di feature real
engineering time na small fraction of im total flow time, di rest na handoff delay
between team wey no single team own metric fit see. Di division restructure around
di value stream instead of di org chart for dat particular product line, and cut
flow time substantially inside two quarter.

## Business case: why, ROI, and TCO

Di return to adopt di Flow Framework na defendable, business-legible ansa to
kweshon wey pipeline metric no fit ansa: engineering capacity dem share am di way
leadership believe. Di insurance eksampol above, wey show nearly half of capacity
dey go to debt work wey before invisible, na common pattern once organization
really classify im work honestly, and dat visibility regularly unlock investment
wey vague "we need more time for technical debt" request never fit.

Di total cost of ownership concentrate for two place: di first value stream mapping
exercise, wey take real facilitation time to do honestly, and di tooling
integration wey need keep flow-item data current without manual upkeep. Both cost
na one-time or low-maintenance once dem do am well, wey make di framework
considerably cheaper to sustain pass to adopt.

## Bad habit and trap dem

- **To treat value stream mapping as one-time workshop wey nobody revisit:** di map
  go stale di moment di organization change, and metric wey dem compute against
  stale map measure di wrong tin.
- **To build parallel, manually maintained flow-item tracking system:** e decay
  quick under real workload; integrate into existing tool instead.
- **To classify flow item after di fact instead of at intake:** di gaming vector
  wey dey di heart of dis topik. Under delivery pressure, team fit quietly relabel
  debt or risk work as feature after di fact to look more productive give
  stakeholder wey only see di flow distribution chart, without anybody ever make
  clear, visible decision to do am. Di guardrail na to require classification at
  intake, before di outcome known, and to periodically audit sample of classified
  item against wetin di underlying change really do, di same audit discipline
  topik 1.2 ask for wit every metric for dis book.
- **To keep flow metric inside engineering only:** e lose di framework main
  advantage, shared vocabulary wit business stakeholder.
- **To map di org chart instead of di real value stream:** e hide cross-team
  handoff wey often be di biggest source of delay.
- **To adopt di framework across di organization before you validate am on one
  value stream:** risk say you go put big investment into metric wey nobody trust
  because nobody ever confirm say di underlying map correct.

## Maturity model

- **Level 1, Initiate:** No value stream map dey; work dem track as generic ticket
  wit no flow-item classification.
- **Level 2, Develop:** Dem don map one value stream and classify flow item
  informally, but tracking na manual and dem apply am anyhow.
- **Level 3, Standardize:** Flow-item classification dey integrated into existing
  tooling and dem apply am consistently at intake across major value stream.
- **Level 4, Manage:** Dem review flow distribution regularly wit business
  stakeholder, and value stream map dem actively keep current as di organization
  change.
- **Level 5, Orchestrate:** Di organization allocate engineering investment on
  purpose across value stream using flow data, and e fit point to specific
  strategic decision, debt-reduction budget, team restructuring, wey dem make
  because di framework make one hidden trade-off visible.

## Tin to yarn about

1. We fit draw correct value stream map for our flagship product today, without guess?
2. Which percentage of last quarter capacity honest flow-item classification go show say go debt and risk, versus feature?
3. Our flow metric dey currently reach business stakeholder, or dem stay inside engineering?
4. Wetin be di biggest cross-team handoff for our value stream wey our org chart no reflect?

## Main tin to carry go

- Di **Flow Framework**, from Mik Kersten *Project to Product*, measure wetin kind
  value dey move through delivery pipeline, no be only how fast di pipeline itself
  dey run.
- **Value stream**, no be team or pipeline, na di framework unit of measurement,
  and to map am honestly come before to instrument anytin.
- **Flow-item classification at intake, no be after di fact**, na di guardrail
  against dis topik central gaming vector: to quietly relabel debt or risk work as
  feature to look more productive.
- **Connect flow metric to existing tool**, Jira, Azure DevOps, GitHub, instead of
  parallel manual tracking system wey no go survive real workload.
- Present flow data **direct to business stakeholder**; dat conversation, no be
  internal engineering dashboard, na di framework main advantage over
  pipeline-only metric.

## Reference and more tin to read

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of
  Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Rother, Mike, and John Shook. *Learning to See: Value Stream Mapping to
  Create Value and Eliminate Muda*. Lean Enterprise Institute, 1999.
- Kim, Gene, Kevin Behr, and George Spafford. *The Phoenix Project*. IT
  Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois, and John Willis. *The DevOps
  Handbook*. IT Revolution Press, 2016.
