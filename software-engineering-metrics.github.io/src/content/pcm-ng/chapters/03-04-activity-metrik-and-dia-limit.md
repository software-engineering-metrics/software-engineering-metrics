# 3.4 Activity metrics and their limits

## Overview and why e matter

**Activity**, di A for SPACE (topik 3.1), count di volume of engineering work wey
you fit observe from system telemetry: commit, pull request wey dem open, line of
code wey change, code review comment wey dem leave. Na di easiest SPACE
dimension to measure, because every one of dis event dem already dey log
automatically by tool wey engineering team dey use every day, and dat ease of
measurement na exactly wetin make dis dimension di most dangerous one to
over-weight. Activity na real, legitimate signal wen you use am carefully. Wen you
use am as standalone productivity proxy, e be di single most gamed, most
misleading metric family for di whole history of [software engineering](https://en.wikipedia.org/wiki/Software_engineering) measurement.

Di core problem be say activity measure movement, no be value. Commit count no
differentiate between commit wey solve hard problem elegantly and commit wey split
one meaningful change into five to look more productive (topik 1.2 substitution
gaming, wey apply direct to dis metric family). Line of code wey change reward
plenty talk pass di far more valuable skill to delete code wey no necessary.
Engineer wey spend full day in deep, uninterrupted thinking before dem write ten
elegant, well-tested line look less "active" by dis metric pass one wey dey commit
shallow, unreviewed change every twenty minutes, even though di first one very
often dey produce far more real value.

For big team, di temptation to use activity metric for individual evaluation dey
constant and well documented, because activity easy to attribute to specific pesin
and easy to compute automatically, different from di harder, more honest signal
for di oda SPACE dimension. Dis topik dey specifically to name dat temptation and
give team language and evidence to resist am, because once organization start to
rank engineer individually by commit count or line of code, di damage to
collaboration, code quality, and morale well documented and hard to reverse.

## Main prinsipol dem

- **Activity measure movement, no be value.** Na legitimate context signal, never
  standalone productivity proxy.
- **Dis na di single most historically misused metric family for software
  engineering measurement.** Treat dat history as warning, no be coincidence.
- **Individual activity ranking almost always dey harmful.** E damage
  collaboration, reward visible busywork, and invite gaming almost immediately.
- **Activity data most useful in aggregate, as context for oda dimension,** no be
  as independent signal about any one pesin or team.
- **Deep, valuable work often look quiet for activity dashboard.** Di metric family
  structurally biased against exactly di kind thinking wey produce di best
  engineering outcome.

## Wetin we advise

### Never rank or evaluate individual by raw activity count

Dis na di single hardest, most important rule for dis topik. Commit count, line of
code, and pull request count never suppose show for individual performance review,
comparative ranking, or any context where engineer pay, standing, or reputation
depend on di number. Dis follow direct from topik 1.2 incentive-exposure
prinsipol: di moment activity turn incentivized individual metric, gaming follow
almost immediately, and di behaviour wey result, to pad commit, split change
trivially, avoid deep, unglamorous work wey produce few visible event, actively
harm di organization.

### Use activity data in aggregate, as context, no be as verdict

Activity data turn truly useful wen dem aggregate am at team level and read am
beside di oda SPACE dimension: sharp drop for team-level commit activity wey happen
same time as rise in satisfaction fit indicate say di team finally get breathing
space to think deep and pay down technical debt, positive pattern, no be negative
one. If you read am alone, di same drop look alarming. Context from di oda
dimension na wetin make activity data possible to interpret instead of misleading.

### Prefer quality-side activity signal over raw volume

Where activity data useful at all, prefer signal wey dem adjust for quality over
raw count: pull request size compare to review depth (topik 2.9), or di ratio of
new code to code wey dem commot, wey fit show whether team dey pile up complexity
or actively dey simplify. Dis adjusted signal still be activity-dimension data but
dem resist di crudest gaming wey raw count invite.

### Watch specifically for di substitution-gaming pattern for activity data

Di most common way activity metric dey get gamed na exactly topik 1.2
substitution pattern: to split truly meaningful work into plenty small, trivial
event to puff up count. If commit or pull request frequency rise while di
complexity or size of change under am drop sharp, investigate before you credit
real productivity improvement, using di same diagnosis discipline topik 2.10
advise for deployment frequency.

### Call out and discourage activity theatre clear

**Activity theatre** na work wey pesin perform, knowingly or not, mainly because e
visible and countable instead of because e valuable: frequent small commit,
show-off late-night activity, or visible busyness for shared channel. To name dis
pattern clear to your team, and be transparent say leadership no use raw activity
to judge contribution, commot plenty of di incentive for am to happen for di first
place.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Individual activity ranking | Simple, easy to compute, feel direct actionable | Gamed almost immediately; damage collaboration and morale; measure di wrong tin |
| No activity measurement at all | Avoid di misuse risk entirely | Lose truly useful context signal for to spot team-level pattern |
| Team-level aggregate activity, read in context | Give useful context without individual risk | Need discipline to interpret am beside oda dimension instead of alone |
| Quality-adjusted activity signal | Resist di crudest raw-count gaming | More complex to compute and explain pass simple count |

Di main tension na **usefulness versus misuse risk**. Activity data, wen you read am
carefully in aggregate and in context, truly useful to spot pattern like pace wey
no sustainable or team wey quietly find space to address technical debt. Di same
data, wen you use am as individual scorecard, almost uniformly harmful. Solve di
tension no be by to avoid activity data entirely but by to build hard organization
rule against individual use, while you permit and even encourage thoughtful,
context-aware team-level use.

## Kweshon to discuss wit your team

1. **Anybody for our organization don ever get evaluated, formally or informally,
   using raw activity count like commit or line of code?** Ask dis direct and be
   ready for uncomfortable but necessary ansa; dis misuse often happen quietly,
   through passing comment from manager, without ever turn official policy.

2. **How activity theatre go look on our team specifically, and we don see sign of
   am?** To name di specific, plausible form wey dis pattern fit take for your own
   team make am far easier to recognize if e start to happen.

3. **Wen our team-level activity data move, we dey interpret am beside di oda SPACE
   dimension, or alone?** Drop in activity wey you read alone look concerning; di
   same drop wey you read beside satisfaction or performance improvement fit look
   like truly positive pattern. Check your real review practice against dis
   difference.

4. **We don ever see rise in commit or pull request frequency wey come wit shrinking
   average change size, wey suggest trivial splitting instead of real productivity
   gain?** Pull real data and check for dis specific substitution-gaming pattern.

5. **How we currently talk about "who dey contribute pass" for our team, and dat talk
   dey lean on activity data even without formal metric?** Informal, unmeasured bias
   toward visible busyness fit shape perception and reward even without clear
   activity-based policy; surface dis honestly.

6. **How truly valuable but quiet work, deep thinking, careful design, mentoring,
   look on our team, and how we make sure say dem recognize am even though e generate
   small visible activity data?** Dis kweshon na di positive partner of di previous
   ones: to name how good, quiet work look help protect am from to dey overlook for
   favour of louder, more countable work.

## How e be for different sector

**Startup.** Wit small team wey dey collaborate tight, activity data usually visible
without need dashboard at all, and di individual-ranking risk wey dis topik warn
against less likely just because everybody don know wetin everybody else dey work
on. Di risk instead na founder wey unconsciously favour visibly "busy" behaviour
wen dem dey make early hiring or equity decision.

**Small business.** Activity data from your existing tool fine to glance at for
general sense of team throughput, but resist to use am to compare individual
contributor direct; small team real value often concentrate in few pipol wey dey do
quiet, high-leverage work wey commit-count view go systematically undervalue.

**Enterprise.** Na here di individual-ranking temptation strongest and most damaging,
because activity data na di easiest signal to pull for performance review process
wey span thousands of engineer, and di pressure to find *some* countable input real.
Build clear, communicated, enforced policy against individual activity ranking, and
audit performance-review practice from time to time to confirm say di policy dey
really followed for practice, no be only written.

**Gofament.** Activity metric fit tempt you to cite am for public report as evidence
of productivity ("ten thousand commit dis year"), but dis kind headline almost
meaningless and fit invite exactly di wrong scrutiny once knowledgeable reviewer
point out say raw activity talk notin about outcome. Report outcome and performance
data (topik 3.3) instead, and avoid activity count for any communication wey face
outside.

## Eksampol dem

**Enterprise.** One software company engineering leadership don, without formal policy,
start to informally refer to individual commit-frequency data for promotion talk.
Internal review, wey unrelated attrition-analysis project trigger, find say engineer
wey dey work on di company most complex, highest-value system, wey need long period of
careful design work before dem write any code, get systematically lower commit count
pass engineer on simpler, more incrementally developed system, and because of dat dem
dey subtly disadvantaged for promotion talk. Leadership issue clear, communicated
policy wey forbid activity-count reference for performance and promotion talk, and
shift promotion evidence toward di multi-signal performance approach from topik 3.3.

**Gofament.** One digital services agency, under pressure to show productivity to
legislative oversight committee, first propose to report total commit and line of code
wey dem write across dia engineering programme as evidence of value wey dem deliver.
One internal technical adviser push back, correctly note say dis framing invite di
exact wrong scrutiny, since committee member wey sabi tech fit easily point out say
raw code volume talk notin about whether di code work or matter. Di agency revised
report instead use outcome metric (topik 5.3): reduction for citizen-reported error
and increase for successful self-service completion, wey hold up far beta under
committee kweshon pass how activity number for do.

## Business case: why, ROI, and TCO

Di return to get activity metric correct, to use dem in context instead of as
individual scorecard, na damage wey you avoid: organization wey rank engineer
individually by activity reliably see gaming behaviour, reduced collaboration (engineer
dey protect dia own visible output instead of to help teammate), and systematic bias
against di deep, high-leverage work wey often produce di most value while e generate di
least visible activity. To reverse dat damage, once e don root inside
performance-review culture, truly hard and slow.

Di total cost to avoid dis trap mostly organizational discipline: clear policy,
consistently enforced, against individual activity ranking, and commitment to invest
for di harder, more honest performance measurement wey topik 3.3 describe instead. Dat
discipline cost less pass di misdirected promotion decision, damaged collaboration, and
gaming behaviour wey individual activity metric reliably produce over time.

## Bad habit and trap dem

- **Individual ranking by commit count or line of code:** di single most damaging, most
  historically common misuse for dis whole book.
- **Activity theatre:** work wey pipol perform mainly for visibility instead of value,
  entirely predictable response to activity-based evaluation.
- **To interpret team-level activity drop alone, without check di oda SPACE
  dimension:** fit mistake truly positive pattern for concerning one.
- **To cite raw activity count for external or leadership-facing communication:** e
  invite exactly di wrong scrutiny and talk small about real value.
- **To systematically undervalue deep, careful work wey generate few visible event:**
  structural bias wey dey baked inside dis whole metric family.
- **Informal activity bias wey no get policy wey dey creep into promotion or review
  talk:** damaging even without official metric behind am.

## Maturity model

- **Level 1, Initiate:** Activity metric dem use, formally or informally, to evaluate or
  rank individual, wit no awareness of di risk.
- **Level 2, Develop:** Some awareness of di risk dey, but no clear policy dey stop
  activity data from informally influence review or promotion talk.
- **Level 3, Standardize:** Clear, communicated organization-wide policy forbid
  individual activity ranking, and activity data dem use only in aggregate, team-level
  context.
- **Level 4, Manage:** Performance-review and promotion practice dem audit from time to
  time to confirm say policy dey followed for practice, and quality-adjusted activity
  signal replace raw count where dem use activity data at all.
- **Level 5, Orchestrate:** Di organization don clearly shift evaluation culture away
  from activity metric toward di multi-signal performance approach of topik 3.3, wit
  visible improvement for collaboration and reduced gaming behaviour as evidence say di
  shift work.

## Tin to yarn about

1. Anybody here don ever feel say dem evaluate am, even informally, by how "busy" im activity look?
2. How activity theatre go look specifically on our team?
3. We get clear, written policy against individual activity ranking, and we really follow am?
4. Which quiet, high-value work for our team currently generate di least visible activity data?
5. How we go redesign our performance-review evidence to commot activity count entirely?

## Main tin to carry go

- Activity measure **movement, no be value**; na di single most historically misused
  metric family for software engineering.
- **Never rank or evaluate individual** by raw activity count; dis na di hardest and most
  important rule for dis topik.
- Use activity data **in aggregate, as context** for di oda SPACE dimension, never as
  standalone verdict.
- Watch for **activity theatre** and di **substitution-gaming pattern** (topik 1.2)
  specifically inside dis metric family.
- Deep, high-value work often generate di **least visible activity data**; protect am from
  to dey systematically undervalued.

## Reference and more tin to read

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021).
- *Peopleware: Productive Projects and Teams*, by Tom DeMarco and Timothy
  Lister (di case against to measure engineer by visible busyness).
- *Deep Work: Rules for Focused Success in a Distracted World*, by Cal
  Newport (di value of quiet, uninterrupted work wey activity metric
  systematically undercount).
- *The Tyranny of Metrics*, by Jerry Z. Muller (metric fixation and im cost,
  direct applicable to activity-based evaluation).
