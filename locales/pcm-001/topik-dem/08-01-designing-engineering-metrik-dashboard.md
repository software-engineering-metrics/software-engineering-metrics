# 8.1 Designing an engineering metrics dashboard

## Overview and why e matter

Every metric wey dis book don cover eventually gats live somewhere wey real pipol really
look, and badly designed [dashboard](https://en.wikipedia.org/wiki/Dashboard_(business)) fit undo di careful work of every topik before: honest,
well-governed, guardrail-paired metric wey dem present dishonestly, cluttered, or to di
wrong audience produce exactly di confusion and mistrust wey dis book don work to prevent.
Dis topik na about di specific craft of dashboard design: to choose wetin to show who, to
visualize am honestly, and to arrange di whole artefact so pipol really use am to make
decision instead of to ignore am or, worse, misread am.

Di central discipline wey dis topik advise na audience-specific design. Dashboard wey dem
build for one engineering team daily standup need different metric, different detail, and
different visual density pass one wey dem build for quarterly executive review, and one
single, one-size-fit-all dashboard wey dey try serve both audience usually no serve either
well. Dis topik treat dashboard design as real design discipline, no be only reporting
after-thought, draw on topik 1.6 statistics honesty prinsipol throughout: every
visualization choice either help or block reader ability to draw di correct conclusion from
di data.

For big team, dashboard design na where dis book many individual metric-level guardrail
either survive enter practice or lost. Enterprise organization wey dey run dozens of team
dashboard need consistency without stiffness, shared standard wey still allow each
audience specific need to dey met; gofament organization, whose dashboard fit face public
scrutiny or serve as basis for oversight reporting, need di honest visualization standard
wey dis topik advise wey dem apply wit particular rigour, since misleading chart wey
outside reviewer discover spoil credibility far pass di specific metric wey involved.

## Main prinsipol dem

- **Design for specific audience and decision, no be for full coverage.** Dashboard wey dey
  try serve everybody usually no serve anybody well.
- **Every visualization choice either help or actively mislead.** Apply topik 1.6 statistics
  honesty rigorously: real trend, honest axis, visible uncertainty.
- **Few, well-chosen metric beat full coverage.** Dis book running prinsipol, from topik
  1.1 onward, apply direct to dashboard design.
- **Dashboard need owner and review schedule**, exactly like any oda governed metric (topik
  1.4), or e go decay enter unmaintained, untrusted artefact.
- **Guardrail pair belong for di same view.** Never separate incentivized metric from im
  guardrail onto different dashboard or different section.

## Wetin we advise

### Design different dashboard for different audience and decision

Build separate, purpose-specific view instead of one dashboard wey dey serve every
audience: team-level operations dashboard (daily or weekly schedule, detailed delivery and
quality metric for di team own use), leadership dashboard (monthly or quarterly schedule,
outcome-weighted per topik 7.4, fewer metric, more context), and, where e apply,
external-facing dashboard (for customer, oversight body, or di public, carefully governed
per topik 1.4 consequence-scaled rigour). Each one serve different decision and suppose dey
designed for dat decision specifically, no be as filtered view of one single master
dashboard.

### Apply honest visualization standard consistently

Follow topik 1.6 statistics honesty prinsipol as hard design requirement, no be optional
polish: start value axis at zero unless stated, visible exception dey documented, show
trend over time instead of single snapshot, use median and percentile instead of average
for skewed data, and annotate context (deploy, incident, organization change) so reader fit
separate real shift from noise. Avoid di specific chart manipulation wey topik 1.6 name
direct: dual axis wey suggest false correlation, cherry-picked date range, and 3-D effect
wey twist proportion.

### Never separate metric from im paired guardrail across different view

Follow topik 1.2 guardrail-pairing prinsipol as hard dashboard design rule: deployment
frequency and change failure rate (topik 2.10) belong for di same view, always visible
together, never split across "speed" dashboard and separate "quality" dashboard wey
different audience fit view alone. Dis no be small layout preference; to separate metric
from im guardrail on different dashboard recreate exactly di incentive-exposure risk wey
topik 1.2 warn against, even if both number technically dey tracked somewhere.

### Assign named owner and review schedule to every dashboard

Apply topik 1.4 governance discipline direct to di dashboard artefact imself, no be only to
di individual metric wey e show: name owner wey responsible for di dashboard continued
accuracy and relevance, and set review schedule wey metric dem go add, retire, or
reconsider. Dashboard wit no owner decay exactly di way unowned metric dey do (topik 1.4),
pile up stale tile wey nobody get authority or responsibility to commot.

### Build in clear, visible statement of wetin di dashboard no be for

Follow topik 1.1 diagnostic-versus-evaluative difference, talk direct and visibly on any
dashboard whose metric fit plausibly dey misused for individual evaluation, exactly wetin
di dashboard no be for: "dis metric describe team and system health; dem no dey use am for
individual performance review." Dis clear statement, apply especially to any dashboard wey
contain activity data (topik 3.4) or on-call load data (topik 6.3), na small design choice
wit big effect to prevent exactly di evaluative drift wey dis book warn against throughout.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Single, full dashboard for all audience | Simple to build and maintain one artefact | No serve any specific audience well; too much for some, not enough for oda ones |
| Audience-specific dashboard | Each one serve im real decision well | More artefact to build, maintain, and keep consistent |
| Full metric coverage on every view | Notin dey miss | Dashboard tiredness; bury di metric wey really matter for dat audience decision |
| Small, decision-driven metric selection per dashboard | Focused, actionable, easier to trust | Need deliberate curation discipline and risk to commot somtin relevant |

Di main tension na **comprehensiveness versus focus**, topik 1.1 foundashon tension apply
specifically to dashboard design. Full dashboard feel safer, notin dey left out, but e
usually serve im real audience worse pass focused one wey dem build specifically around di
decision wey dat audience need make. Solve am by to build plenty, purpose-specific dashboard
instead of one full one, accept di small extra maintenance cost of several focused artefact
in exchange for each one to really dey useful to im intended audience.

## Kweshon to discuss wit your team

1. **Our current dashboard dey try serve plenty audience at once, and if so, who e really
   serve well?** Waka through your existing dashboard and identify im real main audience
   versus im intended audience; mismatch here common and worth to name direct.

2. **Any of our dashboard separate incentivized metric from im paired guardrail onto
   different view?** Audit your current dashboard specifically for dis pattern, check each
   of Part 2 DORA metric and dia pairing as starting point.

3. **Our dashboard visualization go pass topik 1.6 honest visualization standard:
   zero-based axis, trend over snapshot, median over average for skewed data?** Review your
   real current chart against dis checklist direct.

4. **Every dashboard wey we maintain get named owner and review schedule, or some just dey
   exist without anybody responsible to keep dem accurate and relevant?** If any dashboard
   lack named owner, dat gap worth to close immediately, since unowned dashboard decay
   exactly di way unowned metric dey do.

5. **Any dashboard whose metric fit plausibly dey misused for individual evaluation talk
   clear wetin e no be for?** Check any dashboard wey contain activity or on-call load data
   specifically for dis clear statement.

6. **If we redesign our dashboard from scratch today, audience by audience, start from di
   decision wey each audience need make, how different di result go look from wetin
   currently dey?** Dis thought experiment often show how much dashboard structure don pile
   up by habit instead of deliberate design.

## How e be for different sector

**Startup.** One single, simple dashboard usually proper for dis size, since di whole team
and leadership often be di same small group of pipol wey dey make mostly di same decision.
Focus on di honest visualization standard and di clear not-for-evaluation statement even for
small size, since dis habit far easier to set early pass to add later.

**Small business.** Most ready-made tool give reasonable default dashboard; di main
discipline na to trim dem down to di few metric wey really inform real decision for your
specific business, instead of to show every metric wey di tool happen to calculate by
default.

**Enterprise.** Consistency without stiffness na di central challenge here: dozens of team
dashboard need enough shared standard (honest visualization rule, guardrail pairing,
ownership discipline) to be trustworthy and comparable, while still allow each team
specific operations need to shape im own view. Invest for shared dashboard design standard,
wey dem enforce through governance (topik 1.4), instead of either stiff, one-size-fit-all
template or completely unstructured, inconsistent local dashboard.

**Gofament.** Dashboard wey dey face outside or oversight scrutiny need particular rigour
for honest visualization and clear governance documentation, since misleading chart wey
outside reviewer discover spoil institutional credibility well pass di specific metric wey
involved. Apply di highest standard of dis topik advice to any externally facing dashboard
specifically.

## Eksampol dem

**Enterprise.** One logistics technology company don, for years, maintain one single
"engineering health" dashboard wey both individual engineering team and di executive
leadership team dey view, wit over forty tile wey cover everytin from individual commit
count to quarterly business outcome. Neither audience find am truly useful: engineer ignore
di business-outcome tile as no relevant to dia daily work, and executive dey overwhelmed by
detailed delivery metric wit no context to interpret. To split am into focused, six-tile
team operations dashboard and separate, eight-tile leadership dashboard, both follow dis
topik guardrail-pairing and honest visualization standard, produce measurably higher
engagement and, most important, executive report for di first time say dem fit explain
wetin di number mean wen dia own leadership ask dem.

**Gofament.** One state gofament public-facing digital services dashboard don dey criticised
publicly for chart wey show "average" processing time using cut y-axis wey visually puff up
small improvement, violation of topik 1.6 honest visualization standard wey one outside
technology journalist don catch and report. Di agency redesigned dashboard, wey dem build
clearly against dis topik standard, zero-based axis, median instead of average for di
right-skewed processing-time data, and clearly annotated context for any notable change,
follow-up article specifically praise am as model of transparent public-sector data
presentation, direct repair di credibility wey di earlier, misleading chart don spoil.

## Business case: why, ROI, and TCO

Di return for deliberate, audience-specific, honestly designed dashboard na real usage and
real trust: di logistics company eksampol above show di direct cost of badly designed single
dashboard, low engagement from both intended audience, and di direct benefit of di redesign,
measurably higher engagement once each audience get view wey dem really build for im own
decision.

Di total cost of ownership na di design and maintenance effort for plenty, purpose-specific
dashboard instead of one full artefact, plus di ongoing governance discipline (named
ownership, review schedule) wey dis topik advise. Dat cost small compare to di risk of
dashboard wey nobody use, or worse, one wey actively mislead im audience and spoil
credibility, as di gofament eksampol above show solid.

## Bad habit and trap dem

- **Single dashboard wey dey try serve every audience:** usually no serve anybody well.
- **To separate incentivized metric from im guardrail across different view:** recreate di
  incentive-exposure risk wey topik 1.2 warn against.
- **Dishonest visualization choice:** cut axis, cherry-picked date range, and dual axis all
  mislead reader, sometimes wit real reputation consequence.
- **No named owner or review schedule for di dashboard imself:** di artefact decay exactly di
  way unowned metric dey do.
- **No clear statement of wetin dashboard no be for:** invite di evaluative drift wey dis book
  warn against throughout.
- **Full tile coverage over focused, decision-driven curation:** produce dashboard tiredness
  and bury wetin really matter.

## Maturity model

- **Level 1, Initiate:** One single, uncurated dashboard, if any, serve all audience poorly,
  wit no honest visualization standard or guardrail pairing.
- **Level 2, Develop:** Some audience-specific view dey, but visualization standard no
  consistent and ownership no clear.
- **Level 3, Standardize:** Audience-specific dashboard wit consistent, honest visualization
  standard and guardrail pairing dey set across di organization, each wit named owner.
- **Level 4, Manage:** Dashboard dem review on regular schedule, wit clear not-for-evaluation
  statement where e apply, and stale tile dem actively commot.
- **Level 5, Orchestrate:** Di organization dashboard design practice na trusted,
  well-governed capability, and di organization fit point to specific case where honest,
  well-designed dashboard repair or build stakeholder trust.

## Tin to yarn about

1. Who be di real main audience of our current dashboard, versus im intended audience?
2. Any of our dashboard separate metric from im guardrail?
3. Our current chart go pass honest visualization audit?
4. Every dashboard wey we maintain get clearly named, accountable owner?
5. How from-scratch, audience-first redesign of our dashboard go look?

## Main tin to carry go

- Design **audience-specific dashboard** for specific decision, no be one full artefact wey
  dey try serve everybody.
- Apply **honest visualization standard** (topik 1.6) as hard requirement: zero-based axis,
  trend over snapshot, median over average for skewed data.
- **Never separate incentivized metric from im guardrail** across different view; keep
  guardrail pair for di same dashboard.
- Assign **named owner and review schedule** to every dashboard, exactly as topik 1.4 require
  for any governed metric.
- Talk clear **wetin dashboard no be for**, especially where activity or operations-load data
  fit dey misused for individual evaluation.

## Reference and more tin to read

- *The Visual Display of Quantitative Information*, by Edward R. Tufte (di foundashon text on
  honest, high-integrity data visualization).
- *Storytelling with Data*, by Cole Nussbaumer Knaflic (practical dashboard and chart design
  for business audience).
- *Information Dashboard Design*, by Stephen Few (dashboard-specific design prinsipol for
  effective, honest communication).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren, Jez Humble, and
  Gene Kim (di metric-pairing discipline wey dis topik apply direct to dashboard layout).
