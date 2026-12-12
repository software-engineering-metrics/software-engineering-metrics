# 7.2 Measuring AI-assisted software development

## Overview and why e matter

Topik 7.1 establish why several existing metric no longer reliably measure wetin dem
use to under AI-assisted development. Dis topik na about wetin to measure instead: how
to sabi, wit real evidence instead of impression or vendor marketing, whether AI coding
assistance really dey help your organization, and by how much. Dis na truly important
kweshon wit real budget consequence, AI tooling licence represent real, ongoing cost,
topik 5.4 unit economics discipline apply direct, and organization wey no fit ansa am
wit evidence dey either overpay for tool wey no dey help or under-invest for one wey
truly dey help.

Dis topik approach draw direct from topik 1.3 outcomes-over-output prinsipol, now apply
specifically to AI tooling evaluation. Di naive, most common approach measure
AI-assisted development by output volume, lines of code wey e generate, suggestion wey
dem accept, time saved per task as developer report demsef, exactly di metric wey topik
7.1 warn say most exposed to dis shift. Di more rigorous approach wey dis topik advise
measure outcome: AI assistance really reduce cycle time without spoil quality, e reduce
time spent on truly low-value, repetitive work, free capacity for higher-value work, and
e measurably affect di business and product outcome from Part 5.

For big team, to get dis measurement right decide whether AI tooling investment decision
dem make on evidence or on vendor claim and organization momentum. Enterprise
organization wey dey negotiate large-scale AI tooling contract need real evidence of
value to justify di spending and to compare competing tool fair; gofament organization,
often under particular scrutiny for technology spending, need rigorous, defendable
evaluation method before dem commit public fund to AI tooling adoption for scale.

## Main prinsipol dem

- **Measure AI assistance by outcome, no be by output volume or usage statistics wey
  vendor report.** Topik 1.3 discipline apply wit full force here.
- **Use real [comparison group](https://en.wikipedia.org/wiki/Treatment_and_control_groups) wherever possible**, no be only
  before-and-after comparison wey industry-wide baseline wey dey rise fit confuse.
- **Time saving wey pipol report demsef na weak signal by imself.** Pair am wit
  objective cycle-time and quality data.
- **Measure di full cost, including review and correction time**, no be only
  generation speed.
- **Different task and different engineer fit see very different AI assistance value.**
  Avoid one single, blended organization-wide number wey hide dis difference.

## Wetin we advise

### Build real comparison, no be only before-and-after snapshot

Where possible, compare outcome between group wey dey use AI assistance and similar
group wey no dey use am, over di same period, instead of to compare only your own
organization before-and-after number, wey no fit separate AI assistance effect from any
oda change wey happen at di same time (topik 1.6 confounding-variable caution apply
direct). Where real comparison group no practical, at minimum compare against longer
historical baseline (control chart, per topik 1.6) instead of one single
before-and-after snapshot wey weak to regression to di mean or unrelated change wey
happen at di same time.

### Measure cycle time and quality together, never AI assistance speed claim alone

Apply topik 2.6 and topik 2.10 discipline direct: track whether AI-assisted work dey
move faster through di cycle-time stage, and at di same time whether change failure rate
or escaped defect rate (topik 5.1) for dat work dey move for wrong direction. Real
productivity gain show faster cycle time wit stable or better quality; false gain show
faster cycle time wit quality wey dey spoil, exactly di trade wey topik 7.1 warn
against, discovered here through di same paired-metric discipline wey dis book apply
throughout.

### Put review and correction time inside di full cost accounting

AI-generated code wey faster to produce but slower to review, or wey need more
correction and rework after first generation, fit show no net cycle-time improvement once
you measure di full pipeline, even if di first code-generation step feel dramatically
faster to di individual engineer. Measure di full cycle-time chain (topik 2.6), no be
only di coding stage, to capture dis honestly instead of to give AI assistance credit
based on felt, but incomplete, sense of speed.

### Treat time saving wey pipol report demsef as starting hypothesis, no be conclusion

Developer own report say "dis one save me one hour" useful as first signal and as
qualitative context (topik 5.3 combined number-qualitative approach apply here too), but
e dey subject to di same recall and desirability bias wey topik 1.5 warn about for any
self-reported data, and e no say anytin about downstream review or correction cost. Use
self-report to generate hypothesis about where AI assistance dey help pass, then confirm
dose hypothesis against objective cycle-time and quality data before you draw firm
conclusion.

### Split measurement by task type and avoid one single blended number

AI coding assistance likely give very different value for boilerplate, well-understood
task pass for truly new, complex problem-solving. Measure and report by task category
instead of one single, blended organization-wide average, wey fit hide di fact say
assistance dey give strong value for one category while e dey give small or even negative
value for anoda, information wey blended number go cover completely.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Self-reported time saving alone | Quick, easy to collect | Weak signal; subject to bias; ignore downstream review cost |
| Before-and-after comparison only | Simple to set up | Confused by any oda change or industry-wide trend wey happen at di same time |
| Real comparison group | Strongest, most defendable evidence | Harder to arrange; fit no possible for full-adoption rollout |
| Outcome measurement wey split by task | Show where value really concentrate | Need more granular tracking and categorization effort |

Di main tension na **measurement rigour versus practical possibility**. Real, controlled
comparison group na di strongest evidence but often no practical once tool don roll out
across di organization wit no held-back control group; self-reported impression quick and
easy but weak by demsef. Solve am by to use di strongest comparison design wey your real
rollout allow, real control group during early pilot phase if e possible, historical
baseline control chart if no, and treat self-report as tool to generate hypothesis
instead of di final word, no matter which comparison design you end up to use.

## Kweshon to discuss wit your team

1. **We get, or we fit still build, real comparison group to evaluate our AI tooling
   adoption, or we dey rely entirely on before-and-after comparison?** If real comparison
   group never dey established, discuss whether historical baseline control chart fit
   still give reasonably rigorous alternative.

2. **We don measure cycle time and quality together for AI-assisted work, or we only get
   speed claim without matching quality check?** Pull whatever data dey and check for dis
   specific pairing; if e no dey, dat gap na dis topik single highest-priority fix.

3. **Our cycle-time measurement for AI-assisted work include review and correction time,
   or only di first generation step?** Speed claim based only on generation time, wey
   ignore downstream review cost, risk di incomplete-accounting trap wey dis topik warn
   against direct.

4. **Which self-reported time-saving claim we don collect, and we don confirm any of dem
   against objective data?** Pick specific claim wey pipol dey repeat well and check
   whether di objective data really support am.

5. **Our current measurement blend all task type inside one number, or we sabi which
   specific category of work see di strongest AI assistance value?** If e blended, discuss
   wetin task-split breakdown fit show wey di current number hide.

6. **If we gats defend our AI tooling investment to doubting money stakeholder today,
   using evidence instead of impression, wetin we go really fit show dem?** Dis solid test
   show di gap between wetin your organization currently believe about AI assistance value
   and wetin e fit really show wit evidence.

## How e be for different sector

**Startup.** Formal comparison-group study usually no practical for small size, but even
simple, honest before-and-after look at cycle time and defect rate, instead of to rely
purely on how much faster di work feel, give meaningfully more reliable signal pass
impression alone.

**Small business.** Focus measurement effort for your highest-value, most repetitive task
category first, where AI assistance value most likely to clear and measurable, instead of
to try comprehensive evaluation across every kind of work wey your small team dey do.

**Enterprise.** Real, controlled comparison during early pilot phase, before full
organization-wide rollout, often possible here and worth di deliberate effort to arrange,
since e produce far more defendable evidence for di large-scale tooling investment
decision wey typically follow successful pilot.

**Gofament.** Public technology spending decision, including AI tooling procurement, often
face particular scrutiny and fit need formal cost-benefit justification (topik 5.5). Build
di measurement discipline wey dis topik advise into any pilot phase from di start, since
rigorous, documented evaluation method strengthen di eventual funding or procurement case
well well.

## Eksampol dem

**Enterprise.** One software company roll out AI coding assistant to half of im
engineering team as deliberate pilot, and hold di oda half as comparison group for one
quarter before full rollout. Di pilot group show real, statistically meaningful
cycle-time improvement for well-defined, boilerplate-heavy task, but show no measurable
improvement, and slightly higher review-iteration count (topik 2.9), for complex, new
architecture work. Dis task-split finding, wey only visible because of di real comparison
design and di task-category breakdown, lead di company to specifically target AI
assistance rollout message and training toward di task category where e clearly help,
instead of to present am as uniform productivity boost across all work.

**Gofament.** One federal agency wey dey pilot AI coding assistance for some of im
modernization programme team first rely on self-reported time-saving survey, wey show
enthusiastic, uniformly positive response. Follow-up objective analysis, wey compare
cycle time and escaped defect rate between di pilot team and similar non-pilot group wey
dey work on similar system component, find say di objective cycle-time improvement real
but clearly smaller pass wetin di self-reported estimate suggest, and identify small but
real increase for review time wey don dey cancel part of di generation-speed gain,
finding wey di self-report data alone miss completely. Dis more correct, evidence-based
picture direct inform more modest and more defendable business case for di tool
continued, bigger procurement.

## Business case: why, ROI, and TCO

Di return to measure AI-assisted development rigorously na confident, evidence-based
investment decision: organization wey sabi exactly where AI assistance really help fit
invest to expand am dia and avoid to overpay for licence for task category where e give
small value, exactly di task-split insight wey di software company eksampol above show.
Dis direct connect to topik 5.4 unit economics and topik 5.5 ROI discipline, since AI
tooling cost, often licensed per seat, need di same rigorous cost-benefit treatment wey
dis book apply to any oda big engineering investment.

Di total cost of ownership na di analytical effort to build real comparison, measure
full cycle time including review and correction, and split by task type, wey be more
work pass to accept vendor-reported usage statistics or self-reported impression as e
be. Dat effort dey justified direct by di size of AI tooling licensing cost across big
organization and di risk of poorly evidenced, expensive, organization-wide commitment
wey dem base on impression instead of data.

## Bad habit and trap dem

- **To measure AI assistance by output volume or vendor usage statistics alone:** repeat
  topik 7.1 central warning direct.
- **To rely entirely on self-reported time saving:** weak signal wey weak to bias, and
  blind to downstream review and correction cost.
- **To measure only di generation-speed step, ignore full cycle time:** produce
  incomplete, possibly misleading accounting of real productivity effect.
- **To report one single, blended organization-wide number:** hide real difference in
  value across different task category.
- **No comparison group or historical baseline:** no fit separate AI assistance real
  effect from any oda change wey happen at di same time.
- **To treat enthusiastic self-reported survey result as enough evidence for large-scale
  investment decision:** risk di exact gap wey di federal agency eksampol above discover
  only after e build more rigorous comparison.

## Maturity model

- **Level 1, Initiate:** AI-assisted development value dem assess, if at all, through
  self-reported impression and vendor usage statistics alone.
- **Level 2, Develop:** Some cycle-time or quality data dey, but no real comparison group
  or historical baseline and no task-split analysis.
- **Level 3, Standardize:** Real comparison design (control group or historical baseline)
  wit paired cycle-time and quality measurement dem apply consistently, split by task type.
- **Level 4, Manage:** Full cycle-time accounting, including review and correction time,
  dem track; self-reported claim dem systematically confirm against objective data.
- **Level 5, Orchestrate:** Di organization get mature, evidence-based understanding of
  exactly where AI assistance really help, wey inform targeted rollout, training
  investment, and procurement decision wit shown, defendable ROI.

## Tin to yarn about

1. Which real comparison, if any, we get for our current AI tooling adoption?
2. We don measure cycle time and quality together, or only speed claim?
3. Which self-reported AI assistance claim we suppose confirm against objective data?
4. Which specific task category show di strongest evidence of real AI assistance value for us?
5. We fit currently defend our AI tooling investment to doubting money stakeholder wit evidence?

## Main tin to carry go

- Measure AI-assisted development by **outcome**, no be output volume or vendor-reported
  usage statistics.
- Use **real comparison group or historical baseline**, no be only before-and-after
  snapshot wey weak to confounder.
- Measure **cycle time and quality together**, including di full pipeline, review and
  correction time, no be only generation speed.
- Treat **self-reported time saving as hypothesis**, no be conclusion, and confirm am
  against objective data.
- **Split by task type**; one single blended number hide where value really concentrate
  and where e no.

## Reference and more tin to read

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren, Jez Humble,
  and Gene Kim (di outcome-measurement discipline wey dis topik apply to AI tooling
  evaluation).
- GitHub's research on AI pair programming and developer productivity (industry-scale
  empirical research on AI-assisted development outcome).
- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian
  Houck, and Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021) (di
  multi-dimensional measurement discipline wey dis topik apply to specific new tooling
  category).
- *How to Measure Anything*, by Douglas W. Hubbard (to build defendable comparison and
  quantify value under real uncertainty).
