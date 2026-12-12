# 2.1 Ang Flow Framework

## Pangkalahatang-ideya at motibasyon

Ang **Flow Framework** ay modelong pampamamahala at pang-istruktura na nilikha ni Mik Kersten at
inilathala sa kanilang aklat na *Project to Product* noong 2018. Umiiral ito para sagutin ang tanong na
hindi kaya ng purong sukatan ng pipeline: hindi lang kung gaano kabilis at kaligtas lumilipat ang code
mula commit tungo sa production, kundi kung anong uri ng halaga ang dumadaloy sa pipeline, at kung
sumasalamin ba ang halong iyon sa tunay na estratehiya ng negosyo. Itinuturing ng framework ang
paghahatid ng software na **[value stream](https://en.wikipedia.org/wiki/Value_stream)**, ang buong
pagkakasunod-sunod ng gawain mula ideya hanggang sa halagang natatanggap ng customer, na direktang
hinango sa tradisyon ng value stream mapping ng lean manufacturing.

Ginagamit ng aklat ang Flow Framework bilang pang-ayos na istruktura ng Bahagi 2. Ipinakikilala ng paksa
2.2 ang apat nitong flow item, ng mga paksa 2.3 at 2.4 ang limang flow metric, tinutuntun ng paksa 2.8
ang mga sukatang iyon sa pinagmulan sa klasikong Lean value stream mapping, at saklaw ng paksa 2.10 ang
mga sukatang DORA bilang mas makitid na framework ng sanggunian na nakapokus sa pipeline na hindi na
nangunguna sa bahaging ito. Sadyang pagpili iyon, hindi pagbalewala sa pananaliksik ng DORA. Sinusukat
ng DORA ang throughput at katatagan ng sistema nang may tunay na higpit sa estadistika, pero tahimik ito
sa tanong na talagang pinahahalagahan ng pinuno ng negosyo: sa lahat ng naipadala ng engineering
ngayong quarter, gaano ang bagong halaga para sa customer, at gaano ang tahimik na naubos sa pag-ayos ng
depekto, pamamahala ng panganib, o pagbabayad ng utang. Umiiral ang Flow Framework para gawing nakikita
ang halong iyon.

Sa malalaking team, hindi pang-akademiko ang pagkakaibang ito. Maaaring may mahuhusay na numerong DORA
ang platform na organisasyong nagpapatakbo ng dose-dosenang value stream, mabilis, madalas, matatag na
deployment, habang ang tunay nitong output sa produkto ay tahimik nang naging halos purong pagpapanatili,
padron na hindi nakikita ng dashboard na mekanika lang ng pipeline ang sinusukat. Ang malalaking
organisasyon at pamahalaan, na kailangang magbigay-katwiran sa pamumuhunan sa engineering sa mga
stakeholder na nag-iisip sa wika ng negosyo at hindi ng pipeline, ay nangangailangan ng bokabularyong
nag-uugnay sa gawaing paghahatid sa estratehikong layunin. Iyon ang ibinibigay ng framework.

## Mga pangunahing prinsipyo

- **Value stream ang yunit ng pagsukat, hindi team o pipeline.** Sumasaklaw ito mula sa pangangailangan
  ng customer o negosyo hanggang sa naihatid na kinalabasan, tumatawid sa anumang hangganan ng team na
  talagang dinaraanan ng gawa.
- **Ginagawang nakikita ng mga flow item ang "ano", hindi lang ang "gaano kabilis".** Ang apat na
  kategorya ng paksa 2.2, feature, depekto, panganib, at utang, ay ginagawang hayag at nasusukat ang
  dating ipinahihiwatig na pagpili ng priyoridad.
- **Zero-sum ang paglalaan ng kapasidad sa mga flow item.** Ang dagdag na kapasidad sa isang uri ay
  bawas sa iba; ginagawang nakikita ng framework ang kapalit sa halip na iwang ipinahihiwatig.
- **Sumasagot sa tanong ng negosyo ang limang flow metric, hindi lang ng engineering.** Idinisenyo ang
  mga ito para iharap sa di-teknikal na stakeholder, hindi itago sa loob ng engineering.
- **Dapat tuluy-tuloy ang pamamahala ng value stream, hindi minsanang pagmamapa.** Naluluma ang statik
  na mapa; ginawa ang framework para ma-instrument mula sa mga tool na gamit na ng team.

## Mga rekomendasyon

### Imapa ang value stream bago mag-instrument

Bago gamitin ang anumang flow metric, lakarin ang tunay na daan ng isang gawa mula sa pagtukoy ng
pangangailangan hanggang sa pagtanggap ng halaga ng customer, pinangangalanan ang bawat yugto at bawat
pagpasa sa pagitan ng team. Ito ang klasikong
[value stream mapping](https://en.wikipedia.org/wiki/Value_stream_mapping) na iniangkop mula sa lean
manufacturing, at ang paglaktaw dito ang pinakakaraniwang dahilan kung bakit lumilikha ang paggamit ng
Flow Framework ng numerong walang nagtitiwala: bihirang tumugma sa aktuwal na nangyayari ang sukatang
kinalkula laban sa prosesong di-nasuri at impormal na nauunawaan.

### Ikabit ang mga flow metric sa mga tool na gamit na ng team

Ginawa ang Flow Framework para sa tuluy-tuloy at awtomatikong pamamahala ng value stream, hindi
pana-panahong manu-manong pagmamapa. Isama ang pagsubaybay sa flow item sa mga tool na dinaraanan na ng
gawa, Jira, Azure DevOps, GitHub, sa halip na gumawa ng magkahiwalay na sistemang kailangang i-update
nang kamay. Dapat kusang mag-update ang estado ng flow item habang gumagalaw ang pinagbabatayang ticket o
pull request, ang parehong disiplina ng instrumentasyon-kaysa-sariling-ulat na inirerekomenda ng paksa
1.5 sa bawat sukatan sa aklat.

### Iharap ang flow distribution nang direkta sa stakeholder ng negosyo, hindi lang sa pamunuan ng engineering

Ang pinakamalaking nasasayang na pagkakataon sa framework ay ituring itong panloob na tool ng
engineering. Ang flow distribution, proporsiyon ng gawang napupunta sa feature laban sa depekto,
panganib, at utang (paksa 2.3), ay idinisenyo para maging usapan ninyo ng pamunuan ng produkto at
negosyo, dahil ginagawa nitong hayag at mapag-uusapan sa halip na ipinapalagay ang pagpili ng priyoridad,
gaanong kapasidad ang sa bagong halaga at gaano sa pagpapatakbo lang.

### Ituring na tunay na taksonomiya ang apat na flow item, hindi pormalidad

Hingin na ang bawat yunit ng gawa ay mauri sa eksaktong isa sa apat na uri sa pagpasok, hindi pahabol.
Ang pag-uuring inilapat pagkatapos, o maluwag dahil "halos feature naman", ay umaagnas sa buong halaga ng
taksonomiya, dahil ang punto ay tapat at pare-parehong talaan kung saan talaga napunta ang kapasidad.

### Balikan ang mapa ng value stream kapag nagbago ang organisasyon, hindi sa takdang iskedyul

Naluluma ang mapa sa sandaling makabuluhang magbago ang hangganan ng team, tooling, o produkto, hindi sa
arbitraryong taunang dalas. Ituring ang reorganisasyon, malaking migrasyon ng tool, o malaking pagliko ng
produkto na hudyat para lakarin muli ang value stream, dahil tahimik na maling bagay ang sinusukat ng
flow metric na kinalkula laban sa lumang mapa.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Sukatan ng pipeline lang (DORA, paksa 2.10) | Simple, mahusay ang pagpapatunay, murang i-instrument mula sa umiiral na datos ng CI/CD | Tahimik tungkol sa uri ng halagang inihahatid |
| Buong paggamit ng Flow Framework | Ikinakabit ang paghahatid sa estratehiya; ginagawang nakikita at mapag-uusapan ang halo ng halaga | Kailangan ng tapat na mapa at pare-parehong disiplina sa pag-uuri |
| Statik at minsanang value stream mapping | Mura, mabilis patakbuhin bilang workshop | Mabilis maluma; larawan lang, hindi buhay na sukatan |
| Tuluy-tuloy at naka-tool na pamamahala ng value stream | Buhay at laging sariwang datos; lumalaki sa maraming value stream | Kailangan ng tunay na paunang integrasyon |

Ang pangunahing tensiyon ay **pagkabasa ng negosyo laban sa pagsisikap sa instrumentasyon**. Mura ang
sukatan ng pipeline dahil lumilikha na ang pipeline ng datos; kailangan ng sukatan ng value stream ang
tapat na mapa ng buong proseso at disiplinadong kaugalian ng pag-uuri sa pagpasok na hindi hiningi ng
sukatan ng pipeline. Lutasin ito sa pagsisimula sa isang value stream, hindi sa buong organisasyon nang
sabay, imapa nang maayos, at saka lang isama ang pagsubaybay sa flow item sa umiiral na tool, sa halip na
subukan ang biglaang paglulunsad sa lahat ng team.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Makaguguhit ba kami ng tumpak na mapa ng value stream ng pinakamahalaga naming produkto ngayon, o
   manghuhula sa ilang pagpasa?** Karamihan ng organisasyon ay hindi pa kailanman nalakad ang daang ito
   mula dulo hanggang dulo. Subukan nang tapat at itala ang bawat puntong hindi magkasundo ang grupo,
   dahil ang hindi pagkakasundo mismo ay diagnostic.

2. **Kung uuriin namin ang lahat ng naipadala ng team noong nakaraang quarter sa feature, depekto,
   panganib, at utang, magugulat ba ang pamunuan ng produkto?** Karamihan ng team ay hindi pa ginawang
   hayag ang hating ito, at madalas inilalantad ng sagot ang pasanin sa pagpapanatili o problema sa utang
   na dating di-nakikita sa payak na bilang ng "naihatid na story point".

3. **May tunay at naka-tool na paraan ba kami para subaybayan ang flow item, o kakailanganing may mag-uri
   at mag-uri muli nang kamay?** Mabilis humina ang manu-manong sistema sa tunay na bigat ng gawa; hindi
   ang naka-tool. Tapat na suriin kung alin ang talagang kaya ninyong panatilihin.

4. **Kailan huling nagbago ang aming mapa ng value stream, at na-update ba namin ang mga sukatan?**
   Tahimik na pinawawalang-bisa ng reorganisasyon at migrasyon ng tool ang mapa, at kakaunti ang
   nakaaalalang balikan ito kapag nangyari.

5. **Naihaharap ba ang aming flow metric nang direkta sa stakeholder ng negosyo o produkto, o nananatili
   sa engineering?** Ito mismo ang pinakamalaking kalamangan ng framework sa sukatan ng pipeline lang, at
   ang paglaktaw nito ay pagsuko sa karamihan ng halaga.

6. **Ano ang kakailanganin para ma-game ang aming pag-uuri ng flow item nang walang anumang hindi tapat
   sa papel?** Lakarin kung paano maaaring tahimik na tawaging feature ng team na may presyon sa paghahatid
   ang gawaing utang o panganib para magmukhang mas produktibo, at talakayin kung mapapansin ninyo ngayon.

## Pananaw ayon sa sektor

**Startup.** Karaniwang kalabisan ang buong mapa ng value stream sa team na lima na kabisado na ang buong
proseso. Ang kapaki-pakinabang na kaugalian sa lawak na ito ay pagbanggit nang malakas sa apat na uri ng
flow item sa mga usapang pagpaplano, para hindi tahimik na maglaho ang utang at panganib sa sandaling may
deadline ng feature.

**Maliit na negosyo.** Gamitin ang pag-uuri ng flow item sa anumang magaang tool na gamit na ninyo, may
label na kolum o custom na field, sa halip na nakatalagang produkto ng value stream management. Higit na
mahalaga ang disiplina ng pare-parehong pag-uuri kaysa sa sopistikasyon ng tooling sa likod nito.

**Malaking organisasyon.** Dito nagbubunga ang framework, dahil walang ibang maaasahang paraan ang
malaking organisasyong may dose-dosenang value stream sa maraming linya ng produkto para makita sa iisang
lugar kung paano talaga inilalaan ang kapasidad sa feature, depekto, panganib, at utang. Mamuhunan sa
integrasyon ng tooling; hindi nakaliligtas sa tunay na lawak ang manu-manong kapalit.

**Pamahalaan.** Nagbibigay ang flow distribution sa organisasyong engineering ng pampublikong sektor ng
naipagtatanggol at nababasa ng negosyong sagot sa "bakit hindi dumarami ang naipapadalang bagong
tungkulin", kapag ang tapat na sagot ay lumalaking bahagi ng kapasidad na napupunta sa pag-ayos ng
seguridad o lumang utang. Madalas ang paggawang nakikita at hayag sa kapalit, sa halip na tahimik na
saluhin ang presyon, ang pinakakapaki-pakinabang na maibibigay ng framework sa pinuno ng teknolohiya sa
pamahalaan.

## Mga halimbawa

**Malaking organisasyon.** Inakala ng platform ng claims ng isang malaking kompanya ng seguro na
pangunahing bagong feature ang ipinapadala nito, batay sa ulat ng sprint velocity. Inilantad ng unang
value stream mapping at pag-uuri ng flow item na ang gawaing utang at panganib, karamihan di-dokumentadong
teknikal na utang mula sa sampung-taong core system, ay halos kalahati ng buong kapasidad, katotohanang
hindi lumitaw sa anumang naunang ulat dahil laging nakahalo sa pangkalahatang "gawaing engineering".
Sa paghaharap ng hating ito sa komiteng ehekutibo, nakakuha sila sa unang pagkakataon ng nakalaang badyet
sa pagbawas ng utang, sa halip na patuloy na tahimik na makipag-agawan ang utang sa bawat hiling na
feature.

**Pamahalaan.** Ginamit ng digital services na dibisyon ng isang pambansang awtoridad sa buwis ang value
stream mapping para alamin kung bakit mahigit isang taon nang "ginagawa" ang pangunahing feature para sa
mamamayan kahit tuluy-tuloy ang pagtapos ng sprint. Ipinakita ng mapa na sumasaklaw pala ang value stream
sa limang magkakahiwalay na team na may tatlong pagpasang hindi nakikita sa organization chart, at
ipinakita ng pag-uuri na maliit na bahagi lang ng kabuuang flow time ang aktuwal na oras sa engineering,
naubos ang natitira sa mga pagkaantala sa pagpasa na hindi nakikita ng sukatan ng alinmang iisang team.
Muling inayos ng dibisyon ang istruktura ayon sa value stream sa halip na sa organization chart para sa
linyang iyon, at malaking nabawasan ang flow time sa loob ng dalawang quarter.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng paggamit ng Flow Framework ay naipagtatanggol at nababasa ng negosyong sagot sa tanong na
hindi masagot ng sukatan ng pipeline: inilalaan ba ang kapasidad ng engineering ayon sa inaakala ng
pamunuan. Karaniwang padron ang halimbawa sa seguro, na halos kalahati ng kapasidad ay napupunta sa dating
di-nakikitang utang, kapag tapat nang inuuri ng organisasyon ang gawa, at madalas nagbubukas ang
pagkakitang iyon ng pamumuhunang hindi kailanman makukuha ng malabong hiling na "kailangan namin ng oras
para sa teknikal na utang".

Nakatuon ang kabuuang gastos sa dalawang lugar: ang paunang value stream mapping, na nangangailangan ng
tunay na oras ng pagpapadaloy para magawa nang tapat, at ang integrasyon ng tooling para manatiling sariwa
ang datos ng flow item nang walang manu-manong pag-aalaga. Minsanan o mababa ang pagpapanatili ng dalawa
kapag nagawa nang maayos, kaya higit na mas murang panatilihin ang framework kaysa sa gamitin sa simula.

## Mga anti-pattern at patibong

- **Pagturing sa value stream mapping na minsanang workshop na hindi na binabalikan:** naluluma ang mapa sa
  sandaling magbago ang organisasyon, at maling bagay ang sinusukat ng sukatan laban sa lumang mapa.
- **Paggawa ng magkahiwalay at manu-manong sistema ng pagsubaybay sa flow item:** mabilis humina sa tunay
  na bigat; isama sa umiiral na tool.
- **Pag-uuri ng flow item nang paurong sa halip na sa pagpasok:** ang pangunahing daan ng paggi-game sa
  paksang ito. Sa presyon ng paghahatid, maaaring tahimik na tawaging feature ng team ang gawaing utang o
  panganib pagkatapos para magmukhang mas produktibo sa stakeholder na tsart lang ng flow distribution ang
  nakikita, nang walang sinumang gumawa ng hayag at nakikitang desisyon. Ang guardrail ay hingin ang
  pag-uuri sa pagpasok, bago pa malaman ang kinalabasan, at pana-panahong i-audit ang sample ng inuring
  item laban sa talagang ginawa ng pagbabago, ang parehong disiplina ng audit na hinihingi ng paksa 1.2 sa
  bawat sukatan sa aklat.
- **Pananatili ng flow metric sa loob lang ng engineering:** isinusuko ang pangunahing kalamangan ng
  framework, ang pinagsasaluhang bokabularyo sa stakeholder ng negosyo.
- **Pagmamapa ng organization chart sa halip na ng tunay na value stream:** itinatago ang mga pagpasa sa
  pagitan ng team na madalas pinakamalaking pinagmumulan ng pagkaantala.
- **Paglulunsad sa buong organisasyon bago napatunayan sa isang value stream:** panganib ng malaking
  pamumuhunan sa sukatang walang nagtitiwala dahil hindi kailanman napatunayang tumpak ang mapa.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Walang mapa ng value stream; sinusubaybayan ang gawa bilang pangkaraniwang
  ticket na walang pag-uuri ng flow item.
- **Antas 2, Pagpapaunlad:** Naimapa ang isang value stream at impormal na inuuri ang flow item, pero
  manu-mano at di-pare-pareho ang pagsubaybay.
- **Antas 3, Pag-iistandardisa:** Nakasama sa umiiral na tooling ang pag-uuri ng flow item at pare-parehong
  inilalapat sa pagpasok sa mga pangunahing value stream.
- **Antas 4, Pamamahala:** Regular na sinusuri ang flow distribution kasama ang stakeholder ng negosyo, at
  aktibong pinananatiling sariwa ang mga mapa habang nagbabago ang organisasyon.
- **Antas 5, Pag-oorkestra:** Sadyang inilalaan ng organisasyon ang pamumuhunan sa engineering sa mga value
  stream gamit ang datos ng daloy, at makapagtuturo ng tiyak na estratehikong desisyon, badyet sa pagbawas
  ng utang, muling pag-istruktura ng team, na nagawa dahil ginawang nakikita ng framework ang dating
  di-nakikitang kapalit.

## Mga ideyang pag-uusapan

1. Makaguguhit ba kami ng tumpak na mapa ng value stream ng pangunahing produkto ngayon, nang hindi nanghuhula?
2. Ilang porsiyento ng kapasidad noong nakaraang quarter ang ilalantad ng tapat na pag-uuri na napunta sa utang at panganib, laban sa feature?
3. Nakararating ba sa stakeholder ng negosyo ang aming flow metric, o nananatili sa engineering?
4. Ano ang pinakamalaking pagpasa sa pagitan ng team sa aming value stream na hindi nasasalamin sa organization chart?

## Mahahalagang punto

- Sinusukat ng **Flow Framework**, mula sa *Project to Product* ni Mik Kersten, kung anong uri ng halaga ang
  dumadaloy sa pipeline ng paghahatid, hindi lang kung gaano ito kabilis.
- **Value stream**, hindi team o pipeline, ang yunit ng pagsukat ng framework, at nauuna sa anumang
  instrumentasyon ang tapat na pagmamapa.
- Ang **pag-uuri ng flow item sa pagpasok, hindi pagkatapos**, ang guardrail laban sa pangunahing paggi-game
  ng paksa: tahimik na pagtawag na feature sa gawaing utang o panganib para magmukhang mas produktibo.
- **Ikabit ang flow metric sa umiiral na tool**, Jira, Azure DevOps, GitHub, sa halip na magkahiwalay na
  manu-manong sistemang hindi makaliligtas sa tunay na bigat ng gawa.
- Iharap ang datos ng daloy **nang direkta sa stakeholder ng negosyo**; ang usapang iyon, hindi panloob na
  dashboard, ang pangunahing kalamangan ng framework sa sukatan ng pipeline lang.

## Mga sanggunian at karagdagang babasahin

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of
  Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Rother, Mike, and John Shook. *Learning to See: Value Stream Mapping to
  Create Value and Eliminate Muda*. Lean Enterprise Institute, 1999.
- Kim, Gene, Kevin Behr, and George Spafford. *The Phoenix Project*. IT
  Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois, and John Willis. *The DevOps
  Handbook*. IT Revolution Press, 2016.
