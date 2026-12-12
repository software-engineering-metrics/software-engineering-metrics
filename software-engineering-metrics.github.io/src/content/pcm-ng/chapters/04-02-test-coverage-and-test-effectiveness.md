# 4.2 Test coverage and test effectiveness

## Overview and why e matter

**[Test coverage](https://en.wikipedia.org/wiki/Code_coverage)** measure di percentage of code wey test suite run: line coverage,
branch coverage, or di stricter path coverage. Na one of di most widely tracked
metric for dis whole book, cheap to compute, easy to show as one percentage, and
because of dat one of di most often gamed, for exactly di way topik 1.2 predict for
any metric wey turn target. Test suite fit get high coverage while e verify almost
notin meaningful, because coverage measure whether code run during test run, no be
whether di test really check say di code behave correct.

Dis gap between coverage and real test effectiveness no be small footnote; na di
central concern of dis topik. Test wey call function and assert notin about im
result increase coverage di same way like test wey verify di function behaviour
thoroughly across edge case. Di fix wey dis topik advise, **mutation testing**,
deliberately put small, artificial fault inside di code and check whether di test
suite really catch dem, na di direct ansa to dis gap, and dis topik treat am as
coverage necessary complement, no be optional extra.

For big team, coverage target often dem adopt across di organization as quality
gate, exactly di kind incentivized, high-visibility metric wey topik 1.2 warn say
dey exposed pass to gaming. Enterprise and gofament organization wey set blanket
coverage percentage requirement without paired effectiveness check dey, for real,
incentivize exactly di threshold-gaming pattern wey dis book describe: trivial test
wey dem write just to reach number, wit no matching improvement for real defect
prevention.

## Main prinsipol dem

- **Coverage measure execution, no be verification.** Line wey test run talk notin
  about whether di test check anytin meaningful about am.
- **Coverage target wit no effectiveness check na textbook Goodhart law setup**
  (topik 1.2): di number improve while real quality no improve.
- **Mutation testing na coverage necessary complement**, no be replacement; use
  both together.
- **Coverage more useful as floor pass as target to maximize.** Low number show
  truly untested code; to chase 100% often give small or negative return.
- **Critical-path coverage matter pass uniform, blanket coverage.** No all code get
  di same risk if e fail.

## Wetin we advise

### Use coverage to find untested code, no be as target to maximize

Treat coverage report mainly as map of wetin get no test at all, wey be truly useful
information, instead of as score to push toward 100%. Code wit zero coverage na real
gap worth to close; di extra value to push coverage from 85% to 95% usually far lower
and often no worth di effort, especially if dat effort produce low-value test just to
reach di higher number.

### Pair every coverage target wit mutation testing

**Mutation testing** tool automatically put small fault inside your code, flip
comparison operator, change boundary condition, and then run your test suite against
each mutated version. Test suite wey "kill" (fail against) most mutant really dey
verify behaviour; test suite wit high line coverage but low mutation-kill rate dey
run code without really check am. Dis pairing na di single most effective guardrail
against coverage-target gaming, and dis book advise am as standard practice, no be
advanced or optional technique.

### Prioritize coverage and mutation testing on critical path first

No all code carry equal risk. Payment-processing path, authentication check, or
data-migration script deserve far more serious testing pass administrative report
wey pipol rarely use. Instead of to chase uniform coverage across whole codebase,
identify your highest-risk, highest-consequence code path and concentrate both
coverage and mutation testing effort there first, and accept lower coverage on truly
low-risk code as deliberate, informed trade-off instead of oversight.

### Watch for di specific coverage-gaming pattern

Di most common way coverage dey get gamed, once e turn target, include: test wey call
function but no assert anytin meaningful about di result (topik 1.2 threshold gaming
wey apply to dis metric), to disable or delete test wey fail instead of to fix di
problem under am, and to commot hard-to-test code from coverage calculation entirely
instead of to address why e hard to test. From time to time audit sample of test
direct, read dia real assertion, instead of to trust coverage percentage alone.

### Set coverage floor, no be coverage ceiling, for your CI pipeline

Configure your build pipeline to fail if coverage drop below agreed floor for new
code, to stop regression, instead of to require every change to push di overall number
higher. Dis difference matter: floor protect against backsliding without create di same
endless upward pressure wey produce low-value test wey dem write just to push di number
small small.

## Trade-off: di good and di bad

| Approach | Good side | Bad side |
| --- | --- | --- |
| Coverage percentage alone | Cheap, simple, tooling widely support am | Easy to game; measure execution, no be verification |
| Coverage plus mutation testing | Verify say test really check behaviour, resist gaming | More expensive to compute; need tooling investment |
| Uniform coverage target across di codebase | Simple to talk and enforce | Waste effort on low-risk code; under-invest compare to risk somewhere else |
| Risk-based, critical-path-first coverage | Concentrate effort where e matter pass | Need judgement to correctly identify truly critical path |

Di main tension na **simplicity versus honesty**. One coverage percentage easy to report
and easy to set as target, but dat simplicity na exactly wetin make am so easy to game
once e turn incentivized number. Solve am by to accept di extra complexity of mutation
testing and risk-based prioritization as di cost of honest signal, and by to explain clear
to your team why lower overall coverage number, wey concentrate correct on critical path
and backed by strong mutation-kill rate, more valuable pass higher, more evenly spread but
less effectively verified one.

## Kweshon to discuss wit your team

1. **Wetin be our mutation-kill rate on our highest-risk code path, and how e compare to
   our coverage percentage on di same code?** Big gap between high coverage number and low
   mutation-kill rate na di clearest possible sign say coverage alone no dey tell you wetin
   you think e dey tell you.

2. **We don ever write test mainly to increase coverage number, wit small real thinking
   about wetin e suppose verify?** Be honest here; dis happen more often pass wetin team
   like to admit, especially under deadline pressure wen coverage gate dey block merge.

3. **Our coverage effort concentrate on our highest-risk code path, or e spread evenly no
   matter wetin go happen if dat code fail?** Map your current coverage distribution against
   honest risk assessment of your codebase and look for di mismatch.

4. **We don ever disable or delete failing test instead of to fix di problem under am wey e
   show?** Dis na one of di most damaging form of coverage gaming, because e actively commot
   real protection while di reported coverage number fit barely move.

5. **Our CI pipeline enforce coverage floor for new code, or e dey push for ceiling wey dey
   climb no matter di diminishing return?** Discuss whether your current gate design create
   di correct incentive, to protect against regression, or di wrong one, endless upward
   pressure wey reward low-value test padding.

6. **Which code for our codebase dem exclude from coverage calculation, and dat exclusion
   justified or e dey hide real testing gap?** Review your real exclusion configuration; e
   common for dis list to grow quietly over time without anybody revisit whether each
   exclusion still justified.

## How e be for different sector

**Startup.** Formal coverage target often no necessary dis early; focus test-writing effort
direct on your riskiest, most business-critical code path (usually payment or core-workflow
logic) instead of to chase blanket percentage across codebase wey still dey change quick and
fit get rewritten soon anyway.

**Small business.** Most CI platform report coverage automatically at small setup cost; use
am mainly to spot completely untested critical code instead of to chase specific target
percentage, and consider mutation testing only once you get engineering capacity to act on
wetin e show.

**Enterprise.** Blanket, organization-wide coverage target na common and costly mistake for
dis size, since e incentivize exactly di gaming wey dis topik describe across dozens of team
at once. Set risk-based coverage expectation wey differ by service importance, and invest for
mutation testing infrastructure for your highest-risk system specifically.

**Gofament.** Coverage requirement sometimes show for procurement or compliance document as
blunt, easy-to-specify proxy for quality assurance. Where possible, pair any coverage
percentage wey contract require wit mutation-testing or defect-based effectiveness
requirement, so di contract incentive no go accidentally reward exactly di low-value test
padding wey dis topik warn against.

## Eksampol dem

**Enterprise.** One e-commerce platform leadership don set company-wide 95% coverage
requirement for all new code, enforce as hard CI gate. Audit two years later, wey wave of
production defect for code wey supposedly well-tested trigger, find mutation-kill rate under
40% across plenty of di codebase: team don dey write test wey run code path without really
assert dia behaviour, just to satisfy di gate under deadline pressure. Di company replace di
blanket coverage requirement wit risk-tiered policy: strict coverage plus compulsory mutation
testing above 80% kill-rate threshold for payment and authentication code, and far lighter
coverage floor for low-risk internal tooling, wey both reduce wasted testing effort and
measurably improve defect rate for di truly critical path.

**Gofament.** One public health agency benefits-eligibility system don dey contractually
required to keep 90% test coverage under im development vendor agreement. Post-incident
review, after one serious eligibility-calculation defect wey don ship even though dem meet di
coverage requirement, find say di specific function wey cause am get im coverage entirely
through test wey call di function wit valid input but never test boundary condition or invalid
input, exactly where di defect happen. Di agency revised vendor contract now require
documented mutation-testing score beside coverage for any eligibility-calculation code, to
close di specific gap wey don allow compliant but ineffective testing to satisfy di contract.

## Business case: why, ROI, and TCO

Di return to pair coverage wit mutation testing na to catch di gap between apparent and real
test quality before e cost production defect. Di e-commerce eksampol above show di pattern
clear: coverage requirement alone don produce false sense of security wey wave of defect later
expose at far greater cost pass di mutation-testing investment wey for catch di gap earlier.

Di total cost of ownership include di computing cost of mutation testing, wey more expensive
to run pass simple coverage instrumentation and so usually dem keep am for critical-path code
instead of whole codebase, plus di engineering time to interpret and act on result. Dat cost
justified specifically for di highest-risk code, where di cost of undetected gap for test
effectiveness highest.

## Bad habit and trap dem

- **To treat coverage percentage as direct quality verdict:** e measure execution, no be
  verification.
- **To write test mainly to satisfy coverage gate:** e produce exactly di low-value,
  threshold-gaming pattern topik 1.2 warn against.
- **To disable or delete failing test instead of to fix di problem under am:** e commot real
  protection while e barely touch di reported number.
- **To apply uniform coverage target no matter code risk:** e waste effort on low-risk code
  and under-invest for truly critical path.
- **To grow exclusion list quietly over time:** e hide real testing gap behind technically
  correct but misleading coverage figure.
- **To chase coverage ceiling instead of coverage floor:** e create endless upward pressure
  wey reward test padding over real verification.

## Maturity model

- **Level 1, Initiate:** Coverage no dey measured, or e dey measured inconsistently wit no
  floor, target, or effectiveness check.
- **Level 2, Develop:** Coverage target dey and dem track am, but no mutation testing or
  risk-based prioritization dey inform how effort dey shared.
- **Level 3, Standardize:** Coverage floor dem enforce consistently for CI, wit risk-based
  prioritization wey direct where coverage effort concentrate.
- **Level 4, Manage:** Mutation testing run on critical-path code, wit tracked kill-rate
  threshold wey gats be met beside coverage, and exclusion list dem audit from time to time.
- **Level 5, Orchestrate:** Di organization fit point to specific defect reduction wey trace
  to mutation-testing-informed prioritization, and coverage and effectiveness data together
  direct inform testing investment decision.

## Tin to yarn about

1. Wetin be our mutation-kill rate on our single most critical code path, and we even know am?
2. We don ever write low-value test just to satisfy coverage gate?
3. Our current coverage effort concentrate where risk highest, or e spread evenly?
4. Which code currently dem exclude from coverage calculation, and dat exclusion still justified?
5. Mutation-testing investment on our highest-risk system go worth im computing cost?

## Main tin to carry go

- Test coverage measure **execution, no be verification**; covered line talk notin about
  whether dem check am meaningfully.
- Pair coverage wit **mutation testing** to verify say test really catch real fault, no be only
  say dem run di code.
- Concentrate testing effort on **critical, high-risk path** instead of to chase uniform
  coverage across whole codebase.
- Use coverage as **floor to protect against regression**, no be ceiling to maximize without
  end.
- Watch for di specific coverage-gaming pattern: **low-value test, disabled failing test, and
  exclusion list wey dey grow quietly**.

## Reference and more tin to read

- *Working Effectively with Legacy Code*, by Michael Feathers (test coverage strategy for
  existing, hard-to-test codebase).
- Jia, Yue, and Mark Harman, "An Analysis and Survey of the Development of Mutation Testing,"
  *IEEE Transactions on Software Engineering* (2011): comprehensive survey of mutation testing
  technique and dia effectiveness.
- *xUnit Test Patterns*, by Gerard Meszaros (test design pattern wey relevant to to write
  truly effective, no be only coverage-satisfying, test).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren, Jez Humble, and
  Gene Kim (di relationship between test practice and delivery performance).
