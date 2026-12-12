# 5.5 Return on investment for engineering initiatives

## Overview and why e matter

Dis topik close Part 5 by to join everytin wey di previous four topik measure,
quality, adoption, outcome, and cost, into di single financial framing wey
ultimately govern most big engineering investment decision: **[return on investment](https://en.wikipedia.org/wiki/Return_on_investment)
(ROI)**. Whether organization dey decide to fund platform modernization, big
refactoring effort, or new product line, somebody must eventually ansa di kweshon
for money terms: dis worth wetin e cost. Dis topik na about to ansa dat kweshon
honestly, using di metric wey dis book don already build, instead of either to
avoid di kweshon (wey give up influence over investment decision to pipol wey less
equipped to ansa am well) or to ansa am wit puffed-up, unsustainable case wey
spoil credibility wen e no hold.

Di discipline wey dis topik advise draw direct from topik 5.4 unit economics for
di cost side of di equation, and topik 5.3 outcome metric, wit dia honest treatment
of attribution uncertainty, for di benefit side. ROI case wey dem build dis way
necessary more modest and more hedged pass simple, attractive headline number, but
e get di decisive advantage wey dis book don stress throughout: e survive scrutiny,
and organization wey consistently build defendable ROI case earn more trust, and so
more autonomy, for future investment decision pass one wey sometimes over-promise.

For big team, ROI discipline na wetin separate engineering organization wey dem
treat as strategic partner from one wey dem treat as cost centre whose spending dem
only tolerate instead of to invest inside actively. Enterprise organization use
rigorous ROI case to compete successfully for capital against oda business
investment; gofament organization use di matching discipline, often reframed as
cost-benefit analysis, to secure and sustain public technology funding against
political and budget pressure wey get small patience for vague, unsupported
promise.

## Main prinsipol dem

- **Honest ROI case dem build from dis book oda metric**, no be invented separate;
  cost from topik 5.4, benefit from topik 5.1 through 5.3.
- **Total cost of ownership, no be only up-front cost, belong for di cost side.**
  Ongoing maintenance, support, and infrastructure cost compound over system
  lifetime.
- **Benefit estimate carry uncertainty; talk am clear** instead of to present one
  single, falsely precise number.
- **Negative or small ROI finding na legitimate, useful outcome.** Di discipline
  dey to inform decision honestly, no be to justify decision wey dem don already
  make.
- **Track real ROI after di fact, no be only projected case before.** Projection
  wey dem never check against reality teach organization notin.

## Wetin we advise

### Build di cost side from total cost of ownership, no be only up-front investment

Include no be only first development cost but di full **[total cost of ownership](https://en.wikipedia.org/wiki/Total_cost_of_ownership)
(TCO)**: ongoing maintenance, infrastructure (topik 5.4 unit economics direct
useful here), support, and di opportunity cost of engineering capacity wey di
initiative chop wey for fit go alternative work. Project wey look cheap based on
up-front cost alone fit dear over im full lifetime once you honestly account for
ongoing maintenance burden.

### Build di benefit side from documented, honest outcome evidence

Draw benefit estimate from di outcome-measurement discipline of topik 5.1 through
5.3: quality improvement wey turn into reduced incident and support cost, adoption
data wey turn into usage-driven value, and business outcome correlation wey dem
build wit di honest, confounder-checked cause-chain approach from topik 5.3. Avoid
to invent benefit estimate from first prinsipol or optimistic assumption wen real
measured or comparable historical data dey to ground am instead.

### Talk uncertainty clear, using range instead of one number

Present ROI estimate as range (conservative case and optimistic case) instead of
one single, falsely precise figure, and explain wetin drive di range: which specific
assumption, if e turn optimistic or pessimistic, go move di outcome most. Dis
mirror topik 1.6 statistics literacy prinsipol direct, apply to money projection,
and e protect di case credibility, since single point estimate wey turn out wrong
spoil trust far more pass well-explained range wey di real outcome fall inside.

### Treat negative or small finding as legitimate result

Build your ROI analysis process to truly fit conclude "dis one no worth am," and
treat dat conclusion, wen di evidence support am, as valuable outcome instead of
failure of di analysis. Organization wey dem know to only ever produce positive ROI
case, no matter di initiative, quickly lose credibility, because stakeholder rightly
guess say di analysis no really independent from di decision e suppose inform.

### Track real outcome against di projected case, and close di loop publicly

After initiative complete, or reach meaningful milestone, compare real measured
outcome against di original projected range, and publish dat comparison, including
where di projection wrong. Dis closing-the-loop discipline, similar to topik 3.7
advice for survey follow-up, na wetin build organization long-term
ROI-forecasting credibility and improve di accuracy of future estimate by to create
real, visible feedback loop.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Simple, single-number ROI claim | Sweet, easy to communicate | Falsely precise; weak to dey wrong and spoil credibility |
| Range-based ROI wit stated uncertainty | Defendable, survive scrutiny, honest about wetin drive di range | More complex to present; need more analytical effort |
| Up-front-cost-only analysis | Simple, quick to produce | Understate real cost by to commot ongoing maintenance and support burden |
| Full total-cost-of-ownership analysis | Correct, complete picture of real investment cost | Need more data gathering, especially for ongoing cost projection |

Di main tension na **persuasive simplicity versus defendable honesty**, di same
tension wey topik 5.3 name for outcome claim generally, now apply specifically to
di money case. Simple, confident single-number ROI claim easier to sell to
decision-maker for di moment, but honest, range-based case wit clear uncertainty
and full total-cost-of-ownership accounting na wetin really hold up over di life of
di investment and protect di organization credibility for di next case e need make.

## Kweshon to discuss wit your team

1. **For our last big engineering investment case, we account for total cost of
   ownership, or only up-front development cost?** Revisit di original case and check
   whether ongoing maintenance and infrastructure cost dey inside, and if no, estimate
   wetin dem for add.

2. **Our benefit estimate draw on documented, measured outcome evidence, or dem build
   am from optimistic assumption?** Trace di benefit side of recent case back to im
   real evidence source and assess honestly how grounded e really be.

3. **We don ever present ROI estimate as one number wen range for be more honest?**
   Discuss how di range for look for recent case, and which specific assumption drive
   di width of dat range.

4. **Our ROI analysis process don ever conclude say one initiative no worth to
   pursue, and how pipol receive dat conclusion?** If every past analysis conclude
   positive, discuss honestly whether e reflect truly sound initiative selection or a
   process wey only ever produce di ansa stakeholder wan hear.

5. **For one completed initiative, we ever go back and compare real outcome against
   di original projected case?** If no, pick one real, completed initiative and do
   dis comparison now as group exercise, no matter how uncomfortable di gap between
   projection and reality fit turn out.

6. **Wetin e go take to make our next big ROI case defendable under real, doubting
   scrutiny from person outside engineering?** Waka through your next planned case
   and identify di weakest link for im current evidence chain before e go
   decision-maker.

## How e be for different sector

**Startup.** Formal ROI analysis often less relevant pass simpler
survival-and-growth kweshon: dis investment help us reach di next milestone or
funding round. Still, apply di same honesty prinsipol, resist to puff up case to
justify decision wey team don already emotionally commit to, since investor scrutiny
go eventually apply di same doubt wey dis topik advise to apply inside first.

**Small business.** Keep ROI analysis proportionate to di size of decision; big,
multi-year platform investment deserve di full discipline wey dis topik advise, while
small tooling purchase no need di same rigour. Focus formal analysis effort on your
few biggest, most consequential decision.

**Enterprise.** ROI discipline for dis size na wetin decide whether engineering
compete successfully for capital against oda business investment wey get more
established financial-analysis tradition. Build di full total-cost-of-ownership and
range-based discipline wey dis topik advise as standard practice, and invest for di
closing-the-loop tracking wey build long-term forecasting credibility.

**Gofament.** Cost-benefit analysis, di public-sector equivalent of ROI, often be
formal, required part of budget justification, and honesty about uncertainty and
total cost of ownership especially important where finding fit face external audit or
legislative scrutiny. Analysis wey overstate benefit or understate cost, once dem
discover am, cause lasting damage to programme credibility wit im funding body.

## Eksampol dem

**Enterprise.** One logistics technology company engineering leadership propose big
investment to move old monolith go microservices architecture, first present one
single, optimistic ROI figure based mainly on projected deployment-frequency
improvement. One finance stakeholder doubting kweshon show say di case never account
for di big ongoing operational complexity and infrastructure cost wey di new
architecture go bring. Revised case, wey dem build wit full total cost of ownership
and range wey reflect both conservative and optimistic delivery-improvement
scenario, show more modest but still positive expected return, and most important, e
survive di finance team scrutiny and secure funding, where di original, overstated
case likely for no do am.

**Gofament.** One state gofament court-records digitization programme build im first
cost-benefit case around administrative cost saving alone, wit one single, precise ROI
figure. Independent budget office review find say di projection no account for
citizen-side time saving or reduced error rate for legal proceeding, benefit wey real
but dem commot because dem harder to quantify pass administrative cost. Revised
analysis include dis benefit wit clear stated range wey reflect di real measurement
uncertainty wey dey involved, produce stronger and, important, more defendable case
wey di budget office eventually approve, precisely because e transparent about wetin
e sabi and no sabi wit confidence.

## Business case: why, ROI, and TCO

Di return for rigorous ROI discipline na, in some way wey turn back on imself, di ROI
discipline own credibility: organization wey consistently build honest, defendable
case, including sometimes conclude say initiative no worth to pursue, earn greater
trust and so more autonomy for future investment decision pass one whose case pipol
dey view wit doubt because dem don over-promise before. Di logistics company eksampol
above show dis direct: di revised, more modest but honest case succeed where di puffed
original likely for fail under scrutiny.

Di total cost of ownership of dis discipline na di analytical effort to build full
total-cost-of-ownership cost estimate, ground benefit estimate inside real evidence,
talk uncertainty clear, and track real outcome after di fact. Dat effort truly more
work pass quick, confident single-number pitch, and e worth am specifically because
di alternative put di organization credibility at risk for every future case e need
make.

## Bad habit and trap dem

- **Up-front-cost-only analysis, wey commot total cost of ownership:** understate real
  investment cost, especially for long-lived system.
- **To invent benefit estimate from optimistic assumption instead of documented
  evidence:** e produce case wey no survive scrutiny.
- **To present one single, falsely precise ROI number instead of stated range:** e
  spoil credibility wen real outcome differ from di point estimate.
- **Analysis process wey only ever produce positive conclusion:** stakeholder rightly
  read am as evidence say di process no truly independent.
- **Never to track real outcome against di original projection:** e lose di feedback
  loop wey for improve future forecasting accuracy.
- **To build case to justify decision wey dem don already emotionally commit to,
  instead of to truly inform di decision:** di root cause of most puffed ROI case.

## Maturity model

- **Level 1, Initiate:** ROI case informal, no supported by documented evidence, and
  almost always conclude positive no matter di initiative.
- **Level 2, Develop:** Some case include cost and benefit estimate, but total cost of
  ownership no dey applied consistently and uncertainty rarely dem talk clear.
- **Level 3, Standardize:** ROI case consistently use full total cost of ownership,
  documented benefit evidence, and stated range wey reflect real uncertainty, across
  di organization.
- **Level 4, Manage:** Real outcome dem track against original projection after
  completion, and di comparison dem publish and use to improve future forecasting.
- **Level 5, Orchestrate:** Di organization get shown, multi-year track record of
  correct, honest ROI forecasting, including case wey correctly conclude say
  initiative no worth to pursue, and dis track record earn engineering trusted seat
  for strategic investment decision.

## Tin to yarn about

1. Wetin be our biggest current investment case, and e fit survive truly doubting scrutiny today?
2. We don ever track completed initiative real outcome against im original ROI projection?
3. Wetin our analysis process go need change to truly fit conclude "e no worth am"?
4. Which total-cost-of-ownership part most often dey miss from our current cost estimate?
5. Wetin be di single weakest evidence link for our next planned big investment case?

## Main tin to carry go

- Build ROI case from dis book **oda metric**, cost from unit economics (topik 5.4),
  benefit from documented outcome evidence (topik 5.1 through 5.3), no be from
  invented assumption.
- Include **total cost of ownership**, no be only up-front cost, and talk benefit
  estimate as **range wit clear uncertainty**, no be single, falsely precise number.
- Build process wey truly fit conclude say initiative **no worth to pursue**; analysis
  wey only ever produce positive conclusion no dey credible.
- **Track real outcome against di projection** after completion, and publish di
  comparison to build long-term forecasting credibility.
- Honest, defendable ROI discipline na wetin earn engineering **trusted seat** for
  strategic investment decision over time.

## Reference and more tin to read

- *How to Measure Anything*, by Douglas W. Hubbard (to quantify uncertain value and
  build defendable, range-based estimate).
- *Cloud FinOps*, by J.R. Storment and Mike Fuller (total cost of ownership discipline
  for cloud-based infrastructure investment).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren, Jez
  Humble, and Gene Kim (di research basis to connect delivery practice investment to
  business return).
- U.S. Office of Management and Budget Circular A-94, guidance on cost-benefit
  analysis for federal programmes (public-sector ROI discipline).
