# 1.6 Statistics sense for engineering metrics

## Overview and why e matter

You no need statistics degree to run metric programme well, but you need to
avoid small number of specific, common mistake wey make metric wey dem govern
and instrument well turn metric wey dey actively mislead. Team fit do
everytin right, call clear decision, avoid Goodhart's law, lean towards
outcome, govern ownership, instrument reliably, and still draw wrong
conclusion because e read average where e need percentile, take noise as
trend, or fall for coincidence wey wear cloth of cause. Dis topik na di
minimum statistics judgement wey dis book take say every later topik reader
already get.

Di core problem be say engineering metric usually dey noisy, skewed, and
small-sample by di standard of formal statistics. One team weekly deploy count
no be smooth bell curve; na handful of data point wit occasional big outlier
(one big release, one incident-driven rollback spree). To apply simple
intuition wey dem build for big, well-behaved dataset to dis kind data dey
produce confident, wrong conclusion regularly. To learn to spot wen number too
noisy to trust, wen average dey lie to you, and wen two tins wey move together
talk notin about cause no be optional strictness, na wetin separate metric
programme wey dey teach organization somtin true from one wey dey teach am
somtin wey sound true but na lie.

For enterprise and gofament scale, statistics mistake dey pile up because
misleading conclusion, once leadership accept am, dem act on am across plenty
team before anybody think to reexamine di analysis under am. Statistically
naive comparison between two division, or between before and after big
reorganization, fit shape resource decision for years based on notin pass
noise or confound wey nobody control. Dis topik dey to make dat failure less
likely.

## Main prinsipol dem

- **Median or percentile usually tell you more pass average.** Engineering
  data dey routinely skewed by outlier wey average dey swallow and percentile
  no dey.
- **Small sample dey produce noisy number.** Percentage wey dem compute from
  handful of event dey swing anyhow for reason wey no concern real change.
- **Regression to di mean dey fool pipol everytime.** Reading wey unusually
  good or bad often dey followed by more normal one, whether you intervene or
  not.
- **Correlation no be causation, and confounding variable dey everywhere.** Two
  metric wey dey move together fit share hidden third cause instead of one to
  dey drive di oda.
- **[Control chart](https://en.wikipedia.org/wiki/Control_chart) beat single before-and-after comparison.** To see di normal
  range of variation na wetin make you fit tell real shift from noise.

## Wetin we advise

### Use median and percentile by default for skewed data

Engineering time-based metric, lead time, incident recovery time, response
latency, almost always dey right-skewed: most value dey cluster low, wit long
tail of occasional big outlier. Average wey dat tail pull fit paint picture wey
no typical case really look like. Report di **median** (di middle value, where
half of di observation dey above and half dey below) alongside di **90th** or
**95th percentile** (di value wey 90% or 95% of observation fall under), wey
together show both di typical case and di worst-case tail wey team really
experience. Di KPI topik of di sister `software-engineering-guide` book, and
every delivery metric topik for Part 2 of dis book, take dis habit for granted.

### Know wen sample too small to trust

Change failure rate wey dem compute from three deploy for slow week no be
meaningful signal; one failure move di percentage from 0% to 33% overnight for
reason wey fit no concern di real risk at all. Before you react to
percentage-based metric, check di count under am. As practical rule of thumb,
treat rate wey dem compute from fewer pass about twenty to thirty event as
noisy and e need longer observation window before you draw conclusion, and talk
am clear for di dashboard instead of to present volatile small-sample
percentage wit di same confidence as stable large-sample one.

### Watch for regression to di mean before you give intervention credit

If team worst-ever week for incident dem follow am wit leadership attention and
later improvement, e tempt to give di intervention credit. Often, some of dat
improvement for happen anyway, because unusually extreme reading usually dey
followed by more typical one purely as statistical artefact, somtin dem call
**regression to the mean**. Guard against dis by comparing wit longer
historical baseline instead of di single extreme data point wey trigger di
attention, and by to dey humble about how much of any improvement you see to
attribute to one specific action.

### Look for confounding variable before you claim say metric cause outcome

Wen two metric dey move together, deployment frequency dey rise beside customer
satisfaction, resist di reflex to claim say one cause di oda before you
consider **confounding variable**: hidden third factor wey dey drive both. New
feature launch fit independently boost both deploy frequency (more follow-up
fix) and satisfaction (di feature itself), wit no causal link between di two
metric at all. Before you present correlation as evidence of causation, ask
actively wetin else change at di same time wey fit explain both movement.

### Use control chart, no be single before-and-after snapshot

**Control chart** dey plot metric over time wit im normal range of variation
show clear, usually as band around central average. Dis let you distinguish real
shift, one data point or sustained run outside di normal range, from ordinary
noise wey single before-and-after comparison no fit tell apart. Before you
declare "di number improve after di change," plot enough historical data to see
how normal variation look, and check whether di post-change reading really fall
outside am.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Average | Simple, familiar, easy to compute | Outlier dey twist am for skewed engineering data |
| Median and percentile | Strong against outlier, show typical case and tail together | Small less familiar to non-technical audience |
| Single before-and-after comparison | Fast, intuitive, easy to present | Weak against regression to di mean and noise |
| Control chart and longer baseline | Reliably tell real shift from noise | Need more historical data and more explanation to non-technical audience |

Di main tension na **simplicity versus rigour**. Average and single
before-and-after comparison easy to compute and explain, na why dem dey rule
casual reporting, but dem be also di two technique wey most likely to produce
confident, wrong conclusion for di kind noisy, skewed data wey dis book metric
dey generate. Solve am by to use di more rigorous technique, median,
percentile, and control chart, by default for any decision wey get real
consequence, and keep di simpler ones for low-stake, exploratory look where
wrong read cost small.

## Kweshon to discuss wit your team

1. **Which of our dashboard tile dey report average where median or percentile
   go tell more correct story?** Time-based engineering metric almost always dey
   skewed, and average for skewed data fit look fine while di typical case, or
   di worst-case tail, dey tell completely different story. Audit your
   time-based tile specifically for dis replacement.

2. **How small be di sample under our percentage-based metric, and we dey treat
   metric from ten event wit di same confidence as one from one thousand?**
   Volatile small-sample rate wey dem present without im count invite
   over-reaction to noise. Check your change-failure-rate and similar percentage
   tile for dis gap.

3. **We don ever give intervention credit for improvement wey regression to di
   mean for produce anyway?** Dis na one of di easiest statistics mistake to
   make and one of di hardest to notice after di fact, because di intervention
   and di improvement really happen for dat order. Look back at one recent "we
   fix am" story and ask honestly whether di baseline comparison long enough to
   rule dis one out.

4. **Where we assume say one metric cause anoda without check for confounding
   variable?** Two tin wey dey move together common; say one cause di oda na
   stronger claim wey need more evidence. Pick one correlation wey your team
   currently believe and try call one plausible confound wey go explain am
   without any causal link at all.

5. **We get enough historical data to know how normal variation look for our
   most important metric, or we dey compare single point?** Without sense of
   normal range, any single reading look alarming or reassuring depending on
   mood instead of evidence. Discuss whether your most-watched metric don ever
   plot as control chart instead of single number.

6. **How we currently communicate uncertainty to non-technical stakeholder, and
   our dashboard dey imply more precision pass wetin di data really support?**
   Chart wit no sign of normal variation or sample size fit make leadership team
   over-react to noise or, just as often, dismiss real signal as noise. Discuss
   how your report fit communicate dis honestly without become unreadable.

## How e be for different sector

**Startup.** Small team dey generate small sample almost everywhere, and dat
mean di small-sample caution for dis topik matter all di time. Resist to draw
strong conclusion from one single bad week or one great one; wit only handful of
data point, di honest ansa to "dis na trend" often na "we never know."

**Small business.** Built-in dashboard from off-the-shelf tool often default to
average and single-period comparison because dem be simplest to compute and
show. Where di tool allow, switch to median for time-based metric, and doubt any
"up 40% dis month" headline wey dem compute from small count.

**Enterprise.** Statistics mistake for dis scale dey bake inside resource and
reorganization decision wey affect hondreds of pipol. Invest for analyst or
embedded data practitioner wey fit build proper control chart and check for
confound before dem present comparison between business unit or before-and-after
big change to leadership as settled fact.

**Gofament.** Statistically naive comparison wey feed public report or budget
justification fit get outsized real-world consequence and e invite exactly di
kind scrutiny wey expose sloppy analysis in public. Apply di more rigorous
technique, control chart, documented sample size, confound check, as standing
practice for anytin wey you publish externally, no be only as occasional best
effort.

## Eksampol dem

**Enterprise.** One software company leadership team celebrate 25% improvement
for change failure rate one month after dem roll out new code review policy,
and give di policy credit direct. Closer look find say di "before" month na
unusually bad one, wey one single team migration wey go wrong drive, and di
sample size for both month dey under thirty deploy company-wide. Control chart
wey use twelve months of history show say di new reading dey well inside normal
variation, no be real step change, and di policy real effect, although e real,
dey far smaller pass wetin di headline number suggest.

**Gofament.** One public transit agency report big year-over-year improvement
for on-time performance for newly digitized scheduling system, compare one
"before" quarter to one "after" quarter. Independent review find say di
"before" quarter don coincide wit unrelated construction closure wey don push
performance down across di whole network, and longer baseline show say on-time
performance don already dey recover before di new system launch. Di agency
revised report use full multi-year control chart and attribute more modest, but
more defendable, improvement to di new system specifically.

## Business case: why, ROI, and TCO

Di return for statistics literacy na misdirection wey you avoid: organization
wey attribute improvement correctly, or recognize noise as noise correctly,
spend im next investment where e go really help instead of to chase phantom
effect. Di retail eksampol above dey typical: company wey believe say im review
policy alone drive 25% improvement fit under-invest for oda real contributor,
or over-state di policy value in way wey mislead future decision.

Di total cost of statistics rigour mostly na change of habit instead of new
tooling: to choose median pass average, check sample size before you react, plot
longer baseline before you declare victory. Dis habit cost small to adopt and e
prevent di far bigger, harder-to-detect cost of decision wey dem make on
confident, wrong conclusion.

## Bad habit and trap dem

- **To report average on skewed time-based data:** e hide di typical case and
  di tail behind one single misleading number.
- **To react to percentage wit no visible sample size:** treat noise from
  handful of event as if e be stable, meaningful trend.
- **To give intervention credit without rule out regression to di mean:**
  common mistake wey easy to make and hard to notice.
- **To claim causation from correlation without consider confound:** e
  overstate wetin di data really support.
- **To compare single before-and-after snapshot instead of to plot longer
  baseline:** e no fit tell real shift from ordinary variation.
- **To imply more precision pass wetin di data support for leadership-facing
  report:** e invite over-reaction to noise or to dismiss real signal.

## Maturity model

- **Level 1, Initiate:** Dem dey report metric as raw average and single
  before-and-after snapshot wit no attention to sample size, skew, or baseline
  variation.
- **Level 2, Develop:** Some analyst dey apply median or percentile informally,
  but no consistent organization practice and dem rarely check confound.
- **Level 3, Standardize:** Median and percentile be di default for skewed
  time-based metric; sample size dey show beside percentage-based metric across
  di organization.
- **Level 4, Manage:** Control chart wit historical baseline be standard
  practice for any claim of real shift; dem consider confounding variable
  actively before dem make causal claim for report.
- **Level 5, Orchestrate:** Statistics rigour dey build inside di tooling
  itself, dashboard render percentile and control band by default, and di
  organization fit show say one particular past decision dem correct am because
  statistically naive read dem catch before e shape strategy.

## Tin to yarn about

1. Which of our current dashboard headline go look different if we replace average wit median?
2. We don ever change decision because percentage turn out to base on far smaller sample pass wetin we assume?
3. Wetin be recent "we improve dis metric" story wey we suppose reexamine for regression to di mean?
4. Where two of our metric fit correlate through hidden third cause instead of one to dey drive di oda?
5. Our most important chart dey show normal range of variation, or just one trend line?

## Main tin to carry go

- Prefer **median and percentile** pass average for skewed, time-based
  engineering metric.
- Treat **percentage from small sample** as noisy, and talk am clear instead of
  to react to am as stable trend.
- Watch for **regression to the mean** before you give intervention credit for
  improvement wey follow unusually bad reading.
- **Correlation no be causation**; look actively for confounding variable
  before you make causal claim.
- Use **control chart wit real historical baseline**, no be single
  before-and-after snapshot, to tell real shift from ordinary noise.

## Reference and more tin to read

- *The Signal and the Noise*, by Nate Silver (how to tell real signal from
  noise for imperfect data).
- *How to Measure Anything*, by Douglas W. Hubbard (statistics reasoning for
  organization measurement).
- *Understanding Variation: The Key to Managing Chaos*, by Donald J. Wheeler
  (control chart and di difference between common-cause and special-cause
  variation).
- *Thinking, Fast and Slow*, by Daniel Kahneman (mind bias including regression
  to di mean and di illusion of causal story).
- *The Visual Display of Quantitative Information*, by Edward R. Tufte (honest,
  high-integrity way to present quantitative data).
