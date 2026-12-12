# 4.5 Pagsukat ng teknikal na utang

## Pangkalahatang-ideya at motibasyon

Ang **[teknikal na utang](https://en.wikipedia.org/wiki/Technical_debt)**, metaporang nilikha ni Ward Cunningham, ay
naglalarawan sa naiipong gastos ng mga shortcut sa nakaraan, mga madaliang desisyong naghatid ng isang bagay nang mas
maaga pero nag-iwan ng codebase na mas mahirap baguhin pagkatapos, gaya ng utang sa pananalapi na nagpapagastos sa
ngayon kapalit ng interes sa hinaharap. May kaunting teknikal na utang ang bawat codebase, at hindi iyon awtomatikong
pagkabigo; ang tunay na halaga ng metapora ay ibinabalangkas nito ang utang bilang napapamahalaang kapalit sa halip na
nakahihiyang lihim o di-maiiwasan at permanenteng pasanin. Tungkol ang paksang ito sa paggawang nakikita at
napapamahalaan ang kapalit na iyon sa pamamagitan ng pagsukat, sa halip na iwang malabo at laging ipinagpapaliban na
pag-aalalang nararamdaman ng bawat inhinyero pero walang makakikilos nang may ebidensiya.

Ang mga paksang nauna rito, kasalimuotan (4.1), coverage (4.2), churn at hotspot (4.3), at static analysis (4.4), ay
bawat isa naglalantad ng isang mukha ng teknikal na utang. Ang trabaho ng paksang ito ay pagbubuo: paggawa sa
magkakahiwalay na senyales na iyon, kasama ang mga bagay na hindi kailanman lumilitaw sa awtomatikong scan (di-dokumentadong
shortcut sa arkitektura, sadyang ipinagpalibang paglipat), tungo sa iisa, may-priyoridad, at nakikitang backlog na
patas na nakikipagpaligsahan sa pamumuhunan laban sa gawa sa feature, sa halip na matalo bilang default dahil lang
walang nakakabit na sukatan at walang tagapagtanggol sa pulong sa pagpaplano.

Sa malalaking team, nagkakapatong ang di-pinamahalaang teknikal na utang sa paraang tunay na mapanganib at madaling
maliitin: bahagyang nagpapahirap sa susunod na pagbabago ang bawat bagong shortcut, na lumilikha ng presyong magdagdag
pa ng shortcut, na lalong nagpapatong. Lalong nalalantad sa epektong ito ang malalaking organisasyon at pamahalaang
nagpapanatili ng sistema sa maraming taon, at ang pangunahing rekomendasyon ng paksang ito, nakikita, sinusukat, at
may-priyoridad na backlog ng utang, ang mekanismong nagpapahintulot sa organisasyon na sadyang pamahalaan ang kapalit
sa halip na maanod tungo sa krisis.

## Mga pangunahing prinsipyo

- **Sadyang metapora ang teknikal na utang para sa napapamahalaang kapalit, hindi nakahihiyang lihim.** Makatwirang
  desisyon sa negosyo ang ilang utang na alam na kinukuha.
- **Natatalo ang di-nasukat na utang sa paligsahan sa priyoridad laban sa gawa sa feature bilang default,** hindi dahil
  di-gaanong mahalaga, kundi dahil walang nakikitang tagapagtanggol.
- **Sukatin ang utang sa mga terminong matitimbang ng tagapagpasya: gastos sa pag-ayos laban sa gastos sa pagdadala.**
  Bihirang manalo ang malabong "magulo ang code" laban sa kongkretong hiling ng feature.
- **Nagkakapatong ang utang.** Bahagyang nagpapahirap sa susunod na pagbabago ang bawat bagong shortcut, at bumibilis
  ang epekto kapag di-pinamahalaan.
- **Hindi lahat ng utang ay dapat bayaran.** May sulit dalhin nang walang hanggan kung lumalampas ang gastos sa pag-ayos
  sa gastos ng pamumuhay kasama nito.

## Mga rekomendasyon

### Bumuo ng nakikita at iisang backlog ng teknikal na utang

Pagsamahin ang mga senyales mula sa naunang paksa ng bahaging ito, outlier sa kasalimuotan, bahaging mababa ang antas
ng pagpatay sa mutant, hotspot, di-nalutas na natuklasan ng static analysis, kasama ang mga utang na tao lang ang
makatutukoy (shortcut sa arkitektura, ipinagpalibang pag-upgrade ng dependency, di-dokumentadong workaround), sa iisang
nakikitang backlog, na sinusubaybayan nang kasing-higpit at kasing-nakikita ng backlog ng feature. Para sa pag-uuna,
epektibong hindi umiiral ang utang na nasa memorya lang ng indibidwal o sa kalat na komento sa code.

### Sukatin ang gastos ng bawat utang at ang gastos sa pagdadala nito

Para sa bawat item, tantiyahin ang dalawang bilang: gastos sa pag-ayos (oras ng engineering, panganib ng mismong ayos)
at gastos sa pagdadala nang hindi inaayos (gaano bumabagal ang kaugnay na gawa, gaano karaming dagdag na panganib ng
depekto, gaano nito hinaharang ang ibang gawa). Ang balangkas na ito, direktang hiniram sa sariling lohika ng
metaporang utang sa pananalapi, ay nagbibigay sa tagapagpasya ng tunay na batayan ng paghahambing laban sa gastos at
inaasahang halaga ng feature, sa halip na abstrakto at di-nasukat na reklamo.

### Mag-una ayon sa epekto, hindi sa tagal o pinakamalakas na tagapagtanggol

Iranggo ang mga utang ayon sa kombinasyon ng gastos sa pagdadala at kung gaano kadalas ginagalaw ang apektadong code
(direktang kapaki-pakinabang dito ang datos ng churn ng paksa 4.3): higit na di-gaanong mahalaga ang item sa bihirang
baguhing sulok ng codebase, gaano man ito kapangit, kaysa sa nakaharang sa landas ng pinakaaktibong pagbuo. Labanan ang
pag-uuna ayon sa pinakamatagal nang nasa backlog o kung sinong inhinyero ang pinakamasigasig na nagtatanggol, na kapwa
di-maaasahang kaugnay ng aktuwal na epekto sa negosyo.

### Maglaan ng nakalaan at protektadong kapasidad sa pag-aayos ng utang

Palaging natatalo ang backlog ng utang na kailangang makipagpaligsahan item-per-item laban sa bawat dumarating na
hiling ng feature sa bawat siklo ng pagpaplano, dahil karaniwang may mas malinaw at mas agarang tagapagtaguyod sa
negosyo ang feature. Maglaan ng protektadong porsiyento ng kapasidad sa engineering, karaniwang nasa pagitan ng 10% at
20%, partikular sa pag-aayos ng utang, na pinagpasyahan nang maaga sa halip na muling pinagtatawaran bawat sprint, para
nakagawian ang pagbabayad ng utang sa halip na sa pagkatapos lang ng krisis.

### Tanggapin ang ilang utang bilang permanente, at sabihin nang hayag

Hindi lahat ng item ay kabilang sa aktibong plano ng pag-aayos. Kung talagang lumalampas ang gastos sa pag-ayos sa
gastos ng pagdadala nang walang hanggan, lalo sa code ng matatag, bihirang galawin, at malapit nang iretirong sistema,
idokumento nang hayag ang desisyon at ilipat ang item sa sadyang ibinabang kategorya sa halip na hayaang nakatambay
nang walang hanggan sa aktibong backlog, kung saan tahimik na ipinahihiwatig ng pananatili nito ang gawang hindi naman
mangyayari.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Walang pormal na pagsubaybay ng utang | Walang dagdag na gastos | Natatalo ang utang sa pag-uuna bilang default; di-nakikitang nagkakapatong |
| Impormal at biglaang kamalayan sa utang | Magaan, may kaunting pagkakita | Di-pare-pareho; umaasa sa memorya at pagtatanggol ng indibidwal |
| Pormal at sinusukat na backlog ng utang | Patas na nakikipagpaligsahan sa pamumuhunan; nagpapahintulot ng may-kabatirang kapalit | Kailangan ng tuluy-tuloy na pagpapanatili at disiplina sa pagsukat |
| Protektado at nakalaang kapasidad sa pag-aayos | Tinitiyak na pare-pareho ang pagbabayad, hindi lang bilang reaksiyon | Binabawasan ang kapasidad sa feature sa maikling panahon |

Ang pangunahing tensiyon ay **agarang presyon sa paghahatid laban sa pangmatagalang kakayahang mapanatili**. Halos
laging may mas malinaw at mas agarang tagapagtaguyod sa negosyo ang gawa sa feature kaysa sa pag-aayos ng utang, na
lumilikha ng istruktural na presyong matalo ang utang sa bawat indibidwal na pag-uuna kahit mataas ang naiipong gastos.
Lutasin ito sa tuluyang pag-alis ng pag-aayos ng utang sa paligsahang item-per-item sa pamamagitan ng protektado at
paunang inilaang kapasidad, para sadya at maaga ang pagpapasya sa kapalit sa halip na muling pinagtatalunan, at
karaniwang natatalo, sa bawat siklo ng pagpaplano.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **May iisa at nakikitang backlog ba kami ng teknikal na utang, o nasa isip lang ng indibidwal na inhinyero ang
   kamalayan?** Kung ang huli ang tapat na sagot, iyon ang pinakamalaking puwang na inirerekomenda ng paksang unang
   isara.

2. **Para sa pinakamalaking utang, masasabi ba namin ang gastos sa pag-ayos at pagdadala sa terminong sapat na tiyak para
   patas na maihambing sa hiling ng feature?** Kung hindi, sanayin nang magkasama ang pagsukat na ito gamit ang tunay at
   kasalukuyang item.

3. **Ilang porsiyento ng kapasidad ang talagang napupunta sa pag-aayos ng utang, at sadyang pinagpasyahan ba o kung ano
   lang ang natira matapos ilaan sa feature?** Tingnan ang aktuwal na kamakailang sprint at kalkulahin ang tunay na
   numero sa halip na umasa sa impresyon.

4. **Inuuna ba ang backlog ayon sa tunay na epekto, o sa pinakapalaging binabanggit o pinakamatagal nang nakaupo?**
   Iugnay ang kasalukuyang pag-uuna sa datos ng churn (paksa 4.3) at tingnan kung magkatugma.

5. **Anong mga utang ang dapat naming hayag na tanggaping permanente, sa halip na hayaang nakaupo nang walang hanggan sa
   aktibong backlog?** Tukuyin ang kahit isang tunay na item na talagang lumalampas ang gastos sa pag-ayos sa gastos ng
   pagdadala, at talakayin ang paglipat sa hayag na ibinabang katayuan.

6. **Paano nagbago ang backlog sa nakaraang taon, lumalaki, lumiliit, o pirmi, at tumutugma ba sa kutob?** Subaybayan sa
   paglipas ng panahon sa halip na isang sandali lang; madalas mas may impormasyon ang takbo kaysa sa ganap na laki sa
   anumang sandali.

## Pananaw ayon sa sektor

**Startup.** Madalas makatwirang estratehiya sa yugtong ito ang sadya at may-kabatirang utang: mabilis na pagpapadala
para patunayan ang hinuha, na may malinaw na planong balikan ang tiyak na shortcut kung gumana ang produkto, ay
lehitimong kapalit, hindi pagkabigo. Ang panganib ay mawala sa bantay kung aling shortcut ang sadya at mababaligtad at
alin ang tahimik nang naging permanente at di-nasuring pananagutan habang lumalaki ang codebase.

**Maliit na negosyo.** Karaniwang sapat sa lawak na ito ang simple at pinagsasaluhang listahan, kahit impormal, na
nagpapangalan ng kilalang shortcut at tantiyang gastos sa pag-ayos. Ang pangunahing disiplina ay pana-panahong balikan
ang listahan sa halip na hayaang tahimik na mag-ipon at maging di-nakikita dahil sa kasanayan.

**Malaking organisasyon.** Pinakamahalaga rito ang protektado at paunang inilaang kapasidad, dahil maaasahang
pinapaboran ng paligsahan ng utang at feature ang feature sa dose-dosenang team nang sabay kung walang istruktural na
panimbang. Iistandardisa ang gawi sa pagsukat ng utang sa buong organisasyon para patas na maihambing ang mga item sa
mga team para sa desisyon sa pamumuhunan sa antas ng portfolio.

**Pamahalaan.** Nag-iipon ng utang ang matatagal na sistema sa mga taon o dekada ng paunti-unti at bawat isa ay
makatwirang pagbabago ng kinakailangan, madalas walang anumang pormal na pagsubaybay hanggang pilitin ng krisis. Talagang
mapanghikayat na tool ang sinusukat at nakikitang backlog para bigyang-katwiran ang badyet sa modernisasyon sa mga
tagapagbantay, dahil ginagawa nitong tiyak at may-presyong kaso ng pamumuhunan ang malabong "luma na ang sistema".

## Mga halimbawa

**Malaking organisasyon.** Ang plataporma ng billing ng isang kompanya sa telekomunikasyon ay nakaipon ng mahigit isang
dekada ng impormal na kinikilala pero hindi kailanman pormal na sinubaybayang utang, na nakagawiang banggitin ng mga
inhinyero sa retrospective na "magulo ang billing engine" nang walang kasunod. Hinihingi ng bagong direktor sa
engineering na bumuo ang bawat team ng sinusukat na backlog, na tinatantiya ang gastos sa pag-ayos at pagdadala ng
bawat item, at naglaan ng nakapirming 15% ng kapasidad sa pag-aayos ng utang mula noon. Sa loob ng isang taon, nalutas
na ang limang item na pinakamataas ang gastos sa pagdadala, maliit na bahagi ng kabuuang bilang, at masusukat na
bumuti ang change failure rate (paksa 2.10) ng mga deploy na kaugnay ng billing, na ipinakikita ang di-proporsiyonal na
epekto ng pagtarget muna sa pinakamataas ang gastos sa pagdadala sa halip na daanan ang backlog sa kahit anong
pagkakasunod.

**Pamahalaan.** Ang ubod na sistema sa pagproseso ng datos ng isang pambansang ahensiya sa estadistika, na orihinal na
binuo mahigit dalawampung taon na, ay hindi kailanman nagkaroon ng pormal na pagtatasa ng utang kahit malawakang
impormal na kinikilala ng kawani na marupok at kaunti ang nakauunawa sa malaking bahagi nito. Ang nakabalangkas na
pagtatasa, na pinagsama ang natuklasan ng static analysis, datos ng hotspot, at panayam sa iilang natitirang inhinyerong
nakauunawa sa pinakalumang bahagi, ay lumikha ng sinusukat at may-priyoridad na backlog na direktang sumuporta sa
ilang-taong hiling sa badyet ng modernisasyon. Mahalaga, hayag ding tinukoy ng pagtatasa ang ilang matatag at bihirang
galawing lumang bahagi na makatwirang iwanang di-binabago, na iniwasan ang di-kailangang malawak at mahal na ganap na
muling pagsulat pabor sa nakatutok na pamumuhunan sa tiyak na bahaging ipinakita ng datos na may pinakamataas na
tuluy-tuloy na gastos.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng sadyang pamamahala ng teknikal na utang ay naiwasang nagkakapatong na gastos: bahagyang nagpapahirap sa
susunod na pagbabago ang bawat di-natutugunang shortcut, at bumibilis ang epekto nang walang interbensiyon, na
kalaunan ay lumilikha ng codebase na napakarupok na bumabagal at sumasapanganib kahit simpleng pagbabago. Kongkretong
ipinakikita ng halimbawa ng telekomunikasyon ang balik: lumikha ang pagtarget sa kaunting item na pinakamataas ang
gastos sa pagdadala ng masusukat na pagbuti sa paghahatid at kalidad, di-proporsiyonal sa maliit na bahagi ng backlog
na kinatawan nila.

Ang kabuuang gastos ay ang protektadong kapasidad na inilaan sa pag-aayos, karaniwang 10% hanggang 20% ng oras ng
engineering, tunay at nakikitang gastos na nakikipagpaligsahan sa tulin ng feature sa maikling panahon. Sulit bayaran
ang gastos dahil ang kapalit, di-pinamahalaan at nagkakapatong na utang, ay kalaunan higit na mas mahal sa bumagal na
paghahatid at mataas na antas ng depekto sa buong codebase, hindi lang sa mga item na iniwanan.

## Mga anti-pattern at patibong

- **Walang nakikita at sinusubaybayang backlog:** natatalo ang utang sa pag-uuna bilang default at di-nakikitang
  nagkakapatong.
- **Malabo at di-nasukat na reklamo sa utang:** bihirang manalo laban sa kongkreto at sinusukat na hiling ng feature.
- **Pag-uuna ayon sa tagal o dami ng pagtatanggol sa halip na epekto:** inililihis ang limitadong kapasidad.
- **Walang protektadong kapasidad:** nangyayari lang ang pagbabayad bilang reaksiyon matapos ang krisis.
- **Pagturing sa lahat ng utang na pare-parehong sulit ayusin:** nasasayang ang pagsisikap sa mababang-epekto habang
  naiiwan ang mataas ang gastos.
- **Pagpapabayang nakaupo nang walang hanggan ang utang sa aktibong backlog nang hindi pinagpapasyahang permanente:**
  ipinahihiwatig ang gawang hindi mangyayari at pinagugulo ang tunay na pag-uuna.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Impormal na pinag-uusapan ang utang, walang backlog at pagsukat; palaging natatalo sa
  feature.
- **Antas 2, Pagpapaunlad:** Impormal na sinusubaybayan ng ilang team, pero walang pare-parehong pagsukat, pagkakita sa
  mga team, o protektadong kapasidad.
- **Antas 3, Pag-iistandardisa:** May nakikita at sinusukat na backlog sa buong organisasyon, na may pare-parehong
  inilaang protektadong kapasidad.
- **Antas 4, Pamamahala:** Inuuna ayon sa nasukat na epekto (gastos sa pagdadala kasama ang churn), at hayag na
  nakadokumento ang permanenteng tinanggap na utang sa halip na malabo.
- **Antas 5, Pag-oorkestra:** Makapagtuturo ang organisasyon ng masusukat na pagbuti sa paghahatid o kalidad mula sa
  nakatargetang pag-aayos, at nakagawian at pinagkakatiwalaang input sa pamumuhunan kasabay ng feature ang pamamahala
  ng utang.

## Mga ideyang pag-uusapan

1. Ano ang utang na pinakamataas ang gastos sa pagdadala ngayon, at masusukat ba namin?
2. Ilang porsiyento ng kapasidad ang talagang napupunta sa pag-aayos ng utang ngayon?
3. Anong utang ang dapat hayag na tanggaping permanente sa halip na iwang malabo sa backlog?
4. Lumaki, lumiit, o nanatili ba ang backlog sa nakaraang taon?
5. Ano ang ilalantad ng sinusukat na pagtatasa na nawawala sa kasalukuyang impormal na kamalayan?

## Mahahalagang punto

- **Napapamahalaang kapalit, hindi nakahihiyang lihim**, ang teknikal na utang; sukatin sa halip na iwang malabo at
  laging ipinagpapaliban.
- **Sukatin ang gastos sa pag-ayos laban sa gastos sa pagdadala** ng bawat item para patas na makipagpaligsahan sa
  feature.
- **Mag-una ayon sa epekto** (gastos sa pagdadala kasama ang churn), hindi sa tagal o dami ng pagtatanggol.
- Maglaan ng **protektado at nakalaang kapasidad** na pinagpasyahan nang maaga, dahil kung wala ay maaasahang natatalo
  ang utang sa paligsahang item-per-item.
- **Hayag na tanggapin ang ilang utang bilang permanente** kung lumalampas ang gastos sa pag-ayos sa gastos ng
  pagdadala, sa halip na iwang malabo sa aktibong backlog.

## Mga sanggunian at karagdagang babasahin

- Cunningham, Ward, "The WyCash Portfolio Management System" (OOPSLA
  experience report, 1992): ang pinagmulan ng metapora ng teknikal na utang.
- *Managing Technical Debt: Reducing Friction in Software Development*, by
  Philippe Kruchten, Robert Nord, and Ipek Ozkaya (komprehensibong pagtalakay sa pagsukat at pamamahala ng teknikal na
  utang).
- *Refactoring: Improving the Design of Existing Code*, by Martin Fowler
  (mga teknik sa pag-aayos na sa huli ay pinagkukunan ng backlog ng utang).
- *Your Code as a Crime Scene*, by Adam Tornhill (pagsusuri ng hotspot bilang input sa pag-uuna ng utang, paksa 4.3).
