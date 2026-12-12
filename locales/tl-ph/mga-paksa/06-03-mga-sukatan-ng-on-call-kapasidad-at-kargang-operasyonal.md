# 6.3 Mga sukatan ng on-call, kapasidad, at kargang operasyonal

## Pangkalahatang-ideya at motibasyon

Ang pagiging maaasahang ipinakilala ng paksa 6.1 at ang pagtugon sa insidenteng sinukat ng paksa 6.2 ay kapwa nakasalalay sa
sistema ng tao na direktang sinusukat ng paksang ito: ang rota sa on-call, ang mga inhinyerong may dalang pager at tumutugon
kapag may nasira, at ang kapasidad ng imprastrukturang nagtatakda kung gaano karaming karga ang kaya ng sistema bago ito
magsimulang masira. Maaaring mahusay ang SLO, mahusay ang disenyo ng error budget, at tunay na walang paninisi ang kultura sa
insidente ng organisasyon, at sinusunog pa rin ang mga inhinyero sa on-call sa di-mapananatiling karga na kalaunan ay
nagpapahina sa mismong pagiging maaasahang pinoprotektahan sana ng iba pang gawing iyon.

Tinatrato ng paksang ito ang kargang operasyonal bilang sariling pamilya ng sukatan, direktang nakakabit sa pagsukat ng
kagalingan at [pagkaupos](https://en.wikipedia.org/wiki/Occupational_burnout) ng paksa 3.2 pero partikular sa tiyak at
matinding stress ng pagdadala ng pager: putol na tulog, sikolohikal na gastos ng pagiging on call kahit walang nangyayari, at
naiipong bigat ng madalas at di-pantay na karga ng insidente. Kalahati lang ng larawan ang sinusukat ng organisasyong
masusing sumusukat sa pagiging maaasahan ng mga sistema habang hindi sinusukat ang kakayahang mapanatili ng mga taong
nagpapanatiling maaasahan ang mga iyon, at karaniwang lumilitaw ang di-nasukat na kalahati bilang pag-alis, bumababang
kalidad ng pagtugon dahil sa pagod na tagatugon, o pareho.

Sa malalaking team, inilalantad ng mga sukatan ng on-call at kapasidad ang problema sa pagbabalanse ng karga na
sumasalamin sa pagtitipon ng kaalaman ng paksa 3.5: kaunting inhinyerong sumasalo ng di-proporsiyonal na bahagi ng page,
madalas ang pinakabeterano mismo dahil pinakamabilis silang lumutas, na lumilikha ng sabay na panganib ng pagkaupos at ng bus
factor. Umaasa sa mga sukatan ng paksang ito ang malalaking organisasyon at pamahalaang nagpapatakbo ng kritikal na serbisyong
walang tigil para mapanatili ang tauhan sa rota sa halip na matuklasan ang tunay na gastos sa pag-alis lang.

## Mga pangunahing prinsipyo

- **Masusukat at mapamamahalaang resource ang karga sa on-call**, hindi di-maiiwasan at walang hanggang pasanin na kailangan
  lang saluhin ng inhinyero.
- **Kapwa mahalaga ang dalas at distribusyon ng page.** Maaaring itago ng average ng team ang matinding pagtitipon sa iilan.
- **May gastos ang pagkaabala habang on call kahit walang aktuwal na insidente**, ang sikolohikal na bigat ng pagiging
  maaabot at responsable.
- **Magkakabit ang pagpaplano ng kapasidad at karga sa on-call.** Lumilikha ng mas maraming page ang kulang na
  imprastruktura, direktang dumaragdag sa pasanin.
- **Pinoprotektahan ng napananatiling sistema ng on-call ang mismong pagiging maaasahan**, dahil mas mabagal at mas madaling
  magkamali ang desisyon ng pagod na tagatugon habang may insidente.

## Mga rekomendasyon

### Subaybayan ang dalas at distribusyon ng page, hindi lang average ng team

Sukatin kung ilang page ang natatanggap ng bawat inhinyero sa on-call, hindi lang average ng buong team na maaaring magtago
ng matinding pagtitipon. Gaya ng bus factor ng paksa 3.5 at karga ng tagasuri ng paksa 2.9, madalas natitipon ang karga sa
iilang beteranong pinakamabilis lumutas, mismong padron na lumilikha ng panganib ng pagkaupos at mapanganib na iisang punto
ng pagkabigo. Sadyang muling balansehin ang rota kapag lumitaw ang pagtitipong ito.

### Sukatin ang sikolohikal na gastos ng pagiging on call, hindi lang oras ng aktibong insidente

May tunay na gastos ang pagiging on call kahit sa shift na walang kahit isang page: mas mababang kalidad ng tulog sa pag-asam
ng posibleng abala, limitadong personal na gawain, at mahinang stress ng tuluy-tuloy na responsibilidad. Kung magagawa,
kunin ito sa datos ng survey (paksa 3.7) partikular sa karanasan sa on-call, hiwalay sa pangkalahatang kasiyahan, dahil
maaaring mag-ulat ang team ng makatwirang pangkalahatang kasiyahan habang tahimik na inuubos ng on-call ang kagalingan.

### Magtakda ng hayag na limitasyon sa napananatiling dalas ng on-call

Magtatag ng pinakamataas na makatwirang dalas kung gaano kadalas dapat on call ang sinuman, karaniwang hindi hihigit sa isang
linggo sa bawat apat o lima, at subaybayan ang aktuwal na pag-ikot laban doon. Ang rota na teknikal na may sapat na tao sa
listahan pero epektibong umaasa sa dalawa o tatlo dahil sa puwang sa kasanayan o limitasyon sa pagkaabot ay hindi talaga
tumutugon sa limitasyon, anuman ang ipakita ng nominal na iskedyul.

### Direktang ikabit ang pagpaplano ng kapasidad sa karga sa on-call

Ang kulang na imprastruktura, kulang na puwang para sa biglang taas ng trapiko, di-sapat na auto-scaling, ay lumilikha ng mas
maraming page ayon sa depinisyon, direktang dumaragdag sa pasanin. Subaybayan ang paggamit ng kapasidad at iugnay sa dalas ng
page: ang serbisyong regular na tumatakbo malapit sa kisame at lumilikha ng di-proporsiyonal na bahagi ng page ay direkta at
nasusukat na argumento sa pamumuhunan sa kapasidad, hindi lang malabong reklamo sa operasyon.

### Gamitin ang sukatan ng on-call para pabatiran ang pagtatauhan at pagkuha, hindi ebalwasyon ng indibidwal

Pagsamahin ang datos ng karga sa antas ng team para bumuo ng kaso para sa dagdag na tauhan, mas mahusay na tool para bawasan
ang huwad na page, o pamumuhunan sa arkitektura para bawasan ang tunay na dalas ng insidente. Ayon sa pare-parehong gabay ng
aklat sa anumang sukatang direktang tumatama sa indibidwal (paksa 1.2, paksa 3.4), huwag kailanman gamitin ang sukatan ng
pagtugon sa page ng indibidwal para suriin ang pagganap ng tiyak na inhinyero; napananatiling pagtatauhan at disenyo ng
sistema ang layunin, hindi scorecard ng indibidwal.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Walang pormal na pagsubaybay sa karga ng on-call | Walang dagdag na gastos | Di-nakikita ang panganib ng pagkaupos at pagtitipon ng bus factor hanggang lumitaw bilang pag-alis |
| Average ng team na dalas ng page lang | Simpleng kalkulahin | Itinatago ang matinding pagtitipon sa indibidwal |
| Pagsubaybay ng distribusyon ng page sa indibidwal | Direktang inilalantad ang pagtitipon at panganib ng pagkaupos | Kailangan ng ingat na gamitin lang nang pinagsama, hindi kailanman sa ebalwasyon ng indibidwal |
| Pamumuhunan sa kapasidad para bawasan ang page sa pinagmulan | Tinutugunan ang ugat, napananatiling binabawasan ang pasanin | Kailangan ng paunang pamumuhunan sa imprastruktura |

Ang pangunahing tensiyon ay **pagtanggap laban sa pamumuhunan**. Madaling ituring ang mataas na dami ng page na di-maiiwasang
gastos ng pagpapatakbo ng maaasahang serbisyo at hilinging saluhin ito ng inhinyero sa on-call, pero sa huli sinisingil ng
pagtanggap na iyon ang organisasyon sa pag-alis at bumababang kalidad ng pagtugon dahil sa pagod. Lutasin ito sa pagturing sa
mataas na karga na senyales na humihingi ng tunay na pamumuhunan, pagbuti sa kapasidad, mas mahusay na alerto para bawasan ang
huwad na positibo, dagdag na tauhan sa rota, sa halip na di-maiiwasang pasaning tiisin nang walang hanggan.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Ano ang aktuwal na distribusyon ng page sa bawat tao sa rota, hindi lang average ng team?** Kunin ang tunay na datos sa
   antas ng indibidwal; maaaring itago ng mukhang makatwirang average ang isa o dalawang taong sumasalo ng lubhang
   di-proporsiyonal na bahagi.

2. **Sinukat na ba namin nang hiwalay sa pangkalahatang kasiyahan ang sikolohikal na gastos ng pagiging on call?** Kung
   hindi, talakayin kung ang maikli at nakalaang tanong sa karanasan sa on-call ay maglalantad ng nawawala sa pangkalahatang
   survey ng kasiyahan (paksa 3.2).

3. **Sumasalamin ba sa realidad ang nominal na iskedyul ng rota, o epektibong umaasa sa dalawa o tatlong tao dahil sa puwang
   sa kasanayan o pagkaabot?** Maging tapat; hindi tumutugon sa anumang makatwirang limitasyon ng pagpapanatili ang iskedyul
   na walong pangalan pero epektibong umaasa sa dalawa.

4. **Alin sa mga serbisyo ang lumilikha ng di-proporsiyonal na page kaugnay ng puwang sa kapasidad, at direktang mababawasan
   ba ng dagdag na pamumuhunan sa imprastruktura ang karga?** Hayag na iugnay ang dalas ng page sa datos ng paggamit ng
   kapasidad para buuin ang kaso sa tunay na ebidensiya.

5. **Ginamit na ba kailanman ang datos ng karga sa on-call, kahit impormal, para suriin ang pagganap ng indibidwal sa halip na
   pabatiran ang desisyon sa pagtatauhan at arkitektura?** Nanganganib ito sa parehong patibong ng ebalwasyon sa indibidwal na
   babala ng paksa 3.4 sa datos ng aktibidad, inilapat sa kargang operasyonal.

6. **Magkano ang magagastos kung mawala ang pinakamaraming-page na inhinyero sa pagkaupos o pag-alis, at paano ito
   naihahambing sa gastos ng muling pagbabalanse ng rota o pamumuhunan sa ayos ng ugat ngayon?** Madalas mas matibay ang kaso
   ng kongkretong paghahambing na ito sa maagap na pamumuhunan kaysa abstraktong pakiusap sa pagpapanatili.

## Pananaw ayon sa sektor

**Startup.** Kadalasang impormal ang on-call at dahil sa pangangailangan natitipon sa mga tagapagtatag o maliit na maagang
team sa engineering. Ang panganib ay gawing normal nang maaga ang di-mapananatiling tulin bago pa isinaalang-alang ang sadyang
disenyo ng rota, na higit na mas mahirap tanggalin kapag naging default na inaasahan sa mga bagong sumasali.

**Maliit na negosyo.** Maaabot ang simple at hayag na iskedyul ng rota na may malinaw na limitasyon (hindi hihigit sa isang
linggo sa apat, halimbawa) kahit walang nakalaang tool sa on-call. Ang pangunahing disiplina ay paggawang nakikita at hayag sa
rota at pagiging patas nito sa halip na iwang impormal at di-binabanggit na kaayusan.

**Malaking organisasyon.** Masamang lumalaki rito ang pagtitipon ng page at kaugnay na panganib ng pagkaupos at bus factor,
dahil ang mas maraming serbisyo at kasalimuotan ay karaniwang mas maraming posibleng page, at pinalalala ng pagtitipon ng
kadalubhasaan. Mamuhunan sa pagsubaybay sa antas ng indibidwal (pinagsama lang sa desisyon sa pagtatauhan), pamumuhunan sa
kapasidad para bawasan ang page sa pinagmulan, at sadyang muling pagbabalanse ng rota.

**Pamahalaan.** Madalas kailangan ng walang-tigil na saklaw ng on-call ang kritikal na imprastrukturang pampubliko na may
tunay na bunga kapag naantala ang pagtugon, na kapwa nagpapataas sa halaga ng napananatiling pagtatauhan at sa hirap na
makamit ito sa karaniwang limitasyon ng tauhan sa pampublikong sektor. Gamitin nang hayag at direkta ang datos ng karga para
bigyang-katwiran ang hiling ng tauhan, na ibinabalangkas ang napananatiling kapasidad sa on-call na direkta at nasusukat na
kinakailangan sa pagiging maaasahan sa halip na gusto sa pagtatauhan na nasa pagpapasya.

## Mga halimbawa

**Malaking organisasyon.** Natuklasan ng isang kompanya sa imprastrukturang cloud, matapos sa wakas kunin ang datos ng page sa
antas ng indibidwal sa unang pagkakataon, na dalawang senior na inhinyero sa labinlimang-taong rota ang personal na humawak ng
mahigit 60% ng lahat ng page sa nakaraang taon, kapwa dahil pinakamabilis sila sa paglutas ng masalimuot na insidente at
dahil natutunan ng iba sa rota na impormal na ipaubaya sa kanila sa halip na sila mismo ang sumubok. Kapwa nag-ulat ng malaking
sintomas ng pagkaupos ang dalawa sa survey ng kagalingan ng kompanya (paksa 3.2) nang hindi dating ikinabit ng pamunuan ang
senyales ng survey sa tiyak at nasusukat na datos ng pagtitipon sa on-call. Ang sadyang muling pagbabalanse, pati nakatargetang
pagsasanay para buuin ang kumpiyansa sa paglutas sa mas malawak na rota at pormal na takda sa bilang ng sunud-sunod na page
bawat tao, ay nagbawas ng bahagi ng dalawa sa wala pang 25% sa loob ng anim na buwan, na may katumbas na pagbuti sa iniulat na
kagalingan.

**Pamahalaan.** Tumatakbo ang team sa on-call ng isang panrehiyong kompanya ng tubig sa nominal na apat na taong rota para sa
pagmamanman ng kritikal na imprastruktura, pero inilantad ng datos ng paggamit ng kapasidad na iisang lumang pumping station,
na pare-parehong tumatakbo malapit sa kisame, ang lumikha ng halos kalahati ng lahat ng page sa buong rota. Ang pag-upgrade ng
kapasidad ng iisang pumping station na iyon, na direktang pinondohan gamit ang ugnayan ng dalas ng page at kapasidad bilang
kongkretong ebidensiya sa hiling ng badyet, ay nagbawas ng kabuuang page sa organisasyon nang humigit 40% sa sumunod na taon,
na ipinakikitang problema pala sa kapasidad na nakabalatkayo ang malaking bahagi ng pasanin sa on-call, hindi purong problema
sa pagtatauhan o proseso.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng sadyang pamamahala sa karga ng on-call at kapasidad ay naiwasang pag-alis at naiwasang paghina ng pagiging
maaasahan mula sa pagod na tagatugong mas mabagal at mas madaling magkamali. Direktang ipinakikita ng halimbawa sa cloud ang
nagkakapatong na panganib: lumikha ang di-pinamahalaang pagtitipon ng sabay na pagkalantad sa pagkaupos at bus factor na
nalutas ng tuwirang pagbabalanse batay sa datos sa katamtamang gastos kumpara sa panganib na mawala ang alinman sa dalawang
senior na inhinyero.

Kasama sa kabuuang gastos ang instrumentasyon para subaybayan ang distribusyon ng page sa indibidwal (maingat na ginagamit,
pinagsama lang) at, kung ipinahihiwatig, tunay na pamumuhunan sa kapasidad para bawasan ang page sa pinagmulan. Ipinakikita
ng halimbawa ng kompanya ng tubig na maaaring direktang at masusukat na mabayaran ng pamumuhunang ito ang sarili, dahil
lubhang binawasan ng iisang mahusay na tinargetang ayos sa kapasidad ang pasaning operasyonal ng buong organisasyon.

## Mga anti-pattern at patibong

- **Average ng team na bilang ng page lang ang sinusubaybayan:** itinatago ang matinding pagtitipong nagtutulak kapwa ng
  pagkaupos at panganib sa bus factor.
- **Pagturing sa nominal na iskedyul ng rota na sumasalamin sa realidad:** hindi napananatili ang iskedyul na epektibong umaasa
  sa dalawa o tatlo, gaano man karami ang nakalistang pangalan.
- **Paggamit ng datos ng pagtugon sa page ng indibidwal para suriin ang pagganap:** inuulit ang patibong ng ebalwasyon sa
  indibidwal na binabalaan ng aklat sa kabuuan, inilapat sa kargang operasyonal.
- **Pagtanggap sa mataas na dami ng page na di-maiiwasang gastos sa halip na siyasatin ang kapasidad bilang ugat:**
  nakaliligtaan ang madalas na magagamit at direktang ayos.
- **Hindi kailanman pagkabit ng datos ng karga sa survey ng kagalingan:** nakaliligtaan ang pagkakataong tukuyin at kilusan ang
  nagkakapatong na panganib ng pagkaupos bago lumitaw bilang pag-alis.
- **Pagbalewala sa sikolohikal na gastos ng on call na walang aktuwal na page:** kulang ang bilang ng tunay na pasanin ng rota.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Hindi sinusubaybayan ang karga sa on-call, o average ng buong team lang na nagtatago ng pagtitipon.
- **Antas 2, Pagpapaunlad:** May kaunting datos ng page sa indibidwal, pero hindi nakakabit sa survey ng kagalingan o desisyon
  sa kapasidad.
- **Antas 3, Pag-iistandardisa:** Pare-parehong sinusubaybayan ang distribusyon ng page sa indibidwal at ugnayan sa paggamit ng
  kapasidad, na may hayag na limitasyon sa dalas ng pag-ikot.
- **Antas 4, Pamamahala:** Aktibong ginagamit ang datos para itulak ang pamumuhunan sa kapasidad at muling pagbabalanse ng
  rota, hayag na nakakabit sa senyales ng survey ng kagalingan.
- **Antas 5, Pag-oorkestra:** Makapagtuturo ang organisasyon ng masusukat na pagbuti kapwa sa kargang operasyonal at
  kagalingan mula sa nakatargetang pamumuhunan at muling disenyo ng rota, at nakagawian at makatwirang input sa pagpaplano ng
  tauhan at imprastruktura ang napananatiling on-call.

## Mga ideyang pag-uusapan

1. Ano ang hitsura ngayon ng aktuwal na distribusyon ng page sa antas ng indibidwal?
2. Sumasalamin ba ang nominal na iskedyul sa kung sino talaga ang lumulutas ng karamihan ng insidente?
3. Anong iisang pamumuhunan sa kapasidad ang pinakamagbabawas ng kasalukuyang dami ng page?
4. Naikabit na ba namin ang datos ng karga sa on-call sa senyales ng survey ng kagalingan?
5. Magkano ang gastos kung mawala sa pagkaupos ang inhinyerong pinakamaraming page?

## Mahahalagang punto

- **Masusukat at mapamamahalaang resource** ang karga sa on-call; subaybayan ang distribusyon sa indibidwal, hindi lang average
  ng team na maaaring magtago ng matinding pagtitipon.
- May **sikolohikal na gastos ang pagiging on call kahit walang page**; sukatin nang hiwalay sa pangkalahatang kasiyahan.
- **Direktang magkakabit ang pagpaplano ng kapasidad at karga sa on-call**; lumilikha ng mas maraming page at pasanin ang kulang
  na imprastruktura.
- Gamitin ang datos sa on-call para sa **desisyon sa pagtatauhan at kapasidad**, hindi kailanman sa ebalwasyon ng pagganap ng
  indibidwal.
- **Pinoprotektahan ng napananatiling sistema ng on-call ang mismong pagiging maaasahan**, dahil mas mabagal at mas madaling
  magkamali ang pagod na tagatugon.

## Mga sanggunian at karagdagang babasahin

- *Site Reliability Engineering: How Google Runs Production Systems*, by
  Betsy Beyer, Chris Jones, Jennifer Petoff, and Niall Richard Murphy, eds.
  (gawi sa on-call at napananatiling kargang operasyonal).
- *The Site Reliability Workbook*, by Betsy Beyer, Niall Richard Murphy,
  David K. Rensin, Kent Kawahara, and Stephen Thorne, eds. (praktikal na gabay sa disenyo ng rota sa on-call).
- *The Burnout Challenge: Managing People to Avoid Burnout and Improve
  Wellbeing*, by Christina Maslach and Michael P. Leiter (mga sanhi at interbensiyon sa organisasyon sa pagkaupos, na
  nalalapat sa stress ng on-call).
- *Seeking SRE: Conversations About Running Production Systems at Scale*,
  edited by David N. Blank-Edelman (mga pananaw ng praktisyuner sa napananatiling gawi sa operasyon).
