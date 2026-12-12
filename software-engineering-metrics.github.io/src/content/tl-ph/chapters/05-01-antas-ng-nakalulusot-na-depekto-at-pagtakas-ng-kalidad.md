# 5.1 Antas ng nakalulusot na depekto at pagtakas ng kalidad

## Pangkalahatang-ideya at motibasyon

Sinusukat ng **antas ng nakalulusot na depekto** (escaped defect rate) ang mga depektong umabot sa production at
nakaapekto sa tunay na gumagamit, kaiba sa mga depektong nahuli nang mas maaga sa pagsubok, code review, o static
analysis, na lahat ay saklaw sa Bahagi 4 ng aklat na ito. Napakahalaga ng pagkakaiba: ilang minuto ang gastos sa pag-ayos
ng depektong nahuli sa code review at walang gumagamit ang nakakita; ang parehong depekto, kung makalusot sa
production, ay maaaring umabot ng ilang oras na pagtugon sa insidente, tunay na pinsala sa customer, at masusukat na
pagbawas ng tiwala. Sa tunay na diwa, ang sukatang ito ang huling scorecard ng lahat ng saklaw ng Bahagi 4, dahil ang
tumataas na antas sa kabila ng malakas na panloob na sukatan ng kalidad (kasalimuotan, coverage, static analysis) ay
karaniwang nangangahulugang hindi talaga nahuhuli ng mga panloob na senyales ang mga paraan ng pagpalya na mahalaga sa
tunay na gumagamit.

Tinatrato ng paksang ito ang nakalulusot na depekto nang may kaseryosohang nararapat sa gastos habang nilalabanan ang
tuksong ituring ang payak na bilang na simpleng scoreboard. Hindi magkakapantay ang depekto: ang maling baybay sa
bihirang tingnang tulong at ang bug na sumisira ng datos sa sistema ng transaksiyong pinansiyal ay kapwa, sa teknikal,
nakalulusot na depekto, at ang pagturing sa kanila nang pareho ay lumilikha ng sukatang masyadong maingay para kilusan
o, mas masama, aktibong nanlilinlang kung saan talaga nakatira ang panganib. Ang ubod na rekomendasyon ng paksang ito,
pagsubaybay na tinimbang sa kalubhaan na maingat sa pag-uuri ng depekto, ay direktang nakatuon sa problemang iyon.

Sa malalaking team, ang antas ng nakalulusot na depekto ay isa sa pinakamalinaw na tulay sa pagitan ng panloob na mga
sukatan sa engineering ng aklat na ito at ng mundong nakaharap sa customer na pinagtutuunan ng buong Bahagi 5.
Ginagamit ito ng malalaking organisasyon para bigyang-katwiran ang pamumuhunan sa gawi sa pagsubok at review ng Bahagi
4; ang mga pamahalaan, kung saan maaaring mangahulugan ang nakalulusot na depekto ng maling pagkalkula ng benepisyo o
pumalyang pampublikong serbisyo, ay tinatrato ito na direktang sukatan ng tiwala ng publiko at pagkalantad sa batas,
hindi lang panloob na estadistika sa engineering.

## Mga pangunahing prinsipyo

- **Huling scorecard ng panloob na gawi sa kalidad ang antas ng nakalulusot na depekto.** Ang tumataas na antas sa
  kabila ng malakas na sukatan ng Bahagi 4 ay nangangahulugang hindi nahuhuli ng mga iyon ang mahalaga.
- **Mas mahalaga ang kalubhaan kaysa payak na bilang.** Timbangin ang depekto ayon sa aktuwal na epekto sa customer o
  negosyo, hindi pare-parehong turing sa bawat pagtakas.
- **Mahalaga ang pagkakapare-pareho sa pag-uuri.** Ang dalawang team na magkaiba ang pag-uuri ng kalubhaan ay lumilikha
  ng numerong hindi patas na maihahambing.
- **Nalalantad ang sukatang ito sa paggi-game sa depinisyon**, gaya ng change failure rate (paksa 2.10): pinagaganda ng
  pagpapakitid ng binibilang na "depekto" ang numero nang hindi binabawasan ang tunay na pinsala sa customer.
- **Ginagawang tool sa diagnosis ng pagpapangkat ng ugat ang bilang.** Mas maikikilos ang pag-alam *kung bakit*
  nakalulusot ang depekto kaysa kung ilan lang.

## Mga rekomendasyon

### Timbangin ang nakalulusot na depekto ayon sa kalubhaan, gamit ang pare-pareho at nakadokumentong iskala

Uriin ang bawat nakalulusot na depekto gamit ang nakapirming iskala ng kalubhaan (karaniwang kritikal, malaki, maliit,
o katumbas na numero) batay sa aktuwal na epekto sa customer o negosyo: nasa itaas ang pagkawala o pagkasira ng datos,
pagkalantad sa seguridad, at ganap na di-magagamit na feature; nasa ibaba ang kosmetikong isyung walang epekto sa
paggana. Subaybayan ang takbong tinimbang sa kalubhaan, hindi lang payak na bilang, para hindi matabunan ng biglang
dami ng maliit na isyu ang mas maliit pero higit na mabigat na pagtaas ng kritikal.

### Iistandardisa ang pamantayan sa pag-uuri sa mga team

Kung iiwang mag-isang mag-uri ng kalubhaan ang magkakaibang team, maaanod sila tungo sa magkakaibang pamantayan, may
konserbatibo at may maluwag, na nagpapawalang-saysay sa paghahambing sa mga team at, mas masama, lumilikha ng insentibo
na mag-uri nang mapagbigay pababa para gumanda ang numero ng sariling team (isang anyo ng paggi-game sa depinisyon ng
paksa 1.2). Maglathala ng malinaw at may-halimbawang pamantayan, at pana-panahong i-audit ang sample ng pag-uuri sa mga
team para sa pagkakapare-pareho.

### Subaybayan ang [ugat ng sanhi](https://en.wikipedia.org/wiki/Root_cause_analysis), hindi lang bilang at kalubhaan

Para sa bawat nakalulusot na depekto, itala kung bakit nakalusot: puwang sa pagsubok, nakaligtaang edge case sa
kinakailangan, pagkakaiba ng kapaligiran sa staging at production, review na hindi nakakita. Pagsamahin ang datos na
ito sa paglipas ng panahon para mahanap ang sistematikong padron; kung nangingibabaw sa pagtakas ang tiyak na
kategorya (halimbawa, depekto dahil sa pagkakaiba ng kapaligiran), direkta itong tumuturo sa tiyak at naaayos na puwang
sa proseso sa halip na malabo at pangkalahatang panawagang "magsubok pa".

### Ikabit ang nakalulusot na depekto pabalik sa pinagmulang panloob na senyales ng kalidad

Kung maaari, tuntunin ang nakalulusot na depekto pabalik sa bahagi ng code na pinagmulan at tingnan kung nagpakita ang
bahaging iyon ng babala sa mga sukatan ng Bahagi 4: hotspot ba ito ng kasalimuotan (paksa 4.1, paksa 4.3), mababa ba
ang antas ng pagpatay sa mutant (paksa 4.2), may na-flag ba ang static analysis sa malapit (paksa 4.4). Ang koneksiyong
ito ang nagpapatunay kung talagang nakahuhula ang panloob na sukatan ng kalidad ng tunay na depektong nakaharap sa
customer, o sumusukat ng bagay na, sa inyong tiyak na konteksto, hindi kaugnay ng aktuwal na nararanasan ng customer.

### Bantayang huwag maging ehersisyo sa paninisi ang pag-uuri ng depekto

Hayag na balangkasin ang pagsusuri ng ugat bilang tanong sa sistema, ayon sa balangkas sa diagnosis ng paksa 1.1, hindi
paninisi sa indibidwal. Malakas ang insentibo ng team na takot sisihin sa nakalulusot na depekto na magkulang sa
pag-uulat, mag-uri pababa, o tumanggi sa masusing pagsusuri ng ugat, na lahat ay sumisira sa mismong datos na
inaasahan ng paksang ito. Direktang nalalapat dito ang gawi ng postmortem na walang paninisi, mas malalim sa paksa 6.2.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Payak na bilang ng nakalulusot na depekto | Simpleng iulat | Pareho ang turing sa maling baybay at bug na sumisira ng datos; maingay at mapanlinlang |
| Pagsubaybay na tinimbang sa kalubhaan | Mas tumpak na sumasalamin sa epekto sa customer | Kailangan ng pare-pareho at disiplinadong pag-uuri |
| Pamantayan sa pag-uuri na hiwalay bawat team | Nababagay, kaunti ang pag-uugnayan | Di-maihahambing na numero sa mga team; nag-aanyaya ng maluwag na pag-anod |
| Iistandardisado at na-audit na pag-uuri | Patas, maihahambing, lumalaban sa paggi-game | Kailangan ng tuluy-tuloy na pamamahala at pana-panahong audit |

Ang pangunahing tensiyon ay **lokal na kalayaan laban sa paghahambing sa mga team**. Mas simple ipatupad ang pagpapabaya
sa bawat team na uriin ang kalubhaan sa paraang akma sa konteksto, pero lumilikha ng numerong hindi patas na
maihahambing o mapagsasama sa antas ng organisasyon, at tahimik na insentibo na mag-uri nang mapagbigay para
protektahan ang sariling sukatan. Lutasin ito sa pamumuhunan sa iistandardisado at nakadokumentong pamantayan at
pana-panahong audit sa mga team, na itinuturing itong gawain sa pamamahala (paksa 1.4) na sulit dahil direktang
nakakabit ang sukatang ito sa tunay na epekto sa customer.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Sinusubaybayan ba namin ang nakalulusot na depekto ayon sa kalubhaan, o pareho ang turing ng payak na bilang sa
   maliit na kosmetikong isyu at kritikal na problema sa datos?** Tingnan ang aktuwal na dashboard; kung wala pa ang
   pagtimbang sa kalubhaan, ito ang pinakamahalagang pagbabagong inirerekomenda ng paksa.

2. **Pareho bang uuriin ng dalawang magkaibang team ang kalubhaan ng iisang depekto, o nagkalayo na ang pag-uuri sa
   organisasyon?** Pumili ng tunay at malabong depekto sa nakaraan at hayaang hiwalay na uriin ng kinatawan ng dalawang
   team; tapat na ihambing.

3. **Ano ang pinakakaraniwang ugat ng nakalulusot na depekto, at tinutugunan ba talaga ng proseso, o patuloy lang tayong
   tumutugon sa bawat insidente?** Pagsamahin ang datos ng ugat sa ilang buwan at hanapin ang nangingibabaw na padron.

4. **Natunton ba ang mga nakalulusot na depekto sa bahaging na-flag na ng panloob na sukatan (kasalimuotan, coverage,
   static analysis) bilang mapanganib?** Pinatutunayan nito kung talagang nakahuhula ang sukatan ng Bahagi 4 sa inyong
   konteksto, o nakaliligtaan ang mga pagpalyang talagang mahalaga.

5. **Ligtas ba ang pakiramdam sa proseso ng pag-uuri, o takot sisihin ang inhinyero kapag nag-uulat o nag-uuri ng
   depektong kaugnay nila?** Sistematikong sinisira ng kulturang mapanisi ang datos sa kulang na pag-uulat at maluwag
   na pag-uuri; maging tapat sa kasalukuyang kultura.

6. **Bumuti ba nang kahina-hinalang bilis ang antas nang walang katumbas na pagbabago sa pagsubok o review?** Gaya ng
   change failure rate (paksa 2.10), ito ang pinakamalinaw na tanda na pamantayan sa pag-uuri, hindi tunay na panganib,
   ang gumalaw.

## Pananaw ayon sa sektor

**Startup.** Madalas di-kailangan ang pormal na pag-uuri ng kalubhaan sa kaunting depekto at maliit na team na direktang
nakapag-uusap tungkol sa bawat isa. Ang kaugaliang sulit tanggapin nang maaga ay pare-parehong pagsubaybay mula sa
simula, kahit impormal, para may kasaysayang datos kapag lumaki na ang team at kailangan ng mas pormal na pagsusuri.

**Maliit na negosyo.** Ang simple at pinagsasaluhang iskala ng kalubhaan, kahit tatlong antas (kritikal, malaki,
maliit), na pare-parehong inilalapat ng humahawak ng suporta at triage ng bug, ay nakakukuha ng karamihan ng halaga ng
paksa nang walang sopistikadong tool o nakalaang tungkulin sa kalidad.

**Malaking organisasyon.** Pagkakapare-pareho sa pag-uuri sa mga team ang pinakamataas ang balik dito, dahil
nagpapawalang-saysay sa paghahambing ng kalidad ang di-pare-parehong pamantayan sa dose-dosenang team. Mamuhunan sa
nakadokumento at may-halimbawang pamantayan at pana-panahong audit, at sistematikong ikabit ang nakalulusot na depekto
sa panloob na senyales ng Bahagi 4 para patunayan kung alin ang talagang nakahuhula sa organisasyon.

**Pamahalaan.** Ang nakalulusot na depekto sa sistemang nakaharap sa publiko o nagkakalkula ng benepisyo ay may bigat sa
batas at tiwala ng publiko lampas sa gastos sa engineering. Lalong higpitan ang pag-uuri para sa depektong nakaaapekto
sa serbisyo sa mamamayan, at maging handang masuri mula sa labas ang desisyon sa pag-uuri, malakas na argumento para sa
nakadokumento, na-audit, at pare-parehong pamantayan sa halip na biglaang paghusga.

## Mga halimbawa

**Malaking organisasyon.** Dalawang quarter nang tumataas ang bilang ng nakalulusot na depekto ng isang kompanya ng
software na subscription, at sa payak na numero unang nakatuon ang pag-aalala. Inilantad ng pagsusuring tinimbang sa
kalubhaan na halos ganap sa maliit at kosmetikong isyu ang pagtaas, kasabay ng kamakailang muling disenyo ng UI,
habang bahagyang bumaba pa ang kritikal at malaking depekto. Itinuro ng pagsusuri ng ugat ng biglang dami ng maliit na
isyu ang puwang sa visual-regression testing partikular sa mga bagong bahagi ng UI, nakatutok at murang ayos na lubos
sanang nakaligtaan kung tumugon ang team sa payak at di-tinimbang na bilang bilang walang-pagkakaibang krisis sa
kalidad.

**Pamahalaan.** Ang sistema ng pagkalkula ng benepisyo ng isang ahensiya sa kawalan ng trabaho ng estado ay may
nakalulusot na depektong maling tumanggi sa maliit na porsiyento ng mga claim na karapat-dapat sana sa loob ng ilang
buwan bago natuklasan. Natuklasan ng pagsisiyasat ng ugat na nagmula ang depekto sa bahagi ng code na na-flag na bilang
hotspot ng kasalimuotan (paksa 4.1, paksa 4.3) sa panloob na pagsusuri ng kalidad labingwalong buwan bago nito, pero
hindi kailanman inunang ayusin dahil wala pang depektong nagpakongkreto sa panganib. Hayag nang binibigyan ng mas
mabigat na timbang ng binagong proseso ng ahensiya ang mga na-flag na hotspot sa priyoridad ng pagsubok at review,
partikular dahil sa naipakita at napatunayang koneksiyong ito ng panloob na senyales ng kasalimuotan at tunay na
panganib ng nakalulusot na depekto.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng mahigpit na pagsubaybay sa antas ng nakalulusot na depekto, na may pagtimbang sa kalubhaan at pagsusuri ng
ugat, ay kakayahang ituon ang pamumuhunan sa kalidad kung saan talaga nito mababawasan ang pinsala sa customer, sa halip
na tumugon sa walang-pagkakaibang bilang na naghahalo nang walang pinipili ng walang-saysay at malubha. Malinaw itong
ipinakikita ng halimbawa ng software na subscription: ang tugon sa payak na bilang ay magpapasimula sana ng malawak at
walang-tutok na inisyatiba, habang tinukoy ng tugong tinimbang sa kalubhaan at pinabatiran ng ugat ang tiyak, mura, at
nakatutok na ayos.

Kasama sa kabuuang gastos ang disiplina sa pag-uuri (pare-parehong pamantayan, pana-panahong audit) at ang pagsubaybay ng
ugat, na kapwa pangunahing pamumuhunan sa proseso sa halip na gastos sa tool. Direktang nababayaran ang pamumuhunang
iyon ng naiwasang pinsala sa customer at pagtugon sa insidente sa pagtutuon ng pagsisikap sa kalidad sa aktuwal at
napatunayang pinagmulan ng panganib.

## Mga anti-pattern at patibong

- **Pagturing sa payak na bilang ng depekto bilang sukatan:** pinaghahalo ang walang-saysay at malubha at pinalalabo ang
  tunay na senyales.
- **Di-pare-parehong pag-uuri ng kalubhaan sa mga team:** nagpapawalang-saysay sa paghahambing at nag-aanyaya ng maluwag
  na pag-anod.
- **Walang pagsubaybay ng ugat:** ginagawang numerong walang halaga sa diagnosis ang bilang, na iniiwang di-nakikita ang
  sistematikong padron.
- **Kulturang mapanisi sa pag-uulat:** sumisira ng datos sa kulang na pag-uulat at maluwag na pag-uuri, mismong panganib
  ng pagkalantad sa insentibo na babala ng paksa 1.2.
- **Hindi kailanman pagkabit ng nakalulusot na depekto sa panloob na senyales ng kalidad:** nasasayang ang pagkakataong
  patunayan o pabulaanan ang nakahuhulang sukatan ng Bahagi 4 laban sa tunay na kinalabasan.
- **Kahina-hinalang bilis ng pagbuti na walang pagbabago sa proseso:** ang pinakamalinaw na tanda na pamantayan, hindi
  tunay na panganib, ang lumipat.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Sinusubaybayan ang nakalulusot na depekto, kung sakali man, bilang payak na bilang na walang
  pagtimbang sa kalubhaan o pagsusuri ng ugat.
- **Antas 2, Pagpapaunlad:** May kaunting pag-uuri, pero nag-iiba ang pamantayan sa mga team at di-pare-pareho ang
  pagsubaybay ng ugat.
- **Antas 3, Pag-iistandardisa:** Iistandardisado at nakadokumento ang pag-uuri sa buong organisasyon, na pare-parehong
  inilalapat ang pagpapangkat ng ugat.
- **Antas 4, Pamamahala:** Sistematikong tinutunton ang depekto pabalik sa panloob na senyales para patunayan ang
  nakahuhulang halaga, at pana-panahong ina-audit ang pag-uuri.
- **Antas 5, Pag-oorkestra:** Makapagtuturo ang organisasyon ng masusukat na pagbawas ng antas mula sa nakatargetang
  pamumuhunang pinabatiran ng ugat, na napatunayan laban sa panloob na senyales.

## Mga ideyang pag-uusapan

1. Pareho bang uuriin ng ibang team ang pinakamalaking nakalulusot na depekto noong nakaraang quarter?
2. Ano ang pinakakaraniwang ugat, at talaga bang tinutugunan namin?
3. May nakalulusot bang depektong natunton sa bahaging na-flag na ng panloob na sukatan?
4. Ligtas ba ang pakiramdam ng team na mag-ulat at tapat na mag-uri ng depektong sila ang gumawa?
5. Ano ang ilalantad ng tanaw na tinimbang sa kalubhaan na itinatago ng payak na bilang?

## Mahahalagang punto

- **Huling scorecard** ng panloob na gawi sa kalidad ang antas ng nakalulusot na depekto; ang tumataas na antas sa kabila
  ng malakas na sukatan ng Bahagi 4 ay nangangahulugang hindi nahuhuli ng mga iyon ang mahalaga.
- **Timbangin ayon sa kalubhaan**, gamit ang pare-pareho, nakadokumento, at na-audit na iskala, hindi kailanman payak na
  bilang lang.
- Subaybayan ang **ugat ng sanhi**, hindi lang bilang at kalubhaan, para gawing tunay na tool sa diagnosis.
- **Ikabit pabalik sa panloob na senyales ng kalidad** (kasalimuotan, coverage, static analysis) para patunayan kung
  nakahuhula ang mga iyon.
- Bantayan ang **kulturang mapanisi** na sumisira sa pag-uulat at pag-uuri sa kulang na ulat at maluwag na pag-anod.

## Mga sanggunian at karagdagang babasahin

- *Site Reliability Engineering*, by Betsy Beyer, Chris Jones, Jennifer
  Petoff, and Niall Richard Murphy, eds. (gawi sa postmortem na walang paninisi na nalalapat sa pagsusuri ng ugat ng
  depekto).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (ugnayan ng gawi sa paghahatid at kinalabasan sa kalidad).
- *Code Complete*, by Steve McConnell (mga gawi sa pag-uuri ng depekto at pagsusuri ng ugat).
- *The Field Guide to Understanding Human Error*, by Sidney Dekker (ang sistemiko at walang-paninising balangkas ng
  pagsisiyasat ng pagkabigo).
