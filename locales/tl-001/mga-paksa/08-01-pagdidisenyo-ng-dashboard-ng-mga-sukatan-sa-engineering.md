# 8.1 Pagdidisenyo ng dashboard ng mga sukatan sa engineering

## Pangkalahatang-ideya at motibasyon

Ang bawat sukatang saklaw ng aklat na ito ay kalaunang kailangang tumira sa lugar na talagang tinitingnan ng tunay na tao, at
kayang buwagin ng masamang disenyo ng [dashboard](https://en.wikipedia.org/wiki/Dashboard_(business)) ang maingat na gawa ng
bawat naunang paksa: ang tapat, mahusay na pinamamahalaan, at may-kaparehang-guardrail na sukatang inihaharap nang di-tapat,
masikip, o sa maling tagapakinig ay lumilikha ng mismong pagkalito at kawalang-tiwala na pinaghirapang pigilan ng aklat.
Tungkol ang paksang ito sa tiyak na sining ng pagdidisenyo ng dashboard: pagpili ng ipakikita kanino, tapat na pagbibiswal, at
pagbabalangkas ng buong bagay para talagang magamit sa pagpapasya sa halip na balewalain o, mas masama, maling mabasa.

Ang pangunahing disiplinang inirerekomenda ng paksang ito ay disenyong tiyak sa tagapakinig. Ang dashboard na itinayo para sa
pang-araw-araw na standup ng isang engineering team ay nangangailangan ng ibang sukatan, ibang pinong antas, at ibang siksik ng
biswal kaysa sa itinayo para sa quarterly na pagsusuri ng ehekutibo, at ang iisang dashboard na iisa-ang-sukat-para-sa-lahat na
sinusubukang pagsilbihan ang dalawa ay karaniwang hindi mahusay na nagsisilbi sa alinman. Tinatrato ng paksang ito ang disenyo
ng dashboard na tunay na disiplina sa disenyo, hindi lang pahabol sa pag-uulat, na humahango sa mga prinsipyo ng katapatan sa
estadistika ng paksa 1.6 sa kabuuan: bawat pagpili sa biswalisasyon ay tumutulong o humahadlang sa kakayahan ng mambabasa na
makuha ang tamang kongklusyon mula sa datos.

Sa malalaking team, sa disenyo ng dashboard nakaliligtas o nawawala sa praktika ang maraming indibidwal na guardrail ng aklat sa
antas ng sukatan. Ang malalaking organisasyong nagpapatakbo ng dose-dosenang dashboard ng team ay kailangan ng
pagkakapare-pareho nang walang katigasan, magkakabahaging pamantayang hinahayaan pa ring matugunan ang tiyak na pangangailangan
ng bawat tagapakinig; ang mga pamahalaan, na maaaring harapin ng dashboard ang pagsisiyasat ng publiko o maging batayan ng
pag-uulat sa tagapangasiwa, ay kailangang ilapat nang may partikular na higpit ang mga pamantayan ng tapat na biswalisasyon na
inirerekomenda rito, dahil ang mapanlinlang na tsart na natuklasan ng panlabas na tagasuri ay sumisira ng kredibilidad nang
higit sa tiyak na sukatang sangkot.

## Mga pangunahing prinsipyo

- **Magdisenyo para sa tiyak na tagapakinig at desisyon, hindi para sa komprehensibong saklaw.** Ang dashboard na sinusubukang
  pagsilbihan ang lahat ay karaniwang walang nasisilbihan nang mahusay.
- **Tumutulong o aktibong nanlilinlang ang bawat pagpili sa biswalisasyon.** Mahigpit na ilapat ang katapatan sa estadistika ng
  paksa 1.6: tunay na takbo, tapat na axis, nakikitang kawalang-katiyakan.
- **Tinatalo ng mas kaunti at mahusay na piniling sukatan ang komprehensibong saklaw.** Direktang nalalapat sa disenyo ng
  dashboard ang patuloy na prinsipyo ng aklat mula sa paksa 1.1.
- **Kailangan ng dashboard ang may-ari at ritmo ng pagsusuri**, gaya ng anumang pinamamahalaang sukatan (paksa 1.4), kung hindi
  ay nabubulok ito na di-inaalagaan at di-pinagkakatiwalaang bagay.
- **Nasa iisang tanaw ang magkaparehang guardrail.** Huwag kailanman paghiwalayin sa magkaibang dashboard o seksiyon ang
  may-insentibong sukatan at ang guardrail nito.

## Mga rekomendasyon

### Magdisenyo ng magkakaibang dashboard para sa magkakaibang tagapakinig at desisyon

Bumuo ng hiwalay at tiyak-sa-layuning tanaw sa halip na isang dashboard para sa lahat: dashboard sa operasyon sa antas ng team
(araw-araw o lingguhang ritmo, pinong sukatan ng delivery at kalidad para sa sariling gamit ng team), dashboard ng pamunuan
(buwanan o quarterly, tinimbang sa kinalabasan ayon sa paksa 7.4, mas kaunting sukatan, mas maraming konteksto), at, kung may
kaugnayan, dashboard na nakaharap sa labas (para sa customer, lupong tagapangasiwa, o publiko, maingat na pinamamahalaan ayon
sa higpit na nakaayon sa bunga ng paksa 1.4). Bawat isa ay nagsisilbi sa ibang desisyon at dapat idisenyo partikular para
doon, hindi bilang na-filter na tanaw ng iisang pangunahing dashboard.

### Pare-parehong ilapat ang mga pamantayan ng tapat na biswalisasyon

Sundin ang mga prinsipyo ng katapatan sa estadistika ng paksa 1.6 bilang mahigpit na rekisito sa disenyo, hindi opsiyonal na
pampakinis: simulan sa zero ang value axis maliban kung may nakasaad at nakikitang dokumentadong eksepsiyon, ipakita ang takbo
sa paglipas ng panahon sa halip na iisang larawan, gumamit ng median at percentile sa halip na average sa datos na nakahilig,
at i-anota ang konteksto (deploy, insidente, pagbabago sa organisasyon) para maihiwalay ng mambabasa ang tunay na pagbabago sa
ingay. Iwasan ang tiyak na manipulasyon ng tsart na direktang pinangalanan ng paksa 1.6: dalawang axis na nagpapahiwatig ng
huwad na ugnayan, piniling saklaw ng petsa, at 3-D na epektong bumabaluktot sa proporsiyon.

### Huwag kailanman paghiwalayin ang sukatan at kaparehang guardrail sa magkaibang tanaw

Ayon sa prinsipyo ng pagpapareha ng guardrail ng paksa 1.2 bilang mahigpit na tuntunin sa disenyo ng dashboard: nasa iisang
tanaw ang deployment frequency at change failure rate (paksa 2.10), laging nakikita nang magkasama, hindi kailanman hinati sa
dashboard na "bilis" at hiwalay na dashboard na "kalidad" na maaaring tingnan ng magkaibang tagapakinig nang nag-iisa. Hindi ito
maliit na gusto sa ayos; ang paghihiwalay ng sukatan sa guardrail nito sa magkaibang dashboard ay muling lumilikha ng mismong
panganib ng pagkalantad ng insentibo na binabalaan ng paksa 1.2, kahit teknikal na sinusubaybayan ang dalawang numero sa kung
saan.

### Magtalaga ng pinangalanang may-ari at ritmo ng pagsusuri sa bawat dashboard

Direktang ilapat ang disiplina ng pamamahala ng paksa 1.4 sa mismong dashboard, hindi lang sa mga sukatang ipinakikita:
pangalanan ang may-aring responsable sa patuloy na katumpakan at kaugnayan nito, at magtakda ng ritmo ng pagsusuri kung kailan
daragdagan, ireretiro, o muling isasaalang-alang ang sukatan. Nabubulok ang dashboard na walang may-ari gaya ng sukatang walang
may-ari (paksa 1.4), na nag-iipon ng lipas na tile na walang may awtoridad o pananagutang tabasan.

### Magsama ng hayag at nakikitang pahayag kung para saan hindi ang dashboard

Ayon sa pagkakaiba ng pagsusuri at ebalwasyon ng paksa 1.1, direkta at nakikitang isaad sa anumang dashboard na may sukatang
maaaring kapani-paniwalang abusuhin para sa ebalwasyon ng indibidwal kung para saan ito hindi: "inilalarawan ng mga sukatang ito
ang kalusugan ng team at sistema; hindi ginagamit sa pagsusuri ng pagganap ng indibidwal." Maliit na pagpili sa disenyo ang
hayag na pahayag na ito, lalo sa dashboard na may datos ng aktibidad (paksa 3.4) o karga sa on-call (paksa 6.3), na may malaking
epekto sa pagpigil sa mismong pag-anod tungo sa ebalwasyon na binabalaan ng aklat sa kabuuan.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Iisang komprehensibong dashboard para sa lahat ng tagapakinig | Simpleng itayo at panatilihin ang iisang bagay | Walang tiyak na tagapakinig na mahusay na nasisilbihan; nakalulunod sa iba, kulang sa iba |
| Dashboard na tiyak sa tagapakinig | Mahusay na nagsisilbi ang bawat isa sa aktuwal nitong desisyon | Mas maraming bagay na itatayo, pananatilihin, at pananatilihing pare-pareho |
| Komprehensibong saklaw ng sukatan sa bawat tanaw | Walang nakaliligtaan | Pagkapagod sa dashboard; nalilibing ang sukatang talagang mahalaga sa desisyon ng tagapakinig |
| Kaunti at nakabatay sa desisyong pagpili ng sukatan bawat dashboard | Nakatuon, maaaring kilusan, mas madaling pagkatiwalaan | Kailangan ng sadyang disiplina sa pagkuradurya at nanganganib na makaligtaan ang may kaugnayan |

Ang pangunahing tensiyon ay **pagiging komprehensibo laban sa pokus**, ang pundasyong tensiyon ng paksa 1.1 na partikular na
inilapat sa disenyo ng dashboard. Mas ligtas sa pakiramdam ang komprehensibong dashboard, walang naiiwan, pero karaniwang mas
masama ang pagsisilbi nito sa aktuwal na tagapakinig kaysa sa nakatuong itinayo partikular sa mga desisyong kailangan nilang
gawin. Lutasin ito sa pagbuo ng ilang tiyak-sa-layuning dashboard sa halip na iisang komprehensibo, na tinatanggap ang
katamtamang dagdag na gastos sa pagpapanatili ng ilang nakatuong bagay kapalit ng pagiging talagang kapaki-pakinabang ng bawat isa
sa nilalayong tagapakinig.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Sinusubukan ba ng kasalukuyang dashboard na pagsilbihan ang maraming tagapakinig nang sabay, at kung oo, sino ang talagang
   nasisilbihan nang mahusay?** Daanan ang umiiral na dashboard at tukuyin ang aktuwal laban sa nilalayong pangunahing
   tagapakinig; karaniwan ang di-pagtugma at sulit na direktang pangalanan.

2. **Pinaghihiwalay ba ng alinman sa dashboard ang may-insentibong sukatan sa kaparehang guardrail sa magkaibang tanaw?** I-audit
   ang kasalukuyang dashboard partikular para sa padrong ito, na sinisimulan sa bawat sukatang DORA ng Bahagi 2 at pagpapareha
   ng mga ito.

3. **Papasa ba ang biswalisasyon ng dashboard sa pamantayan ng tapat na biswalisasyon ng paksa 1.6: axis na nagsisimula sa zero,
   takbo kaysa larawan, median kaysa average sa datos na nakahilig?** Direktang suriin ang aktuwal na tsart laban sa checklist
   na ito.

4. **May pinangalanang may-ari at ritmo ng pagsusuri ba ang bawat dashboard na pinananatili namin, o may ilan lang na umiiral nang
   walang responsable sa katumpakan at kaugnayan?** Kung may dashboard na walang may-ari, sulit na agad isara ang puwang, dahil
   nabubulok ang dashboard na walang may-ari gaya ng sukatang walang may-ari.

5. **Hayag bang isinasaad ng anumang dashboard na may sukatang maaaring abusuhin sa ebalwasyon ng indibidwal kung para saan ito
   hindi?** Tingnan partikular ang dashboard na may datos ng aktibidad o karga sa on-call para sa hayag na pahayag na ito.

6. **Kung muling idisenyo ngayon ang mga dashboard mula sa wala, tagapakinig bawat tagapakinig, simula sa desisyong kailangan ng
   bawat isa, gaano kaiba ang hitsura sa kasalukuyang umiiral?** Madalas inilalantad ng eksperimento sa isip na ito kung gaano
   karaming istruktura ng dashboard ang naipon dahil sa pagkahilig sa dati sa halip na sadyang disenyo.

## Pananaw ayon sa sektor

**Startup.** Karaniwang angkop sa ganitong lawak ang iisa at simpleng dashboard, dahil madalas iisang maliit na grupo ang buong
team at pamunuan na gumagawa ng halos parehong desisyon. Ituon ang mga pamantayan ng tapat na biswalisasyon at hayag na
di-para-sa-ebalwasyong pahayag kahit sa maliit na lawak, dahil mas madaling itatag nang maaga ang mga kaugaliang ito kaysa
idagdag pagkatapos.

**Maliit na negosyo.** Nagbibigay ng makatwirang default na dashboard ang karamihan ng handang-gamiting tool; ang pangunahing
disiplina ay pagkuradurya ng mga ito tungo sa kaunting sukatang talagang nagpapabatid ng tunay na desisyon sa tiyak na negosyo,
sa halip na ipakita ang bawat sukatang kinakalkula ng tool bilang default.

**Malaking organisasyon.** Pagkakapare-pareho nang walang katigasan ang pangunahing hamon dito: kailangan ng dose-dosenang
dashboard ng team ng sapat na magkakabahaging pamantayan (tuntunin sa tapat na biswalisasyon, pagpapareha ng guardrail,
disiplina ng pagmamay-ari) para mapagkatiwalaan at maihambing, habang hinahayaan pa ring hubugin ng tiyak na pangangailangan sa
operasyon ng bawat team ang sariling tanaw. Mamuhunan sa magkakabahaging pamantayan sa disenyo ng dashboard, na ipinatutupad sa
pamamahala (paksa 1.4), sa halip na matigas na template para sa lahat o lubos na walang istrukturang magkakaibang lokal na
dashboard.

**Pamahalaan.** Kailangan ng partikular na higpit sa tapat na biswalisasyon at hayag na dokumentasyon ng pamamahala ang mga
dashboard na humaharap sa panlabas o pagsisiyasat ng tagapangasiwa, dahil ang mapanlinlang na tsart na natuklasan ng panlabas na
tagasuri ay sumisira ng kredibilidad ng institusyon nang higit sa tiyak na sukatang sangkot. Ilapat ang pinakamataas na
pamantayan ng mga rekomendasyong ito partikular sa anumang dashboard na nakaharap sa labas.

## Mga halimbawa

**Malaking organisasyon.** Ilang taon nang pinananatili ng isang kompanya sa teknolohiya ng lohistika ang iisang dashboard na
"kalusugan ng engineering" na tinitingnan kapwa ng mga engineering team at ng pamunuan ng ehekutibo, na may mahigit apatnapung
tile na sumasaklaw sa lahat mula sa bilang ng commit ng indibidwal hanggang quarterly na kinalabasan sa negosyo. Walang alinman
sa dalawa ang talagang nakinabang: binalewala ng mga inhinyero ang tile ng kinalabasan sa negosyo na walang kaugnayan sa
pang-araw-araw, at nalunod ang mga ehekutibo sa pinong sukatan ng delivery na walang konteksto para bigyang-kahulugan. Ang
paghati nito sa nakatuong anim-na-tile na dashboard sa operasyon ng team at hiwalay na walong-tile na dashboard ng pamunuan,
kapwa sumusunod sa mga pamantayan ng pagpapareha ng guardrail at tapat na biswalisasyon, ay lumikha ng masusukat na mas mataas na
pakikisangkot at, kritikal, iniulat ng mga ehekutibo na sa unang pagkakataon ay naipaliliwanag nila ang kahulugan ng mga numero
kapag tinanong ng sariling pamunuan.

**Pamahalaan.** Pinuna sa publiko ang nakaharap-sa-publikong dashboard ng serbisyong digital ng isang pamahalaang estado dahil sa
tsart na nagpapakita ng "average" na oras ng pagpoproseso gamit ang pinutol na y-axis na biswal na nagpalabis sa katamtamang
pagbuti, paglabag sa mga pamantayan ng tapat na biswalisasyon ng paksa 1.6 na nahuli at iniulat ng panlabas na mamamahayag sa
teknolohiya. Ang muling idinisenyong dashboard ng ahensiya, hayag na itinayo ayon sa mga pamantayan ng paksang ito, axis na
nagsisimula sa zero, median sa halip na average sa nakahilig-pakanang datos ng oras ng pagpoproseso, at malinaw na naka-anotang
konteksto sa anumang kapansin-pansing pagbabago, ay partikular na pinuri sa kasunod na artikulo bilang modelo ng hayag na
paghahain ng datos sa pampublikong sektor, na direktang inayos ang kredibilidad na sinira ng naunang mapanlinlang na tsart.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng sadya, tiyak sa tagapakinig, at tapat na idinisenyong dashboard ay tunay na paggamit at tunay na tiwala:
ipinakikita ng halimbawa ng kompanya ng lohistika ang tuwirang gastos ng masamang disenyo ng iisang dashboard, mababang
pakikisangkot ng dalawang nilalayong tagapakinig, at tuwirang pakinabang ng muling disenyo, masusukat na mas mataas na
pakikisangkot nang magkaroon ang bawat tagapakinig ng tanaw na talagang itinayo para sa sariling desisyon.

Kasama sa kabuuang gastos ang pagsisikap sa pagdisenyo at pagpapanatili ng ilang tiyak-sa-layuning dashboard sa halip na iisang
komprehensibong bagay, kasama ang tuluy-tuloy na disiplina ng pamamahala (pinangalanang may-ari, ritmo ng pagsusuri) na
inirerekomenda ng paksa. Katamtaman ang gastos kumpara sa panganib ng dashboard na hindi ginagamit, o mas masama, aktibong
nanlilinlang sa tagapakinig at sumisira ng kredibilidad, gaya ng kongkretong ipinakikita ng halimbawa ng pamahalaan.

## Mga anti-pattern at patibong

- **Iisang dashboard na sinusubukang pagsilbihan ang lahat ng tagapakinig:** karaniwang walang nasisilbihan nang mahusay.
- **Paghihiwalay ng may-insentibong sukatan sa guardrail nito sa magkaibang tanaw:** muling lumilikha ng panganib ng pagkalantad
  ng insentibo na binabalaan ng paksa 1.2.
- **Di-tapat na pagpili sa biswalisasyon:** nanlilinlang sa mambabasa ang pinutol na axis, piniling saklaw ng petsa, at dalawang
  axis, kung minsan may tunay na bunga sa reputasyon.
- **Walang pinangalanang may-ari o ritmo ng pagsusuri ang mismong dashboard:** nabubulok ang bagay gaya ng sukatang walang may-ari.
- **Walang hayag na pahayag kung para saan hindi ang dashboard:** nag-aanyaya sa pag-anod tungo sa ebalwasyon na binabalaan ng
  aklat sa kabuuan.
- **Komprehensibong saklaw ng tile kaysa nakatuon at batay-sa-desisyong pagkuradurya:** lumilikha ng pagkapagod sa dashboard at
  naililibing ang talagang mahalaga.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Iisang di-nakuraduryang dashboard, kung mayroon man, ang hindi mahusay na nagsisilbi sa lahat, walang
  pamantayan ng tapat na biswalisasyon o pagpapareha ng guardrail.
- **Antas 2, Pagpapaunlad:** May kaunting tanaw na tiyak sa tagapakinig, pero di-pare-pareho ang pamantayan sa biswalisasyon at
  malabo ang pagmamay-ari.
- **Antas 3, Pag-iistandardisa:** Naitatag sa buong organisasyon ang dashboard na tiyak sa tagapakinig na may pare-pareho at tapat
  na pamantayan sa biswalisasyon at pagpapareha ng guardrail, bawat isa may pinangalanang may-ari.
- **Antas 4, Pamamahala:** Sinusuri ang dashboard sa regular na ritmo, may hayag na pahayag na di-para-sa-ebalwasyon kung may
  kaugnayan, at aktibong tinatabasan ang lipas na tile.
- **Antas 5, Pag-oorkestra:** Pinagkakatiwalaan at mahusay na pinamamahalaang kakayahan ang gawi sa disenyo ng dashboard, at
  makapagtuturo ang organisasyon ng tiyak na pagkakataong inayos o binuo ng tapat at mahusay na disenyo ang tiwala ng
  stakeholder.

## Mga ideyang pag-uusapan

1. Sino ang aktuwal na pangunahing tagapakinig ng kasalukuyang dashboard, laban sa nilalayon?
2. Pinaghihiwalay ba ng alinman sa dashboard ang sukatan sa guardrail nito?
3. Papasa ba ang kasalukuyang tsart sa audit ng tapat na biswalisasyon?
4. May malinaw na pinangalanang may-aring may pananagutan ba ang bawat dashboard na pinananatili namin?
5. Ano ang magiging hitsura ng muling disenyo mula sa wala, na inuuna ang tagapakinig?

## Mahahalagang punto

- Magdisenyo ng **dashboard na tiyak sa tagapakinig** para sa tiyak na desisyon, hindi iisang komprehensibong bagay para sa lahat.
- Ilapat ang mga **pamantayan ng tapat na biswalisasyon** (paksa 1.6) bilang mahigpit na rekisito: axis na nagsisimula sa zero,
  takbo kaysa larawan, median kaysa average sa nakahilig na datos.
- **Huwag kailanman paghiwalayin ang may-insentibong sukatan sa guardrail nito** sa magkaibang tanaw; panatilihin ang magkapareha
  sa iisang dashboard.
- Magtalaga ng **pinangalanang may-ari at ritmo ng pagsusuri** sa bawat dashboard, gaya ng hinihingi ng paksa 1.4 sa anumang
  pinamamahalaang sukatan.
- Hayag na isaad kung **para saan hindi ang dashboard**, lalo kung maaaring abusuhin sa ebalwasyon ng indibidwal ang datos ng
  aktibidad o karga sa operasyon.

## Mga sanggunian at karagdagang babasahin

- *The Visual Display of Quantitative Information*, by Edward R. Tufte
  (ang pundasyong teksto sa tapat at mataas-na-integridad na biswalisasyon ng datos).
- *Storytelling with Data*, by Cole Nussbaumer Knaflic (praktikal na disenyo ng dashboard at tsart para sa tagapakinig sa
  negosyo).
- *Information Dashboard Design*, by Stephen Few (mga prinsipyo ng disenyong tiyak sa dashboard para sa mabisa at tapat na
  komunikasyon).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (ang disiplina ng pagpapareha ng sukatan na direktang inilalapat ng paksang ito sa ayos ng
  dashboard).
