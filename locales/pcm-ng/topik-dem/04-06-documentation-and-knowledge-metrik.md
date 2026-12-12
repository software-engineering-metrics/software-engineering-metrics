# 4.6 Documentation and knowledge metrics

## Overview and why e matter

Dis topik close Part 4 by to measure whether di knowledge wey need to maintain
codebase safe really dey documented and findable, no be only whether documentation
technically dey somewhere. Topik 3.5 cover communication and collaboration as
developer-experience matter; dis topik cover di same matter under am, knowledge
availability, from di code side: new engineer, or existing one wey dey work on
code e no sabi, get wetin e need to make safe change, or dat knowledge dey live
only for di head of shrinking number of long-serving pipol.

Di measurement challenge here truly hard, harder pass most oda metric for dis
book, because documentation quality and usefulness naturally more subjective pass
coverage percentage or complexity score. Dis topik approach na to measure proxy for
usefulness instead of existence: how often pipol really access documentation, how
often di same kweshon dey get asked again and again even though documented ansa
dey, and how long e take somebody wey no sabi system to turn productive inside am.
None of dis proxy perfect alone, but together dem give far more honest picture pass
to count di number of wiki page or README file wey codebase get.

For big team, dis topik concern dey compound wit organization tenure and turnover
for way wey easy to underestimate until crisis force di matter: system wey di same
two engineer don maintain for years fit dey function well wit almost no written
documentation, right until both dose engineer leave inside di same year, at which
point di organization discover say di knowledge never really dey captured anywhere
durable. Enterprise and gofament organization, wit system lifespan wey usually
longer and less certain staff continuity pass startup, carry dis risk more sharp
pass most.

## Main prinsipol dem

- **Documentation existence no be di same as documentation usefulness.** Measure
  whether e really help, no be only whether e dey.
- **Repeated kweshon even though documented ansa dey show discoverability problem,
  no be documentation-effort problem.** More content no always be di fix.
- **Onboarding time to productive contribution na strong, practical proxy** for
  overall knowledge health, wey connect direct to topik 3.5 collaboration metric.
- **Knowledge wey dey live only inside pipol head na durability risk,** no be
  stable, sustainable condition, no matter how well e dey function now.
- **Documentation dey decay.** Page wey correct one year ago fit now be actively
  misleading, and staleness itself need to dey tracked.

## Wetin we advise

### Track documentation access and staleness, no be only existence

Where your documentation platform support am, track how often pipol really view
page, and separately, how long since dem last update page compare to how often di
system wey e describe don change (to cross-reference churn data from topik 4.3
direct useful here). Page wey describe system wey don change well since dem last
edit di page na strong candidate to be actively misleading instead of just no dey
helpful, and dis staleness signal deserve at least as much attention as to track
whether documentation dey at all.

### Watch for repeated kweshon as discoverability signal

If di same kweshon dey get asked again and again for team chat channel or during
onboarding, even though documented ansa technically dey somewhere, dat pattern show
discoverability problem, di ansa no dey where pipol naturally look for am, instead
of documentation-effort problem wey more writing go fix. Track repeated kweshon
clear, and use dem to prioritize to reorganize or surface existing content beta over
to write more of am.

### Measure onboarding time to first meaningful, independent contribution

Dis metric, wey topik 3.5 introduce as collaboration signal, na equally
documentation and knowledge-health signal from di code side. Consistently short,
predictable onboarding time suggest truly accessible, correct knowledge; long, very
variable time, especially one wey depend well on which specific pesin happen to
onboard new team member, suggest knowledge wey dey dangerously concentrated for
individual memory instead of durable, written form.

### Identify and prioritize undocumented critical-knowledge area clear

Cross-reference your knowledge-concentration data (topik 3.5
[bus-factor](https://en.wikipedia.org/wiki/Bus_factor) analysis) wit documentation coverage: system wit bus factor of one and
no meaningful documentation na serious, compounding risk wey deserve priority
attention pass well-documented system wit di same low bus factor, since di
documentation at least give partial protection while dem dey train successor.

### Treat documentation debt as category inside your technical debt backlog

Instead of to track documentation gap separately and informally, fold significant
documentation gap inside di same visible, quantified backlog wey topik 4.5 describe,
especially for critical, low-bus-factor system, so documentation work compete fairly
for prioritized capacity instead of to dey pushed back forever as lower-status task
compare to code-focused debt fix.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| No documentation measurement | Low overhead | Knowledge risk remain invisible until crisis force discovery |
| To count documentation existence (page count, README presence) | Simple, easy to report | Talk notin about usefulness, correctness, or discoverability |
| To track access and staleness | Show real usefulness and decay | Need documentation-platform analytics and ongoing review discipline |
| Onboarding time as proxy | Practical, solid, tie direct to real business impact | Indirect; oda factor beside documentation also affect onboarding speed |

Di main tension na **measurability versus meaning**. Documentation existence too easy
to count and tell you almost notin useful; real usefulness, whether person fit
actually find and rely on documented knowledge wen dem need am, na wetin really
matter but e harder to measure direct. Solve am by to use di proxy wey dis topik
advise, access pattern, staleness compare to churn, repeated kweshon, and onboarding
time, together, accept say none of dem perfect but dia convergence far more
meaningful pass existence count alone.

## Kweshon to discuss wit your team

1. **For our most critical, lowest-bus-factor system, meaningful, correct
   documentation really dey, or departing expert go carry most of di real knowledge
   commot?** Dis na di sharpest, most solid version of dis topik central concern;
   ansa am honestly for your single riskiest system first.

2. **Which kweshon dey get asked again and again for our team chat even though
   documented ansa dey somewhere?** If you fit name one quick, dat na
   discoverability problem worth to fix direct, likely by to reorganize or surface
   existing content beta instead of to write more.

3. **How long our most recent new team member take to make dia first meaningful,
   independent contribution, and how dat compare to di team member before dem?** Big,
   unexplained difference between individual often point to knowledge wey depend well
   on who happen to onboard somebody, instead of durable, accessible documentation.

4. **When we last check whether one documentation still correct, compare to how much
   di system under am don change since dem write am?** If di honest ansa be "we no
   dey check dis systematically," dat staleness risk likely bigger pass wetin anybody
   currently assume.

5. **Our technical debt backlog (topik 4.5) include documentation gap, or
   documentation work dey get pushed back forever as lower-status task compare to
   code fix?** Check your real backlog and see whether documentation debt visible and
   dey compete for prioritized capacity or practically invisible.

6. **Wetin e go cost us if di one or two pipol wey understand our most critical,
   least-documented system leave inside di same year?** Dis solid, uncomfortable
   kweshon worth to ansa honestly instead of to treat di risk as abstract or
   unlikely.

## How e be for different sector

**Startup.** Formal documentation metric usually no necessary wit small team where
knowledge dey spread through constant, direct talk. Di risk to watch for na di same
bus-factor concentration wey topik 3.5 warn about, now specifically apply to
documentation: as team grow pass di size where everybody dey talk every day,
undocumented knowledge wey work well informally turn real liability.

**Small business.** Prioritize to document your single most critical, least-backed-up
system first, even informally, instead of to try complete documentation across
everytin. Short, correct document wey cover your riskiest single point of failure
deliver more real value pass wide but shallow coverage everywhere.

**Enterprise.** Documentation staleness and discoverability both scale badly here,
since big organization pile up documentation across many team and platform faster
pass wetin anybody fit keep current or consistently organized. Invest for
documentation-platform analytics to track access and staleness at scale, and treat
documentation debt as first-class category for your organization-wide debt backlog.

**Gofament.** Long employee tenure wey common for public-sector organization fit
cover serious undocumented-knowledge risk behind apparent stability, since system wey
di same pesin don maintain for fifteen years fit function well right until dat pesin
retire. Treat documentation health clear as continuity-of-operations matter, wey
connect direct to workforce and succession planning, no be just engineering nicety.

## Eksampol dem

**Enterprise.** One financial services company discover, during unrelated
reorganization, say im core risk-calculation engine no get any meaningful
documentation pass few outdated code comment, and di two engineer wey understand am
best dey both get reassigned to new initiative at di same time. Emergency
documentation effort, wey dem do under serious time pressure, extract and record di
critical knowledge before di reassignment take effect, but di process take several
weeks of dedicated senior-engineer time wey for fit spread more small small and
cheaper if dem don track and prioritize documentation health early instead of to
discover am as emergency.

**Gofament.** One state gofament case-management system wey don old for decades don
pile up plenty documentation over di years, but discoverability audit find say new
team member consistently no fit find relevant existing documentation and dey ask di
same few kweshon again and again for team channel, kweshon wey, for real, dem don
ansa somewhere inside di agency wide, badly organized documentation platform. Instead
of to write more content, di agency invest to reorganize and improve di search and
navigation structure of im existing documentation, and follow-up survey show
measurable reduction for repeated kweshon and meaningfully faster reported onboarding
experience for new staff, without add even one new page of content.

## Business case: why, ROI, and TCO

Di return to measure and manage documentation health on purpose na crisis cost wey you
avoid: di financial services eksampol above show di difference between early, gradual
knowledge capture and expensive, compressed emergency effort wey unplanned staff
movement force. Undocumented critical knowledge na standing liability wey cost notin
visible until di moment e turn very expensive all at once.

Di total cost of ownership mostly di discipline to track di proxy wey dis topik
advise, access pattern, staleness, repeated kweshon, onboarding time, and di
willingness to fold documentation gap inside prioritized backlog instead of to treat
dem as forever lower-status pass code-focused work. Dat discipline cost far less pass
di crisis-mode knowledge extraction wey di financial services eksampol show as di
alternative.

## Bad habit and trap dem

- **To count documentation existence instead of usefulness:** e tell you almost notin
  about whether knowledge really accessible wen you need am.
- **To write more content in response to repeated kweshon, without first check
  discoverability:** often address di wrong problem entirely.
- **Never to check documentation staleness compare to how much di system don
  change:** risk actively misleading, outdated content.
- **To treat documentation debt as forever lower-status pass code debt:** leave am
  chronically pushed back and invisible for di backlog.
- **To mistake apparent stability, system wey no change for years, for low risk:**
  fit cover serious, undocumented bus-factor problem behind system wey just never need
  im only expert yet.
- **To discover critical undocumented knowledge only during emergency staff
  transition:** di expensive, avoidable failure wey dis topik dem build to prevent.

## Maturity model

- **Level 1, Initiate:** Documentation health no dey measured; knowledge concentration
  and staleness risk dem discover only through crisis.
- **Level 2, Develop:** Some documentation dey, but no systematic tracking of access,
  staleness, or discoverability.
- **Level 3, Standardize:** Access and staleness dem track for critical system, and
  onboarding time dem measure as proxy for knowledge health across di organization.
- **Level 4, Manage:** Documentation gap dem fold inside di prioritized technical debt
  backlog, cross-referenced wit bus-factor risk to identify di most serious combined
  risk.
- **Level 5, Orchestrate:** Di organization early identify and address undocumented
  critical-knowledge risk before staffing transition force di matter, and fit point to
  specific, measurable onboarding or incident-response improvement wey trace to
  documentation investment.

## Tin to yarn about

1. Wetin be our single most serious combination of low bus factor and poor documentation right now?
2. Which kweshon dey get asked again and again even though documented ansa dey?
3. How we go know if one critical documentation don turn stale and misleading?
4. Our technical debt backlog include documentation gap, or dem invisible?
5. Wetin e go cost us if di only expert of our most under-documented system leave dis year?

## Main tin to carry go

- Measure **usefulness, no be existence**: whether documentation really help, using
  proxy like access pattern, staleness, and repeated kweshon.
- **Repeated kweshon even though documented ansa dey** show discoverability problem, no
  be necessarily content-effort problem.
- **Onboarding time to productive contribution** na strong, practical proxy for
  overall knowledge health.
- **Undocumented critical knowledge na compounding risk**, especially wen e combine wit
  low bus factor (topik 3.5); e cost notin visible until e cost plenty all at once.
- Fold **documentation gap inside your technical debt backlog** (topik 4.5) so dem
  compete fairly for prioritized capacity.

## Reference and more tin to read

- *Docs for Developers: An Engineer's Field Guide to Technical Writing*, by Jared
  Bhatti, Zachariah Goldberg, Ted Kubaska, and Sarah Moir (practical documentation
  practice for engineering team).
- *A Philosophy of Software Design*, by John Ousterhout (di relationship between
  documentation, complexity, and maintainability).
- *Team Topologies*, by Matthew Skelton and Manuel Pais (organization design meaning of
  concentrated versus shared knowledge).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren, Jez
  Humble, and Gene Kim (documentation as one of di capability wey correlate wit delivery
  performance).
