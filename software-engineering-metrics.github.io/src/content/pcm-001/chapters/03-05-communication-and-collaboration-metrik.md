# 3.5 Communication and collaboration metrics

## Overview and why e matter

**Communication and collaboration**, di C for SPACE (topik 3.1), measure how
information really dey flow between pipol and team: how easy documentation be to
find, how even knowledge spread across team, how well cross-team dependency dey get
coordinated, and how new team member dey onboard into di flow of shared
understanding. Dis dimension often be di least instrumented of di five, precisely
because e harder to observe pass delivery data and less personal pass satisfaction
data, and dat gap na mistake, because breakdown here often be di root cause of
problem wey show, wrongly attributed, for every oda dimension.

Rising change failure rate (topik 2.10) wey look like testing problem sometimes
actually be communication problem: team wey no know about dependency change until e
break for production. Satisfaction trend wey dey drop (topik 3.2) wey look like
workload problem sometimes actually be isolation problem: engineer wey dem don
quietly commot from di talk where decision dey happen. Dis topik central argument
be say communication and collaboration deserve direct measurement precisely because
dia failure dey disguise as oda problem, and team wey dey chase di wrong root cause
waste real effort dey fix di wrong tin.

For big team, dis dimension turn structurally harder to sustain exactly as e turn
more important. Five-pesin team coordination happen through daily closeness and need
almost no deliberate measurement; five-hundred-pesin organization wey spread across
time zone and business unit depend on documentation, discoverability, and cross-team
coordination mechanism wey dem gats design on purpose and actively monitor, because
di informal channel wey work for small size just no reach dat far.

## Main prinsipol dem

- **Communication breakdown often disguise as oda problem.** Quality or
  satisfaction matter fit get collaboration root cause.
- **Dis dimension na di hardest to instrument automatically**, and di temptation na
  to skip am entirely; resist dat temptation on purpose.
- **Knowledge concentration na measurable risk, no be just vague worry.** Track how
  narrow critical knowledge dey held.
- **Cross-team dependency friction often invisible to di team wey dey involved** until
  person measure am direct.
- **Onboarding speed na direct, measurable proxy for how well shared understanding
  really dey flow** for organization.

## Wetin we advise

### Measure knowledge concentration direct

Track how many pipol fit competently review, change, or operate each critical system
component: component wit only one qualified pesin get **[bus factor](https://en.wikipedia.org/wiki/Bus_factor)** of one,
serious and often invisible risk (di sibling `software-engineering-guide` book topik
on how to sustain long-lived system cover dis deeper). Version control blame data,
wey combine wit on-call rotation record, fit surface dis concentration automatically:
look for component where one author or one on-call responder account for bigger share
of change or incident response over meaningful period.

### Measure cross-team dependency friction wit direct signal

Track how long cross-team request, needed API change, shared library update,
coordinated release, take from wen dem raise am to wen dem resolve am, similar for
spirit to di cycle-time breakdown for topik 2.6 but apply specifically to inter-team,
no be intra-team, coordination. Team wey consistently wait weeks for dependency wey
anoda team own get collaboration problem wey no go show clean for either team own
internal delivery metric.

### Use documentation discoverability, no be just documentation existence, as di signal

Wiki wey full wit outdated or impossible-to-find page no be evidence of good
communication just because content technically dey somewhere. Where possible, track
how often dem actually access documentation, how often new team member report say dem
no fit find ansa dem need, or how often di same kweshon dey get asked again and again
for chat channel because di ansa, though documented, no discoverable. Dis connect
documentation quality (topik 4.6) direct to dis dimension collaboration concern.

### Track onboarding time to productive contribution as direct proxy

Di time from wen new team member join to dia first meaningful, independent
contribution na strong, practical proxy for how well shared understanding really dey
flow for organization: team where knowledge dey live entirely inside pipol head
onboard slow and unpredictably; team wit truly good documentation, clear ownership,
and accessible mentorship onboard faster and more consistently. Track dis metric clear
and treat long or very variable onboarding time as collaboration signal, no be just HR
matter.

### Map real communication network from time to time, no be only org chart

Organization chart describe who suppose report to who; e rarely describe who really
dey talk to who to get work done. Periodic, light analysis of communication pattern,
code review network (who dey review whose work), or meeting attendance overlap, fit
show real collaboration structure wey differ well from di formal org chart, often
expose informal bottleneck (one pesin wey everybody dey route through) or isolated
pocket (subteam wey don drift commot from di wider information flow) wey for otherwise
remain invisible.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| No direct collaboration measurement | Low overhead | Root cause get wrongly attributed to oda dimension; risk remain invisible |
| Knowledge-concentration tracking | Surface real, serious risk (bus factor) direct | Need to combine data from plenty system (version control, on-call) |
| Cross-team dependency friction tracking | Show coordination problem wey invisible inside either team | Need deliberate instrumentation; e no automatic from existing tool |
| Communication-network mapping | Show di real, informal structure behind di org chart | Fit feel invasive if dem no handle am wit di same care like satisfaction data |

Di main tension na **instrumentation difficulty versus diagnosis value**. Dis
dimension truly harder to measure automatically pass delivery or activity data, and
dat difficulty na exactly why many organization skip am, even though im failure often
be di hidden root cause of problem wey dem attribute to oda dimension. Solve am by to
start wit di highest-value, most manageable signal, knowledge concentration and
cross-team dependency friction, both of dem fit come largely from existing version
control and issue-tracking data, before you try more ambitious communication-network
analysis.

## Kweshon to discuss wit your team

1. **We know our bus factor for each critical system component, or we go only find out
   di hard way wen di one pesin wey understand am no dey available?** Pull version
   control and on-call data for your most critical system and check honestly how
   concentrated di knowledge really be.

2. **How long typical cross-team dependency request take to resolve, and either team
   wey involved for notice dat friction without deliberately measure am?** Pick one
   recent cross-team dependency and trace im real timeline; di ansa often longer, and
   less visible to di ones wey involved, pass wetin either team assume.

3. **Wen we get quality or satisfaction problem recently, communication or
   collaboration breakdown fit be part of di real root cause?** Look back at one recent
   incident or satisfaction drop and ask dis kweshon specifically, instead of to accept
   di first, more obvious explanation.

4. **How long e take new team member to make dia first meaningful, independent
   contribution, and how much dat time differ from pesin to pesin?** Long or very
   variable onboarding time na direct, measurable symptom of how well shared
   understanding really dey flow for your team.

5. **Our informal communication network match our formal org chart, or hidden
   bottleneck or isolated pocket don grow wey nobody name?** If you never look at dis
   direct, dat absence dey worth to discuss by imself.

6. **Our documentation truly discoverable, or e just dey somewhere wey hard to find?**
   Ask recent new team member, or deliberately try to ansa real kweshon using only your
   documented resource, and see how di experience actually go.

## How e be for different sector

**Startup.** Communication dey happen natural through closeness and daily talk for small
team, and formal measurement usually no necessary. Di risk to watch for na bus factor
wey concentrate dangerously as team grow pass di size where informal absorption still
reach everybody, often around eight to twelve pipol.

**Small business.** Simple, periodic, honest talk, "who be di only pesin wey understand
dis system," often surface di most critical knowledge-concentration risk without need
formal instrumentation. Prioritize to document di two or three most fragile, most
concentrated area of knowledge first.

**Enterprise.** Cross-team dependency friction and knowledge concentration both scale
badly here, since more team mean more coordination surface and more critical system wey
fit end up owned by shrinking pool of long-serving expert. Invest for di instrumentation
wey dis topik advise on purpose, since informal awareness truly no fit cover
organization of dis size.

**Gofament.** Long-lived system and long employee tenure wey common for public-sector
organization fit create serious bus-factor risk wey hide behind apparent stability,
since system wey no don change hand for ten years fit depend entirely on one or two
pipol wey near retirement. Treat knowledge-concentration measurement as
continuity-of-operations matter, no be just engineering nicety.

## Eksampol dem

**Enterprise.** One logistics company platform team discover, only after critical
incident wen key engineer dey on leave, say one core routing algorithm get effective bus
factor of one: version control history show say one pesin write over 90% of di
component recent change, and di on-call rotation record show say di same pesin don
personally resolve every related incident for di previous two years. Di team start
deliberate knowledge-spreading programme, pairing session and rotating ownership of
related incident, and follow-up analysis eight months later show say di bus factor don
rise to four, wit di original engineer free to take new, higher-leverage work instead of
to remain permanent single point of failure.

**Gofament.** One state benefits agency engineering team measure cross-team dependency
friction for di first time after repeated, informally noticed delay for one shared
eligibility-verification service. Di data show say di median wait for dependency change
from di shared service team na eleven days, far longer pass wetin either team assume wen
dem ask informally, and di root cause turn out to be unclear, undocumented request
process instead of any capacity shortage. To publish clear, simple request process and
committed response-time target for di shared service bring di median wait down under two
days inside one quarter, wit no extra staffing needed.

## Business case: why, ROI, and TCO

Di return to measure communication and collaboration direct na to catch root cause wey
oda dimension wrongly attribute: quality problem wey look like testing gap but actually
be communication breakdown waste effort wen team try to fix am by to add more test
instead of to fix di coordination failure under am. Di bus-factor eksampol above show di
starkest version of dis return: organization wey discover and fix serious
knowledge-concentration risk early avoid di catastrophic cost to discover am during real
crisis, wen di one pesin wey understand critical system truly no dey available.

Di total cost of ownership mostly instrumentation effort, to combine version control,
on-call, and issue-tracking data for way wey no automatic out of di box, plus di
periodic discipline to review knowledge concentration and dependency friction clear. Dat
cost small compare to di cost of real bus-factor crisis or chronic, unaddressed
cross-team coordination failure.

## Bad habit and trap dem

- **To skip dis dimension because e hard to instrument automatically:** e leave root
  cause wrongly attributed to oda, easier-to-measure dimension.
- **To treat org chart as correct picture of real communication pattern:** often wrong,
  and di gap na exactly where hidden bottleneck dey live.
- **To ignore bus factor until crisis force di discovery:** di single most damaging
  failure mode wey dis topik warn against.
- **To assume say documentation existence equal documentation usefulness:** outdated or
  impossible-to-find content give small real communication value.
- **To measure cross-team friction but no act on clear, fixable root cause once you find
  am:** e waste di diagnosis investment.
- **To treat slow, variable onboarding as purely HR matter instead of engineering
  collaboration signal:** e miss truly useful, measurable proxy.

## Maturity model

- **Level 1, Initiate:** Communication and collaboration no dey measured at all; bus
  factor and cross-team friction dem discover only through crisis.
- **Level 2, Develop:** Some informal awareness of knowledge concentration dey, but no
  consistent measurement or early investigation.
- **Level 3, Standardize:** Bus factor and cross-team dependency friction dem measure
  consistently for critical system and shared service across di organization.
- **Level 4, Manage:** Communication-network mapping show hidden bottleneck and isolated
  pocket from time to time, and onboarding time dem track as direct proxy for
  shared-understanding health.
- **Level 5, Orchestrate:** Di organization reduce knowledge-concentration risk and
  cross-team friction early before dem cause incident, and fit point to specific
  intervention, deliberate knowledge spreading, clarified dependency process, wey
  measurably improve dis dimension.

## Tin to yarn about

1. Wetin be our bus factor for our single most critical system, honestly?
2. Which cross-team dependency cause di most friction for di last quarter, and we measure am?
3. New team member go find our documentation, or just find say e technically dey somewhere?
4. Our informal communication network match our org chart?
5. Which quality or satisfaction problem fit actually get collaboration root cause wey we never investigate?

## Main tin to carry go

- Communication and collaboration failure often **disguise as oda problem**; root cause
  wey dem attribute to di wrong dimension waste effort.
- Track **knowledge concentration (bus factor)** direct using version control and on-call
  data, instead of to wait for crisis to show am.
- Measure **cross-team dependency friction** clear; e usually invisible to di team wey
  involved until you measure am.
- Use **onboarding time to productive contribution** as direct, practical proxy for how
  well shared understanding dey flow.
- From time to time map **real communication network**, since e often differ well from di
  formal org chart.

## Reference and more tin to read

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021).
- *Team Topologies*, by Matthew Skelton and Manuel Pais (team interaction mode
  and cross-team dependency design).
- *Peopleware: Productive Projects and Teams*, by Tom DeMarco and Timothy
  Lister (informal communication structure and dia effect on productivity).
- Conway, Melvin E., "How Do Committees Invent?" (1968): di origin of Conway
  Law, on di relationship between communication structure and system structure.
