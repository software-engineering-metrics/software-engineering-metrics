# 3.7 Developer experience surveys and DevEx metrics

## Overview and why e matter

Dis topik close Part 3 wit di practical mechanics wey make every earlier topik
self-report data trustworthy: how to design developer experience (DevEx) survey
wey produce real signal instead of popularity contest, and how to combine survey
data wit objective instrumentation into metric set wey organization fit really act
on. Every topik for dis part depend on one kind self-report, satisfaction and
well-being (topik 3.2) most direct, but performance, communication, and flow all
benefit from well-designed survey too, and badly designed survey spoil di value of
all of dem at once.

**Developer experience (DevEx)** na di wider, more recent framing wey don come out
around di same core idea wey SPACE formalize: engineer real, day-to-day experience
of to get work done, friction, tooling, cognitive load, feedback loop, na
measurable, improvable tin by imself, no be only soft culture matter. DevEx
research, especially di framework wey Abi Noda, Margaret-Anne Storey, Nicole
Forsgren, and Michaela Greiler propose, organize dis experience around three
dimension: feedback loop, cognitive load, and flow state, wey map close onto and
extend di SPACE dimension wey dis part don already cover deep.

For big team, di difference between survey wey produce trustworthy signal and one
wey produce noise or, worse, actively misleading data dey entirely for di design
detail wey dis topik cover: kweshon wording, response scale choice, sampling and
schedule, and how di result dey communicate back to respondent. Enterprise and
gofament organization wey dey run dis survey at scale, across thousands of
engineer, no fit afford to get am wrong, because faulty instrument at dat size
produce confidently wrong conclusion wey shape real resourcing decision.

## Main prinsipol dem

- **Survey design quality dey decide data trustworthiness far pass survey length or
  sophistication.** Short, well-designed survey beat long, badly designed one every
  time.
- **Response rate itself na signal**, no be only data-collection metric; rate wey
  dey drop often show trust for di process wey dey wear away.
- **Combine survey data wit objective instrumentation** wherever possible, follow
  topik 1.5 instrumentation prinsipol; use survey data specifically for wetin
  objective data no fit capture.
- **Close di loop wit respondent.** Survey wey never visibly lead to any change
  teach pipol to stop to take am serious.
- **DevEx and SPACE na complementary framing of di same concern under dem**, no be
  competing framework wey you gats choose between.

## Wetin we advise

### Design kweshon for clarity and avoid leading or double-barrelled wording

Write survey kweshon wey ask about exactly one tin, for plain language, without
embed assumption inside di kweshon itself. "How satisfied you be wit our tooling
and documentation?" na double-barrelled kweshon wey join two potentially very
different ansa into one confusing response. Split am into two separate kweshon.
Avoid leading wording like "how much our recent investment for tooling don improve
your experience?" wey assume say di improvement happen instead of to ask neutrally
whether e happen.

### Use consistent response scale and pilot new kweshon before wide rollout

Standardize on consistent response scale (five- or seven-point [Likert](https://en.wikipedia.org/wiki/Likert_scale) scale
common and well studied) across your survey instrument, so response comparable
across kweshon and across time. Pilot any new kweshon wit small group before you
roll am out across di organization, to catch unclear wording or unexpected
interpretation before e spoil full dataset.

### Treat response rate as diagnosis signal by imself

Track survey response rate over successive cycle, and treat rate wey dey drop as
warning sign worth to investigate direct, similar to di trust signal wey topik 3.2
discuss. Falling response rate often show survey tiredness, trust say result go
lead to action wey dey wear away, or growing suspicion say anonymity no truly
protected, any of dem deserve direct investigation instead of to dismiss am as just
data-collection wahala.

### Combine survey data wit objective DevEx instrumentation

Pair subjective survey response wit objective signal where e dey: build time, test
suite run time, local development environment setup time, and di flow-time and
interruption data from topik 3.6. Survey response wey talk say "our build too
slow" turn far more actionable wen you pair am wit di real measured build time
trend, and di combination catch case where perception and objective reality dey go
different way for either direction, worth to investigate by imself.

### Close di loop: publish result and visible follow-up action

After every survey cycle, publish honest summary of result, including result wey
leadership fit prefer no highlight, and commit publicly to at least one solid
action wey dem take in response. Survey wey produce no visible follow-up teach
respondent say dia honest input no matter, wey spoil both response rate and
response honesty for every cycle wey follow. Dis closing-the-loop discipline often
be di single biggest tin wey decide whether DevEx survey programme remain useful
over plenty year or slowly decay into box-ticking exercise.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Long, comprehensive survey | Rich, detailed data across plenty topik | Lower response rate, higher tiredness, more space for badly designed kweshon |
| Short, focused survey | Higher response rate, easier to design well | Less coverage; fit miss new matter outside di chosen focus |
| Survey data alone | Capture subjective experience direct | Weak to bias and no fit verify against objective reality |
| Survey combine wit objective instrumentation | Catch difference between perception and reality, more actionable | Need more data-integration effort |

Di main tension na **coverage versus response quality**. Longer, more comprehensive
survey capture more ground but spoil response rate and raise di risk say badly
designed kweshon go slip through; short, focused survey get beta-quality response
but risk to miss somtin important outside im scope. Solve am by to keep di core,
recurring survey short and well-piloted, and use occasional, clearly labelled
deep-dive survey for specific topik wey need more detailed exploration, instead of
to try cover everytin for every cycle.

## Kweshon to discuss wit your team

1. **We don ever pilot new survey kweshon wit small group before we roll am out wide,
   or new kweshon go straight to di full survey?** To skip di pilot step na common way
   unclear or double-barrelled kweshon dey end up spoil full dataset before anybody
   notice say di wording no clear.

2. **Wetin our response rate don do over di last several survey cycle, and we don
   investigate drop if one happen?** Treat dis trend as real signal worth to discuss,
   no be only data-collection wahala to mention in passing.

3. **We combine survey data wit any objective instrumentation, or subjective
   perception stand entirely by imself for our report?** Identify at least one place
   where to pair survey kweshon wit objective data, build time, deployment frequency,
   fit make di result more actionable.

4. **Which solid action we don take as direct, visible result of our last survey
   cycle, and we communicate dat action back to respondent?** If di honest ansa be
   "notin visible," dat gap likely dey already wear away trust for di instrument,
   whether or no be say e don show for response rate yet.

5. **Any of our current survey kweshon leading or double-barrelled, and we go notice
   if dem be?** Review your real current kweshon against dis specific test as group
   exercise.

6. **How our DevEx or SPACE survey data compare against objective signal wen di two
   seem to disagree, and wetin dat disagreement tell us?** Case where perception and
   objective data differ often more valuable for diagnosis pass case where dem agree,
   since di gap itself tell you somtin.

## How e be for different sector

**Startup.** Simple, very short pulse survey, sometimes just one or two kweshon, wey
dey run informally and often, usually reach for dis size, and formal instrument design
rigour matter less wen founder still fit yarn direct wit almost everybody regularly.

**Small business.** Free or cheap survey tool wit short, adapted kweshon set, wey run
quarterly, capture most of di value here without need special survey-design expertise.
Prioritize di closing-the-loop discipline over sophistication; even small team benefit
from to visibly act on wetin short survey show.

**Enterprise.** Survey design quality matter well well at scale, because faulty kweshon
or broken anonymity guarantee spoil data across thousands of respondent at once, and di
confidently wrong conclusion wey result fit misdirect big resourcing decision. Invest
for real survey-design expertise, or partner wit established DevEx measurement
platform, instead of to build ad hoc instrument inside.

**Gofament.** Response rate and trust especially fragile for organization where staff
fit already dey careful about how data dey use inside. Over-invest for transparent
anonymity guarantee and visible follow-up action specifically to build di trust wey make
honest response rate possible for context where doubt about data use fit already run
higher pass for typical private-sector setting.

## Eksampol dem

**Enterprise.** One software company first DevEx survey include kweshon wey ask
engineer to rate "satisfaction with tooling and process," double-barrelled kweshon wey
join two very different concern. Wen di combined score come back average, leadership no
fit talk whether di problem na tooling, process, or both, and first remediation effort
target di wrong area for two quarter. To split di kweshon for later revision show say di
tooling score actually strong and di process score poor, redirect investment toward to
simplify one heavy release-approval process, wey produce measurable satisfaction
improvement inside one quarter, unlike di earlier tooling-focused effort wey show small
effect.

**Gofament.** One national digital agency first DevEx survey get response rate under
30%, and internal review find say staff widely believe, correctly as e turn out, say
individual manager fit see who don and never respond, even though aggregate result suppose
be anonymous. Di agency move to truly independent, third-party survey platform wit
verified anonymity, communicate di change clear and repeatedly, and publish clear summary
of di previous cycle result together wit three solid action wey dem take in response.
Response rate rise pass 70% inside two cycle, and di agency leadership specifically give
credit to di combination of real anonymity and visible follow-up action as di reason
trust for di instrument recover.

## Business case: why, ROI, and TCO

Di return for well-designed DevEx survey programme na trustworthy, actionable data about
dimension, developer experience, wey otherwise remain invisible until e show as attrition
or delivery slowdown. Di software company eksampol above show di cost to get design wrong:
two quarter of misdirected remediation effort because one badly worded kweshon join two
different concern.

Di total cost of ownership include survey tooling, di design and piloting discipline wey
dis topik advise, and di ongoing commitment to close di loop wit visible follow-up action
every cycle. Dat commitment, pass any tooling cost, na wetin decide whether survey
programme remain useful for years or decay into box-ticking exercise wey dey produce data
wey dey get less trustworthy over time.

## Bad habit and trap dem

- **Double-barrelled or leading kweshon:** join different concern or bias response, and
  often pass undetected without piloting.
- **To skip di pilot step for new kweshon:** e let unclear wording spoil full-scale
  dataset.
- **To ignore response rate wey dey drop:** e miss important trust signal by imself.
- **Never to close di loop wit visible follow-up action:** e teach respondent say honest
  input no matter, and spoil future data quality.
- **To treat survey data as enough by imself, wit no objective support:** e miss case
  where perception and reality differ for either direction.
- **Weak or unverifiable anonymity guarantee:** di single fastest way to crash both
  response rate and response honesty.

## Maturity model

- **Level 1, Initiate:** Survey kweshon ad hoc and unpiloted, response rate no dey tracked
  as signal, and result rarely lead to visible action.
- **Level 2, Develop:** Some survey design discipline dey, but piloting no consistent and
  di loop no dey reliably closed wit respondent.
- **Level 3, Standardize:** Kweshon dem pilot before rollout, response rate dem track and
  investigate wen e drop, and result dem consistently publish wit at least one solid
  follow-up action.
- **Level 4, Manage:** Survey data dem systematically combine wit objective
  instrumentation, and difference between di two dem actively investigate as diagnosis
  signal.
- **Level 5, Orchestrate:** Di organization get mature, trusted, multi-year survey
  programme wit consistently high response rate, visible action from every cycle, and
  track record to catch and correct badly designed kweshon before dem spoil data.

## Tin to yarn about

1. Any current survey kweshon for our instrument don ever confuse or mislead respondent?
2. Wetin be di last solid action we take as direct result of survey data?
3. How we go know if our anonymity guarantee don break, even by accident?
4. Where our survey data agree or disagree wit objective instrumentation, and wetin dat tell us?
5. Wetin e go take to double our current response rate?

## Main tin to carry go

- Survey **design quality**, clear, single-idea, unbiased kweshon, matter pass length or
  sophistication.
- **Response rate na signal by imself**; investigate drop instead of to treat am as just
  wahala.
- **Combine survey data wit objective instrumentation** to catch difference between
  perception and reality.
- **Close di loop**: publish result and visible follow-up action every cycle, or trust for
  di instrument go wear away.
- **DevEx and SPACE dey complement each oda**, dem no be competing framing of di same
  concern for developer experience.

## Reference and more tin to read

- Noda, Abi, Margaret-Anne Storey, Nicole Forsgren, and Michaela Greiler,
  "DevEx: What Actually Drives Productivity," *ACM Queue* (2023): di DevEx
  framework of feedback loops, cognitive load, and flow state.
- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021).
- *Ask Your Developer: How to Harness the Power of Software Developers and
  Win in the 21st Century*, by Jeff Lawson (organization investment for
  developer experience).
- *Designing and Conducting Survey Research: A Comprehensive Guide*, by
  Louis M. Rea and Richard A. Parker (general survey-design methodology wey
  apply to DevEx instrument).
