# ఈ ప్రాజెక్ట్ గురించి

పుస్తక ప్రాజెక్ట్ డాక్యుమెంటేషన్: అది ఎలా కూర్చబడింది, ఎలా నిర్మించి తనిఖీ చేయాలి, సత్య
మూలం ఎక్కడ ఉంది. పుస్తకం కోసమైతే, [విషయసూచిక](../index.md) చూడండి.

## ప్రాజెక్ట్ పటం

- **పుస్తకం:** `locales/` కింద నాలుగు localeలలో ప్రచురితం;
  [spec/locales.md](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md)
  చూడండి. ఈ locale, `en-gb-oxendict/topics/` (63 ఫైళ్లు),
  `en-gb-oxendict/front-matter/`, భాగం 9 అనుబంధాలు చేతితో రాసిన మూలం; `en-001`,
  `en-gb`, `en-us` దాని నుంచి ఉత్పన్నమవుతాయి.
- **సత్య మూలం:** repository మూలంలో `spec/` (సైట్‌లో ప్రచురించబడదు). నిర్మాణం
  `spec/structure.md`లో, రచన నియమాలు `spec/conventions.md`లో, spelling
  `spec/oxford-spelling.md`లో ప్రకటించబడ్డాయి. మిగతావన్నీ సరిపోలేలా నిర్మించబడతాయి.
- **సాధనాలు:** `tools/localize.py` మిగతా మూడు localeలను ఉత్పన్నం చేస్తుంది;
  `tools/gen_nav.py` నావిగేషన్ సృష్టిస్తుంది; `tests/validate.py` specను అమలు
  చేస్తుంది; `justfile` వాటిని కలుపుతుంది.
- **సహకారుల మార్గదర్శకం:** repository మూలంలో
  [`AGENTS.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/AGENTS.md),
  [సహకార విభాగం](../contributing/index.md)లోని మార్గదర్శులు.

## నిర్మాణం, తనిఖీ

ధృవీకరణ సమితి ఇతర ఆధారితతలు, నెట్‌వర్క్ యాక్సెస్ లేకుండా Python 3పై నడుస్తుంది.
పనులు [just](https://github.com/casey/just) ద్వారా నడుస్తాయి.

```sh
just test    # validate structure, style, links, and spec-vs-disk
just nav     # regenerate the generated navigation files
just check   # nav, then test
just stats   # topic and word counts
```

ఈ repository పుస్తక విషయం, వివరణను కలిగి ఉంటుంది. విడిగా ఉన్న
[`software-engineering-metrics.github.io`](https://github.com/software-engineering-metrics/software-engineering-metrics.github.io)
repository దీనిని వెబ్‌సైట్‌గా రూపొందిస్తుంది.

## ఇక్కడ వివరణ నడిపే అభివృద్ధి ఎలా పనిచేస్తుంది

వివరణ ముందు వస్తుంది. `spec/structure.md` ఏ అంశాలు ఉన్నాయో, వాటి సంఖ్యాక్రమం ఎలాగో
చెబుతుంది. `spec/conventions.md` అవి ఎలా రాయాలో చెబుతుంది. అంశాలు రెండింటినీ
తీర్చేలా రాయబడతాయి. `tools/gen_nav.py` అంశాల నుంచి నావిగేషన్ ఉత్పన్నం చేస్తుంది,
`tests/validate.py` ఫలితాన్ని తిరిగి specతో తనిఖీ చేస్తుంది. అంశాలు, spec ఎప్పుడైనా
విభేదిస్తే, పరీక్షలు విఫలమవుతాయి, వాటిని తిరిగి సమలేఖనంలోకి తేవడానికి అదే సంకేతం.

ఇది దారితప్పడాన్ని బయట ఉంచుతుంది: spec, అంశాలు, ఉత్పన్నమైన నావిగేషన్, పరీక్షలు అన్నీ
అంగీకరించినప్పుడే మార్పు "పూర్తయింది".

## తెలుసుకోదగిన రూపకల్పన నిర్ణయాలు

- **చదునైన, దశాంశ సంఖ్యల అంశాలు.** ఫైళ్లు
  `locales/<locale>/topics/PP-CC-slug.md`, ప్రతి localeలో అదే slug. భాగం పూర్ణ
  సంఖ్య; అంశం దశాంశం; N.0 భాగ పరిచయం. ఇది స్థిర గుర్తింపులను ఉంచి, డైరెక్టరీ చెట్టు
  లేకుండా సాధనాలు క్రమబద్ధం, గుంపు చేయడానికి వీలిస్తుంది.
- **ఒక చేతితో రాసిన locale, మూడు ఉత్పన్నమైనవి.** `en-gb-oxendict` చాలా అంతర్జాతీయ
  ప్రమాణ సంస్థల house style అయిన Oxford spelling (`spec/oxford-spelling.md`
  చూడండి); `en-001`, `en-gb`, `en-us` దాని నుంచి యాంత్రికంగా ఉత్పన్నమవుతాయి,
  కాబట్టి అనువాదం మూలం నుంచి ఎన్నడూ దారితప్పదు.
- **ఉత్పన్నమైన నావిగేషన్.** విషయసూచిక, contents పేజీ, విషయ సూచిక ఉత్పన్నమవుతాయి,
  కాబట్టి అంశాల నుంచి ఎన్నడూ దారితప్పవు.
- **Offline, ఆధారితతలు లేని పరీక్షలు.** సమితి standard library మాత్రమే వాడుతుంది
  కాబట్టి CI, pre-commit hookలతో సహా ఎక్కడైనా నడుస్తుంది.
- **Cross-referenceలు సాదా వచనంగా ఉంటాయి.** spec కోరినట్లు వచనం అంశాలను దశాంశ సంఖ్యతో
  ("అంశం 2.1 చూడండి") సూచిస్తుంది; ఆ సూచనలను లింక్‌లుగా మార్చే బాధ్యత రూపొందించే
  సైట్‌ది.
- **నియమం, పరీక్ష ద్వారా em-dashలు లేవు.** ఉద్దేశపూర్వక శైలి ఎంపిక, పుస్తకం పెరిగే కొద్దీ
  నిజంగా ఉండేలా అమలు చేయబడుతుంది.
- **ప్రతి కొలమాన కుటుంబం తన స్వంత గేమింగ్ వెక్టర్ పేరు పెడుతుంది.** సహోదర
  `software-engineering-guide` ప్రాజెక్ట్‌లో సమానం లేని, నమూనాలోని ఏకైక నియమం ఇది:
  ఈ పుస్తక మొత్తం విషయం కొలత కాబట్టి, కొలత ప్రమాదమే పరోక్షం కాకుండా ప్రథమ శ్రేణిగా
  ఉండాలని ఇది ఉంది.

## తదుపరి పఠనం

- [రచన](../contributing/authoring.md) : అంశాలు రాయడం, సవరించడం.
- [నావిగేషన్](../contributing/navigation.md) : ఉత్పన్నమైన ఫైళ్లు ఎలా పనిచేస్తాయి.
- [పరీక్ష](../contributing/testing.md) : పరీక్షలు ఏమి తనిఖీ చేస్తాయి, వైఫల్యాలు ఎలా సరిచేయాలి.
- [ఉదాహరణలు](../examples/index.md) : చిన్న, మూర్త ఉదాహరణలు.
- [Changelog](changelog.md) : గమనార్హ మార్పుల చరిత్ర.
