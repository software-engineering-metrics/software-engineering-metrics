# 5.2 Feature adoption and usage metrics

## Overview and why e matter

**Feature adoption** measure whether di pipol wey dem build feature for really use
am, at wetin rate, and whether dat use last over time. E be, for very direct sense,
di reality check on everytin Part 2 to 4 of dis book measure: organization fit
deploy often, keep excellent developer experience, and ship perfectly tested code,
and still dey build tin wey nobody want. Adoption data na where engineering
organization find out whether im output connect to any real outcome at all, wey be
exactly di input-output-outcome difference wey topik 1.3 introduce apply to di most
solid case for dis book: specific feature wey don ship.

Dis topik central concern be say adoption data, pass almost any oda metric family
for dis book, easy to measure for way wey flatter instead of inform. Feature fit
show impressive first adoption purely from curiosity or forced exposure (popup wey
show whether user want am or no) while real, sustained value delivery, wey you
measure by whether pipol continue to use am once di newness don fade, tell
completely different story. To separate real adoption from temporary spike na dis
topik core technical challenge, and to get am wrong routinely make organization
celebrate feature wey quietly fail and abandon ones wey just dey start to find dia
audience.

For big team, feature adoption data na wetin make roadmap prioritization
evidence-based instead of to be driven by whoever advocate most persuasively for dia
own team work. Enterprise organization wey dey manage big product portfolio need
adoption data to identify which investment dey earn dia keep; gofament organization
wey dey build citizen-facing digital service need am to show say public investment
produce service wey pipol really dey use, no be only service wey technically dey.

## Main prinsipol dem

- **First adoption and sustained adoption na different signal.** Spike from
  curiosity or forced exposure no be di same as real, lasting value delivery.
- **Adoption suppose dey measured against di audience wey dem build am for**, no be
  against your whole user base anyhow.
- **Feature wit low adoption no automatically be failure.** E fit be say pipol no
  fit find am well, dem target am badly, or e just new; investigate before you
  conclude.
- **Retention of usage matter pass one single adoption snapshot.** Track whether
  pipol wey try feature continue to come back to am.
- **Adoption data dey exposed to gaming through forced exposure or dark pattern.**
  Number wey dem puff up by to make feature hard to avoid no be real signal.

## Wetin we advise

### Separate first trial from sustained retention

Track two separate number: di percentage of your target audience wey try feature at
least once (first adoption), and di percentage wey still dey use am after meaningful
period, such as four or eight weeks (retained adoption). Feature wit high first trial
and low retention suggest say discoverability work but di feature itself no deliver
enough value to keep pipol dey come back, very different diagnosis, and very
different fix, pass low first trial wit high retention, wey suggest truly valuable
feature wey not enough pipol know about.

### Define di target audience precise before you measure adoption

Adoption wey you measure against your whole user base fit mislead if feature dem
only ever mean for specific segment: feature for enterprise administrator wey you
measure against mostly individual-user base go always look like e get terrible
adoption, no matter how well e really serve di pipol e dem build for. Define di
intended audience clear before launch, and measure adoption against dat specific
denominator, no be your total user count.

### Investigate low adoption before you conclude say feature fail

Low adoption number get several possible cause wey call for very different response:
di feature truly no valuable, di feature valuable but hard to find (user no know say
e dey), di feature valuable but badly explained (user see am but no understand im
purpose), or di measurement window just too short for slower-adopting feature to
find im audience yet. Investigate which of dis apply before you decide whether to
invest more, redesign, or retire am.

### Watch for adoption wey forced exposure or [dark pattern](https://en.wikipedia.org/wiki/Dark_pattern) puff up

Adoption number wey dey driven by feature wey hard to avoid, intrusive onboarding
flow, popup wey user gats close, default wey hard to change, no dey measure real
value delivery, and to celebrate am as if e be repeat topik 1.2 substitution-gaming
pattern for product form. Pair raw adoption number wit satisfaction or Net
Promoter-style signal for di specific feature where possible, so forced exposure wey
no turn into real satisfaction go get catch instead of celebrated.

### Connect adoption trend back to specific product and engineering decision

Wen adoption unexpectedly rise or fall, trace di change back to specific decision,
UI change, change for default setting, marketing push, performance improvement or
drop, instead of to treat di movement as unexplained mystery. Dis connect adoption
data to actionable product and engineering learning, close di loop between specific
change and im measured effect on real usage.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| To measure against total user base | Simple, one denominator | Mislead for feature wey aim at specific segment |
| To measure against defined target audience | Fair, correct reflection of intended reach | Need deliberate audience definition before launch |
| First trial only | Quick signal, dey available shortly after launch | Miss whether di feature deliver lasting value |
| First trial plus retention | Separate curiosity from real value | Need to wait longer (weeks) before full picture come out |

Di main tension na **speed versus honesty**. First trial data dey available almost
immediately after launch and satisfy di organization pressure to report early result,
but e no fit separate curiosity or forced exposure from real, lasting value by imself.
Solve am by to report first trial data early and clearly labelled as preliminary,
while you commit publicly to follow-up retention read at fixed, predetermined
interval, so early excitement no go harden into unexamined success story before di
real signal don get time to come out.

## Kweshon to discuss wit your team

1. **For our most recently shipped feature, we know first trial and retained usage
   separately, or only one combined number?** If only combined number dey, dat gap
   hide exactly di curiosity-versus-value difference wey dis topik treat as central.

2. **Our target audience for dis feature dem define clear before launch, and we dey
   measure adoption against dat specific group?** Check whether your current adoption
   denominator match who di feature really dem build for, or whether e dey diluted
   because you measure am against broader population wey no concern am.

3. **For feature wit low adoption, we don investigate which of di several possible
   cause, low value, poor discoverability, poor explanation, not enough time, really
   apply?** Waka through dis specific diagnosis list for real, current low-adoption
   feature instead of to default to "e go be say e no valuable."

4. **Any part of our reported adoption number puff up by forced exposure, intrusive
   default, or popup wey you gats close, instead of real, voluntary use?** Be honest
   here; dis na common and easy pattern to fall inside, especially under pressure to
   show early positive result.

5. **Wen adoption for feature move well, we fit trace dat movement back to specific
   change wey we make?** If di ansa usually "we no sure," dat gap limit how much your
   organization fit really learn from im own adoption data over time.

6. **We pair adoption number wit any satisfaction signal for di same feature, or we
   only track raw usage?** High adoption number wey pair wit low satisfaction na
   warning sign wey raw usage alone go completely miss.

## How e be for different sector

**Startup.** Feature adoption often be di single most important signal wey young
company get, wey tie close to product-market fit itself. Track retention specifically,
no be only first trial, from di very first feature launch, since to separate real value
from early curiosity critical wen di company survival fit depend on to get dis
diagnosis correct.

**Small business.** Most analytics platform report basic usage data wit minimal setup;
di main discipline na to define your target audience clear before you measure, instead
of to report adoption against your whole customer base no matter who one specific
feature really dem build for.

**Enterprise.** Adoption data for dis size essential for fair, evidence-based roadmap
prioritization across big product portfolio, and di discipline to separate first trial
from sustained retention matter even more here, since big enough user base fit produce
impressive-looking first spike for almost any launch no matter di real value.

**Gofament.** Adoption of citizen-facing digital service na direct, solid measure of
whether public investment turn into real public benefit, and e often be far more
persuasive metric to oversight body pass delivery or activity count. Measure adoption
against di population wey di service really dem build to serve, and be honest about
barrier (digital literacy, access, awareness) wey fit explain low adoption beyond di
service own design.

## Eksampol dem

**Enterprise.** One project management software company launch new collaborative-editing
feature and celebrate impressive 60% first trial rate inside di first two weeks.
Follow-up retention read for eight weeks show say only 8% of dose first triers still dey
use di feature regularly, wey show say di high trial rate almost entirely come from one
prominent, hard-to-close onboarding tooltip instead of real, sustained interest.
Investigation of qualitative feedback from early triers wey don stop to use di feature
show specific, fixable usability problem, interaction pattern wey no make sense, wey
targeted redesign fix, and retained usage almost triple after di fix, though e never
come near di misleadingly high first trial number.

**Gofament.** One national employment service launch new online job-matching tool, first
report adoption against di agency whole registered user base, produce discouragingly low
percentage wey threaten di programme continued funding. Revised analysis, wey measure
adoption specifically against di part of registered user wey dey actively look for work
for di tool target industry, di real intended audience, show well higher and more correct
adoption rate. Combined wit targeted outreach campaign specifically to dat defined
audience, and later retention read wey show strong sustained use among adopter, di
programme secure continued funding based on di corrected, honestly targeted metric
instead of di misleadingly diluted original figure.

## Business case: why, ROI, and TCO

Di return for rigorous feature adoption measurement na evidence-based roadmap
investment: organization wey fit separate real, retained value from curiosity-driven
first trial fit confidently invest more for feature wey truly dey work and redirect
effort commot from ones wey no dey, instead of to chase misleading first spike or
abandon truly valuable but slow-to-find feature too early.

Di total cost of ownership mostly analytics instrumentation, usually already dey
available for most modern product analytics platform, plus di discipline to define
target audience clear and commit to follow-up retention read instead of to stop at
early, incomplete signal. Dat discipline cost small and prevent di far more expensive
mistake to misread either false success or false failure.

## Bad habit and trap dem

- **To report only first trial, never retention:** e no fit separate curiosity or forced
  exposure from real, lasting value.
- **To measure adoption against di wrong denominator:** e dilute or puff up di signal for
  feature wey aim at specific audience segment.
- **To conclude say feature fail without investigate di specific cause** of low
  adoption: risk to abandon truly valuable but poorly found or poorly timed feature.
- **To celebrate adoption wey forced exposure or dark pattern puff up:** product-side
  instance of topik 1.2 substitution gaming.
- **Never to trace adoption movement back to specific decision:** e limit organization
  learning from di organization own data.
- **To track usage without any paired satisfaction signal:** e miss di case where high
  usage dey together wit low real value or satisfaction.

## Maturity model

- **Level 1, Initiate:** Adoption no dey measured, or only one single, early, unretained
  trial number dem report.
- **Level 2, Develop:** Some adoption tracking dey, but target audience dem no define
  precise and retention dem measure inconsistently.
- **Level 3, Standardize:** First trial and retained adoption both dem track
  consistently against precisely defined target audience for every major feature.
- **Level 4, Manage:** Low-adoption feature dem systematically investigate for specific
  root cause before decision to redesign or retire; adoption dem pair wit satisfaction
  data.
- **Level 5, Orchestrate:** Adoption data direct and routinely inform roadmap
  prioritization and investment decision, and di organization fit trace specific adoption
  movement back to specific product and engineering decision wit confidence.

## Tin to yarn about

1. Which recent feature where our first trial and retained adoption tell very different story?
2. Our last feature target audience dem define precise before launch, or only after?
3. Which low-adoption feature deserve honest root-cause investigation before we decide im fate?
4. Any part of our current adoption report puff up by forced exposure?
5. Wetin e go show about our most-used feature if we pair adoption data wit satisfaction data?

## Main tin to carry go

- Separate **first trial from sustained retention**; spike from curiosity or forced
  exposure no be real, lasting value.
- Measure adoption against **precisely defined target audience**, no be broader user base
  wey no concern am.
- **Investigate di specific cause** of low adoption before you conclude say feature fail;
  several very different cause call for very different response.
- Watch for adoption **wey forced exposure or dark pattern puff up**, and pair adoption wit
  **satisfaction signal** to catch dis.
- **Trace adoption movement back to specific decision** to turn di data into real
  organization learning.

## Reference and more tin to read

- *Lean Analytics*, by Alistair Croll and Benjamin Yoskovitz (actionable versus vanity
  metric wey apply to product usage data).
- *Continuous Discovery Habits*, by Teresa Torres (to connect product decision to customer
  outcome evidence, including adoption data).
- *Hooked: How to Build Habit-Forming Products*, by Nir Eyal (retention and habit
  formation, and di ethical line between real value and dark pattern).
- *Measure What Matters*, by John Doerr (outcome-based goal setting wey apply to adoption
  target-setting).
