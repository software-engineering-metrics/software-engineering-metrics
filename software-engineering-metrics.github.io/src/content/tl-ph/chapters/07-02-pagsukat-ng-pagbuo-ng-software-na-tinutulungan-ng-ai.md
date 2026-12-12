# 7.2 Pagsukat ng pagbuo ng software na tinutulungan ng AI

## Pangkalahatang-ideya at motibasyon

Itinatag ng paksa 7.1 kung bakit hindi na maaasahang sumusukat ng dati ang ilang umiiral na sukatan sa pagbuong tinutulungan
ng AI. Tungkol ang paksang ito sa dapat sukatin sa halip: paano malalaman, gamit ang tunay na ebidensiya sa halip na impresyon
o marketing ng vendor, kung talagang nakatutulong ang AI coding assistance sa organisasyon, at gaano. Talagang mahalagang
tanong ito na may tunay na bunga sa badyet, kumakatawan sa tunay at tuluy-tuloy na gastos ang mga lisensiya ng AI tool,
direktang nalalapat ang disiplina ng unit economics ng paksa 5.4, at ang organisasyong hindi makasagot nang may ebidensiya ay
alinman sa labis na nagbabayad para sa tool na hindi nakatutulong o kulang ang pamumuhunan sa talagang nakatutulong.

Direktang kumukuha ang paraan ng paksa sa prinsipyong kinalabasan kaysa output ng paksa 1.3, ngayon ay partikular na inilalapat
sa ebalwasyon ng AI tool. Sinusukat ng payak at pinakakaraniwang paraan ang pagbuong tinutulungan ng AI sa dami ng output, linya
ng code na nalikha, mungkahing tinanggap, oras na natipid bawat gawain ayon sa sariling ulat ng developer, mismong mga sukatang
binalaan ng paksa 7.1 na pinakanalalantad sa pagbabagong ito. Sinusukat ng mas mahigpit na paraang inirerekomenda ang
kinalabasan: talaga bang binawasan ng tulong ng AI ang cycle time nang hindi pinahihina ang kalidad, binawasan ba ang oras sa
talagang mababang-halaga at paulit-ulit na gawa, na pinalaya ang kapasidad para sa mas mahalagang gawa, at masusukat ba nitong
naapektuhan ang mga kinalabasan sa negosyo at produkto ng Bahagi 5.

Sa malalaking team, ang tamang pagsukat dito ang nagtatakda kung batay sa ebidensiya o sa pahayag ng vendor at momentum ng
organisasyon ang desisyon sa pamumuhunan sa AI tool. Ang malalaking organisasyong nakikipagnegosasyon ng malakihang kontrata sa
AI tool ay kailangan ng tunay na ebidensiya ng halaga para bigyang-katwiran ang gastos at patas na paghambingin ang
nakikipagpaligsahang tool; ang mga pamahalaang madalas lalong sinisiyasat sa gastos sa teknolohiya ay kailangan ng mahigpit at
naipagtatanggol na metodolohiya sa ebalwasyon bago mangako ng pondo ng publiko sa malawakang pagtibay ng AI tool.

## Mga pangunahing prinsipyo

- **Sukatin ang tulong ng AI sa kinalabasan, hindi sa dami ng output o estadistika ng paggamit na iniulat ng vendor.** Buong
  puwersang nalalapat dito ang disiplina ng paksa 1.3.
- **Gumamit ng tunay na [pangkat ng paghahambing](https://en.wikipedia.org/wiki/Treatment_and_control_groups) kung maaari**,
  hindi lang paghahambing ng bago-at-pagkatapos na maaaring malito ng tumataas na batayan ng buong industriya.
- **Mahinang senyales nang mag-isa ang sariling ulat na oras na natipid.** Ipareha sa obhetibong datos ng cycle time at kalidad.
- **Sukatin ang buong gastos, pati oras ng review at pagwasto**, hindi lang bilis ng paglikha.
- **Maaaring lubhang magkaiba ang halaga ng tulong ng AI sa iba't ibang gawain at inhinyero.** Iwasan ang iisang pinaghalong
  numero ng buong organisasyon na nagtatago ng pagkakaibang ito.

## Mga rekomendasyon

### Bumuo ng tunay na paghahambing, hindi lang larawan ng bago-at-pagkatapos

Kung maaari, ihambing ang kinalabasan ng pangkat na gumagamit ng tulong ng AI at maihahambing na pangkat na hindi, sa parehong
panahon, sa halip na ihambing lang ang sariling numero ng bago-at-pagkatapos, na hindi maihihiwalay ang epekto ng AI sa anumang
ibang sabay na pagbabago (direktang nalalapat ang paunawa sa nakalilitong salik ng paksa 1.6). Kung di-praktikal ang tunay na
pangkat ng paghahambing, kahit papaano ay ihambing sa mas mahabang batayang kasaysayan (control chart, ayon sa paksa 1.6) sa
halip na iisang larawan ng bago-at-pagkatapos na bulnerable sa pagbalik sa average o di-kaugnay na sabay na pagbabago.

### Sukatin nang magkasama ang cycle time at kalidad, hindi kailanman pahayag ng bilis lang ng AI

Direktang ilapat ang disiplina ng paksa 2.6 at paksa 2.10: subaybayan kung mas mabilis bang dumadaan sa mga yugto ng cycle time
ang gawang tinulungan ng AI, at sabay kung gumagalaw ba sa maling direksiyon ang change failure rate o antas ng nakalulusot na
depekto (paksa 5.1) ng gawang iyon. Ang tunay na pakinabang ay mas mabilis na cycle time na matatag o bumubuting kalidad; ang
huwad ay mas mabilis na cycle time na humihinang kalidad, mismong kapalit na binalaan ng paksa 7.1, natutuklasan dito sa parehong
disiplina ng magkaparehang sukatan ng aklat.

### Isama ang oras ng review at pagwasto sa buong pagkuwenta ng gastos

Ang code na gawa ng AI na mas mabilis likhain pero mas mabagal i-review, o nangangailangan ng dagdag na pagwasto at muling gawa
matapos ang paunang paglikha, ay maaaring walang netong pagbuti sa cycle time kapag sinukat ang buong pipeline, kahit
kapansin-pansing mas mabilis sa pakiramdam ng inhinyero ang paunang paglikha. Sukatin ang buong kadena ng cycle time (paksa
2.6), hindi lang yugto ng pag-code, para tapat itong makuha sa halip na bigyang-puri ang tulong ng AI batay sa nararamdaman pero
kulang na pakiramdam ng bilis.

### Ituring ang sariling ulat na oras na natipid na panimulang hinuha, hindi kongklusyon

Kapaki-pakinabang ang ulat ng developer na "natipid nito ang isang oras ko" bilang paunang senyales at kualitatibong konteksto
(nalalapat din dito ang pinagsamang kuwantitatibo at kualitatibong paraan ng paksa 5.3), pero nasasailalim ito sa parehong
pagkiling sa paggunita at pagiging kanais-nais na babala ng paksa 1.5 sa anumang sariling iniulat na datos, at walang sinasabi
tungkol sa gastos sa review o pagwasto pababa ng agos. Gamitin ang sariling ulat para bumuo ng hinuha kung saan pinakanakatutulong
ang AI, saka patunayan laban sa obhetibong datos ng cycle time at kalidad bago bumuo ng matibay na kongklusyon.

### Hatiin ang pagsukat ayon sa uri ng gawain at iwasan ang iisang pinaghalong numero

Malamang lubhang magkaiba ang halaga ng AI coding assistance sa boilerplate at kilalang gawain kaysa sa talagang bago at
masalimuot na paglutas ng problema. Sukatin at iulat ayon sa kategorya ng gawain sa halip na iisang average ng buong
organisasyon, na maaaring itago na malakas ang halaga sa isang kategorya habang kaunti o negatibo pa sa iba, impormasyong lubos
na tatakpan ng pinaghalong numero.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Sariling ulat na oras na natipid lang | Mabilis, madaling kolektahin | Mahinang senyales; nasasailalim sa pagkiling; binabalewala ang gastos sa review |
| Paghahambing ng bago-at-pagkatapos lang | Simpleng ayusin | Nahahaluan ng anumang sabay na pagbabago o takbo ng industriya |
| Tunay na pangkat ng paghahambing | Pinakamatibay at pinakanaipagtatanggol na ebidensiya | Mas mahirap ayusin; maaaring di-magagawa sa lubos na paglulunsad |
| Pagsukat ng kinalabasan na hinati ayon sa gawain | Inilalantad kung saan talaga natitipon ang halaga | Kailangan ng mas pinong pagsubaybay at pagpapangkat |

Ang pangunahing tensiyon ay **higpit ng pagsukat laban sa praktikal na pagiging magagawa**. Pinakamatibay na ebidensiya ang tunay
at kontroladong pangkat ng paghahambing pero madalas di-praktikal kapag nailunsad na sa buong organisasyon nang walang
ipinagpaliban na pangkat; mabilis at madali pero mahina nang mag-isa ang impresyong sariling ulat. Lutasin ito sa paggamit ng
pinakamatibay na disenyo ng paghahambing na pinahihintulutan ng aktuwal na paglulunsad, tunay na pangkat ng kontrol sa maagang
pilot kung maaari, control chart ng batayang kasaysayan kung hindi, at pagturing sa sariling ulat na tool sa paglikha ng hinuha
sa halip na huling salita, anuman ang disenyong gagamitin.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Nagkaroon ba, o makabubuo pa ba kami, ng tunay na pangkat ng paghahambing sa pagsusuri ng pagtibay ng AI tool, o lubos na
   umaasa sa paghahambing ng bago-at-pagkatapos?** Kung hindi kailanman naitatag ang tunay na pangkat, talakayin kung makapagbibigay
   pa ng makatwirang mahigpit na alternatibo ang control chart ng batayang kasaysayan.

2. **Sinukat ba namin nang magkasama ang cycle time at kalidad ng gawang tinulungan ng AI, o pahayag ng bilis lang na walang
   katumbas na pagsusuri sa kalidad?** Kunin ang anumang datos na mayroon at tingnan ang pagparehang ito; kung wala, iyon ang
   pinakamataas na priyoridad na ayusin ng paksang ito.

3. **Kasama ba sa pagsukat ng cycle time ng gawang tinulungan ng AI ang oras ng review at pagwasto, o paunang paglikha lang?**
   Nanganganib sa kulang na pagkuwentang patibong na binabalaan ng paksa ang pahayag ng bilis na batay lang sa oras ng paglikha.

4. **Anong sariling ulat na pahayag ng natipid na oras ang nakolekta namin, at napatunayan ba ang alinman laban sa obhetibong
   datos?** Pumili ng tiyak at madalas ulitin na pahayag at tingnan kung sinusuportahan ng obhetibong datos.

5. **Pinaghahalo ba ng kasalukuyang pagsukat ang lahat ng uri ng gawain sa iisang numero, o alam namin kung aling tiyak na
   kategorya ang may pinakamalakas na halaga ng tulong ng AI?** Kung pinaghalo, talakayin kung ano ang maaaring ilantad ng
   paghimay ayon sa gawain na itinatago ng kasalukuyang numero.

6. **Kung kailangang ipagtanggol ngayon ang pamumuhunan sa AI tool sa mapagdudang stakeholder sa pananalapi gamit ang ebidensiya,
   ano ang talagang maipakikita?** Inilalantad ng kongkretong pagsubok na ito ang agwat ng pinaniniwalaan ng organisasyon at ng
   aktuwal na mapatutunayan.

## Pananaw ayon sa sektor

**Startup.** Karaniwang di-praktikal sa maliit na lawak ang pormal na pag-aaral na may pangkat ng paghahambing, pero kahit simple
at tapat na pagtingin sa bago-at-pagkatapos ng cycle time at antas ng depekto, sa halip na purong umasa sa kung gaano kabilis sa
pakiramdam, ay nagbibigay ng makabuluhang mas maaasahang senyales kaysa impresyon lang.

**Maliit na negosyo.** Ituon muna ang pagsukat sa pinakamahalaga at pinakapaulit-ulit na kategorya ng gawain, kung saan
pinakamalamang malinaw at masusukat ang halaga ng AI, sa halip na subukin ang komprehensibong ebalwasyon sa bawat uri ng gawa ng
maliit na team.

**Malaking organisasyon.** Madalas magagawa rito ang tunay at kontroladong paghahambing sa maagang pilot, bago ang buong
paglulunsad, at sulit ang sadyang pagsisikap na ayusin, dahil lumilikha ng higit na naipagtatanggol na ebidensiya para sa
malakihang desisyon sa pamumuhunan sa tool na karaniwang sumusunod sa matagumpay na pilot.

**Pamahalaan.** Madalas lalong sinisiyasat ang desisyon sa gastos ng publiko sa teknolohiya, pati procurement ng AI tool, at
maaaring kailangan ng pormal na pagbibigay-katwiran ng gastos at pakinabang (paksa 5.5). Itayo mula sa simula sa anumang yugto
ng pilot ang disiplina sa pagsukat na inirerekomenda ng paksa, dahil lubhang pinatitibay ng mahigpit at nakadokumentong
metodolohiya ang huling kaso sa pondo o procurement.

## Mga halimbawa

**Malaking organisasyon.** Naglunsad ang isang kompanya ng software ng AI coding assistant sa kalahati ng mga team sa engineering
bilang sadyang pilot, na hinawakan ang kalahati bilang pangkat ng paghahambing sa isang quarter bago ang buong paglulunsad.
Nagpakita ang pangkat ng pilot ng tunay at makabuluhan sa estadistikang pagbuti sa cycle time sa mahusay na natukoy at mabigat sa
boilerplate na gawain, pero walang masusukat na pagbuti, at bahagyang mas mataas na bilang ng pag-ulit sa review (paksa 2.9), sa
masalimuot at bagong gawaing arkitektural. Ang natuklasang hinati ayon sa gawain, na nakita lang dahil sa tunay na disenyo ng
paghahambing at paghimay ayon sa kategorya, ang nagtulak sa kompanya na partikular na ituon ang mensahe at pagsasanay sa
paglulunsad ng tulong ng AI sa mga kategorya ng gawain kung saan talaga nakatulong, sa halip na iharap ito na pare-parehong pagtaas
ng pagiging produktibo sa lahat ng gawa.

**Pamahalaan.** Unang umasa ang isang pederal na ahensiyang sumusubok ng AI coding assistance sa ilang team ng programa sa
modernisasyon sa mga survey ng sariling ulat na natipid na oras, na nagpakita ng masigla at pare-parehong positibong tugon.
Natuklasan ng kasunod na obhetibong pagsusuri, na naghambing ng cycle time at antas ng nakalulusot na depekto ng mga team sa pilot
at maihahambing na cohort na wala sa pilot na gumagawa sa magkahawig na bahagi ng sistema, na totoo ang obhetibong pagbuti sa cycle
time pero kapansin-pansing mas maliit kaysa iminungkahi ng sariling ulat, at natukoy ang katamtaman pero tunay na pagtaas ng oras
ng review na kumokontra sa bahagi ng pakinabang sa bilis ng paglikha, natuklasang lubos na nakaligtaan ng datos ng sariling ulat
lang. Direktang nagpabatid ang mas tumpak at batay-sa-ebidensiyang larawang ito sa mas katamtaman at mas naipagtatanggol na kaso
sa negosyo para sa tuloy at pinalawak na procurement ng tool.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng mahigpit na pagsukat ng pagbuong tinutulungan ng AI ay may-kumpiyansa at batay-sa-ebidensiyang desisyon sa
pamumuhunan: ang organisasyong tumpak na nakaaalam kung saan talaga nakatutulong ang AI ay makapamumuhunan sa pagpapalawak doon at
maiiwasang labis na magbayad ng lisensiya sa kategorya ng gawaing kaunti ang halaga, mismong kaalaman sa paghahati ng gawain na
ipinakikita ng halimbawa ng kompanya ng software. Direktang kumokonekta ito sa unit economics ng paksa 5.4 at disiplina ng ROI ng
paksa 5.5, dahil ang gastos ng AI tool, madalas lisensiya bawat upuan, ay kailangan ng parehong mahigpit na pagtrato ng gastos at
pakinabang na inilalapat ng aklat sa anumang ibang malaking pamumuhunan sa engineering.

Ang kabuuang gastos ay ang pagsisikap sa pagsusuri para bumuo ng tunay na paghahambing, sukatin ang buong cycle time pati review
at pagwasto, at hatiin ayon sa uri ng gawain, na mas maraming gawa kaysa sa pagtanggap sa mukhang-halaga ng estadistikang iniulat
ng vendor o sariling impresyon. Direktang nabibigyang-katwiran ang pagsisikap ng laki ng gastos sa lisensiya sa malaking
organisasyon at ng panganib ng mahinang-ebidensiya, mahal, at pang-organisasyong pangako batay sa impresyon at hindi datos.

## Mga anti-pattern at patibong

- **Pagsukat ng tulong ng AI sa dami ng output o estadistika ng vendor lang:** direktang inuulit ang pangunahing babala ng paksa
  7.1.
- **Lubos na pag-asa sa sariling ulat na natipid na oras:** mahinang senyales na bulnerable sa pagkiling at bulag sa gastos sa
  review at pagwasto pababa ng agos.
- **Pagsukat ng hakbang sa bilis ng paglikha lang, binabalewala ang buong cycle time:** lumilikha ng kulang at posibleng
  mapanlinlang na pagkuwenta ng aktuwal na epekto.
- **Pag-uulat ng iisang pinaghalong numero ng buong organisasyon:** itinatago ang tunay na pagkakaiba ng halaga sa mga kategorya
  ng gawain.
- **Walang pangkat ng paghahambing o batayang kasaysayan:** hindi maihihiwalay ang aktuwal na epekto ng AI sa anumang ibang sabay
  na pagbabago.
- **Pagturing sa masiglang resulta ng survey ng sariling ulat na sapat na ebidensiya para sa malakihang desisyon sa pamumuhunan:**
  nanganganib sa mismong puwang na natuklasan lang ng halimbawa ng ahensiyang pederal matapos bumuo ng mas mahigpit na
  paghahambing.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Sinusuri ang halaga ng pagbuong tinutulungan ng AI, kung sakali man, sa sariling impresyon at
  estadistika ng vendor lang.
- **Antas 2, Pagpapaunlad:** May kaunting datos ng cycle time o kalidad, pero walang tunay na pangkat ng paghahambing o batayang
  kasaysayan at walang pagsusuring hinati ayon sa gawain.
- **Antas 3, Pag-iistandardisa:** Pare-parehong inilalapat ang tunay na disenyo ng paghahambing (pangkat ng kontrol o batayang
  kasaysayan) na may magkaparehang pagsukat ng cycle time at kalidad, hinati ayon sa uri ng gawain.
- **Antas 4, Pamamahala:** Sinusubaybayan ang buong pagkuwenta ng cycle time, pati review at pagwasto; sistematikong
  pinatutunayan ang sariling ulat laban sa obhetibong datos.
- **Antas 5, Pag-oorkestra:** May hinog at batay-sa-ebidensiyang pag-unawa ang organisasyon kung saan eksaktong nakatutulong ang
  AI, na nagpapabatid sa nakatargetang paglulunsad, pamumuhunan sa pagsasanay, at procurement na may naipakita at
  naipagtatanggol na ROI.

## Mga ideyang pag-uusapan

1. Anong tunay na paghahambing, kung mayroon man, ang hawak namin para sa kasalukuyang pagtibay ng AI tool?
2. Sinukat ba namin nang magkasama ang cycle time at kalidad, o pahayag ng bilis lang?
3. Anong sariling ulat na pahayag sa tulong ng AI ang dapat patunayan laban sa obhetibong datos?
4. Aling tiyak na kategorya ng gawain ang may pinakamalakas na ebidensiya ng tunay na halaga ng tulong ng AI sa amin?
5. Maipagtatanggol ba namin ngayon ang pamumuhunan sa AI tool sa mapagdudang stakeholder sa pananalapi gamit ang ebidensiya?

## Mahahalagang punto

- Sukatin ang pagbuong tinutulungan ng AI sa **kinalabasan**, hindi sa dami ng output o estadistika ng paggamit na iniulat ng
  vendor.
- Gumamit ng **tunay na pangkat ng paghahambing o batayang kasaysayan**, hindi lang larawan ng bago-at-pagkatapos na bulnerable
  sa nakalilitong salik.
- Sukatin nang magkasama ang **cycle time at kalidad**, pati buong pipeline, oras ng review at pagwasto, hindi lang bilis ng
  paglikha.
- Ituring ang **sariling ulat na natipid na oras bilang hinuha**, hindi kongklusyon, at patunayan laban sa obhetibong datos.
- **Hatiin ayon sa uri ng gawain**; itinatago ng iisang pinaghalong numero kung saan talaga natitipon ang halaga at kung saan
  wala.

## Mga sanggunian at karagdagang babasahin

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (ang disiplina sa pagsukat ng kinalabasan na inilalapat ng paksang ito sa ebalwasyon ng AI tool).
- Pananaliksik ng GitHub sa AI pair programming at pagiging produktibo ng developer (empirikal na pananaliksik sa lawak ng
  industriya sa kinalabasan ng pagbuong tinutulungan ng AI).
- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021) (ang disiplina ng maraming-dimensiyong pagsukat na inilalapat ng paksang ito sa bagong
  kategorya ng tool).
- *How to Measure Anything*, by Douglas W. Hubbard (pagbuo ng naipagtatanggol na paghahambing at pagsukat ng halaga sa tunay na
  kawalang-katiyakan).
