# 6.0 Introdukshon to Part 6: Reliability, Operations, and Security Metrics

Part 2 cover how change dey go from commit to production; dis part cover wetin
happen once e dey run dia, forever, under real condition wey di team no fit fully
control. Reliability, operations, and security metric na where software
engineering promise meet steady reality: no be "dis deploy succeed" but "dis
system dey continue to work, night after night, under load, under attack, and
under di strain of on-call rotation wey gats sustain for years, no be only for di
next incident."

Dis part four topik follow arrangement on purpose. Service level indicator and
objective (topik 6.1) establish di vocabulary and target-setting discipline wey
everytin else for dis part depend on. Incident metric (topik 6.2) measure wetin
happen wen dat target miss. On-call and capacity metric (topik 6.3) measure di
human and infrastructure cost to keep di target. Security and vulnerability
metric (topik 6.4) extend di same reliability discipline to different but close
related risk: no be "dis one go fail by imself" but "person go make am fail on
purpose." All four topik share dis book central discipline: name di metric, name
how e dey get gamed, and pair am wit di guardrail wey catch dat gaming.

For big team, dis part metric na where engineering promise turn contract and, for
gofament context, sometimes legal. Enterprise organization write service level
agreement against di metric wey topik 6.1 introduce, wit real money penalty if dem
miss dem; gofament organization run critical public infrastructure where
reliability or security failure carry consequence well beyond one company balance
sheet. Dis part treat dat weight seriously throughout.

## Topik dem for dis part

- **6.1 Service level indicators, objectives, and error budgets:** Di vocabulary and
  target-setting discipline wey dey under all of site reliability engineering, and
  how error budget turn reliability into spendable, manageable resource instead of
  absolute wey you no fit reach.
- **6.2 Incident metrics: detection, response, and recovery:** To measure how quick
  organization notice, respond to, and resolve failure, and di blameless discipline
  wey keep dat measurement honest.
- **6.3 On-call, capacity, and operational load metrics:** Di human and
  infrastructure cost to sustain reliability, and why on-call burden wey no
  sustainable eventually show as reliability problem itself.
- **6.4 Security and vulnerability management metrics:** To extend di same
  disciplined, guardrail-paired approach to security risk, from vulnerability
  discovery through fix.

## How dis topik dem connect

Topik 6.1 set di foundashon wey every later topik for dis part build on: without
clear service level objective, "how bad dis incident be" (topik 6.2) and "our
on-call load sustainable" (topik 6.3) no get shared reference point to measure
against. Topik 6.2 incident metric na, for real sense, di record of error-budget
spending wey topik 6.1 introduce; topik 6.3 measure di sustainability of di human
system wey responsible to keep dat spending inside budget; and topik 6.4 apply di
same target-and-budget thinking to security posture wey, if dem leave am
unmeasured, tend to get attention only reactively, after incident, instead of
early.

Dis part connect direct back to Part 2: DORA change failure rate and failed
deployment recovery time (both covered for topik 2.10) na, respectively, leading
indicator for and one instance of dis part incident metric. E also connect forward
to Part 8, where di dashboard and programme-maturity guidance draw heavy on dis
part error-budget model as worked eksampol of how to turn abstract goal
(reliability, security) into solid, trackable, non-absolute target wey team fit
really manage day to day.
