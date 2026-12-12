# 4.4 Static analysis and code smell metrics

## Overview and why e matter

**[Static analysis](https://en.wikipedia.org/wiki/Static_program_analysis)** tool scan source code without run am, flag pattern wey dem know say
connect wit defect, security weakness, or maintenance problem: code wey nobody fit
reach, resource wey nobody close, suspicious type conversion, duplicated logic, and
di wider category of **code smells**, structural pattern wey no necessarily be bug
but tend to make code harder to understand, test, or change safe. Static analysis
na di automated, continuous layer under di more targeted metric for dis part oda
topik, e dey run on every commit and surface matter di moment dem enter instead of
to wait for periodic audit.

Dis topik central concern na di gap between wetin static analysis tool report and
wetin really matter. Tool fit flag thousands of finding across big codebase, and di
number of finding alone na poor metric, since e join trivial style preference wit
real, serious risk, and you fit drive am down through suppression just as easy as
through real fix. Di value of static analysis no come from di raw finding count but
from how well organization triage severity, stop regression, and resist di
temptation to treat di tool judgement as substitute for human review instead of
complement to am.

For big team, static analysis na di only practical way to enforce baseline of code
quality and security hygiene across codebase too big for any team to review manually
complete. Enterprise and gofament organization, wey often face compliance
requirement around secure coding practice, depend on static analysis as documented,
auditable evidence say baseline level of scrutiny dem apply consistently, no be only
wen human reviewer happen to notice problem.

## Main prinsipol dem

- **Raw finding count na poor metric by imself.** E join trivial and serious
  matter, and you fit game am through suppression instead of real fix.
- **Severity triage matter pass volume.** Small number of critical finding deserve
  more attention pass big number of trivial ones.
- **Static analysis complement human review; e no replace am.** Tool catch pattern;
  dem no understand intention or business context.
- **"New issue wey enter" trend more actionable pass total backlog count.** E tell
  you whether current practice dey improve or go backward.
- **False positive wear away trust for di tool.** Unmanaged false-positive rate make
  team ignore finding wholesale, including di real ones.

## Wetin we advise

### Track severity-weighted finding, no be raw count

Configure your static analysis tooling to classify finding by severity (critical,
high, medium, low, or similar scale), and track severity-weighted trend instead of
flat total count. Codebase wit zero critical finding and five hundred low-severity
style suggestion dey for very different state pass one wit fifty critical finding and
no style matter at all, and raw count treat dis two as roughly equal wen dem no be.

### Gate on new finding wey enter, no be on total historical backlog

Most established codebase carry old backlog of finding wey old pass current practice
and go cost too much to fix all at once. Instead of to block all work until di whole
backlog clear, gate CI on whether specific change introduce new finding above agreed
severity threshold, let di backlog shrink small small through normal maintenance while
you stop more pile-up. Dis difference mirror topik 4.2 coverage-floor advice: protect
against regression instead of to demand unrealistic, all-at-once fix.

### Actively manage di false-positive rate

From time to time review sample of finding, especially any category wit high volume, and
check how many be real false positive, case where di tool flag pattern wey no really be
problem for context. Tune rule configuration to suppress truly noisy, low-value rule
category specifically, instead of to let team form habit to ignore di tool output
wholesale because too much of am na noise. High, unmanaged false-positive rate na di
single fastest way to destroy static analysis programme credibility.

### Use static analysis finding as prompt for review, no be automatic verdict

Even legitimate, no-false-positive finding no always warrant automatic, compulsory fix;
some flagged pattern dey acceptable given specific context wey tool no fit see. Build
light process for human to review and either fix or explicitly, visibly waive finding
wit documented reason, instead of either to blindly enforce every finding as
compulsory or to allow silent, undocumented suppression wey wear away di tool value
over time.

### Combine static analysis wit di oda code-quality metric for dis part

Static analysis finding, complexity score (topik 4.1), and hotspot data (topik 4.3)
na complementary evidence, no be competing metric. File wit high concentration of
unresolved static analysis finding wey also be churn-complexity hotspot na especially
strong candidate for prioritized attention, since plenty independent signal dey point
to di same conclusion.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Raw finding count as di metric | Simple to report | Join trivial and serious matter; easy to game through suppression |
| Severity-weighted trend | Reflect real risk more correct | Need ongoing severity-classification maintenance |
| Gate on whole historical backlog | Maximize final code cleanliness | Often impractical for established codebase; fit stop all work |
| Gate on new finding only | Practical, stop regression, let backlog shrink small small | Old matter last longer without deliberate fix plan |

Di main tension na **thoroughness versus practicality**. Static analysis policy wey
demand say you resolve whole historical backlog before any new work proceed dey
thorough but usually impractical for any codebase wit real history, and team under dat
pressure tend to suppress finding wholesale instead of to truly fix dem. Solve am by to
gate strictly on new finding while you run separate, deliberately paced fix effort
against di old backlog, prioritized using di severity and cross-referencing technique
wey dis topik and topik 4.3 advise.

## Kweshon to discuss wit your team

1. **We track severity-weighted trend, or just raw total finding count?** Pull your
   real dashboard and check; raw count common by default for many tool and often need
   deliberate configuration to surface severity well instead.

2. **Wetin be our current old backlog of unresolved finding, and we get deliberate,
   paced plan to reduce am, or e just dey pile up forever?** Unaddressed, quietly
   growing backlog common and worth to name honestly instead of to leave am
   unexamined.

3. **Wetin be our estimated false-positive rate for our highest-volume finding
   category, and we don tune rule configuration in response?** If you never check dis,
   sample batch of finding from your noisiest category and assess honestly how many
   truly actionable.

4. **Engineer for our team trust static analysis finding, or dem don learn to tune am
   out because too much of di output na noise?** Dis na direct, honest gut-check
   kweshon worth to ask di team, since tool wey dem ignore give no real value no matter
   im theoretical power.

5. **How we currently handle legitimate finding wey team believe suppose waive given
   specific context?** Check whether your process make dis visible, documented
   decision, or whether e happen through silent, undocumented suppression wey wear
   away di tool signal over time.

6. **Where static analysis finding, complexity score, and hotspot data converge on di
   same file or module?** Cross-reference dis three signal clear; convergence across
   plenty independent metric na stronger prioritization signal pass any one alone.

## How e be for different sector

**Startup.** Light, free static analysis tool wey integrate inside CI from di start na
cheap insurance and catch real matter early, before old backlog get any chance to pile
up. Keep di rule set focused on truly high-value, low-noise category instead of to
turn on every available rule at once.

**Small business.** Most modern language ecosystem include capable free static
analysis tooling; to enable am for CI wit sensible default rule set need small
investment. Focus on to gate new finding instead of to try resolve any old backlog all
at once.

**Enterprise.** To manage false-positive rate and severity triage on purpose turn
essential for dis size, since poorly tuned tool wey dey generate too much noise across
dozens of team go dey ignored across di whole organization. Invest for dedicated owner
for di static analysis tooling configuration itself, treat rule tuning as ongoing
discipline instead of one-time setup task.

**Gofament.** Static analysis finding, especially security-related ones, often direct
relevant to compliance and audit requirement. Keep documented, auditable process for
how finding dem triage, fix, or formally waive wit recorded justification, since dis
documentation itself often be wetin external auditor go want see.

## Eksampol dem

**Enterprise.** One software company static analysis dashboard don pile up over forty
thousand unresolved finding across im codebase after several year without
severity-weighted triage, number so big say engineer don largely stop to look di
dashboard at all. Revised approach classify finding by severity, find say fewer than
two hundred truly critical, and gate CI specifically on new critical and high-severity
finding while e leave di low-severity backlog to shrink small small through normal code
maintenance. Inside six months, critical finding don drop to single digit, and, more
important, engineer survey data show renewed trust for di tool output now wey e surface
manageable, truly actionable signal instead of overwhelming, ignored backlog.

**Gofament.** One defence agency software supply-chain security policy require static
analysis scanning wit zero unresolved finding before any release, policy wey, for
practice, don make development team suppress big number of finding, including some real
security matter, just to meet release deadline under unworkable all-or-nothing gate.
Revised policy require zero new critical or high-severity finding wey any release
introduce, combined wit documented, tracked fix plan and timeline for di old backlog,
reviewed quarterly by security governance board. Dis practical, phased approach both
restore real security scrutiny to new code and make real, measurable progress against
di old backlog over eighteen months, unlike di unworkable previous policy wey mostly
produce suppression instead of real fix.

## Business case: why, ROI, and TCO

Di return for well-managed static analysis na to catch real defect and security
weakness before dem reach production, at cost far lower pass wetin equal human review
effort for need for di same coverage. Di defence agency eksampol above show di cost to
get dis wrong: unworkable, all-or-nothing policy don actually reduce real security
scrutiny by to drive suppression, di opposite of im intention.

Di total cost of ownership include di tooling itself, often free or cheap for common
language ecosystem, and di ongoing discipline of severity triage, false-positive
management, and old-backlog fix planning. Dat ongoing discipline, pass di tool itself,
na wetin decide whether static analysis programme give real, trusted value or decay into
ignored noise.

## Bad habit and trap dem

- **To treat raw finding count as di metric:** e join trivial and serious matter and
  easy to game through suppression.
- **To require whole historical backlog resolve before any new work proceed:** usually
  impractical and drive suppression instead of real fix.
- **To ignore false-positive rate:** unmanaged noise level make team tune out di tool
  output entirely, including real finding.
- **Silent, undocumented suppression of legitimate finding:** wear away di tool signal
  and leave no audit trail for compliance purpose.
- **To treat static analysis finding as automatic verdict wit no human review:** e miss
  context wey tool no fit see.
- **Never to cross-reference finding wit complexity and hotspot data:** e miss di
  stronger prioritization signal wey converging evidence give.

## Maturity model

- **Level 1, Initiate:** Static analysis no dey run, or finding dey pile up unmanaged wit
  no severity triage or trend tracking.
- **Level 2, Develop:** Some static analysis run for CI, but severity triage no
  consistent and false-positive rate unmanaged.
- **Level 3, Standardize:** Finding dem severity-weighted and CI gate on new critical and
  high-severity finding, across di organization.
- **Level 4, Manage:** False-positive rate dem actively tune, old backlog get documented,
  paced fix plan, and waiver visible and documented.
- **Level 5, Orchestrate:** Static analysis finding, complexity data, and hotspot data dem
  routinely cross-reference to prioritize investment, and di organization fit point to
  specific, measurable defect or security improvement wey trace to di programme.

## Tin to yarn about

1. Wetin be our current severity-weighted trend, and e dey improve or worsen?
2. How big our old finding backlog be, and we get deliberate plan to reduce am?
3. Wetin be our estimated false-positive rate for our noisiest finding category?
4. Engineer for our team currently trust or ignore our static analysis output?
5. Where static analysis finding converge wit complexity or hotspot data for our codebase?

## Main tin to carry go

- Track **severity-weighted trend**, no be raw finding count, wey join trivial and
  serious matter.
- Gate CI on **new finding wey enter**, no be whole historical backlog, to stop
  regression without demand impractical all-at-once fix.
- Actively manage **false-positive rate**; unmanaged noise destroy trust for di tool and
  make finding get ignored wholesale.
- Treat finding as **prompt for human review**, wit visible, documented waiver, no be
  automatic verdict or silent suppression.
- Cross-reference static analysis wit **complexity and hotspot data** (topik 4.1, 4.3)
  for converging, stronger prioritization evidence.

## Reference and more tin to read

- *Static Program Analysis*, by Anders Møller and Michael I. Schwartzbach (di
  theoretical and practical foundashon of static analysis technique).
- OWASP guidance on static application security testing (SAST), part of di wider OWASP
  Foundation resource on secure software development practice.
- *Refactoring: Improving the Design of Existing Code*, by Martin Fowler (di code smell
  catalogue wey plenty static analysis tooling draw from).
- *Working Effectively with Legacy Code*, by Michael Feathers (how to manage old backlog
  of quality matter for established codebase).
