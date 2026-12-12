# Pag-aambag

Salamat sa pagtulong na pahusayin ang aklat na ito. Malugod na tinatanggap ang ambag ng lahat ng laki, mula sa pag-ayos ng mali sa baybay
hanggang pagsulat ng bagong paksa.

## Mga pangunahing tuntunin

Sumusunod ang aklat sa mahigpit na estilo ng bahay. Ang mga mahalaga:

- Walang em-dash. Gumamit ng kuwit, tutuldok, panaklong, o dalawang pangungusap.
- Walang gasgas na parirala ("not only ... but also", "load-bearing", at katulad).
- Mainit, payak, at tuwirang pagsulat. Kausapin ang mambabasa bilang "kayo". Maiikling pangungusap.
- Ipaliwanag ang mga termino sa unang gamit. I-link sa Wikipedia ang mga pangunahing konsepto sa unang pagbanggit.
- Mga tunay na sanggunian lang.
- Pinangangalanan ng bawat paksa ng pamilya ng sukatan ang paraan ng paggi-game at ang guardrail nito.

Nasa `spec/conventions.md` sa ugat ng repository ang buong mga tuntunin, at ang maikling bersiyon ay ang
[mga tuntunin sa estilo](style-rules.md). Ipinatutupad ng mga test ang mga mekanikal na bahagi.

## Paghahanda

Kailangan ang Python 3 at [just](https://github.com/casey/just). Hawak ng repository na ito ang nilalaman at espesipikasyon ng aklat, kasama
ang SvelteKit na site (`software-engineering-metrics.github.io/`) na nagre-render nito bilang inilathalang website.

```sh
just         # ilista ang mga gawain
just test    # patakbuhin ang hanay ng pagpapatunay
just nav     # muling likhain ang mga nalilikhang file ng nabigasyon
just stats   # bilang ng paksa at salita
```

## Paggawa ng pagbabago

1. Basahin ang kaugnay na gabay: [pagsulat](authoring.md) para sa mga paksa, [nabigasyon](navigation.md) para sa mga nalilikhang file,
   [pagsubok](testing.md) para sa mga test.
2. Gawin ang pinakamaliit na pagbabagong sapat sa gawain.
3. Kung nagdagdag, nag-alis, nagpalit ng pangalan, o nagpalit ng bilang ng paksa, i-update ang `spec/structure.md` sa ugat ng repository at
   patakbuhin ang `just nav`.
4. Patakbuhin ang `just test`. Dapat pumasa.
5. Magdagdag ng isang-linyang entry sa [changelog](../proyekto/changelog.md) sa ilalim ng **Unreleased**.

## Ano ang maaaring pagtrabahuhan

- Ayusin ang mali, malabong talata, o lipas na sanggunian.
- Pahusayin ang mga halimbawa, lalo ang kongkretong mula sa malaking organisasyon at pamahalaan.
- Patunayan ang mga sipi laban sa tunay na pinagkunan.
- Punan ang puwang sa saklaw ng paksa nang hindi sinisira ang template.

## Ano ang dapat iwasan

- Huwag i-edit nang kamay ang mga nalilikhang file (`README.md`, ang `index.md` ng bawat locale, `front-matter/table-of-contents.md`, at
  `topics/09-07-index.md`). Baguhin ang mga paksa at patakbuhin ang `just nav`.
- Huwag direktang i-edit ang `en-001`, `en-gb`, o `en-us`; hango ang mga ito sa `en-gb-oxendict` sa pamamagitan ng
  `tools/localize.py`.
- Huwag magdagdag ng paksa nang hindi rin ina-update ang `spec/structure.md`.
- Huwag magpasok ng em-dash o ng mga ipinagbabawal na parirala; babagsak ang mga test.

## Pag-uulat ng isyu

Magbukas ng isyu na naglalarawan ng problema, ng file at paksa, at, kung may kaugnayan, ng tamang pinagkunan o sanggunian. Pinakamadaling
kilusan ang maliit at tiyak na ulat.
