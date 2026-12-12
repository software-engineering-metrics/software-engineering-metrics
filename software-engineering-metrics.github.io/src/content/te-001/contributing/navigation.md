# నావిగేషన్: ఉత్పన్నమైన ఫైళ్లు ఎలా పనిచేస్తాయి

ప్రతి localeకు, నాలుగు నావిగేషన్ కళాఖండాలు చేతితో రాయకుండా ఆ locale అంశాల నుంచి
ఉత్పన్నమవుతాయి (అదనంగా సంప్రదింపు locale `en-gb-oxendict`కు ఒకసారి ఉత్పన్నమయ్యే
`README.md`):

- `README.md` (repository హోమ్ పేజీలో విషయసూచిక; సంప్రదింపు locale మాత్రమే)
- `locales/<locale>/index.md` (ప్రచురిత సైట్ హోమ్ పేజీ)
- `locales/<locale>/front-matter/table-of-contents.md`
- `locales/<locale>/topics/09-07-index.md` (లింక్‌లతో విషయ సూచిక)

వాటిని
[`tools/gen_nav.py`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/tools/gen_nav.py)
తయారు చేస్తుంది. తదుపరి ఉత్పత్తి మీ మార్పును తిరిగి రాసేస్తుంది కాబట్టి వాటిని చేతితో
సవరించకండి.

## ఎప్పుడు తిరిగి ఉత్పన్నం చేయాలి

మీరు ఇవి చేసినప్పుడల్లా `just nav` (లేదా `python3 tools/gen_nav.py`) నడపండి:

- అంశం చేర్చడం, తొలగించడం, పేరు లేదా సంఖ్య మార్చడం, లేదా
- అంశ `# N.M Title` శీర్షిక మార్చడం (TOC దానిని వాడుతుంది).

`locales/en-gb-oxendict/` కింద ఏదైనా మార్చి ఉంటే, `gen_nav.py` చదివే ముందు మిగతా మూడు
localeల అంశాలు (వాటి ఉత్పన్న శీర్షికలు) తాజాగా ఉండేలా ముందు
`python3 tools/localize.py` నడపండి;
[`spec/locales.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md)
చూడండి.

## ఇది ఎలా పనిచేస్తుంది

ప్రతి localeకు, `gen_nav.py` ప్రతి `locales/<locale>/topics/*.md` ఫైల్ చదివి, దశాంశ
సంఖ్యతో క్రమబద్ధం చేసి, భాగం వారీ గుంపు చేసి:

- ప్రతి అంశ H1 శీర్షిక నుంచి భాగం వారీ విషయసూచిక నిర్మిస్తుంది,
- దానిని `locales/<locale>/index.md`,
  `locales/<locale>/front-matter/table-of-contents.md`లో (సంప్రదింపు localeకు
  మాత్రమే `README.md`లో కూడా) రాస్తుంది,
- కీలక పదాల నిర్ణీత జాబితా కోసం ప్రధాన అంశాలను (భాగాలు 1 నుంచి 8) స్కాన్ చేసి, విషయ
  సూచికను `locales/<locale>/topics/09-07-index.md`కు రాస్తుంది.

ఉమ్మడి మూస వచనం (పరిచయ పేరా, "How to read this book", "Cross-cutting themes", భాగ
శీర్షికలు) `tools/localize.py` locale functionల ద్వారా అంశ వచనం వలెనే
స్థానికీకరించబడుతుంది, కాబట్టి ఉత్పన్నమైన పేజీలు ప్రతి localeలో సహజంగా చదువుతాయి.

భాగ శీర్షికలు script పైభాగంలోని `PART_TITLES` dictionaryలో ఉంటాయి. Generator colon
శైలి భాగ శీర్షికలు వాడుతుంది ("Part 2: Delivery and Flow Metrics"), em-dashలు ఎన్నడూ
కాదు.

## ఇది తాకనివి

Repository మూలంలోని వివరణ (`spec/index.md`, `spec/structure.md`, దాని సహచర ఫైళ్లు)
చేతితో రాసిన సత్య మూలం. Generator దానిని రాయదు, అది ప్రచురిత సైట్‌లో భాగం కాదు. మీరు
నిర్మాణం మార్చితే, `spec/structure.md`ను మీరే నవీకరించి, ఉత్పన్న ఫైళ్లకు `just nav`,
అన్నీ సరిపోలాయని నిర్ధారించడానికి `just test` నడపండి.
