# Kitba: kif tikteb u teditja suġġetti

## Qabel ma tikteb

- Aqra [ir-regoli tal-istil](style-rules.md) u `spec/conventions.md` fil-għerq tar-repożitorju.
- Iċċekkja `spec/structure.md` fil-għerq tar-repożitorju biex tara fejn is-suġġett jidħol u liema numru għandu jkollu.

## Kitba ta' suġġett ġdid

1. Agħżel il-parti u n-numru deċimali ħieles li jmiss f'dik il-parti. In-numerazzjoni hija kontinwa, għalhekk suġġett ġdid normalment jieħu n-numru li jmiss wara l-aħħar wieħed fil-parti tiegħu.
2. Oħloq `locales/en-gb-oxendict/topics/PP-CC-slug.md` (prefiss mimli biż-żero u separat b'dash, pereżempju `02-01-...`) mill-[mudell ta' suġġett](chapter-template.md). Iktbu fl-ortografija Oxford (ara `spec/oxford-spelling.md`); qatt teditja direttament it-tliet lokali l-oħra.
3. Iktbu skont il-mudell. Kull suġġett ta' kontenut jeħtieġ is-sezzjonijiet kollha tiegħu: ħarsa ġenerali, prinċipji ewlenin, rakkomandazzjonijiet, kompromessi (b'tabella), mistoqsijiet għad-diskussjoni, perspettiva skont is-settur (startup, negozju żgħir, intrapriża, gvern), eżempji (wieħed tal-intrapriża u wieħed tal-gvern), każ kummerċjali, anti-mudelli, mudell ta' maturità ta' ħames livelli, ideat għad-diskussjoni, punti ewlenin, u referenzi.
4. Semmi l-vettur tal-manipulazzjoni. Kull familja ta' metriki teħtieġ tweġiba espliċita għal "kif tim jagħmel dan in-numru jidher tajjeb mingħajr ma jtejjeb il-ħaġa li jkejjel, u liema garanzija taqbad dan" (ara s-suġġett 1.2).
5. Iddefinixxi t-termini mal-ewwel użu. Żid links tal-Wikipedia għall-kunċetti ewlenin mal-ewwel tismija, fil-proża biss.
6. Irreferi b'mod inkroċjat għal suġġetti relatati bid-deċimali, pereżempju "(suġġett 2.1)."
7. Żid is-suġġett ma' `spec/structure.md`.
8. Jekk l-introduzzjoni tal-parti (N.0) telenka s-suġġetti tagħha, żid bullet hemm.
9. Ħaddem `python3 tools/localize.py` biex tidderiva s-suġġett f'`en-001`, `en-gb`, u `en-us`.
10. Ħaddem `just nav`, imbagħad `just test`.

## Editjar ta' suġġett eżistenti

- Żomm l-ordni tas-sezzjonijiet u l-intestaturi intatti. It-testijiet jiċċekkjaw li s-suġġetti ta' kontenut għad għandhom kull sezzjoni meħtieġa.
- Ippreserva d-definizzjonijiet inline, il-links tal-Wikipedia, it-tabelli, u l-lista tar-referenzi sakemm il-bidla ma tkunx speċifikament dwarhom.
- Iddaħħalx em-dashes jew il-frażijiet projbiti. Jekk qed tifformula mill-ġdid, ibdel il-kliem aktar milli tpoġġi dash.
- Ħaddem `python3 tools/localize.py` wara biex terġa' tidderiva `en-001`, `en-gb`, u `en-us` mis-sors editjat `en-gb-oxendict`.

## Bdil tal-isem jew tan-numerazzjoni

- Ibdel l-isem tal-fajl f'`locales/en-gb-oxendict/`, aġġorna l-intestatura `# N.M Title` tiegħu, aġġorna `spec/structure.md`, u aġġorna kull referenza inkroċjata li tindika n-numru l-antik.
- Ħaddem `python3 tools/localize.py` biex tibdel l-isem tal-fajl fit-tliet lokali l-oħra wkoll (jidderiva l-erbgħa mill-istess mogħdijiet relattivi).
- Ħaddem `just nav` u `just test`. It-testijiet se jimmarkaw nuqqas ta' qbil bejn l-H1 u l-isem tal-fajl, vojt fin-numerazzjoni, lokal li tbiegħed mis-sors, jew link miksur.

## Tfakkira dwar it-ton

Ikteb bħal kollega b'esperjenza li jrid li l-qarrej jirnexxi. Sħun, ċar, dirett, u utli. Sentenzi qosra. L-ebda mili.
