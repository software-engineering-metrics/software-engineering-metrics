# Introdukshon

Dis book na working guide to measure [software engineering](https://en.wikipedia.org/wiki/Software_engineering)
well, for team wey range from five-pesin startup to enterprise wit thousands of engineer
or gofament agency wey dey report against statutory performance
framework. E dey because most metrics advice na either framework
summary wit no operations detail, or tool vendor feature list. Dis book
try no be either one: e get opinion about wetin to measure, e talk clear
how each metric dey get gamed, and e practical about how to run metrics
programme wey team trust instead of fear.

## Who dis book dey for

Di main audience na di pipol wey choose wetin organization dey measure:
engineering leader, staff and principal engineer, platform and DevOps
team, and programme and product manager. Di second audience na any
engineer wey wan understand di reason behind dashboard wey dem
ask am to move, and how to challenge metric wey don stop to serve im
purpose. You no need read am from cover to cover. Each topik stand on
im own, talk im prinsipol first, and end wit practical tin to carry go,
maturity model, and reference.

## How dem arrange di book

Dem divide di book into **part** (whole number) and **topik**
(decimal). Topik **N.0** introduce each part and explain how im
topik dem connect; topik **N.1, N.2, …** cover di topik deeply.

- **Part 1, Foundations of Measurement:** why to measure at all, Goodhart's law
  and di psychology of gaming, to choose outcome pass output, governance and
  ownership, data source, and di statistics sense wey every metrics
  programme need.
- **Part 2, Flow Metrics:** di Flow Framework, im flow item and five flow
  metric, cycle time, queueing theory, classical Lean value stream
  metric, pull request and code review metric, and di DORA framework as
  reference topik.
- **Part 3, Developer Experience and the SPACE Framework:** di SPACE
  framework and im five dimension, and how to run developer experience
  survey without am to turn popularity contest.
- **Part 4, Code and Quality Metrics:** complexity, test coverage and
  effectiveness, churn and hotspot, static analysis, technical debt, and
  documentation.
- **Part 5, Product and Business Metrics:** escaped defect, feature
  adoption, customer and business outcome, unit economics, and return on
  investment.
- **Part 6, Reliability, Operations, and Security Metrics:** SLI, SLO, and
  error budget, incident metric, on-call and capacity, and security and
  vulnerability metric.
- **Part 7, Metrics in the Age of AI:** di generative AI paradigm shift, how
  to measure AI-assisted development, di risk of metric inflation, and why
  outcome telemetry turn di north star as output dey cheap.
- **Part 8, Building a Metrics Program:** to design dashboard, build versus
  buy, to roll out metric without breed fear, maturity model, and
  small-small adoption roadmap.
- **Part 9, Appendices:** glossary, metric definition and formula
  reference, checklist, template, maturity self-assessment, reference, and
  index.

## Prinsipol wey guide am

Eight prinsipol form di backbone of di book:

1. **Measure wey turn target stop to be good measure.** Design
   against Goodhart's law from di start, no be after di twisting don show.
2. **Outcome pass output pass activity.** Weigh every metric set toward
   wetin change for di customer or di business, no be wetin di team produce
   or how busy dem be.
3. **Every incentivized metric need guardrail.** Pair speed wit quality,
   throughput wit stability, and never chase one number alone.
4. **Measure system, no be pipol.** Metric wey put blame on one person spoil
   trust and invite gaming; metric wey show system constraint invite
   improvement.
5. **Prefer instrumentation pass self-report where you fit get am, and
   self-report where you no fit.** Deployment count come from di pipeline;
   satisfaction come from to ask.
6. **Metric earn im keep or e get retired.** Every tile on dashboard
   cost attention. Trim am on purpose.
7. **Definition matter pass dashboard.** Two team wey calculate "lead
   time" different go spend more time to argue about di number pass to
   act on am.
8. **Generative AI na reason to re-examine, no be only to re-baseline.** Wen
   output dey cheap, metric wey dem build around output volume need new guardrail,
   no be only new target.

## Theme wey cut across

[Goodhart's law](https://en.wikipedia.org/wiki/Goodhart%27s_law) na di one
theme wey run through every part of dis book, no be only topik 1.2. Every
metric-family topik talk how di metric wey e cover dey get gamed and which
guardrail catch am. Gofament and enterprise reporting obligation,
where metric fit carry statutory or contract weight, dem treat am as
design input throughout, no be after-thought wey dem lock inside one topik.

## How to use am

Adopt am small small; no big-bang dashboard on top team wey never
get one before. Start where di pain big pass, use each topik maturity model
to locate yourself honest, and let di adoption roadmap (topik 8.5)
arrange di work. Di goal no be wall of chart. Na organization
wey fit tell, wit evidence, whether wetin e dey do dey work, and wey
trust im own number enough to act on dem.
