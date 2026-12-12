# 9.2 Sanggunian ng mga depinisyon at pormula ng sukatan

Bawat pormula mula sa aklat, tinipon sa iisang lugar. Pinangangalanan ng bawat entry ang paksang may buong talakayan, pati panganib ng
paggi-game at guardrail. Gamitin ito na mabilisang sanggunian, hindi kapalit ng mismong paksa.

## Mga sukatan ng daloy (Bahagi 2)

| Sukatan | Pormula | Paksa |
| --- | --- | --- |
| Flow velocity | Bilang ng natapos na flow item bawat yunit ng oras | 2.3 |
| Flow distribution | (Natapos na item ng isang uri ng flow item) / (Kabuuang natapos na item) x 100% | 2.3 |
| Flow time | Oras mula pagpasok ng flow item sa value stream hanggang paghahatid | 2.4 |
| Flow load | Bilang ng flow item na kasalukuyang aktibo o naghihintay sa value stream | 2.4 |
| Batas ni Little | Flow load (work in process) = Antas ng pagdating x Flow time (cycle time) | 2.4, 2.7 |
| Flow efficiency | Oras ng aktibong gawa / Kabuuang lumipas na oras x 100% | 2.5 |
| Cycle time | Kabuuan ng haba ng mga yugto: pag-code + pagkuha + review + pagsubok + deploy | 2.6 |
| Utilization | Antas ng pagdating / Antas ng serbisyo | 2.7 |
| Porsiyentong kumpleto at tumpak (%C/A) | (Yunit na magagamit pababa nang walang muling gawa) / (Kabuuang yunit) x 100% | 2.8 |
| Rolled throughput yield | %C/A ng yugto 1 x %C/A ng yugto 2 x ... x %C/A ng yugto N | 2.8 |
| Takt time | Magagamit na oras ng paggawa / Demand ng customer sa panahong iyon | 2.8 |
| Oras hanggang unang review | Oras mula pagbukas ng pull request hanggang unang makabuluhang tugon ng tagasuri | 2.9 |
| Deployment frequency | Bilang ng matagumpay na deployment sa production bawat yunit ng oras | 2.10 |
| Lead time for changes | Oras mula unang commit hanggang matagumpay na deployment sa production (iulat ang median at ika-90 percentile) | 2.10 |
| Change failure rate | (Mga deployment na nagdulot ng pagpalya) / (Kabuuang deployment) x 100% | 2.10 |
| Failed deployment recovery time | Oras mula pagtuklas ng pagpalya hanggang tunay na pagbabalik ng serbisyo | 2.10 |

## Karanasan ng developer (Bahagi 3)

| Sukatan | Pormula | Paksa |
| --- | --- | --- |
| Oras ng pokus | Bilang at haba ng di-naabalang bloke na dalawang oras pataas bawat linggo, mula sa datos ng kalendaryo | 3.6 |
| Antas ng pagtugon | (Natanggap na sagot sa survey) / (Ipinadalang imbitasyon sa survey) x 100% | 3.7 |

## Code at kalidad (Bahagi 4)

| Sukatan | Pormula | Paksa |
| --- | --- | --- |
| Cyclomatic complexity | Magkakahiwalay na landas sa daloy ng kontrol (edges − nodes + 2, ayon kay McCabe) | 4.1 |
| Test coverage | (Linya/sanga na pinatakbo ng test) / (Kabuuang linya/sanga) x 100% | 4.2 |
| Mutation kill rate | (Mutant na napatay ng test suite) / (Kabuuang ipinasok na mutant) x 100% | 4.2 |
| Code churn | Linyang idinagdag + binago + binura bawat file sa isang takdang panahon | 4.3 |
| Marka ng hotspot | Churn x Kasalimuotan, niraranggo bawat file | 4.3 |
| Gastos sa pagdadala ng utang | Tinatayang tuluy-tuloy na gastos ng hindi pag-aayos ng item (mas mabagal na kaugnay na gawa, mas mataas na panganib ng depekto) | 4.5 |

## Produkto at negosyo (Bahagi 5)

| Sukatan | Pormula | Paksa |
| --- | --- | --- |
| Antas ng nakalulusot na depekto | (Nakalulusot na depektong tinimbang sa kalubhaan) / (Yunit ng delivery o oras) | 5.1 |
| Paunang pagtanggap | (Mga user na sumubok ng feature kahit minsan) / (Target na tagapakinig) x 100% | 5.2 |
| Napanatiling pagtanggap | (Mga user na gumagamit pa ng feature pagkalipas ng N linggo) / (Mga user na unang sumubok) x 100% | 5.2 |
| Gastos bawat yunit | Kabuuang gastos (tao + imprastruktura + tool) / Makabuluhang yunit (customer, transaksiyon) | 5.4 |
| ROI | (Kabuuang pakinabang − Total cost of ownership) / Total cost of ownership, inihaharap na saklaw | 5.5 |

## Pagiging maaasahan, operasyon, at seguridad (Bahagi 6)

| Sukatan | Pormula | Paksa |
| --- | --- | --- |
| Error budget | (1 − target na SLO) x Takdang panahon (hal. 0.1% ng 30 araw ≈ 43 minuto) | 6.1 |
| Burn rate ng error budget | Nagamit na error budget / Inilaang error budget, sa isang takdang panahon | 6.1 |
| MTTD | Oras mula simula ng insidente hanggang pagtuklas | 6.2 |
| MTTA | Oras mula abiso ng insidente hanggang pagkilala | 6.2 |
| MTTR (insidente) | Oras mula pagkilala hanggang tunay na pagbabalik ng serbisyo | 6.2 |
| Distribusyon ng page sa on-call | Page na natanggap bawat indibidwal, sa gumugulong na panahon (hindi average ng team) | 6.3 |
| Oras ng pag-aayos ng kahinaan | Oras mula pagtuklas hanggang tunay na pag-aayos, sinusubaybayan ayon sa kalubhaan | 6.4 |

## Mga tala sa paggamit ng mga pormulang ito

- **Laging ipareha sa guardrail ang pormula ng bilis o output** (paksa 1.2): change failure rate sa deployment frequency at lead time; antas
  ng nakalulusot na depekto sa bilis ng delivery; burn ng error budget sa aktibidad ng deployment.
- **Gumamit ng median at percentile, hindi average, sa pormulang batay sa oras** (paksa 1.6) maliban kung hayag na humihingi ng mean ang
  pormula.
- **Kailangan ng bawat pormula ang nakadokumentong pinagkukunang sistema at paraan ng pagkolekta** (paksa 1.5) kasabay ng matematikal na
  depinisyon; hindi lilikha ng maihahambing na numero ang dalawang team na kinakalkula ang parehong pormula mula sa magkaibang pinagkunan.
- **Hindi hayag na ipinakikita sa bawat pormula sa itaas ang pagtimbang sa kalubhaan** pero nalalapat saanman lumitaw ang "tinimbang sa
  kalubhaan"; tingnan ang kaugnay na paksa para sa buong sistema ng pag-uuri.
