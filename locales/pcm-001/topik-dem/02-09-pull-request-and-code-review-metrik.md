# 2.9 Pull request and code review metrics

## Overview and why e matter

[Code review](https://en.wikipedia.org/wiki/Code_review) usually be di single biggest source of wait time inside di cycle-time
breakdown from topik 2.6, and e also be di stage wey dey most direct under team
own control to improve, different from shared platform bottleneck or external
dependency. Dis topik cover di specific metric wey dey live inside di review
stage: time to first review, pull request size, review iteration count, and
reviewer load distribution, and how to use dem to improve review speed without
sacrifice di real quality benefit wey review suppose give.

Di risk wey dis topik dey watch pass na one wey dis book never cover direct yet:
to optimize review speed fit quietly wear away review quality if you pursue am
careless. Team wey halve im time-to-first-review by to approve everytin wit rubber
stamp don improve metric while e destroy di real value of di practice. Every
advice for dis topik dem write wit dat trade-off for mind, because pull request
metric dey among di easiest for dis book to game for way wey look good for
dashboard while e make di codebase under am measurably worse.

For big team, review metric show load-balancing problem wey otherwise invisible:
small number of senior engineer wey dey absorb bigger share of review load,
specific team or codebase area where review dey always stall, or pattern of
oversized pull request wey make thorough review practically impossible no matter
how diligent reviewer be. Dis pattern dey compound for big size far pass for small
team, where everybody fit see di imbalance direct without need metric to surface
am.

## Main prinsipol dem

- **Time to first review usually be di biggest lever, no be review thoroughness
  itself.** Most delay come from pull request wey dey wait make person look am, no
  be from review talk wey dey take long once e start.
- **Smaller pull request dey get reviewed faster and more thorough, no be only
  faster.** Size na leverage point for both speed and quality at di same time.
- **Review speed and review quality no dey automatically against each oda, but you
  fit trade dem carelessly.** Guard against dat trade clear.
- **Reviewer load imbalance common and usually invisible without metric.** Small
  number of pipol often absorb bigger share.
- **Dis metric dey exposed to di rubber-stamp gaming risk.** Quick approval wit no
  real scrutiny spoil di whole purpose of review.

## Wetin we advise

### Track time to first review as di primary speed metric

Measure di interval from wen dem open pull request to reviewer first real comment
or approval, instrumented automatically from your version control platform. Dis
usually be di biggest source of wait time inside di review stage (topik 2.5, topik
2.6), and to improve am, through clearer review-assignment norm, notification
practice, or dedicated review time block, typically produce di biggest single
improvement to overall cycle time wey team fit get.

### Track pull request size and actively encourage smaller change

Measure line wey change or file wey touch per pull request, and treat persistently
big median size as signal worth to address direct. Smaller pull request dey get
reviewed faster, reviewed more thorough (reviewer fit truly hold di whole change
for im head), and easier to revert if somtin go wrong, wey connect direct back to
di batch-size prinsipol behind deployment frequency for topik 2.10. Encourage to
split big change into sequence of smaller, independently reviewable pull request
wherever di work allow am.

### Monitor reviewer load distribution clear

Track di number of review wey each pesin complete over rolling window, and watch
specifically for small number of pipol wey dey absorb bigger share. Dis pattern
common, often fall on di most senior or most trusted engineer, and e create both
bottleneck (dia availability cap di whole team review throughput) and burnout risk
(topik 3.2 cover well-being metric deeper). Rotate review responsibility on purpose
instead of to let am concentrate by default around whoever dey respond fastest.

### Guard against di rubber-stamp gaming risk clear

Pair time-to-first-review wit quality signal: di rate of defect or incident wey
trace back to change wey dem approve wit zero review comment, or di rate of
post-merge fix wey recently reviewed code need. Team wey improve review speed by to
approve without real scrutiny suppose see dis guardrail drop, wey be exactly di
pairing prinsipol from topik 1.2 wey apply to dis specific metric family. Never chase
review speed without dis counter-metric for view.

### Use review iteration count to spot friction, no be to judge individual

Di number of review round pull request go through before merge fit signal real
friction, unclear requirement, disagreement about approach, inconsistent style
expectation, worth to investigate at process level. Avoid to use dis number to judge
individual author or reviewer direct; high iteration count more often be system or
communication signal pass personal one, and to treat am as individual scorecard
risk exactly di evaluative drift wey topik 1.1 warn against.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| To optimize purely for time to first review | Quick, clear signal, easy to instrument | Fit encourage surface, rubber-stamp review if nobody guard am |
| To optimize purely for pull request size reduction | Improve both speed and thoroughness at di same time | No all work split clean into small increment |
| To rotate review load evenly | Reduce bottleneck and burnout risk | Fit slow review for specialized, hard-to-review code wey need specific expertise |
| To concentrate review among senior engineer | Deep domain expertise apply consistently | E create bottleneck and burnout risk over time |

Di main tension na **speed versus depth of scrutiny**. Every technique for dis topik
to speed up review, faster first response, smaller pull request, more spread
reviewer load, carry some risk to trade real scrutiny away if you pursue am without
di quality guardrail wey dis topik advise. Solve am by to pair every speed metric wit
quality signal, tracked over di same period, so team fit tell real process
improvement from review standard wey dey quietly wear away.

## Kweshon to discuss wit your team

1. **Wetin be our real time to first review, and how much of our overall cycle time
   di review stage dey chop?** Pull di real number instead of to depend on
   impression; review wait time often bigger pass wetin team assume, precisely because
   e easy to underestimate time wey you spend dey wait instead of actively dey work.

2. **Wetin be our median pull request size, and how much of our review delay go
   shrink if dat size come down?** Big pull request both slower to review and more
   likely to get surface review just because reviewer no fit hold di whole tin for im
   head at once. Look your real size distribution, no be only di median.

3. **Review load dey concentrate among small number of pipol, and wetin go happen to
   our review throughput if one of dem no dey for two weeks?** Dis kweshon dey show
   both bottleneck risk and burnout risk at di same time. Pull real reviewer-load data
   instead of to depend on impression.

4. **We don ever improve review-speed metric for way wey, wen you think am well,
   reduce real scrutiny?** Be honest here; dis na exactly di rubber-stamp risk wey dis
   topik name, and e easy to slide inside am without any deliberate decision to do am.

5. **Wetin high review iteration count usually signal for our team: real
   disagreement, unclear requirement, or inconsistent style expectation?** Look sample
   of pull request wit unusually high iteration count and diagnose di real pattern,
   instead of to assume say e reflect bad on either di author or di reviewer.

6. **We get quality guardrail wey pair wit our review-speed metric, or we dey track
   speed alone?** If di honest ansa be say no such guardrail dey, dat na gap worth to
   close before you push review speed further, per topik 1.2 pairing prinsipol.

## How e be for different sector

**Startup.** Review often quick by default wit small team, sometimes almost too
quick, single-approver review wit minimal scrutiny because everybody trust everybody.
Di risk to watch as team grow na review quality wey no dey scale beside team size,
since informal trust wey work for five engineer no go automatically work for fifty.

**Small business.** Most version-control platform report time-to-merge and
review-count statistics out of di box; use dis one instead of to build custom
instrumentation. Di main discipline worth to adopt na just to notice if review load
don quietly concentrate on one or two pipol as di team don grow.

**Enterprise.** Reviewer load imbalance and specialized-knowledge bottleneck
especially common here, where deep domain expertise for critical system fit
concentrate review responsibility on small group no matter team size. Invest for
deliberate knowledge-sharing and review rotation to spread expertise, reduce both di
bottleneck and di bus-factor risk of expertise wey live inside too few pipol.

**Gofament.** Review process here often carry compliance weight beside quality goal,
wey fit make pull request bigger and review slower by design. Where real compliance
requirement demand thorough review, focus improvement effort on to reduce wait time
(faster review assignment, clearer triage) instead of to compromise di review real
depth, and document di trade-off clear if scrutiny gats remain heavy for regulation
reason.

## Eksampol dem

**Enterprise.** One cybersecurity company engineering organization find say handful of
principal engineer dey complete over 40% of all code review across one two-hundred-pesin
organization, imbalance wey nobody don measure direct until dem pull reviewer-load
data. Dis concentration na both bottleneck, since dose engineer availability cap review
throughput for di whole organization, and burnout risk wey engagement survey (topik
3.2) flag separately. Di organization introduce structured review-rotation programme
pair wit targeted knowledge-sharing session, and inside two quarter review load don
spread across far wider group, wit time to first review wey improve as direct side
effect of di reduced bottleneck.

**Gofament.** One tax authority engineering team, under pressure to improve delivery
speed, set target to halve time to first review. Inside one quarter, dem hit di target,
but quality audit wey follow find sharp rise in post-merge defect-fix pull request,
concentrated in change wey dem approve wit one short comment. Di team fix pair di speed
target wit clear quality guardrail, di rate of post-merge fix wey need inside two weeks
of review, and retrain di team on wetin substantive review really require, restore real
scrutiny while dem keep most of di speed improvement wey come from beta review
assignment and smaller pull request size.

## Business case: why, ROI, and TCO

Di return for well-managed review metric na faster delivery without sacrifice quality,
wey be rare combination: most delivery improvement trade speed against risk somewhere,
but review-stage improvement, smaller pull request, beta load distribution, faster
first response, truly improve both at di same time wen you pursue dem wit di quality
guardrail wey dis topik advise. Di cybersecurity eksampol above dey typical: to fix
bottleneck improve speed while di review quality under am, if anytin, improve as
expertise spread wider.

Di total cost of ownership low: most of dis metric come direct from existing
version-control platform data wit small extra instrumentation, and di process change dem
point to, review rotation, to encourage smaller pull request, cost mostly discipline
instead of tooling investment.

## Bad habit and trap dem

- **To optimize time to first review without paired quality guardrail:** e invite
  rubber-stamp approval wey spoil review purpose.
- **To ignore reviewer load concentration:** e create both bottleneck and burnout risk
  wey remain invisible until you measure am.
- **To treat review iteration count as individual scorecard:** e more often be system
  or communication signal pass personal one.
- **To accept persistently big pull request as tin you no fit avoid:** most big change
  fit split further pass wetin team first assume.
- **To apply uniform review depth no matter change risk:** e waste scrutiny on low-risk
  change while e fit under-scrutinize high-risk ones.
- **To measure review speed but never check whether real scrutiny drop beside am:** na
  di single most common way dis metric family dey get gamed without intention.

## Maturity model

- **Level 1, Initiate:** Review metric no dey tracked; review load distribution and pull
  request size invisible.
- **Level 2, Develop:** Some review-speed data dey from platform default, but no quality
  guardrail and no active management of reviewer load.
- **Level 3, Standardize:** Time to first review, pull request size, and reviewer load
  dem track consistently, wit clear quality guardrail wey pair against speed
  improvement.
- **Level 4, Manage:** Reviewer load dem actively rebalance through rotation and
  knowledge sharing; iteration-count pattern dem investigate at process level instead of
  individual level.
- **Level 5, Orchestrate:** Review-stage metric direct inform process investment, and di
  organization fit show improvement at di same time for both review speed and
  review-linked quality outcome over sustained period.

## Tin to yarn about

1. Wetin be our current median time to first review, and where dat time actually dey go?
2. Our review load dey concentrate on small number of pipol, and wetin be di risk if one of dem no dey?
3. We don ever improve review speed at di cost of real scrutiny, even without intention?
4. Wetin be our median pull request size, and how much smaller most change fit realistically be?
5. We dey treat high review iteration count as system signal or individual judgement?

## Main tin to carry go

- **Time to first review** usually be di biggest single lever inside di review stage,
  pass di length of di review talk itself.
- **Smaller pull request** improve both review speed and review thoroughness at di same
  time.
- **Reviewer load imbalance** common and usually invisible without direct measurement;
  e create both bottleneck and burnout risk.
- Pair every review-speed metric wit clear **quality guardrail** to catch di
  rubber-stamp gaming risk wey dis metric family especially dey prone to.
- Use **review iteration count** to diagnose system-level friction, no be to judge
  individual author or reviewer.

## Reference and more tin to read

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (code review practice and dia relationship to delivery
  performance).
- *Modern Code Review* research by Alberto Bacchelli and Christian Bird
  (empirical study of code review practice at scale).
- *Peer Reviews in Software: A Practical Guide*, by Karl E. Wiegers (review
  process design and im trade-off).
- *The Principles of Product Development Flow*, by Donald G. Reinertsen
  (batch-size reasoning wey apply to pull request size).
