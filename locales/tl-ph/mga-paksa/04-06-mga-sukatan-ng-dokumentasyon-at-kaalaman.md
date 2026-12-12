# 4.6 Mga sukatan ng dokumentasyon at kaalaman

## Pangkalahatang-ideya at motibasyon

Isinasara ng paksang ito ang Bahagi 4 sa pagsukat kung talagang nakadokumento at matatagpuan ang kaalamang kailangan
para ligtas na mapanatili ang codebase, hindi lang kung teknikal na umiiral ang dokumentasyon sa kung saan. Sinaklaw ng
paksa 3.5 ang komunikasyon at pakikipagtulungan bilang usapin sa karanasan ng developer; sinasaklaw ng paksang ito ang
parehong pinagbabatayang isyu, pagkakaroon ng kaalaman, mula sa panig ng code: mayroon ba ang bagong inhinyero, o ang
dati nang gumagawa sa di-pamilyar na code, ng kailangan para gumawa ng ligtas na pagbabago, o nasa isip lang ng
lumiliit na bilang ng matatagal na tao ang kaalamang iyon.

Talagang mahirap ang hamon sa pagsukat dito, mas mahirap kaysa karamihan ng sukatan sa aklat na ito, dahil likas na
mas pansarili ang kalidad at pakinabang ng dokumentasyon kaysa porsiyento ng coverage o marka ng kasalimuotan. Ang
paraan ng paksang ito ay sukatin ang mga kinatawan ng pakinabang sa halip na pag-iral: gaano kadalas talaga binubuksan
ang dokumentasyon, gaano kadalas paulit-ulit na itinatanong ang parehong tanong kahit may nakadokumentong sagot, at
gaano katagal bago maging produktibo sa sistema ang taong di-pamilyar. Walang perpekto sa mga ito nang mag-isa, pero
magkakasama ay higit na mas tapat ang larawan kaysa pagbilang ng pahina ng wiki o README sa codebase.

Sa malalaking team, nagkakapatong ang mga usapin ng paksang ito sa tagal at pagpapalit ng tao sa paraang madaling
maliitin hanggang pilitin ng krisis: ang sistemang ilang taong pinanatili ng parehong dalawang inhinyero ay maaaring
gumana nang perpekto na halos walang nakasulat na dokumentasyon, hanggang sa parehong umalis ang dalawa sa loob ng
iisang taon, at doon natutuklasan ng organisasyon na hindi kailanman naitala ang kaalaman sa anumang matibay na lugar.
Mas matindi ang panganib na ito sa malalaking organisasyon at pamahalaan, na karaniwang mas mahaba ang buhay ng sistema
at mas di-tiyak ang pananatili ng kawani kaysa sa startup.

## Mga pangunahing prinsipyo

- **Hindi pareho ang pag-iral at pakinabang ng dokumentasyon.** Sukatin kung talagang nakatutulong, hindi lang kung
  naroon.
- **Ang paulit-ulit na tanong kahit may nakadokumentong sagot ay naglalantad ng problema sa pagkamatatagpuan, hindi sa
  pagsisikap sa dokumentasyon.** Hindi laging lunas ang mas maraming nilalaman.
- **Matibay at praktikal na kinatawan ang oras ng onboarding hanggang produktibong ambag** ng kabuuang kalusugan ng
  kaalaman, direktang nakakabit sa mga sukatan ng pakikipagtulungan ng paksa 3.5.
- **Panganib sa katatagan ang kaalamang nasa isip lang,** hindi matatag at napananatiling kalagayan, gaano man kahusay
  gumana ngayon.
- **Nabubulok ang dokumentasyon.** Ang pahinang tumpak noong isang taon ay maaaring aktibong nanlilinlang ngayon, at
  kailangang subaybayan ang mismong pagkaluma.

## Mga rekomendasyon

### Subaybayan ang pagbubukas at pagkaluma ng dokumentasyon, hindi lang pag-iral

Kung sinusuportahan ng platform, subaybayan kung gaano kadalas talaga tinitingnan ang pahina, at hiwalay, gaano na
katagal mula huling ina-update kaugnay ng kung gaano kadalas nagbago ang sistemang inilalarawan (direktang
kapaki-pakinabang dito ang pag-uugnay sa datos ng churn ng paksa 4.3). Ang pahinang naglalarawan ng sistemang lubhang
nagbago mula huling pag-edit ay malakas na kandidato ng aktibong panlilinlang sa halip na simpleng di-nakatutulong, at
karapat-dapat ang senyales na ito ng pagkaluma sa kahit kasing-daming pansin gaya ng pagsubaybay kung umiiral ang
dokumentasyon.

### Bantayan ang paulit-ulit na tanong bilang senyales ng pagkamatatagpuan

Kung paulit-ulit na itinatanong ang parehong tanong sa chat ng team o sa onboarding, kahit teknikal na may
nakadokumentong sagot sa kung saan, inilalantad ng padron ang problema sa pagkamatatagpuan, wala ang sagot kung saan
likas na naghahanap ang mga tao, sa halip na problemang maaayos ng dagdag na pagsulat. Hayag na subaybayan ang mga
umuulit na tanong, at gamitin para unahin ang muling pag-aayos o mas mahusay na pagpapalitaw ng umiiral na nilalaman
kaysa sa pagsulat ng higit pa.

### Sukatin ang oras ng onboarding hanggang unang makabuluhan at independiyenteng ambag

Ang sukatang ito, ipinakilala sa paksa 3.5 bilang senyales ng pakikipagtulungan, ay kapareho ring senyales ng
kalusugan ng dokumentasyon at kaalaman mula sa panig ng code. Ang pare-parehong maikli at mahuhulaang oras ay
nagpapahiwatig ng talagang naaabot at tumpak na kaalaman; ang mahaba at lubhang pabagu-bago, lalo kung nakasalalay sa
kung sinong tiyak na tao ang nag-onboard sa bagong kasapi, ay nagpapahiwatig ng kaalamang mapanganib na nakatipon sa
memorya ng indibidwal sa halip na sa matibay at nakasulat na anyo.

### Tukuyin at unahin nang hayag ang di-nakadokumentong kritikal na kaalaman

Iugnay ang datos ng pagtitipon ng kaalaman (pagsusuri ng [bus factor](https://en.wikipedia.org/wiki/Bus_factor) ng
paksa 3.5) sa saklaw ng dokumentasyon: ang sistemang bus factor na isa at walang makabuluhang dokumentasyon ay
malubha at nagkakapatong na panganib na karapat-dapat sa may-priyoridad na pansin kaysa sa mahusay na nakadokumentong
sistema na parehong mababa ang bus factor, dahil kahit papaano ay bahagyang lunas ang dokumentasyon habang sinasanay
ang nakalaang kahalili.

### Ituring ang utang sa dokumentasyon na kategorya sa backlog ng teknikal na utang

Sa halip na hiwalay at impormal na subaybayan ang puwang, isama ang mahahalagang puwang sa dokumentasyon sa parehong
nakikita at sinusukat na backlog na inilalarawan sa paksa 4.5, lalo para sa kritikal at mababang-bus-factor na sistema,
para patas na makipagpaligsahan ang gawaing dokumentasyon sa may-priyoridad na kapasidad sa halip na laging ipagpaliban
bilang mas mababang gawain kumpara sa pag-aayos ng utang sa code.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Walang pagsukat ng dokumentasyon | Magaan | Di-nakikita ang panganib sa kaalaman hanggang pilitin ng krisis |
| Pagbilang ng pag-iral (bilang ng pahina, may README) | Simple, madaling iulat | Walang sinasabi tungkol sa pakinabang, katumpakan, o pagkamatatagpuan |
| Pagsubaybay ng pagbubukas at pagkaluma | Inilalantad ang tunay na pakinabang at pagkabulok | Kailangan ng analytics ng platform at tuluy-tuloy na disiplina sa pagsusuri |
| Oras ng onboarding bilang kinatawan | Praktikal, kongkreto, direktang kaugnay sa epekto sa negosyo | Di-direkta; nakaaapekto rin ang ibang salik sa bilis ng onboarding |

Ang pangunahing tensiyon ay **kakayahang masukat laban sa kahulugan**. Napakadaling bilangin ang pag-iral ng
dokumentasyon at halos walang sinasabing kapaki-pakinabang; ang tunay na pakinabang, kung talagang mahahanap at
maaasahan ng tao ang nakadokumentong kaalaman kapag kailangan, ang talagang mahalaga pero mas mahirap direktang
sukatin. Lutasin ito sa paggamit ng mga kinatawang inirerekomenda ng paksa, padron ng pagbubukas, pagkaluma kaugnay ng
churn, umuulit na tanong, at oras ng onboarding, nang magkakasama, tinatanggap na walang perpekto nang mag-isa pero
higit na mas makabuluhan ang pagtatagpo nila kaysa bilang ng pag-iral lang.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Para sa pinakakritikal at pinakamababang-bus-factor naming sistema, talaga bang may makabuluhan at tumpak na
   dokumentasyon, o dadalhin ng aalis na eksperto ang karamihan ng tunay na kaalaman?** Ito ang pinakamatalas at
   pinakakongkretong bersiyon ng ubod na usapin; tapat na sagutin muna para sa pinakamapanganib na sistema.

2. **Anong tanong ang paulit-ulit sa chat ng team kahit may nakadokumentong sagot sa kung saan?** Kung may
   mapapangalanan agad, problema sa pagkamatatagpuan iyon na sulit direktang ayusin, malamang sa muling pag-aayos o
   pagpapalitaw ng umiiral kaysa pagsulat ng higit.

3. **Gaano katagal bago nakagawa ang pinakahuling bagong kasapi ng unang makabuluhan at independiyenteng ambag, at
   paano ito naihahambing sa nauna?** Madalas itinuturo ng malaki at di-maipaliwanag na pagkakaiba ang kaalamang lubhang
   nakasalalay sa kung sino ang nag-onboard, sa halip na matibay at naaabot na dokumentasyon.

4. **Kailan namin huling tiningnan kung tumpak pa ang isang dokumentasyon, kaugnay ng laki ng pagbabago ng sistema mula
   nang isulat?** Kung "hindi namin ito sistematikong tinitingnan" ang tapat na sagot, malamang mas malaki ang panganib
   ng pagkaluma kaysa ipinapalagay.

5. **Kasama ba sa backlog ng teknikal na utang (paksa 4.5) ang puwang sa dokumentasyon, o laging ipinagpapaliban bilang
   mas mababang gawain kaysa pag-ayos ng code?** Tingnan ang aktuwal na backlog kung nakikita at nakikipagpaligsahan ang
   utang sa dokumentasyon o epektibong di-nakikita.

6. **Magkano ang gastos kung umalis sa loob ng iisang taon ang isa o dalawang nakauunawa sa pinakakritikal at
   pinakakulang sa dokumentasyong sistema?** Sulit tapat na sagutin ang kongkreto at di-komportableng tanong na ito sa
   halip na ituring na abstrakto o malabo ang panganib.

## Pananaw ayon sa sektor

**Startup.** Karaniwang di-kailangan ang pormal na sukatan sa maliit na team na kumakalat ang kaalaman sa tuluy-tuloy at
direktang usapan. Ang babantayan ay ang parehong pagtitipon ng bus factor na babala ng paksa 3.5, na ngayon ay partikular
sa dokumentasyon: habang lumalaki ang team lampas sa laki na araw-araw nag-uusap ang lahat, nagiging tunay na
pananagutan ang di-nakadokumentong kaalamang gumana nang impormal.

**Maliit na negosyo.** Unahing idokumento ang iisang pinakakritikal at pinakawalang-kapalit na sistema, kahit impormal,
sa halip na subukin ang komprehensibong dokumentasyon sa lahat. Mas maraming tunay na halaga ang naibibigay ng maikli at
tumpak na dokumentong sumasaklaw sa pinakamapanganib na iisang punto ng pagkabigo kaysa malawak pero mababaw.

**Malaking organisasyon.** Kapwa masamang lumalaki rito ang pagkaluma at pagkamatatagpuan, dahil mas mabilis mag-ipon ng
dokumentasyon ang malaking organisasyon sa maraming team at platform kaysa kayang panatilihing napapanahon o
maayos. Mamuhunan sa analytics ng platform para subaybayan ang pagbubukas at pagkaluma sa malaking lawak, at ituring
ang utang sa dokumentasyon na pangunahing kategorya sa backlog ng buong organisasyon.

**Pamahalaan.** Maaaring itago ng mahabang panunungkulan sa pampublikong sektor ang malubhang panganib ng
di-nakadokumentong kaalaman sa likod ng mukhang katatagan, dahil maaaring gumana nang perpekto ang sistemang
labinlimang taon nang pinananatili ng iisang tao hanggang magretiro siya. Hayag na ituring ang kalusugan ng
dokumentasyon na usapin ng pagpapatuloy ng operasyon, nakakabit sa pagpaplano ng manggagawa at kahalili, hindi lang
magandang gawi sa engineering.

## Mga halimbawa

**Malaking organisasyon.** Natuklasan ng isang kompanya sa serbisyong pinansiyal, habang may di-kaugnay na
reorganisasyon, na walang makabuluhang dokumentasyon ang ubod na engine sa pagkalkula ng panganib lampas sa ilang lumang
komento sa code, at sabay na inililipat sa bagong inisyatiba ang dalawang inhinyerong pinakanakauunawa rito. Kinuha at
naitala ng emerhensiyang pagsisikap sa dokumentasyon, sa matinding presyon ng oras, ang kritikal na kaalaman bago
umepekto ang paglipat, pero umabot ng ilang linggo ng nakalaang oras ng senior na inhinyero na maaari sanang ikalat
nang mas dahan-dahan at mas mura kung maagap na sinubaybayan at inuna ang kalusugan ng dokumentasyon sa halip na
natuklasan bilang emerhensiya.

**Pamahalaan.** Ang ilang-dekadang sistema ng pamamahala ng kaso ng isang pamahalaang estado ay nakaipon ng malaking
dokumentasyon sa mga taon, pero natuklasan ng audit sa pagkamatatagpuan na palaging hindi mahanap ng mga bagong kasapi
ang kaugnay na umiiral na dokumentasyon at paulit-ulit na itinatanong ang parehong iilang tanong sa mga channel, mga
tanong na sa katunayan ay nasagot na sa kung saan sa malawak at magulong platform ng ahensiya. Sa halip na sumulat ng
dagdag, namuhunan ang ahensiya sa muling pag-aayos at pagpapabuti ng istruktura ng paghahanap at nabigasyon ng umiiral
na dokumentasyon, at ipinakita ng kasunod na survey ang masusukat na pagbaba ng umuulit na tanong at makabuluhang mas
mabilis na iniulat na karanasan sa onboarding ng bagong kawani, nang walang idinagdag na kahit isang pahina.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng sadyang pagsukat at pamamahala ng kalusugan ng dokumentasyon ay naiwasang gastos ng krisis: ipinakikita ng
halimbawa sa serbisyong pinansiyal ang pagkakaiba ng maagap at unti-unting pagkuha ng kaalaman at ng mahal at
pinagsiksik na emerhensiyang pagsisikap na pinilit ng di-planadong paglipat ng tao. Nakatayong pananagutan ang
di-nakadokumentong kritikal na kaalaman na walang nakikitang gastos hanggang sa sandaling biglang maging napakamahal.

Karamihan ng kabuuang gastos ay disiplina ng pagsubaybay sa mga kinatawang inirerekomenda ng paksa, padron ng
pagbubukas, pagkaluma, umuulit na tanong, oras ng onboarding, at kahandaang isama ang puwang sa may-priyoridad na
backlog sa halip na laging ituring na mas mababa kaysa gawaing nakatuon sa code. Higit na mas mura ang disiplinang iyon
kaysa sa pagkuha ng kaalaman sa gitna ng krisis na ipinakikita ng halimbawa bilang kapalit.

## Mga anti-pattern at patibong

- **Pagbilang ng pag-iral ng dokumentasyon sa halip na pakinabang:** halos walang sinasabi kung talagang naaabot ang
  kaalaman kapag kailangan.
- **Pagsulat ng dagdag na nilalaman bilang tugon sa umuulit na tanong, nang hindi muna tinitingnan ang
  pagkamatatagpuan:** madalas ibang problema ang tinutugunan.
- **Hindi kailanman pagtingin sa pagkaluma kaugnay ng laki ng pagbabago ng sistema:** nanganganib sa aktibong
  mapanlinlang at luma nang nilalaman.
- **Pagturing sa utang sa dokumentasyon na laging mas mababa kaysa utang sa code:** naiiwang talamak na ipinagpapaliban
  at di-nakikita sa backlog.
- **Pagkakamali sa mukhang katatagan, sistemang ilang taon nang di-nagbabago, bilang mababang panganib:** maaaring itago
  ang malubha at di-nakadokumentong problema sa bus factor sa likod ng sistemang hindi pa lang nangailangan ng tanging
  eksperto.
- **Pagtuklas sa kritikal na di-nakadokumentong kaalaman sa gitna lang ng emerhensiyang paglipat ng kawani:** ang mahal
  at maiiwasang pagkabigong idinisenyong pigilan ng paksang ito.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Hindi sinusukat ang kalusugan ng dokumentasyon; sa krisis lang natutuklasan ang pagtitipon
  ng kaalaman at pagkaluma.
- **Antas 2, Pagpapaunlad:** May kaunting dokumentasyon, pero walang sistematikong pagsubaybay ng pagbubukas,
  pagkaluma, o pagkamatatagpuan.
- **Antas 3, Pag-iistandardisa:** Sinusubaybayan ang pagbubukas at pagkaluma sa kritikal na sistema, at sinusukat ang
  oras ng onboarding bilang kinatawan sa buong organisasyon.
- **Antas 4, Pamamahala:** Isinasama ang puwang sa may-priyoridad na backlog ng utang, iniuugnay sa panganib ng bus
  factor para matukoy ang pinakamalubhang pinagsamang panganib.
- **Antas 5, Pag-oorkestra:** Maagap na tinutukoy at tinutugunan ng organisasyon ang di-nakadokumentong kritikal na
  kaalaman bago pilitin ng paglipat ng kawani, at makapagtuturo ng masusukat na pagbuti sa onboarding o pagtugon sa
  insidente mula sa pamumuhunan sa dokumentasyon.

## Mga ideyang pag-uusapan

1. Ano ang pinakamalubhang kombinasyon ng mababang bus factor at mahinang dokumentasyon ngayon?
2. Anong tanong ang paulit-ulit na itinatanong kahit may nakadokumentong sagot?
3. Paano namin malalaman kung naging luma at mapanlinlang na ang kritikal na dokumentasyon?
4. Kasama ba sa backlog ng teknikal na utang ang puwang sa dokumentasyon, o di-nakikita?
5. Magkano ang gastos kung umalis ngayong taon ang tanging eksperto ng pinakakulang sa dokumentasyong sistema?

## Mahahalagang punto

- Sukatin ang **pakinabang, hindi pag-iral**: kung talagang nakatutulong ang dokumentasyon, gamit ang mga kinatawan gaya
  ng padron ng pagbubukas, pagkaluma, at umuulit na tanong.
- Naglalantad ang **umuulit na tanong kahit may nakadokumentong sagot** ng problema sa pagkamatatagpuan, hindi
  kailangang sa dami ng nilalaman.
- Matibay at praktikal na kinatawan ang **oras ng onboarding hanggang produktibong ambag** ng kalusugan ng kaalaman.
- **Nagkakapatong na panganib ang di-nakadokumentong kritikal na kaalaman**, lalo kasama ng mababang bus factor (paksa
  3.5); walang nakikitang gastos hanggang biglang napakamahal.
- Isama ang **puwang sa dokumentasyon sa backlog ng teknikal na utang** (paksa 4.5) para patas na makipagpaligsahan sa
  may-priyoridad na kapasidad.

## Mga sanggunian at karagdagang babasahin

- *Docs for Developers: An Engineer's Field Guide to Technical Writing*, by
  Jared Bhatti, Zachariah Goldberg, Ted Kubaska, and Sarah Moir (praktikal na gawi sa dokumentasyon para sa mga team sa
  engineering).
- *A Philosophy of Software Design*, by John Ousterhout (ugnayan ng dokumentasyon, kasalimuotan, at kakayahang
  mapanatili).
- *Team Topologies*, by Matthew Skelton and Manuel Pais (implikasyon sa disenyo ng organisasyon ng tipon laban sa
  nakakalat na kaalaman).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (dokumentasyon bilang isa sa mga kakayahang kaugnay ng pagganap sa paghahatid).
