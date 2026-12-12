# 6.4 Mga sukatan ng seguridad at pamamahala ng kahinaan

## Pangkalahatang-ideya at motibasyon

Isinasara ng paksang ito ang Bahagi 6 sa pagpapalawak ng parehong disiplina ng pagiging maaasahang binuo ng bahagi,
pagtatakda ng target, pagpapareha ng guardrail, tapat na pag-uulat ng insidente, sa naiiba pero malapit na kaugnay na
panganib: hindi kung papalya ang sistema nang mag-isa, kundi kung may sadyang magpapapalya rito o magsasamantala. Sinusukat
ng mga sukatan ng **pamamahala ng kahinaan** (vulnerability management) kung gaano kahusay natatagpuan at naaayos ng
organisasyon ang kahinaan sa seguridad bago mapagsamantalahan: ilang kahinaan ang umiiral, gaano kalubha, at kritikal, gaano
kabilis naaayos kapag natuklasan, dahil ang kilala pero di-na-patch na kahinaan ay nakatayong nasusukat na panganib na
pinili ng organisasyong dalhin, sadya man o dahil sa pagpapabaya.

Direktang kahanay ng pagtrato ng paksa 4.4 sa natuklasan ng static analysis ang pangunahing usapin ng paksang ito: mahinang
sukatan ang payak na bilang ng kahinaan, na naghahalo ng walang-saysay at kritikal na isyu, at nalalantad sa mismong parehong
panganib ng paggi-game, pagpapakitid ng depinisyon, pagsupil, at paggi-game sa hangganan, na pangkalahatang inilalarawan ng
paksa 1.2. Ang tiyak na dagdag na hinihingi ng mga sukatan ng seguridad ay ang oras ng pag-aayos na sinusubaybayan laban sa
kalubhaan, dahil ang kritikal na kahinaang nakatenggang di-na-patch nang ilang buwan ay lubhang ibang panganib kaysa sa
parehong kahinaang nahuli at naayos sa loob ng isang araw, impormasyong hindi maipaaabot ng simpleng bilang.

Sa malalaking team, may bunga ang mga sukatan ng seguridad na lampas sa agarang teknikal na panganib: humaharap ang malalaking
organisasyon sa pagkalantad sa kontrata at reputasyon mula sa paglabag, at ang mga pamahalaan sa bunga sa pambansang
seguridad, batas, at tiwala ng publiko na ginagawang usapin ng tunay na interes ng publiko ang mga sukatan ng seguridad, hindi
lang panloob na alalahanin sa engineering. Tinatrato ng paksang ito ang pamamahala ng kahinaan nang may parehong higpit at
disiplina ng pagpapareha ng guardrail na inilalapat ng aklat sa kabuuan, dahil nalalantad ang mga sukatan ng seguridad sa
bawat panganib ng paggi-game na inilalarawan ng aklat, na may katumbas na mas mataas na pusta kapag nagtagumpay ang paggi-game.

## Mga pangunahing prinsipyo

- **Mas mahalaga ang oras ng pag-aayos ayon sa kalubhaan kaysa payak na bilang ng kahinaan.** Lubhang ibang panganib ang
  kritikal na isyung ilang buwang di-na-patch kaysa sa parehong isyung mabilis nahuli at naayos.
- **Nalalantad ang mga sukatan ng seguridad sa parehong panganib ng paggi-game gaya ng natuklasan ng static analysis** (paksa
  4.4), na mas mataas ang pusta kapag nagtagumpay.
- **Kailangan ng pag-uuri ng kalubhaan ang panlabas at iistandardisadong pamantayan** kung maaari, hindi purong panloob na
  paghusga na maaaring maanod tungo sa pagluluwag.
- **Tanda ng malusog na proseso, hindi pagkabigong itatago, ang kahinaang mabilis na ibinunyag at naayos.** Pinahihina ng
  pagparusa sa pagbubunyag ang pag-uulat na inaasahan ng buong sistema.
- **Kategorya ng teknikal na utang ang utang sa seguridad** (paksa 4.5) at dapat makipagpaligsahan sa may-priyoridad na
  kapasidad sa pag-aayos sa parehong hayag at sinusukat na batayan.

## Mga rekomendasyon

### Subaybayan ang oras ng pag-aayos ayon sa kalubhaan bilang pangunahing sukatan

Para sa bawat natuklasang kahinaan, itala ang kalubhaan (gamit ang iistandardisadong iskala gaya ng [Common Vulnerability
Scoring System](https://en.wikipedia.org/wiki/Common_Vulnerability_Scoring_System), CVSS, kung nalalapat) at subaybayan ang
oras mula pagtuklas hanggang tunay na pag-aayos, hindi hanggang isara ang ticket o ma-merge ang ayos na hindi pa
nai-deploy. Magtakda ng hayag na target sa oras ng pag-aayos ayon sa kalubhaan, karaniwang sinusukat sa araw para sa
kritikal at linggo para sa mas mababa, at subaybayan ang pagsunod laban sa mga target bilang pangunahing sukatan ng kalusugan
ng seguridad, sa halip na payak at di-tinimbang na bilang.

### Gumamit ng iistandardisadong pagmamarka ng kalubhaan sa halip na purong panloob na paghusga

Kung may iistandardisadong panlabas na sistema gaya ng CVSS, gamitin bilang pangunahing batayan ng pag-uuri sa halip na
lubusang umasa sa panloob at posibleng di-pare-parehong paghusga. Sinasalamin nito ang disiplina ng pag-uuri ng nakalulusot
na depekto ng paksa 5.1 at ng insidente ng paksa 6.2, inilapat dito sa seguridad, at nilalabanan ang parehong panganib ng
maluwag na pag-anod na babala ng mga paksang iyon, dahil mas mahirap tahimik na tukuyin muli pababa ang markang nakaangkla sa
labas kaysa sa purong panloob.

### Bumuo ng tunay na di-mapaparusang kultura sa pagbubunyag at panloob na pag-uulat ng kahinaan

Direktang ilapat sa seguridad ang prinsipyo ng walang-paninising postmortem ng paksa 6.2: ang inhinyerong nakatuklas at
nag-ulat ng kahinaang siya ang nagpasok, o ang mananaliksik na responsableng nagbunyag ng natagpuan mula sa labas, ay dapat
ituring na nagbibigay ng mahalagang serbisyo, hindi umaamin ng pagkabigo. Ang pagparusa sa pagbubunyag, mula sa loob o
panlabas na mananaliksik, ay maaasahang nagpapahina sa mismong pag-uulat na inaasahan ng buong sistema, na itinutulak ang
tunay na panganib sa ilalim ng lupa sa halip na sa pinamamahalaang proseso ng pag-aayos.

### Ituring ang utang sa seguridad na kategorya sa backlog ng teknikal na utang

Isama ang kilala at tinanggap-ang-panganib na kahinaan, mga sadyang hindi pa inaayos dahil sa nakikipagpaligsahang
priyoridad, sa parehong nakikita at sinusukat na backlog ng teknikal na utang na inilalarawan sa paksa 4.5, na may parehong
balangkas na gastos sa pag-ayos laban sa gastos sa pagdadala. Pinipigilan nitong mawala ang panganib sa seguridad sa
di-nakikita at di-dokumentadong katayuang "alam namin" o di-patas na makipagpaligsahan laban sa feature nang walang hayag at
sinusukat na kaso sa priyoridad.

### Pagsamahin ang sukatan ng kahinaan sa konteksto ng pagkalantad at kakayahang mapagsamantalahan

Hindi lahat ng kahinaang pareho ang nominal na marka ng kalubhaan ay pareho ang aktuwal na panganib: ang kritikal na kahinaan
sa panloob na tool na walang panlabas na pagkalantad sa network ay ibang panganib kaysa parehong nominal na kalubhaan sa
serbisyong nakaharap sa internet na humahawak ng datos ng customer. Kung magagawa, timbangin ang pag-uuna ayon sa aktuwal na
konteksto ng pagkalantad at kakayahang mapagsamantalahan, hindi marka lang, para matipon ang kapasidad sa pag-aayos sa
talagang pinakamapanganib muna.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Payak na bilang ng kahinaan | Simpleng iulat | Pinaghahalo ang walang-saysay at kritikal; madaling i-game sa pagsupil |
| Pagsubaybay ng oras ng pag-aayos na tinimbang sa kalubhaan | Sumasalamin sa aktuwal na pagkalantad sa panganib sa paglipas ng panahon | Kailangan ng disiplinado at pare-parehong pag-uuri at pagsubaybay |
| Purong panloob na paghusga sa kalubhaan | Nababagay, iniakma sa konteksto | Madaling maanod sa pagluluwag at di-pagkakapare-pareho sa mga team |
| Iistandardisadong panlabas na pagmamarka (hal. CVSS) kasama ang pagtimbang sa konteksto | Pare-pareho, nakaangkla sa labas, lumalaban sa paggi-game | Kailangan ng dagdag na pagsusuri ng konteksto para sa tunay na tumpak na pag-uuna |

Ang pangunahing tensiyon ay **pagkakapare-pareho laban sa konteksto**. Pare-pareho at lumalaban sa paggi-game ang purong
iistandardisadong pagmamarka pero maaaring makaligtaan ang tunay na konteksto, pagkalantad at kakayahang mapagsamantalahan,
na nagtatakda ng aktuwal na panganib; nakukuha ng purong kontekstuwal at panloob na paghusga ang pino pero madaling maanod sa
pagluluwag na binabalaan ng aklat sa bawat sukatang nakasalalay sa pag-uuri. Lutasin ito sa pag-aangkla sa iistandardisadong
pagmamarka bilang pare-parehong batayan, saka paglalapat ng nakadokumento at naa-audit na pagtimbang sa konteksto sa ibabaw
nito, sa halip na alinman sa dalawang sukdulan nang mag-isa.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Sinusubaybayan ba namin ang oras ng pag-aayos ayon sa kalubhaan, o payak na bilang ng kahinaan lang?** Tingnan ang
   aktuwal na kasalukuyang sukatan kung naihihiwalay nito ang kritikal na isyung ilang buwang nakatengga sa naayos sa loob ng
   isang araw, dahil pareho ang turing ng payak na bilang sa lubhang magkaibang mapanganib na sitwasyon.

2. **Gumagamit ba kami ng iistandardisadong panlabas na pagmamarka, o umaasa sa purong panloob at posibleng di-pare-parehong
   paghusga ang pag-uuri?** Kung purong panloob, talakayin kung ano ang babaguhin ng pagtibay ng pamantayang gaya ng CVSS.

3. **Ligtas ba ang pakiramdam ng inhinyerong nagpasok at saka nag-ulat ng kahinaan, o takot sa parusa?** Ito ang direktang
   bersiyon sa seguridad ng tanong sa kulturang walang paninisi ng paksa 6.2, at napakahalaga ng tapat na sagot kung
   mapagkakatiwalaan ang datos sa kahinaan.

4. **May nakikita at sinusukat ba kaming backlog ng kilala at tinanggap-ang-panganib na kahinaan, o tahimik bang nagiging
   di-nakikita at di-natutugunan ang katayuang "alam namin"?** Tingnan kung sinusubaybayan ang utang sa seguridad nang may
   parehong higpit ng pangkalahatang backlog ng teknikal na utang (paksa 4.5).

5. **Isinasaalang-alang ba ng pag-uuna ang aktuwal na pagkalantad at kakayahang mapagsamantalahan, o umaasa lang sa nominal na
   marka anuman ang konteksto?** Pumili ng tunay na halimbawa kung saan dalawang kahinaang magkahawig ang nominal na
   kalubhaan ay lubhang magkaiba ang aktuwal na panganib, at talakayin kung tama sanang naiuna ng kasalukuyang proseso.

6. **Naanod na ba pababa ang pag-uuri ng kalubhaan ng kahinaan sa paglipas ng panahon nang walang malinaw na katwiran?**
   Sinasalamin nito ang padrong paggi-game sa depinisyon na kapwa babala ng paksa 1.2 at 6.2; i-audit ang sample ng
   kamakailang pag-uuri para sa tiyak na panganib na ito.

## Pananaw ayon sa sektor

**Startup.** Madalas di-kailangan sa napakaaga ang pormal na proseso ng pamamahala ng kahinaan, pero mura ang pagtibay ng
batayang awtomatikong pag-scan ng dependency at simple at tapat na pamantayan sa panloob na pag-uulat mula sa simula at
pinipigilan ang tahimik na pag-iipon ng utang sa seguridad bago magkaroon ng kapasidad ang team para tugunan nang
sistematiko.

**Maliit na negosyo.** Kasama sa karamihan ng modernong development platform ang libre o murang awtomatikong pag-scan ng
kahinaan sa dependency; paganahin ito nang maaga at subaybayan ang oras ng pag-aayos ng anumang na-flag na kritikal, kahit
walang nakalaang tungkulin sa seguridad o sopistikadong tool.

**Malaking organisasyon.** Kapwa mahalaga at mas mahirap mapanatili sa malaking lawak ang pare-pareho at iistandardisadong
pagmamarka at tunay na di-mapaparusang kultura sa pagbubunyag, kung saan palaging panganib ang di-pagkakapare-pareho sa
dose-dosenang team at pag-anod sa paghahanap ng masisisi matapos ang seryosong insidente. Mamuhunan sa nakalaang tungkulin sa
pamamahala ng seguridad para mapanatili ang pagkakapare-pareho at aktibong protektahan ang kultura ng pagbubunyag.

**Pamahalaan.** Madalas direktang sumasalubong ang mga sukatan ng seguridad dito sa pambansang seguridad, pagsunod sa
regulasyon, at tiwala ng publiko, at may bunga ang seryoso at maling-nahawakang kahinaan na lampas sa karaniwang paglabag sa
pribadong sektor. Panatilihin ang mahigpit at nakaangklang-sa-labas na pag-uuri, aktibong protektahan ang panloob at
panlabas na kultura ng pagbubunyag, at tratuhin ang utang sa seguridad nang may pagiging hayag at higpit sa pag-uuna na
inirerekomenda ng paksa, dahil tunay na seryoso at naa-audit na panganib ang di-nakadokumento at tahimik na tinanggap na
kritikal na kahinaan sa imprastrukturang pampubliko.

## Mga halimbawa

**Malaking organisasyon.** Ilang taon nang payak na bilang ng kahinaan lang ang iniuulat ng security team ng isang kompanya ng
software sa pamunuan, numerong pirmi ang takbo na nagbibigay ng huwad na pakiramdam ng katatagan. Inilantad ng binagong
pagsusuri na tinimbang sa kalubhaan at oras ng pag-aayos na habang pirmi ang kabuuan, mahigit siyamnapung araw sa karaniwan
ang pag-aayos ng kritikal na kahinaan, lubhang lampas sa anumang makatwirang target, dahil natatalo sa pakikipagpaligsahan sa
feature sa bawat siklo ng pagpaplano nang walang nakalaan at protektadong kapasidad. Ang pagtatatag ng mahigpit na 7-araw na
target sa kritikal na kahinaan, suportado ng protektadong kapasidad sa pag-aayos ng utang sa seguridad na sumasalamin sa
modelo ng paglalaan ng teknikal na utang ng paksa 4.5, ay nagbaba ng karaniwang oras ng pag-aayos ng kritikal sa wala pang
limang araw sa loob ng dalawang quarter.

**Pamahalaan.** Natuklasan ng isang pambansang ahensiya sa imprastruktura, matapos ang panlabas na audit sa seguridad, na
impormal na umiiwas ang mga panloob na inhinyero sa pag-uulat ng kahinaang natagpuan sa sariling code, sa takot na masama ang
dating nito sa pagsusuri ng pagganap, malinaw na kahanay ng padrong kulang na pag-uulat ng insidente dahil sa paninisi ng
paksa 6.2. Nagtatag ang ahensiya ng hayag at ipinaalam sa publikong patakarang nagpoprotekta sa mga panloob na nag-uulat
laban sa anumang bunga sa pagganap, direktang hinango sa gawing walang paninisi sa pagtugon sa insidente, at lubhang tumaas
ang mga panloob na ulat ng kahinaan sa sumunod na taon, resultang tamang binigyang-kahulugan ng pamunuan bilang patunay ng
pinabuting pagtuklas at tapat na pag-uulat, hindi ng bumababang kalidad ng code, na iniwasan ang likas pero maling
kongklusyong lumala ang mga bagay dahil tumaas ang numero.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng mahigpit, mahusay na inuri, at tapat na iniulat na pamamahala ng kahinaan ay naiwasang gastos ng paglabag, na
para sa seryosong insidente sa seguridad ay madalas maraming beses na mas malaki kaysa gastos ng maagap na pag-aayos, kasama
ang naiwasang pinsala sa regulasyon, kontrata, at reputasyon. Ipinakikita ng halimbawa ng kompanya ng software ang tiyak na
mekanismo: ilang taon nang tahimik na natatalo sa paligsahan sa priyoridad laban sa feature ang utang sa seguridad, mismong
padron na babala ng paksa 4.5 sa teknikal na utang sa pangkalahatan, hanggang direktang inayos ito ng protektadong kapasidad
sa pag-aayos.

Kasama sa kabuuang gastos ang tool sa awtomatikong pag-scan, ang protektadong kapasidad sa pag-aayos na inirerekomendang
ilaan ng paksa, at tuluy-tuloy na pamumuhunan sa kultura ng di-mapaparusang pagbubunyag. Katamtaman ang gastos na iyon
kumpara sa gastos ng seryoso at matagumpay na napagsamantalahang kahinaan na nahuli at naayos sana nang maaga ng maagap at
mahusay na inunang pag-aayos.

## Mga anti-pattern at patibong

- **Pagsubaybay ng payak na bilang ng kahinaan lang:** pinaghahalo ang walang-saysay at kritikal at nagbibigay ng huwad na
  pakiramdam ng katatagan o krisis anuman ang aktuwal na panganib.
- **Purong panloob at di-iistandardisadong pag-uuri ng kalubhaan:** madaling maanod sa pagluluwag at di-pagkakapare-pareho sa
  mga team.
- **Pagparusa sa pagbubunyag ng kahinaan, panloob man o panlabas:** itinutulak ang tunay na panganib sa ilalim ng lupa sa
  halip na sa pinamamahalaang pag-aayos.
- **Utang sa seguridad na walang nakikita at sinusukat na backlog:** natatalo sa pag-uuna laban sa feature bilang default.
- **Pag-uuna ayon sa nominal na marka lang, binabalewala ang konteksto ng pagkalantad at kakayahang mapagsamantalahan:**
  inililihis ang limitadong kapasidad sa pag-aayos.
- **Pagbibigay-kahulugan sa tumataas na bilang ng ulat bilang bumababang kalidad nang hindi tinitingnan kung bumuti ang
  mismong pag-uulat:** tiyak na anyo ng patibong ng nakalilitong salik ng paksa 1.6.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Sinusubaybayan ang kahinaan, kung sakali man, bilang payak na bilang na walang pagtimbang sa
  kalubhaan, pagsubaybay sa oras ng pag-aayos, at may mapaparusang kultura sa pagbubunyag.
- **Antas 2, Pagpapaunlad:** May kaunting pag-uuri, pero di-pare-pareho ang pamantayan at hindi sinusubaybayan ang oras ng
  pag-aayos laban sa hayag na target.
- **Antas 3, Pag-iistandardisa:** Pare-parehong inilalapat ang iistandardisado at nakaangklang-sa-labas na pagmamarka at hayag
  na target ayon sa kalubhaan, na may tunay na di-mapaparusang kultura sa pagbubunyag.
- **Antas 4, Pamamahala:** Sinusubaybayan ang utang sa seguridad sa nakikita at sinusukat na backlog na may protektadong
  kapasidad; isinasaalang-alang ng pag-uuna ang pagkalantad at kakayahang mapagsamantalahan, hindi kalubhaan lang.
- **Antas 5, Pag-oorkestra:** Makapagtuturo ang organisasyon ng masusukat na pagbaba ng oras ng pag-aayos ng kritikal at
  maipakikita ang tuluy-tuloy at pinagkakatiwalaang kultura ng pagbubunyag na lumilikha ng tapat at komprehensibong datos.

## Mga ideyang pag-uusapan

1. Ano ang kasalukuyang karaniwang oras ng pag-aayos ng kritikal na kahinaan, at tumutugon ba sa hayag na target?
2. Ligtas ba ang pakiramdam ng inhinyerong nagpasok ng kahinaan na siya mismo ang mag-ulat?
3. May nakikita at sinusukat ba kaming backlog ng kilala at tinanggap-ang-panganib na utang sa seguridad?
4. Isinasaalang-alang ba ng pag-uuna ang aktuwal na pagkalantad, o nominal na kalubhaan lang?
5. Naanod na ba pababa ang pag-uuri ng kalubhaan nang walang malinaw na katwiran?

## Mahahalagang punto

- Subaybayan ang **oras ng pag-aayos ayon sa kalubhaan**, hindi payak na bilang, bilang pangunahing sukatan ng kalusugan ng
  seguridad.
- Gumamit ng **iistandardisadong panlabas na pagmamarka** (gaya ng CVSS) bilang pare-parehong batayang lumalaban sa maluwag na
  pag-anod ng purong panloob na paghusga.
- Bumuo ng tunay na **di-mapaparusang kultura sa pagbubunyag**; itinutulak ng pagparusa sa pag-uulat ang tunay na panganib sa
  ilalim ng lupa.
- Ituring ang **utang sa seguridad na kategorya ng teknikal na utang** (paksa 4.5), na patas na nakikipagpaligsahan sa
  protektadong kapasidad sa pag-aayos.
- Timbangin ang pag-uuna ayon sa **aktuwal na pagkalantad at kakayahang mapagsamantalahan**, hindi marka lang ng kalubhaan.

## Mga sanggunian at karagdagang babasahin

- Ang espesipikasyon ng Common Vulnerability Scoring System (CVSS) ng FIRST.org: ang iistandardisadong balangkas ng
  pagmamarka ng kalubhaan na binabanggit sa buong paksang ito.
- Mga resources ng OWASP Foundation sa pamamahala ng kahinaan at gawi sa ligtas na lifecycle ng pagbuo ng software.
- *Site Reliability Engineering: How Google Runs Production Systems*, by
  Betsy Beyer, Chris Jones, Jennifer Petoff, and Niall Richard Murphy, eds.
  (mga prinsipyo ng kulturang walang paninisi na inilalapat ng paksang ito sa pagbubunyag sa seguridad).
- NIST Special Publication 800-40, *Guide to Enterprise Patch Management
  Planning*: awtoritatibong gabay sa gawi sa pag-aayos ng kahinaan.
