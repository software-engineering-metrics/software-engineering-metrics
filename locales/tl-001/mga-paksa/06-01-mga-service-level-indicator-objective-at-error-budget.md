# 6.1 Mga service level indicator, objective, at error budget

## Pangkalahatang-ideya at motibasyon

Nag-ambag ang **[site reliability engineering](https://en.wikipedia.org/wiki/Site_reliability_engineering) (SRE)**, ang
disiplinang pinangunahan ng Google at idinokumento sa aklat na *Site Reliability Engineering*, ng bokabularyong direktang
pinagtatayuan ng paksang ito: ang **service level indicator (SLI)** ay direktang nasukat na senyales ng kalusugan ng
serbisyo, latency ng kahilingan, antas ng mali, availability. Ang **service level objective (SLO)** ay ang target na
saklaw ng indikador na iyon, halimbawa, 99.9% ng kahilingan ang nagtatagumpay sa loob ng 200 milisegundo. At ang **error
budget** ay ang pinahihintulutang kakulangan, ang 0.1% ng kahilingang maaaring pumalya, na itinuturing hindi depektong
aalisin kundi nagagastos na resource na maaaring sadyang gamitin para tumanggap ng panganib: pagpapadala ng mapanganib na
pagbabago, pagpapatakbo ng eksperimento, o simpleng pagtanggap na hindi maaabot ang perpektong pagiging maaasahan at,
lampas sa tiyak na punto, hindi sulit sa gastos.

Ang huling ideyang ito, ang error budget bilang nagagastos na resource sa halip na numerong pababain patungong zero, ang
pinakamahalagang konsepto ng paksang ito at marahil ng buong bahagi. Nilulutas nito ang tensiyong nagpapahirap sa maraming
organisasyon: gusto ng engineering na magpadala ng feature at tumanggap ng makatwirang panganib; gusto ng operasyon ang
pinakamataas na katatagan. Kung walang pinagsasaluhan at sinusukat na error budget, nagiging walang katapusan at
may-pulitikang negosasyon ito. Kapag mayroon, nagiging simple at obhetibong tuntunin: gumastos nang malaya habang may
natitira, bumagal at awtomatikong unahin ang gawa sa katatagan kapag naubos. Ginagawa nitong aritmetika ang pilosopikal na
di-pagkakasundo.

Sa malalaking team, ang mga SLO at error budget ang nagpapagawa sa pagiging maaasahan na masusukat at mapagtatawaran sa
halip na di-maaabot at di-binabanggit na ganap na tahimik na hindi naaabot ng bawat team habang malabong nakokonsensiya.
Ginagamit ng malalaking organisasyon ang SLO para magtakda ng malinaw at kontraktuwal na inaasahan sa pagitan ng mga team at
sa mga customer; ginagamit ng mga pamahalaang nagpapatakbo ng kritikal na imprastrukturang pampubliko ang mga ito para
magtakda ng naipagtatanggol at makatwiran sa publikong target sa halip na imposibleng pamantayan ng kasakdalan na walang
tunay na sistemang makatutugon.

## Mga pangunahing prinsipyo

- **Maling target ang 100% na pagiging maaasahan sa halos anumang sistema.** Karaniwang di-maaabot, at ang paghabol dito
  lampas sa tiyak na punto ay aktibong ipinagpapalit ang tulin nang walang makabuluhang pakinabang sa gumagamit.
- **Dapat sumalamin ang SLO sa talagang napapansin at pinahahalagahan ng gumagamit**, hindi arbitraryong bilog na numerong
  pinili dahil nakapapanatag pakinggan.
- **Ginagawa ng error budget ang pagiging maaasahan na nagagastos na resource**, na nagbibigay sa engineering at operasyon
  ng pinagsasaluhan at obhetibong tuntunin kung kailan magmabilis at kung kailan bumagal.
- **Dapat sukatin ang SLI mula sa aktuwal na karanasan ng gumagamit** kung maaari, hindi lang sa sariling iniuulat na
  kalusugan ng panloob na sistema.
- **Nagpapasimula ng paunang itinakda at napagkasunduang tugon ang pagkaubos ng error budget**, hindi biglaang pagtatalo sa
  bawat pagkakataon.

## Mga rekomendasyon

### Pumili ng mga SLI na sumasalamin sa tunay na karanasan ng gumagamit

Pumili ng mga indikador na sinusukat nang kasinglapit sa aktuwal na karanasan hangga't maaari: antas ng tagumpay at latency
ng kahilingan sa edge o load balancer, hindi lang panloob na health check na maaaring mag-ulat na "malusog" habang
nakararanas ng tunay na problema ang gumagamit. Maling bagay ang sinusukat ng SLI na sumusukat ng bagay na hindi kailanman
napapansin ng gumagamit, panloob na bahaging teknikal na nakabukas habang pumapalya pa rin ang kabuuang kahilingan, gaano man
kadali itong i-instrument.

### Itakda ang target ng SLO batay sa talagang kailangan ng gumagamit, hindi arbitraryong bilog na numero

Labanan ang awtomatikong pagtatakda ng target gaya ng "99.99% uptime" dahil lang kahanga-hangang mahigpit pakinggan. Sa halip,
saliksikin kung anong antas ang talagang napapansin at pinahahalagahan ng gumagamit, batay sa kasaysayang datos ng insidente,
pananaliksik sa gumagamit, at naipakitang gastos ng bawat dagdag na hakbang, dahil ang pag-akyat mula 99.9% tungo sa 99.99% ay
madalas higit na mas mahal sa pagsisikap sa engineering kaysa mula 99% tungo sa 99.9%, para sa lumiliit at kalaunan
bale-walang pakinabang na mapapansin ng gumagamit.

### Ituring ang error budget na nagagastos na resource na may paunang itinakdang tugon sa pagkaubos

Direktang kalkulahin ang error budget mula sa SLO (ang target na 99.9% availability sa 30 araw ay nagpapahintulot ng humigit
43 minutong downtime) at tuluy-tuloy na subaybayan ang paggastos. Magkasundo, nang maaga at bago ang anumang tiyak na
insidente, sa mangyayari kapag naubos: ang karaniwan at mabisang patakaran ay hihinto ang gawa sa feature at awtomatikong
lilipat ang priyoridad ng team sa pagiging maaasahan hanggang makabawi ang badyet. Inaalis ng paunang tuntuning ito ang
pangangailangang muling pagtalunan ang kapalit sa gitna ng presyon sa bawat insidente.

### Gamitin ang error budget para sa sadya at may-kabatirang desisyon sa panganib

Hindi itatago ang malusog at di-pa-nagagastos na error budget; pahintulot ito na tumanggap ng makatwirang panganib, magpadala
ng pagbabagong mataas pero katanggap-tanggap ang panganib, magpatakbo ng eksperimento sa chaos engineering (direktang saklaw
ng paksa sa chaos engineering ng kapatid na aklat na `software-engineering-guide`), o tumanggap ng mas mapanganib na
pagbabago sa arkitektura, dahil umiiral ang badyet mismo para sadyang gastusin sa halip na panatilihing di-nagagalaw. Ang
error budget na hindi kailanman nagagastos ay nagpapahiwatig ng masyadong konserbatibong team o SLO na masyadong maluwag
kaugnay ng aktuwal na naabot, na kapwa sulit siyasatin.

### Pana-panahong suriin at baguhin ang SLO, batay sa ebidensiya, hindi sa nakagawian

Maaaring hindi na sumasalamin sa kasalukuyang inaasahan ng gumagamit, arkitektura, o priyoridad ng negosyo ang SLO na itinakda
ilang taon na. Suriin ang mga SLO nang regular, tinitingnan ang kasaysayang naabot na pagiging maaasahan, puna ng gumagamit,
at kung kumakatawan pa ang target sa makabuluhang punto ng kapalit sa halip na madaling maabot na maaaring higpitan para
magbigay-daan sa dagdag na tulin sa iba, o di-makatotohanang epektibong isinuko na ng team.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Walang pormal na SLO (di-binabanggit na "kasing-maaasahan hangga't maaari") | Walang gastos sa pag-setup | Walang katapusan at walang-batayang negosasyon ng tulin at katatagan; walang pinagsasaluhang tuntunin |
| Mapangarap at napakataas na SLO (99.99%+) | Nagpapahiwatig ng kaseryosohan sa pagiging maaasahan | Madalas di-kailangang gastos; lumiliit ang balik lampas sa napapansin ng gumagamit |
| SLO na batay sa ebidensiya at karanasan ng gumagamit | Sumasalamin sa tunay na halaga; naipagtatanggol at maaabot | Kailangan ng tunay na datos at pagsusuri para tamang maitakda |
| Error budget na may paunang itinakdang tugon | Inaalis ang biglaang negosasyon; obhetibo at mabilis na pagpapasya | Kailangan ng pagsang-ayon ng organisasyon at disiplina para talagang sundin ang tuntunin |

Ang pangunahing tensiyon ay **hangarin laban sa maaabot**. Ang mataas at mapangarap na SLO ay parang nagpapahiwatig ng
kaseryosohan sa kalidad, pero ang paghabol sa pagiging maaasahan lampas sa napapansin ng gumagamit ay ipinagpapalit ang tunay
na tulin nang walang tunay na pakinabang, at ang di-makatotohanang target na hindi kailanman naaabot ng team ay nagtuturo sa
lahat na huwag na itong seryosohin. Lutasin ito sa pagbabatay ng SLO sa aktuwal na ebidensiya, ano ang napapansin ng
gumagamit, ano ang naabot ng sistema sa kasaysayan, magkano ang bawat dagdag na hakbang, sa halip na sa hangarin o kagustuhang
magmukhang mahigpit sa scorecard.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Nakabatay ba sa ebidensiya ng talagang napapansin ng gumagamit ang kasalukuyang SLO, o itinakda dahil sa pangarap na
   parang angkop na seryoso ang mataas na numero?** Tuntunin ang pinagmulan ng target, kung kaya, at tapat na tasahin kung
   sumasalamin sa tunay na pananaliksik sa gumagamit o sa kutob ng engineering lang.

2. **May paunang itinakda at napagkasunduang tugon ba kami sa pagkaubos ng error budget, o muling pinagtatalunan ang
   kapalit tuwing mangyayari?** Kung ang huli ang tapat na sagot, sulit isara ang puwang bago pilitin ng susunod na
   insidente ang pagtatalo sa gitna ng presyon.

3. **Talaga bang sadyang nagagastos ang error budget, sa pagbabagong kalkulado ang panganib o eksperimento, o aksidente lang
   nauubos sa mga insidente?** Ang badyet na hindi kailanman sadyang ginagastos ay maaaring magpahiwatig ng labis na
   maingat na team na nakaliligtaan ang lehitimong pagkakataong pinaposible ng badyet.

4. **Sinusukat ba ang SLI mula sa tunay na karanasan ng gumagamit, o sa kalusugan ng panloob na sistema na maaaring hindi
   sumasalamin sa nararanasan ng gumagamit?** Tingnan ang kasalukuyang instrumentasyon laban sa pagkakaibang ito; karaniwang
   puwang ito kahit sa hinog na programa.

5. **Kailan namin huling sinuri ang SLO laban sa kasalukuyang ebidensiya, at may nagbago ba, inaasahan ng gumagamit,
   arkitektura, priyoridad ng negosyo, na magbibigay-katwiran sa pagbabago?** Kung wala kayong maalalang kamakailang
   pagsusuri, sulit talakayin ang kawalang iyon.

6. **Magkano ang magagastos, sa pagsisikap sa engineering, sa pag-akyat ng SLO ng isa pang "siyam" ng pagiging maaasahan, at
   makatwiran ba ito ng anumang tunay na pakinabang sa gumagamit?** Tumutulong ang kongkretong balangkas na ito ng gastos at
   pakinabang na ibatay sa tunay na numero ang tensiyon ng hangarin at maaabot sa halip na sa abstraktong gusto.

## Pananaw ayon sa sektor

**Startup.** Madalas di-kailangan ang pormal na SLO sa napakaaga, kapag direkta at impormal na makatutugon ang team sa
problema. Magtibay ng kahit magaspang at impormal na SLO kapag may tunay nang nagbabayad na customer na umaasa sa uptime,
dahil ang disiplina ng hayag na target, kahit maluwag ang pagsubaybay, ay tumutulong unahin ang gawa sa pagiging maaasahan
laban sa presyon ng feature nang mas maaga kaysa naiisip ng karamihan ng batang kompanya.

**Maliit na negosyo.** Iniuulat ng karamihan ng modernong hosting at observability platform ang batayang datos ng uptime at
latency sa kaunting pag-setup; gamitin ito para magtakda ng simple at maaabot na SLO sa halip na mapangarap na hindi
realistikong masusubaybayan o makikilusan sa limitadong kapasidad sa operasyon.

**Malaking organisasyon.** Madalas pinagbabatayan ng mga SLO sa lawak na ito ang kontraktuwal na service level agreement na
may tunay na bunga sa pananalapi, kaya lalong mahalaga ang pagtatakda ng target batay sa ebidensiya at disiplinadong
pamamahala ng error budget. Mamuhunan sa SLI na talagang batay sa karanasan ng gumagamit sa halip na maginhawang panloob na
health check, at pormal na itatag ang paunang patakaran sa pagkaubos, na may pagsang-ayon ng ehekutibo, bago kailanganin sa
gitna ng presyon.

**Pamahalaan.** Minsan may bigat sa batas o regulasyon ang target ng pagiging maaasahan para sa kritikal na imprastrukturang
pampubliko, at ang di-makatotohanan at di-naabot na target na natuklasan sa audit o pampublikong insidente ay lubhang
sumisira sa kredibilidad ng institusyon. Magtakda batay sa tunay at nakadokumentong pangangailangan ng gumagamit at misyon,
at hayag sa publiko na ipaliwanag ang sadyang kapalit na kinakatawan ng error budget, sa halip na magpahiwatig ng di-maaabot
na pamantayan ng kasakdalan.

## Mga halimbawa

**Malaking organisasyon.** Ilang taon nang "pinakamataas na uptime" ang target ng isang kompanya sa cloud storage nang walang
pormal na SLO, na humantong sa talamak at di-nalutas na tensiyon ng product team (gustong mabilis magpadala) at
infrastructure team (gustong pinakamaingat), na muling pinagtatalunan sa bawat pulong ng pagpaplano ng release. Ang
pagtibay ng pormal na 99.95% availability na SLO na may hayag na error budget at paunang patakaran, awtomatikong humihinto
ang gawa sa feature kapag naubos, ay ganap na lumutas sa umuulit na negosasyon: nakikita ng dalawang team ang parehong
numero at sumasang-ayon sa parehong tuntunin, at iniulat ng kompanya ang masusukat na pagtaas ng naipadalang feature sa mga
panahong malusog ang badyet kasama ang masusukat at sadyang pagbagal sa dalawang panahon sa sumunod na taon nang talagang
naubos ang badyet, eksaktong ayon sa layunin ng patakaran.

**Pamahalaan.** Ilang taon nang tumatakbo ang sistema ng pampublikong alerto ng isang pambansang serbisyo sa panahon sa
impormal na inaasahang "laging magagamit", walang nakadokumentong target at may malaki at di-natutugunang bigat sa on-call
team na sumusubok tugunan ang di-binabanggit at epektibong imposibleng pamantayan. Ang bagong pormal na SLO, 99.9%
availability na may malinaw na paliwanag ng error budget sa publiko, ay nagbigay sa operations team ng hayag at
naipagtatanggol na pahintulot na mag-iskedyul ng planadong maintenance window sa loob ng badyet, bagay na pinahirap sa
pulitika ng naunang di-binabanggit na "laging magagamit" kahit talagang kailangan para sa pangmatagalang kalusugan ng
sistema. Ang pampublikong komunikasyong direktang nagpapaliwanag ng konsepto ng error budget, sa halip na itago, ay
tinanggap nang mabuti bilang tanda ng tapat at hinog na gawi sa operasyon sa halip na paghina ng pangako sa kalidad ng
serbisyo.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng pormal na pagtibay ng SLO at error budget ay paglutas sa walang katapusan at magastos sa pulitikang negosasyon
ng tulin at katatagan sa iisa, pinagsasaluhan, at obhetibong tuntunin. Kongkreto itong ipinakikita ng halimbawa sa cloud
storage: nalutas ng iisang pormal na target at paunang patakaran ang mga taon ng umuulit at di-nalutas na tensiyon ng
dalawang team, na pinalaya ang malaking lakas ng organisasyong dating napupunta sa paulit-ulit na pagtatalo sa parehong
kapalit.

Kasama sa kabuuang gastos ang pagsisikap sa pagsusuri para tamang magtakda ng target batay sa ebidensiya at ang disiplinang
sundin ang paunang tugon kahit sa presyong magpadala pa rin ng lubhang gustong feature. Totoo ang gastos ng disiplinang
iyon, pero higit na mas mababa kaysa sa tuluy-tuloy na gastos ng di-nalutas at talamak na negosasyong kumakain ng lakas ng
organisasyon sa bawat siklo ng pagpaplano nang walang hanggan.

## Mga anti-pattern at patibong

- **Pagtatakda ng mapangarap na SLO na walang ebidensiya:** lumilikha ng di-makatotohanang target na hindi na seseryosohin ng
  team, o di-kailangang mahal na humahabol sa pakinabang na hindi napapansin ng gumagamit.
- **Walang paunang tugon sa pagkaubos ng error budget:** pinipilit ang parehong mahirap na pagtatalo sa gitna ng presyon
  tuwing mangyayari.
- **Pagsukat ng SLI mula sa kalusugan ng panloob na sistema sa halip na tunay na karanasan ng gumagamit:** maaaring mag-ulat
  na "malusog" habang may tunay na problema ang gumagamit.
- **Hindi kailanman sadyang paggastos ng malusog na error budget:** maaaring magpahiwatig ng labis na pag-iingat at
  nakaligtaang lehitimong pagkakataon.
- **Pagtatakda ng target nang isang beses at hindi na binabalikan:** maaaring lumuma ang SLO habang nagbabago ang inaasahan,
  arkitektura, at priyoridad.
- **Pagturing sa patakaran ng error budget na opsiyonal sa gitna ng presyon:** walang tunay na halaga sa pagpapasya ang
  paunang tuntuning natatabunan kapag di-maginhawa.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Di-binabanggit o mapangarap ang target ng pagiging maaasahan, walang pormal na SLO, SLI, o error
  budget.
- **Antas 2, Pagpapaunlad:** May impormal na SLO ang ilang serbisyo, pero maaaring hindi sumasalamin ang SLI sa tunay na
  karanasan at walang paunang patakaran sa pagkaubos.
- **Antas 3, Pag-iistandardisa:** Pare-parehong itinatag sa kritikal na serbisyo ang SLO batay sa ebidensiya, SLI batay sa
  tunay na karanasan ng gumagamit, at paunang patakaran sa pagkaubos.
- **Antas 4, Pamamahala:** Aktibo at sadyang ginagastos ang error budget sa kalkuladong pagtanggap ng panganib, at regular na
  sinusuri at binabago ang SLO batay sa ebidensiya.
- **Antas 5, Pag-oorkestra:** Isinama sa buong organisasyon ang SLO at error budget bilang pinagsasaluhan at obhetibong
  mekanismo sa pagbabalanse ng tulin at katatagan, at makapagtuturo ng tiyak na desisyong pinaposible ng balangkas na hindi
  sana malulutas nang kasing-husay ng walang-batayang negosasyon.

## Mga ideyang pag-uusapan

1. Nakabatay ba sa ebidensiya o hangarin ang kasalukuyang SLO?
2. May paunang tugon ba sa pagkaubos ng error budget na talagang susundin namin sa gitna ng presyon?
3. Kailan namin huling sadyang ginastos ang malusog na error budget sa kalkuladong panganib?
4. Sumusukat ba ang SLI ng tunay na karanasan ng gumagamit o ng maginhawang panloob na health check?
5. Magkano ang pag-akyat ng SLO ng isa pang "siyam", at makatwiran ba ang gastos?

## Mahahalagang punto

- Sumusukat ang **service level indicator (SLI)** ng tunay na karanasan ng gumagamit; ang **service level objective (SLO)** ang
  target na batay sa ebidensiya; ang **error budget** ang pinahihintulutang kakulangang sadyang nagagastos.
- **Karaniwang maling target ang 100% na pagiging maaasahan**; ibatay ang SLO sa talagang napapansin ng gumagamit at sa tunay
  na gastos ng bawat dagdag na hakbang.
- Ituring ang error budget na **nagagastos na resource na may paunang tugon sa pagkaubos**, para hindi na muling pagtalunan
  ang tulin laban sa katatagan sa gitna ng presyon.
- Sukatin ang SLI mula sa **tunay na karanasan ng gumagamit**, hindi lang sa maginhawang panloob na health check.
- **Pana-panahong suriin at baguhin ang SLO** batay sa ebidensiya, dahil nawawalan ng silbi ang lumang target habang
  nagbabago ang sistema at gumagamit.

## Mga sanggunian at karagdagang babasahin

- *Site Reliability Engineering: How Google Runs Production Systems*, by
  Betsy Beyer, Chris Jones, Jennifer Petoff, and Niall Richard Murphy, eds.
  (ang pangunahing tekstong tumutukoy sa mga SLI, SLO, at error budget).
- *The Site Reliability Workbook*, by Betsy Beyer, Niall Richard Murphy,
  David K. Rensin, Kent Kawahara, and Stephen Thorne, eds. (praktikal na gabay sa pagpapatupad ng SLO at error budget).
- *Implementing Service Level Objectives*, by Alex Hidalgo (komprehensibong gabay na nakatuon sa praktisyuner sa
  pagdisenyo at pagsasaoperasyon ng SLO).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (ugnayan ng gawi sa pagiging maaasahan at pagganap sa paghahatid).
