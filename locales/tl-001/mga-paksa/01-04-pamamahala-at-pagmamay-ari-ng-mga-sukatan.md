# 1.4 Pamamahala at pagmamay-ari ng mga sukatan

## Pangkalahatang-ideya at motibasyon

Ang sukatang walang may-ari ay pagtatalong naghihintay mangyari. Magkaiba ang pagkalkula ng dalawang
team sa "aktibong user" at naubos ang pulong sa pagtutugma ng numero sa halip na pamahalaan ang takbo;
isang tile sa dashboard na walang nag-aalaga ang tahimik na naluluma nang ilang buwan bago may
makapansin; sukatang orihinal na ginawa para sa diagnosis ng isang team ang ginamit ng iba sa
layuning hindi kailanman idinisenyong suportahan ng orihinal na kahulugan. Wala sa mga ito ang
problema sa pagsukat sa estadistikang diwa. Problema ito sa pamamahala, at malulutas sa parehong
disiplinang inilalapat na ng mga organisasyon sa code: hayag na pagmamay-ari, nakadokumentong
[pinagmumulan ng katotohanan](https://en.wikipedia.org/wiki/Single_source_of_truth), at proseso ng
pagsusuri.

Hindi burokrasya para sa sarili ang pamamahala. Ito ang nagpapatagal sa programa ng pagsukat kapag
tumama sa lawak ng organisasyon. Kaya ng isang team na itago sa isip ng isang tao ang mga kahulugan
at ituwid ang pagkaligaw sa araw-araw na usapan. Hindi iyon kaya ng organisasyong may dose-dosenang
team na bawat isa ay gumagawa at kumokonsumo ng sukatan. Kung walang pamamahala, tahimik na lumilihis
ang mga kahulugan, dumarami ang sukatan nang walang nagtatabas, at sa oras na mapansin ng pamunuang
nagkakasalungat ang dalawang ulat, ang gastos ng pagtutugma ay ilang ulit nang nabayaran sa
nasayang na pulong at naagnas na tiwala.

Sa malalaking organisasyon at pamahalaan, may dagdag na bigat ang pamamahala dahil lalong nagpapakain
ang mga sukatan sa mga desisyong may tunay na bunga, paglalaan ng badyet, pampublikong ulat ng
pagganap, kontrata sa vendor, na mas tumatagal kaysa sa sinumang gumawa ng orihinal na dashboard. Ang
metrics charter na nakaliligtas sa pagpapalit ng tauhan, na mababasa at mauunawaan ng anumang bagong
kasapi, ang nagpapanatiling pareho ng kahulugan ng mga numero limang taon mula ngayon gaya ng ngayon.

## Mga pangunahing prinsipyo

- **May eksaktong isang may-ari ang bawat sukatan.** Walang may-ari ang pinagsasaluhang pagmamay-ari;
  kapag lahat ang may-ari ng kahulugan, walang nag-aalaga.
- **May iisang pinagmumulan ng katotohanan ang sukatan.** Ang dalawang sistemang magkaiba ang
  pagkalkula sa iisang sukatan ay pagkabigo sa pamamahala na naghihintay lumitaw.
- **Nakasulat ang pamamahala, hindi kaalamang pang-tribo.** Ang metrics charter na nasa memorya lang
  ng isang tao ay hindi nakaliligtas sa pag-alis niya.
- **Kasinghalaga ng paggamit ang pagreretiro.** Ang malusog na programa ay nagtatabas nang kasingsadya
  ng paglago.
- **Lumalaki ang pamamahala ayon sa bunga, hindi sa dami ng sukatan.** Mas mabigat na pamamahala ang
  kailangan ng sukatang nagpapakain sa pampublikong ulat kaysa sa ginagamit ng isang team para i-debug
  ang sariling sprint.

## Mga rekomendasyon

### Sumulat ng metrics charter para sa bawat hanay ng sukatang tumatawid sa hangganan ng team

Ang **metrics charter** ay maikli at buhay na dokumentong nagsasaad ng layunin ng hanay ng sukatan,
mga hayag na hindi-layunin (dito nabibilang ang pagkakaiba sa paksa 1.1 ng pang-diagnose at
pang-ebalwasyon), may-ari at pinagmumulan ng katotohanan ng bawat sukatan, at dalas ng pagsusuri.
Panatilihin sa isang pahina. Ipinakikita ng file na [metrics-charter-example.md](../mga-halimbawa/metrics-charter-example.md) sa
kasamang repository ng aklat ang hugis. Nababasa ang ganitong kaikling charter; hindi ang charter na
lumobo bilang dokumento ng patakaran.

### Magtalaga ng pinangalanang may-ari sa bawat sukatan, hindi team

Ang "ang platform team ang may-ari ng sukatang ito" ay nagkakalat ng pananagutan hanggang wala nang
talagang nag-aalaga. Pangalanan ang tao o tiyak at may pananagutang papel. Responsable ang may-aring
iyon na manatiling tumpak ang kahulugan, malusog ang instrumentasyon, at sagutin ang tanong na "bakit
mukhang mali ang numerong ito" kapag di maiiwasang lumitaw. Maaari at dapat umikot ang pagmamay-ari
habang nagpapalit ng papel ang mga tao, pero dapat laging may pinangalanang kasalukuyang may-ari ang
charter, hindi kailanman blangko.

### Magtakda ng iisang pinagmumulan ng katotohanan bawat sukatan at ipagbawal ang magkahiwalay na pagkalkula

Kapag magkaiba ang pagkalkula ng dalawang sistema sa sukatang iisa ang pangalan, halimbawa binibilang
ng "aktibong user" ng isang team ang login at ng isa pa ang tawag sa API, higit na mas mahal sa mga
pulong ng pagtutugma ang nagiging di-pagkakasundo kaysa sa kung nagkasundo sa iisang pinagmumulan sa
simula. Pangalanan sa charter ang awtoritatibong sistema sa bawat sukatan, at ituring ang anumang
ibang pagkalkula ng parehong sukatan na bug na aayusin o sukatang iba ang pangalan na dapat ibahin.

### Isama sa dalas ng pamamahala ang pagsusuri para sa pagreretiro

Ang programang puro dagdag lang ay nag-iipon ng kalat sa dashboard na walang makakikilos (paksa 1.1).
Sa bawat pagsusuri ng pamamahala, kasabay ng pagmumungkahi ng bago, itanong kung alin sa mga umiiral
ang hindi nakapagbigay-kaalaman sa desisyon sa huling dalawang siklo at kandidato sa pagreretiro.
Hindi pagkabigo ang pagreretiro; ito ang parehong disiplinang inilalapat ng malusog na codebase sa
patay na code.

### Iangkop ang higpit ng pamamahala sa bunga, hindi sa dami

Hindi lahat ng sukatan ay nangangailangan ng parehong proseso. Halos walang kailangang pamamahala ang
sukatang inimbento ng isang team para i-debug ang sariling sprint lampas sa pagkaalam ng team kung ano
ang ibig sabihin nito. Ang sukatang nagpapakain sa scorecard ng ehekutibo, pampublikong ulat ng
pagganap, o sahod ng indibidwal ay kailangan ng nakadokumentong kahulugan, pinangalanang may-ari,
audit trail, at pag-apruba bago ilunsad. Itugma ang bigat ng proseso sa bunga ng pagkakamali ng
sukatan, hindi sa kung ilan ang sukatan.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Walang pormal na pamamahala | Mabilis, magaan sa maliliit na team | Lumilihis ang kahulugan; kumakalat ang pagmamay-ari; lumolobo ang dashboard nang walang pumipigil |
| Magaang charter bawat hanay ng sukatan | Mura, nababasa, lumalaki kasabay ng organisasyon | Kailangan ng disiplina para manatiling sariwa; maaaring laktawan sa presyon ng deadline |
| Mabigat na sentral na lupon ng pamamahala | Matibay na pagkakapare-pareho at audit trail | Mabagal mag-apruba ng bago; maaaring maging bara na iniiwasan ng mga team |
| Pamamahalang iniangkop sa bunga | Itinutugma ang pagsisikap sa tunay na panganib | Kailangan ng paghatol para tamang mauri ang bunga; maaaring i-game sa pagmamaliit ng nakataya |

Ang pangunahing tensiyon ay **pagkakapare-pareho laban sa bilis**. Lumilikha ang mabigat na sentral na
pamamahala ng mapagkakatiwalaan at pare-parehong sukatan pero pinababagal ang team sa mismong oras na
gusto nitong mag-instrument nang mabilis para sagutin ang apurahang tanong. Lutasin ang tensiyon sa
pag-aangkop ng bigat ng pamamahala sa bunga: hayaang malayang mag-instrument ang mga team para sa
sariling diagnosis, at hingin ang buong disiplina ng charter, pagmamay-ari, at pag-apruba kapag
tumawid na ang sukatan sa hangganan ng team o nagpakain sa gamit na pang-ebalwasyon o pampubliko.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **May pinangalanang may-ari ba ang bawat sukatang tumatawid sa hangganan ng team, at kikilalanin ba
   ng may-aring iyon na siya ang may pananagutan kung tatanungin ngayon?** Hindi sagot ang "ang
   platform team ang may-ari"; tiyak na tao o papel ang sagot. I-audit ang mga sukatang tumatawid ng
   team at tingnan kung alam ng pinangalanang may-ari, kung mayroon, na hawak niya ang responsibilidad.

2. **Saan namin kasalukuyang kinakalkula sa dalawang magkaibang paraan ang sukatang iisa ang pangalan,
   at gaanong oras na ang naubos sa pagtutugma?** Isa ito sa pinakamahal at pinakakaraniwang pagkabigo
   sa pamamahala sa malalaking organisasyon, at lubos na maiiwasan sa nakadokumentong iisang
   pinagmumulan. Magdala ng tunay na halimbawa kung mayroon at tuntunin ang gastos.

3. **Kailan kami huling nagretiro ng sukatan, at ano ang nag-udyok sa desisyon?** Ang organisasyong
   paraan lang ng pagdaragdag ang mailalarawan, hindi ang pag-aalis, ay nag-iipon ng utang sa
   dashboard. Kung wala kayong maalalang pagreretiro, iyon na mismo ang sagot sa tanong.

4. **Nakaayon ba sa bunga ang aming proseso ng pamamahala, o pareho ang bigat ng pagsusuri sa bawat
   sukatan anuman ang nakataya?** Pinababagal ng sobrang bigat sa mababang nakataya ang gawain nang
   walang pakinabang sa kaligtasan; tunay na panganib ang sobrang gaan sa sukatang nagpapakain sa
   pampublikong ulat o desisyon sa sahod. Imapa ang mga sukatan ayon sa bunga at tapat na ihambing ang
   bigat ng proseso.

5. **Ano ang nangyayari sa pagmamay-ari ng sukatan kapag nagpalit ng papel o umalis ang gumawa nito?**
   Naglalaho kasama ng tao ang metrics charter na nasa isip lang niya. Subukan ito sa pagpili ng
   sukatan at pagtatanong kung mauunawaan ng bagong kawani, mula sa nakasulat na dokumentasyon lang,
   ang kahulugan, pinagmumulan ng katotohanan, at layunin.

6. **Paano namin malalaman kung tahimik na nagbago ang kahulugan ng sukatan?** Halos di-nakikita ang
   pagbabago sa paraan ng pagkalkula nang walang pagbabago sa pangalan o tala sa kasaysayan hanggang
   may maghambing ng luma at bagong datos at makatagpo ng putol na hindi maipaliwanag. Talakayin kung
   may anumang anyo ng change log ang inyong mga sukatan ngayon.

## Pananaw ayon sa sektor

**Startup.** Kalabisan ang pormal na pamamahala sa team na lima na alam na ng lahat ang ibig sabihin
ng bawat numero. Ang iisang disiplinang sulit ipasok nang maaga ay ang pagpapangalan nang nakasulat ng
iisang may-ari bawat sukatan, dahil halos walang gastos at napipigilan ang kalituhan habang dumarating
ang unang ilang bagong tao at nagtatanong kung ano ang ibig sabihin ng numero.

**Maliit na negosyo.** Dito, ang pamamahala ay kadalasang pagpili at paninindigan sa iisang tool bilang
pinagmumulan ng katotohanan ng bawat sukatan sa halip na hayaang tahimik na magkaiba ang mga
spreadsheet at built-in na dashboard ng platform. Isulat ang charter bilang iisang pinagsasaluhang
dokumento, kahit impormal, para malaman ng bagong empleado ang ibig sabihin ng numero nang hindi
nagtatanong-tanong.

**Malaking organisasyon.** Dito nagbubunga ang pamamahala. Iisahin ang kahulugan sa mga yunit ng
negosyo, hingin ang charter sa anumang nagpapakain sa scorecard ng ehekutibo, at isama ang pagsusuri sa
pagreretiro sa paulit-ulit na dalas, dahil mabilis na nagiging mahal ang paglobo ng dashboard sa lawak
na ito, kapwa sa pagpapanatili at sa nawawalang kredibilidad kapag nag-ulat ang dalawang dibisyon ng
magkasalungat na numero para sa iisang bagay.

**Pamahalaan.** Madalas may legal o pang-audit na bahagi ang pamamahala rito: maaaring kailangang
tumugon ang nailathalang sukatan sa pag-uulat na ayon sa batas, at maaaring may tunay na bunga sa
pulitika ang pagbabago ng kahulugan. Idokumento sa publiko ang metodolohiya, ipirmi ang kahulugan sa
mga panahon ng pag-uulat maliban kung hayag na nabigyang-katwiran ang pagbabago, at ituring na
tuluy-tuloy na gawi ng pamamahala ang independiyenteng audit ng kahulugan, hindi lang ng kasalukuyang
halaga.

## Mga halimbawa

**Malaking organisasyon.** Natuklasan ng isang multinasyonal na kompanya ng software, habang pinagsasama
matapos ang pagbili, na magkaiba ang kahulugan ng "deployment frequency" sa dalawa nitong
pinakamalaking yunit: binibilang ng isa ang bawat push sa staging, ang isa ay mga release lang sa
production. Mahigit isang taon nang inihahambing ng pamunuan ang pagganap sa paghahatid ng dalawang
yunit gamit ang mga numerong hindi pala maihahambing. Ang lunas ay lupon ng pamamahala ng sukatan sa
buong kompanya na naglathala ng iisang glosaryo ng kahulugan (nasasalamin sa paksa 9.2 ng aklat),
hiningan ang bawat team ng pagpapatunay ng pagsunod, at inireretiro ang malalabong lokal na kahulugan
sa loob ng isang quarter.

**Pamahalaan.** Natuklasan ng pambansang tanggapan ng estadistika na naglalathala ng dashboard ng
pagganap ng digital na serbisyo na ang pagbabago sa pagkalkula ng "nalutas sa loob ng SLA", na tahimik
na ginawa ng team ng engineering na nag-ayos sa inakala nilang bug, ay naglipat ng ilang puntos sa
pangunahing numero ng pagsunod nang walang pampublikong dokumentasyon. Nagtatag ang tanggapan ng pormal
na proseso ng pagkontrol sa pagbabago para sa anumang kahulugang nagpapakain sa pampublikong ulat:
kailangan ng nakadokumentong katwiran, paghahambing ng bago at pagkatapos na inilalathala kasabay ng
pagbabago, at pag-apruba ng pinangalanang opisyal na may pananagutan, na nagsara sa puwang na
nagpalusot sa naunang pagbabago.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng pamamahala ay naiwasang gastos ng pagtutugma. Bawat oras sa pulong kung saan nagtatalo ang
dalawang team kung kaninong numero ang tama ay oras na lubos na naiwasan sana ng disiplinadong
pamamahala, iisang pinagmumulan, pinangalanang may-ari. Sa lawak ng malaking organisasyon,
nagkakapatong ang gastos na ito sa dose-dosenang team at maaaring kumain ng talagang malaking bahagi ng
atensiyon ng pamunuan sa problemang naiwasan sana ng isang-pahinang charter bawat hanay.

Katamtaman at karamihan paunang gastos ang kabuuang gastos ng magaang pamamahala, charter,
pinangalanang may-ari, pana-panahong pagsusuri. Ang kapalit, na matuklasan isang taon sa isang malaking
inisyatiba na hindi pala maihahambing ang mga numerong pinagkatiwalaan ng pamunuan, ay higit na mas
mahal, kapwa sa nasayang na pagsusuri at sa pinsala sa kredibilidad ng pagtutuwid ng pampubliko o
panloob na talaan pagkatapos.

## Mga anti-pattern at patibong

- **Pagmamay-ari ng team sa halip na pinangalanang tao:** ikinakalat ang pananagutan hanggang wala nang
  nag-aalaga ng kahulugan.
- **Magkahiwalay na pagkalkula ng sukatang iisa ang pangalan:** tiyak na hahantong sa di-pagkakasundo at
  mahal na pagtutugma.
- **Charter na nasa isip lang ng isang tao:** naglalaho sa sandaling magpalit siya ng papel.
- **Programang puro dagdag, walang pagreretiro:** lumilikha ng kalat na walang makakikilos.
- **Pare-parehong bigat ng pamamahala anuman ang bunga:** pinababagal ang mababang nakataya habang kulang
  ang proteksiyon sa mga sukatang mataas ang nakataya, pampubliko o kaugnay sa sahod.
- **Tahimik na pagbabago ng kahulugan:** lumilipat ang ibig sabihin nang walang change log, at tahimik na
  nawawalan ng bisa ang paghahambing sa kasaysayan.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Walang pormal na may-ari ang mga sukatan; nasa memorya ng indibidwal ang
  kahulugan at tahimik na lumilihis sa mga team.
- **Antas 2, Pagpapaunlad:** May impormal na dokumentasyon ang ilang team sa sariling sukatan, pero
  walang pinagsasaluhang anyo ng charter o pagkakapare-pareho sa mga team.
- **Antas 3, Pag-iistandardisa:** May nakadokumentong charter, pinangalanang may-ari, at iisang
  napagkasunduang pinagmumulan ng katotohanan ang bawat sukatang tumatawid ng team, na ipinatutupad sa
  buong organisasyon.
- **Antas 4, Pamamahala:** Sinusuri ng paulit-ulit na dalas ang kaugnayan ng mga sukatan, inireretiro ang
  hindi na nagbabalik ng halaga, at sinusubaybayan ang pagbabago ng kahulugan na may nakikitang
  kasaysayan.
- **Antas 5, Pag-oorkestra:** Nakaayon sa bunga ang pamamahala, awtomatiko kung maaari (katalogo ng
  sukatan na nagtatakda ng walang dokumento o walang may-ari), at maipakikita ng organisasyon anumang oras
  ang buong pinagmulan ng alinmang nailathalang numero.

## Mga ideyang pag-uusapan

1. Malalaman ba ng bagong kawani, mula sa dokumentasyon lang, ang talagang ibig sabihin ng tatlo naming pinakamahalagang sukatan?
2. Aling mga sukatan namin ang kasalukuyang magkaiba ang pagkalkula ng dalawang sistema?
3. Kailan kami huling nagretiro ng sukatan, at paano kami nagpasya?
4. Mas mabigat ba ang aming pamamahala kung saan pinakamataas ang bunga, o pare-pareho?
5. Sino, sa pangalan, ang may-ari ng pinakamabigat na pampublikong sukatan ng aming organisasyon?

## Mahahalagang punto

- Kailangan ng bawat sukatan ng **isang pinangalanang may-ari**, hindi team, at **isang pinagmumulan ng
  katotohanan**, hindi magkahiwalay na pagkalkula.
- Sumulat ng maikli at buhay na **metrics charter** para sa anumang hanay na tumatawid ng team,
  nagsasaad ng layunin, hindi-layunin, pagmamay-ari, at dalas ng pagsusuri.
- Kasinghalaga ng paggamit ang **pagreretiro** bilang disiplina ng pamamahala; magtabas nang sadya.
- Iangkop ang higpit sa **bunga**, hindi sa dami ng sukatan: mas mabigat na proseso sa pampubliko,
  pang-ebalwasyon, o kaugnay-sa-sahod na sukatan.
- Maaaring tahimik na lumihis ang kahulugan; subaybayan ang pagbabago na may nakikitang kasaysayan para
  makaligtas ang tiwala sa numero sa pagpapalit ng tauhan.

## Mga sanggunian at karagdagang babasahin

- *Data Governance: How to Design, Deploy, and Sustain an Effective Data
  Governance Program*, by John Ladley (mga istruktura ng pamamahalang magagamit sa programa ng
  pagsukat).
- *Measuring and Managing Performance in Organizations*, by Robert D. Austin
  (pagkasira sa organisasyon kaugnay ng pagmamay-ari at paggamit ng sukatan).
- *Key Performance Indicators*, by David Parmenter (pagmamay-ari ng sukatan, disiplina sa kahulugan,
  at dalas ng pagsusuri).
- U.S. Government Accountability Office (GAO) guidance on performance
  measurement and the GPRA Modernization Act: pamamahala ng sukatan at pagkontrol sa pagbabago sa
  pampublikong sektor.
