# Stiilireeglid (ühised, jõustatavad)

Majastiil ühes kohas. Märkega „(test)" punktid jõustab `tests/validate.py`; rikkumine nurjab ehituse. Täielik jutustav versioon on hoidla juurkausta fail `spec/conventions.md`.

## Ranged reeglid

- **Mitte ühtegi em-kriipsu.** Ärge kasutage kunagi märki U+2014. Kasutage koma, koolonit, sulge või kahte lauset. En-kriipsud „–" on lubatud ainult arvuvahemikes, näiteks `1–9` või `2.1–2.8`. (test)
- **Mitte mingit tüüpfraseoloogiat.** Ärge kasutage väljendeid „not only ... but also", „but also" ega „load-bearing". Vältige väljendeid „It's important to note", „In today's fast-paced world", „It's crucial to consider", „It appears that", „One could argue" ja valemit „it's not just X, it's Y". (test, esimese kolme puhul)
- **Defineerige terminid esmakordsel kasutamisel.** Kirjutage akronüümid lahti ja selgitage žargooni esimest korda, kui iga teema neid kasutab, näiteks „keskmine taastumisaeg (MTTR)".
- **Linkige põhimõisted Wikipediale** esmamainimisel, üks kord teema kohta, ainult jooksvas tekstis. Vorm: `[term](https://en.wikipedia.org/wiki/Article_Title)`. Mitte kunagi pealkirjades, tabelites, koodis ega viidete jaotises. (lingi vorm on test)
- **Ainult päris viited.** Ehtsate teoste autor ja pealkiri. Mitte mingeid väljamõeldud pealkirju, autoreid ega URL-e.
- **Nimetage mängimise vektor.** Mõõdikuperekonna teema ütleb, kuidas mõõdikut mängitakse ja milline kaitsemõõdik selle tabab (teema 1.2).

## Hääl

- Soe, otsene, julgustav. Pöörduge lugeja poole sõnaga „teie". Lühikesed laused, lihtsad sõnad. Alustage peamisest.
- Arvamusega ja praktiline. Müüjaneutraalne. Nimetage tooteid ainult faktiliste näidetena.

## Struktuur (test)

- Sisuteemad kasutavad täpset jaotiste järjekorda failist [`teema-mall.md`](chapter-template.md).
- Esimene pealkiri on `# N.M Title` (punktiga teemanumber) ja see vastab faili nullidega täidetud eesliitele `PP-CC`.
- Numeratsioon on igas osas järjestikune ja algab N.0-st.

## Pärast muutmist

- Kui muutsite teemade hulka, uuendage `spec/structure.md` ja käivitage `just nav`.
- Käivitage alati `just test`.
