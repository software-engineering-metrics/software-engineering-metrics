# 4.5 Technical debt measurement

## Overview and why e matter

**[Technical debt](https://en.wikipedia.org/wiki/Technical_debt)**, metaphor wey Ward Cunningham create, describe di piled-up cost
of past shortcut, quick-quick decision wey ship somtin sooner but leave di codebase
harder to change afterward, di same way wey money debt let you spend now at di cost
of interest later. Every codebase carry some technical debt, and dat no
automatically mean failure; di metaphor real value be say e frame debt as
manageable trade-off instead of either shameful secret or permanent burden wey you
no fit avoid. Dis topik na about to make dat trade-off visible and manageable
through measurement, instead of to leave am as vague, forever-pushed-aside worry
wey every engineer dey feel but nobody fit act on wit evidence.

Di topik dem before dis one, complexity (4.1), coverage (4.2), churn and hotspot
(4.3), and static analysis (4.4), each surface one face of technical debt. Dis
topik job na synthesis: to turn dat separate signal, plus item wey never show for
any automated scan (undocumented architecture shortcut, migration wey dem push back
on purpose), into one, prioritized, visible backlog wey compete fairly for
investment against feature work, instead of to lose dat competition by default just
because e no get metric join am and no advocate for planning meeting.

For big team, unmanaged technical debt compound for way wey truly dangerous and
easy to underestimate: each new shortcut make di next change small harder, wey
create pressure for more shortcut, wey compound further. Enterprise and gofament
organization wey dey maintain system over plenty year dey especially exposed to
dis compounding effect, and dis topik central advice, visible, quantified,
prioritized debt backlog, na di system wey let organization really manage di
trade-off on purpose instead of to drift inside crisis.

## Main prinsipol dem

- **Technical debt na deliberate metaphor for manageable trade-off, no be shameful
  secret.** Some debt, wey you take on knowingly, na reasonable business decision.
- **Unmeasured debt lose di prioritization competition against feature work by
  default,** no be because e matter less, but because e no get visible advocate.
- **Quantify debt in term wey decision-maker fit weigh: cost to fix versus cost to
  carry am.** Vague claim say "di code messy" rarely compete well against solid
  feature request.
- **Debt dey compound.** Each new shortcut make future change small harder, and dat
  effect speed up if you leave am unmanaged.
- **No all debt suppose dey paid down.** Some worth to carry forever if di cost to
  fix am pass di cost to live wit am.

## Wetin we advise

### Build visible, single technical debt backlog

Join di signal from dis part earlier topik, complexity outlier, low
mutation-kill-rate area, hotspot, unresolved static analysis finding, together wit
debt item wey only human fit identify (architecture shortcut, dependency upgrade
wey dem push back, undocumented workaround), into one visible backlog, tracked wit
di same rigour and visibility as your feature backlog. Debt wey live only inside
individual engineer memory or scattered code comment practically no dey for
prioritization purpose.

### Quantify each debt item cost and im carrying cost

For each item, estimate two figure: di cost to fix am (engineering time, risk of di
fix itself) and di cost to carry am unfixed (how much slower related work dey go,
how much extra defect risk e carry, how much e block oda work). Dis framing, wey dem
borrow direct from di money debt metaphor own logic, give decision-maker real basis
to compare am against feature work cost and expected value, instead of abstract,
unquantified complaint.

### Prioritize using impact, no be age or loudest advocate

Rank debt item by dia combination of carrying cost and how often di affected code dey
touched (topik 4.3 churn data direct useful here): item for rarely changed corner of
codebase, no matter how unpleasant, matter far less pass one wey sit direct for di
path of your most active development. Resist to prioritize by which item don stay
for di backlog longest or which engineer advocate for am most persistently, neither
of dem reliably correlate wit real business impact.

### Set aside dedicated, protected capacity for debt fix

Debt backlog wey gats compete item by item against every incoming feature request
for every planning cycle tend to lose consistently, because feature work usually get
clearer, more immediate business champion. Set aside protected percentage of
engineering capacity, common pattern na somewhere between 10% and 20%, specifically
for debt fix, decided ahead instead of negotiated fresh every sprint, so debt paydown
happen as matter of course instead of only after crisis.

### Accept some debt as permanent, and talk am clear

No every item belong on active fix plan. Where di cost to fix truly pass di cost to
carry item forever, especially for code for stable, rarely touched, soon-to-retire
system, document dat decision clear and move di item to deliberately deprioritized
category instead of to let am sit forever on active backlog where im continued
presence quietly imply work wey never go happen.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| No formal debt tracking | No overhead | Debt lose di prioritization competition by default; compound invisibly |
| Informal, ad hoc debt awareness | Low overhead, some visibility | No consistent; depend on individual memory and advocacy |
| Formal, quantified debt backlog | Compete fairly for investment; allow informed trade-off | Need ongoing maintenance and quantification discipline |
| Protected, dedicated fix capacity | Make sure paydown happen consistently, no be only reactively | Reduce capacity wey dey for feature work for short term |

Di main tension na **immediate delivery pressure versus long-term maintainability**.
Feature work almost always get clearer, more immediate business champion pass debt fix,
wey create structural pressure for debt to lose every individual prioritization
decision even wen im total cost high. Solve am by to commot debt fix from di
item-by-item competition entirely through protected, pre-allocated capacity, so di
trade-off dem decide on purpose and ahead instead of to re-argue, and usually lose,
for every single planning cycle.

## Kweshon to discuss wit your team

1. **We get single, visible technical debt backlog, or debt awareness mostly live
   inside individual engineer head?** If di honest ansa na di second one, dat na di
   single biggest gap wey dis topik advise to close first.

2. **For our top debt item, we fit talk im cost to fix and im cost to carry in term
   specific enough to compare fairly against feature request?** If no, practise dis
   quantification together as group exercise using real, current item.

3. **Which percentage of our engineering capacity really go toward debt fix, and dat
   percentage dem decide on purpose or na just whatever survive after dem allocate
   feature work?** Look your real recent sprint and calculate di real number instead
   of to depend on impression.

4. **Our debt backlog prioritized by real business impact, or by whichever item dem
   raise most persistently or e don stay longest?** Cross-reference your current
   prioritization against churn data (topik 4.3) and see whether di two align.

5. **Which debt item we suppose accept clear as permanent, instead of to let am sit
   forever on active backlog?** Identify at least one real item where di cost to fix
   truly pass di cost to carry, and discuss to move am to clearly deprioritized
   status.

6. **How our debt backlog don change over di last year, growing, shrinking, or flat,
   and dat trend match our intuition?** Track dis over time instead of only to look
   one snapshot; di trend often more informative pass di absolute size at any moment.

## How e be for different sector

**Startup.** Deliberate, informed debt often be reasonable strategy at dis stage: to
ship fast to test hypothesis, wit clear plan to revisit specific shortcut if di
product prove out, na legitimate trade, no be failure. Di risk na to lose track of
which shortcut deliberate and reversible versus which don quietly turn permanent,
unexamined liability as di codebase grow.

**Small business.** Simple, shared list, even informal one, wey name your known
shortcut and dia rough cost to fix usually reach for dis size. Di main discipline
worth to adopt na to revisit dat list from time to time instead of to let am pile up
quietly and turn invisible because pipol don get used to am.

**Enterprise.** Protected, pre-allocated fix capacity matter pass here, since di
individual prioritization competition between debt and feature work reliably favour
feature across dozens of team at once without structural counterweight. Standardize
debt quantification practice across di organization so debt item fit compare fairly
across team for portfolio-level investment decision.

**Gofament.** Long-lived system pile up debt over year or decade of incremental,
individually reasonable requirement change, often without any formal debt tracking at
all until crisis force di matter. Quantified, visible debt backlog na truly persuasive
tool to justify modernization budget to oversight body, since e turn vague "di system
old" claim into specific, costed case for investment.

## Eksampol dem

**Enterprise.** One telecommunications company billing platform don pile up over one
decade of informally acknowledged but never formally tracked technical debt, wit
engineer dey routinely talk "di billing engine na mess" for retrospective wit no
follow-through. New engineering director require every team to build quantified debt
backlog, estimate fix cost and carrying cost for each item, and set aside fixed 15% of
engineering capacity for debt fix going forward. Inside one year, di top five
highest-carrying-cost item, wey represent small fraction of di total backlog by count,
don resolve, and change failure rate (topik 2.10) for billing-related deploy measurably
improve, wey show di bigger-than-size impact to target highest-carrying-cost item
first instead of to work through di backlog for any order.

**Gofament.** One national statistics agency core data-processing system, wey dem
originally build over twenty years before, never get formal debt assessment even though
staff widely informally acknowledge say big part fragile and poorly understood.
Structured debt assessment, wey combine static analysis finding, hotspot data, and
interview wit di few remaining engineer wey understand di oldest component, produce
quantified, prioritized backlog wey direct support multi-year modernization budget
request. Most important, di assessment also clearly identify several stable, rarely
touched legacy component as reasonable to leave unchanged, avoid unnecessarily wide and
expensive full-system rewrite for favour of targeted investment for di specific area wey
di data show carry di highest ongoing cost.

## Business case: why, ROI, and TCO

Di return to manage technical debt on purpose na compounding cost wey you avoid: each
unaddressed shortcut make future change small harder, and dat effect speed up without
intervention, eventually produce codebase so fragile say even simple change turn slow
and risky. Di telecommunications eksampol above show di return for real: to target
small number of di highest-carrying-cost item produce measurable delivery and quality
improvement, bigger pass di small fraction of di total backlog wey dat item represent.

Di total cost of ownership na di protected capacity wey you set aside for fix, usually
10% to 20% of engineering time, wey be real, visible cost wey compete wit feature
velocity for short term. Dat cost worth to pay because di alternative, unmanaged,
compounding debt, eventually cost far more in slow delivery and high defect rate across
di whole codebase, no be only di specific item wey dem leave unaddressed.

## Bad habit and trap dem

- **No visible, tracked debt backlog:** debt lose di prioritization competition by
  default and compound invisibly.
- **Vague, unquantified debt claim:** rarely compete well against solid, quantified
  feature request for planning.
- **To prioritize debt by age or advocacy volume instead of impact:** misdirect limited
  fix capacity.
- **No protected capacity for fix:** debt paydown only happen reactively, after crisis,
  instead of as routine, deliberate practice.
- **To treat all debt as equally worth to fix:** waste effort on low-impact item while
  high-carrying-cost item remain unaddressed.
- **To let debt sit forever on active backlog without ever decide say e permanent:**
  imply future work wey never go happen and clutter real prioritization.

## Maturity model

- **Level 1, Initiate:** Technical debt dem discuss informally, wit no tracked backlog
  and no quantification; e consistently lose to feature work.
- **Level 2, Develop:** Some team track debt informally, but no consistent
  quantification, cross-team visibility, or protected fix capacity.
- **Level 3, Standardize:** Visible, quantified debt backlog dey across di organization,
  wit protected fix capacity wey dem set aside consistently.
- **Level 4, Manage:** Debt item dem prioritize by measured impact (carrying cost
  combined wit churn), and permanently accepted debt dem document clear instead of to
  leave am unclear.
- **Level 5, Orchestrate:** Di organization fit point to specific, measurable delivery or
  quality improvement wey trace to targeted debt fix, and debt management na routine,
  trusted input to engineering investment decision beside feature work.

## Tin to yarn about

1. Wetin be our single highest-carrying-cost debt item right now, and we fit quantify am?
2. Which percentage of our capacity really go to debt fix today?
3. Which debt item we suppose accept clear as permanent instead of to leave am unclear on our backlog?
4. Our debt backlog don grow, shrink, or remain flat over di last year?
5. Wetin quantified debt assessment go show wey our current informal awareness dey miss?

## Main tin to carry go

- Technical debt na **manageable trade-off, no be shameful secret**; quantify am instead of
  to leave am as vague, forever-pushed-aside matter.
- **Quantify cost to fix versus cost to carry** for each item so e compete fairly against
  feature work.
- **Prioritize by impact** (carrying cost combined wit churn), no be by age or advocacy
  volume.
- Set aside **protected, dedicated fix capacity**, decided ahead, since debt otherwise
  reliably lose item-by-item competition against feature work.
- **Clearly accept some debt as permanent** where di cost to fix pass di cost to carry,
  instead of to leave am unclear on active backlog.

## Reference and more tin to read

- Cunningham, Ward, "The WyCash Portfolio Management System" (OOPSLA experience report,
  1992): di origin of di technical debt metaphor.
- *Managing Technical Debt: Reducing Friction in Software Development*, by Philippe
  Kruchten, Robert Nord, and Ipek Ozkaya (comprehensive treatment of technical debt
  measurement and management).
- *Refactoring: Improving the Design of Existing Code*, by Martin Fowler (di fix
  technique wey debt backlog ultimately draw from).
- *Your Code as a Crime Scene*, by Adam Tornhill (hotspot analysis as input to debt
  prioritization, topik 4.3).
