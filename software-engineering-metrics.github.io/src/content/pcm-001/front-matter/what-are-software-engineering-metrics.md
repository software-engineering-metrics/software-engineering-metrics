# Wetin be software engineering metrics?

[Software engineering metrics](https://en.wikipedia.org/wiki/Software_metric)
na number measure wey dem use to evaluate, track, and improve di quality,
efficiency, and impact of software development process, product, and
team. Wen dem do am well, dem work as system diagnosis tool: dem uncover
operations bottleneck, justify technical debt fix, and align
engineering activity wit solid business outcome. Wen dem do am badly, dem
twist behaviour, spoil trust, and reward exactly di wrong tin.

Dis book dey because most team dey reach for metric before dem don
decide wetin metric dey *for*. Dashboard fill up wit everytin wey
easy to count, leadership team start to ask "dis number dey up or down,"
and inside one quarter di team dey optimize di number instead of di outcome
wey e suppose represent. Dat failure get name,
[Goodhart's law](https://en.wikipedia.org/wiki/Goodhart%27s_law): wen
measure turn target, e stop to be good measure. Every topik for
dis book dem write wit dat law dey stand behind am.

## Di two foundashon framework

Di industry don mostly gather around two research-backed framework to
measure engineering delivery and team health.

**[DORA metrics](https://dora.dev/guides/dora-metrics/)** (from di DevOps
Research and Assessment programme) measure system throughput and stability:
deployment frequency, lead time for changes, change failure rate, and failed
deployment recovery time. Part 2 of dis book cover all four inside
one dedicated reference topik, beside di Flow Framework wey e use to
organize delivery and flow metric more widely, because DORA measure
pipeline mechanics well but e no talk anytin about which kind value dey move
through di pipeline.

**Di [SPACE framework](https://queue.acm.org/detail.cfm?id=3454124)**,
wey researcher for Microsoft, GitHub, and di University of Victoria create,
balance raw throughput wit developer experience across five
dimension: satisfaction and well-being, performance, activity, communication
and collaboration, and efficiency and flow. Part 3 cover am deeply.

Pass dis two framework, team dey track local metric wey dem group by domain:
code and quality metric (Part 4), product and business metric (Part 5), and
reliability, operations, and security metric (Part 6). Part 7 address
shift wey don already dey happen: generative AI tool don make raw code output almost
free, wey mean say several metric wey dis industry don rely on for ten year no
longer mean wetin dem use to.

## Who dis book dey for

Di main audience na di pipol wey choose wetin team dey measure and why:
engineering leader, staff and principal engineer, platform and DevOps
team, and programme and product manager wey dey build metrics dashboard or
scorecard for di first time, or dey repair one wey don start to twist
behaviour. Di second audience na any engineer wey wan understand why
dia organization dey track wetin e dey track, and how to push back wen dem dey
misuse metric.

## How to read am

Start here, den read di [introdukshon](introduction.md) for how dem
arrange di book, or jump straight go di [table of contents](table-of-contents.md).
Each topik stand on im own: e talk im prinsipol first, give
solid advice, name how di metric wey e cover dey get gamed, and end
wit maturity model, kweshon to discuss, and reference. You no need
read di book from cover to cover to use am.
