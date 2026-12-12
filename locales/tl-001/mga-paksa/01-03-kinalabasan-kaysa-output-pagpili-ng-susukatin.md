# 1.3 Kinalabasan kaysa output: pagpili ng susukatin

## Pangkalahatang-ideya at motibasyon

Nahuhulog sa isa sa tatlong kategorya ang bawat sukatan sa engineering, at ang pagkalito sa mga ito
ang ikalawang pinakakaraniwang pagkabigo sa aklat na ito, kasunod ng lubos na pagbalewala sa
[batas ni Goodhart](https://en.wikipedia.org/wiki/Goodhart%27s_law). Ang **input metric** ay
sumusukat sa ginugol na pagsisikap: oras ng inhinyero, perang inilabas, ipinangakong story point. Ang
**output metric** ay sumusukat sa nilikha ng sistema: naipadalang feature, na-merge na pull request,
saradong ticket. Ang **outcome metric** ay sumusukat sa pagbabagong talagang mahalaga: napanatiling
kita, naiwasang insidente, oras na natipid ng gumagamit. Nahihila ang mga team sa input at output
dahil madaling bilangin at lubos na hawak ng team. Halos laging nasa kinalabasan ang halaga, na mas
mabagal lumitaw, mas maingay sukatin, at mas mahirap iugnay sa gawa ng iisang team.

Tungkol ang paksang ito sa sadyang paglaban sa hilang iyon. Ang dashboard na buo sa input at output
ay maaaring magmukhang kahanga-hangang abala habang walang tunay na halagang nalilikha: maaaring
magpadala ang team ng dose-dosenang feature na walang gumagamit, magsara ng daan-daang ticket na
muling nabubuksan makalipas ang isang linggo, o tamaan ang bawat tantiya sa story point habang ang
tunay na kinalabasan ng produkto, pananatili ng gumagamit, kasiyahan, kita, ay pirmi o bumababa.
Wala sa pagkaabalang iyon ang lumilitaw na problema sa dashboard na output lang, dahil hindi ito
ginawa para makita iyon.

Sa lawak ng malaking organisasyon at pamahalaan, tinutukoy ng pagkakaibang ito kung masasabi ng
pamunuan ang pagkakaiba ng produktibong team at ng team na aktibo lang. Maaaring magpakita ang
dibisyon ng napakagandang numero ng output nang ilang taon, naipadalang feature, saradong sprint,
habang ang kinalabasang talagang pinahahalagahan ng nagpopondo o lehislatura, napanatiling kita,
nabawasang paghihintay ng mamamayan, ay tahimik na naaagnas sa ilalim. Ang "naihatid namin ang
roadmap" ay hindi kapareho ng "pinabuti ng roadmap ang mga bagay", at tanging hanay ng sukatang may
bigat sa kinalabasan ang makapaghihiwalay sa dalawa.

## Mga pangunahing prinsipyo

- **Kinatawan ang input at output; ang kinalabasan ang mismong bagay.** Bigyang bigat ang hanay ng
  sukatan patungo sa kinalabasan saanman ninyo ito maaabot.
- **Hindi dahilan ang dali ng pagsukat para sukatin ang isang bagay.** Karaniwang input at output ang
  pinakamadaling bilangin, hindi dahil pinakamahalaga kundi dahil mekanikal na simpleng makuha.
- **Humihirap ang pag-uugnay habang papalapit sa kinalabasan.** Sadyang tanggapin ang kapalit na iyon
  sa halip na umatras sa output dahil mas mahirap iugnay ang kinalabasan.
- **Kontrolado ng team ang input at output pero naiimpluwensiyahan lang ang kinalabasan.** Idisenyo
  ang pananagutan nang ayon dito: papanagutin ang team sa talagang kontrolado nila, at subaybayan ang
  kinalabasan bilang pinagsasaluhang senyales ng maraming team.
- **Mas mahusay ang iisang north-star na kinalabasan na may kakaunting tagapaghimok kaysa sa pader ng
  mga tile ng output.** Dapat manggaling sa istruktura ang saklaw, hindi sa dami ng dashboard.

## Mga rekomendasyon

### Uriin ang bawat sukatan bago gamitin

Para sa anumang kandidatong sukatan, itanong kung saan ito sa tatlong kategorya. Output ang "na-merge
na pull request bawat linggo". Mas malapit sa kinalabasan ang "porsiyento ng na-merge na pull request
na nagdulot ng insidente sa production sa loob ng isang linggo", dahil bunga ang sinusukat at hindi
dami. Tatlumpung segundo lang ang pag-uuring ito at dapat maging sapilitan bago idagdag ang sukatan
sa anumang dashboard ng team o organisasyon, dahil ito ang pinakamabilis na paraan para mahuli ang
dashboard na tahimik na napupuno ng madaling bilanging output habang inaakalang halaga ang sinusukat.

### Bumuo ng metric tree sa ilalim ng iisang kinalabasan

Huwag sumubaybay ng patag na listahan. Ayusin ang mga sukatan bilang **metric tree** (tinatawag din
minsang KPI tree): pangunahing sukatan ng kinalabasan na hinihimay sa mga tagapaghimok na sanhi o
matematikong nagpapakain dito, hanggang sa mga pang-operasyong sukatan ng output at input na talagang
pag-aari ng bawat team. Kapag gumalaw ang tuktok, itinuturo ng puno kung aling mas mababang
tagapaghimok ang sisiyasatin, kaya ang "bumaba ang numero" ay nagiging "ang tiyak na hakbang na ito sa
pipeline ang sanhi". Pangalanan ang iisang **north-star metric** sa tuktok saanman sinusuportahan ng
inyong larangan: ang sukat na pinakamahusay na kumukuha sa naihatid na halaga, deployment frequency na
ipinares sa change failure rate para sa platform team, o lingguhang aktibong paggamit ng pangunahing
feature para sa product team.

### Bigyang bigat ang kinalabasan sa pagsusuri, hindi lang sa dashboard

Kasinghusay lang ng metric tree ang paraan ng paggamit dito sa gawa. Sa mga sprint review,
quarterly na pagsusuri ng negosyo, at ulat sa pamunuan, ipauna ang numero sa antas ng kinalabasan at
gamitin ang output at input sa ilalim nito para lang ipaliwanag ang paggalaw, hindi ipalit dito. Ang
team na nag-uulat ng "nagsara kami ng 40 ticket ngayong sprint" nang walang konteksto ng kinalabasan
ay walang sinabi kung mahalaga ba ang gawa; ang team na nag-uulat ng "bumaba nang 30% ang escaped
defect at narito ang pamumuhunan sa pagsubok na nagtulak nito" ay may sinabing totoo.

### Tanggapin ang mas mabagal na puna ng outcome metric, at iparis sa mas mabilis na leading indicator

Madalas nahuhuli ang mga sukatan ng kinalabasan: pinatutunayan nila ang resulta kapag lumipas na ang
sapat na panahon para makasiguro. Tunay na gastos ang pagkaantalang iyon, dahil inaantala nito ang
pagkatuto. Iparis ang bawat outcome metric sa kahit isang leading indicator, sukatang mas maagang
gumagalaw at humuhula sa kinalabasan, para makapagmaniobra ang team bago pa dumating ang mabagal at
awtoritatibong numero. Leading indicator ng kinalabasan sa paghahatid ang deployment frequency;
leading indicator ng paparating na problema sa pagiging maaasahan ang pataas na takbo ng nakalulusot
na depekto. Gamitin ang leading indicator para kumilos nang maaga at ang nahuhuling outcome metric
para patunayang tama kayo.

## Mga kapalit: kalamangan at kahinaan

| Kategorya | Kalamangan | Kahinaan |
| --- | --- | --- |
| Mga input metric | Lubos na hawak ng team, madaling bilangin | Pinakamahinang ugnay sa tunay na halaga; madaling i-game sa dami |
| Mga output metric | Madaling bilangin, malinaw ang may-ari, mabilis ang puna | Ginagantimpalaan ang aktibidad kaysa epekto; maaaring tumaas habang bumababa ang halaga |
| Mga outcome metric | Direktang sumasalamin sa mahalaga; mahirap i-game nang mura | Mabagal, maingay, at mahirap iugnay sa iisang team |
| Istrukturang metric tree | Inuugnay ang araw-araw na gawa sa estratehikong halaga; tumutulong sa diagnosis | Kailangan ng tunay na gawaing pagsusuri para mabuo at mapanatili nang tama |

Ang pangunahing tensiyon ay **kakayahang kontrolin laban sa halaga**. Lubos na kontrolado ng team ang
input at output, kaya nakatutuksong papanagutin sila roon; dala ng kinalabasan ang halaga pero
bahagya lang naiimpluwensiyahan ng iisang team, dahil maaari pa ring mabigo ang mahusay na feature sa
mga dahilang labas sa engineering. Lutasin ito sa pagpapanagot sa team sa input at output na lubos
nilang kontrolado, habang sinusubaybayan ang kinalabasan bilang pinagsasaluhang senyales ng buong
organisasyon, na ikinabit sa hayag na metric tree sa halip na iwang di-maipaliwanag na puwang sa
pagitan ng "ginawa namin" at "nakatulong ba".

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Ang bawat sukatan ba sa kasalukuyan naming dashboard ay input, output, o outcome, at tapat ba ang
   kuwento ng balanse ng tatlo?** Karamihan ng dashboard, kapag tapat na in-audit, ay halos puro input
   at output, dahil iyon ang default na iniuulat ng mga tool. Uriin ang bawat tile at bilangin ang
   hati; ang dashboard na walang outcome tile ay sumusukat ng aktibidad at ipinipresenta itong
   pagganap.

2. **Ano ang nag-iisa naming north-star na outcome metric, at masusundan ba namin ito pababa sa metric
   tree hanggang sa bagay na talagang pag-aari ng bawat team?** Kung wala ang ugnayang istrukturang
   ito, walang ibinibigay na pahiwatig ang gumagalaw na pangunahing numero, at hindi makita ng mga team
   kung paano kumakabit ang araw-araw nilang output sa anumang mahalaga. Dalhin ang kasalukuyang
   pangunahing sukatan at subukang buuin ang puno nang harapan.

3. **Saan namin pinapapanagot ang team sa kinalabasang naiimpluwensiyahan lang nila, hindi
   kinokontrol?** Karaniwang pinagmumulan ito ng pagkabigo at tahimik na paggi-game, dahil ang team na
   pinarurusahan sa kinalabasang hinubog ng mga salik na labas sa kontrol ay may lahat ng insentibo
   para protektahan ang sarili sa halip na pabutihin ang tunay na sistema. Tukuyin ang mga di-pagtutugma
   at ayusin ang pananagutan o idagdag ang kulang na pingga.

4. **Anong leading indicator ang mayroon kami para sa bawat nahuhuling outcome metric, at gaano kaaga
   nito nahuhulaan?** Ang hanay ng sukatang puro nahuhuli ay nangangahulugang malalaman ninyong mali
   kayo kapag huli na para magbago nang mura. Dalhin ang mga outcome metric at tingnan kung may tunay na
   leading indicator ang bawat isa, o lumilipad kayong bulag sa pagitan ng mga ulat.

5. **Gaano sa ipinagdiriwang namin sa mga review at retrospective ang output ("naipadala namin ang X")
   laban sa kinalabasan ("binago ng X ang Y tungo sa mas mabuti")?** Hinuhubog ng wikang ginagamit sa
   pagdiriwang ang ino-optimize ng team sa paglipas ng panahon, madalas higit pa sa dashboard. Pakinggan
   ang sarili ninyong mga pulong sa loob ng isang sprint at tapat na bilangin ang hati.

6. **Kung magdoble ang aming pangunahing output metric magdamag, tiyak bang bubuti ang outcome metric,
   o maaari pa itong sumama?** Inilalantad ng pagsasanay sa isip na ito ang mga output metric na
   nahiwalay na, o sumasalungat pa, sa kinalabasang dapat nilang pagsilbihan, gaya ng dami ng feature na
   mas mabilis magpabigat sa pagpapanatili kaysa magpataas ng paggamit.

## Pananaw ayon sa sektor

**Startup.** Pumili ng isang kinalabasan, karaniwang kinatawan kung patuloy bang nakakukuha ng halaga
ang mga customer, gaya ng lingguhang pananatili o activation, at ituring itong north-star mula sa unang
araw. Labanan ang hila ng vanity metric ng output gaya ng kabuuang bilang ng feature, na nakatutuksong
iulat sa mamumuhunan pero walang sinasabi kung gumagana ba ang produkto para kaninuman.

**Maliit na negosyo.** Ang inyong mga kasalukuyang tool, point-of-sale, support desk, analytics, ay
karaniwang nag-uulat na ng numerong malapit sa kinalabasan, antas ng muling pagbili, antas ng muling
pagbubukas ng ticket. Gamitin ang mga iyon sa halip na gumawa ng sariling instrumentasyong hindi ninyo
kayang panatilihin, at labanan ang tuksong bumalik sa payak na bilang ng aktibidad dahil lang iyon ang
default na tanawin.

**Malaking organisasyon.** Ang nangingibabaw na pagkabigo ay portfolio ng mga team na bawat isa ay
nag-o-optimize ng lokal na output na hindi nabubuo sa anumang magkakaugnay na kinalabasan. Sadyang
buuin ang metric tree, iisahin ang mga kahulugan ng kinalabasan sa mga yunit ng negosyo, at hingin sa
bawat malaking inisyatiba ang hipotesis sa kinalabasan bago pondohan, hindi lang ang plano sa output.

**Pamahalaan.** Lalong nakauunawa ang mga tagapagbantay at publiko sa pagkakaiba ng "naihatid ang
statement of work" at "napabuti ang kinalabasan", at inaanyayahan ng ulat na output lang ang mismong
pagsisiyasat na iyon. Tukuyin ang tagumpay bilang kinalabasang nararamdaman ng mamamayan (oras ng
paghihintay, antas ng mali, kasiyahan) saanman legal at praktikal na posible, at maging hayag kung
output metric lang ang mayroon at kung bakit.

## Mga halimbawa

**Malaking organisasyon.** Dalawang taong nag-ulat ang dibisyong engineering ng isang kompanyang
logistics ng patuloy na tumataas na bilang ng "naipadalang feature bawat quarter", habang tahimik na
pumirmi ang pangunahing marka ng kasiyahan ng customer ng kompanya. Bumuo ang bagong VP ng engineering
ng metric tree na nakaugat sa antas ng on-time na paghahatid, ang tunay na kinalabasan ng negosyo,
hinimay sa tagal ng pananatili sa hub at tagumpay ng huling milya hanggang sa mga output ng engineering
sa antas ng team. Sa loob ng isang siklo ng pag-uulat ay luminaw na may ilang team na mataas ang output
na nagpapadala ng feature sa mga larangang walang masusukat na epekto sa north-star, at lumipat ang
pamumuhunan sa mga tagapaghimok na ipinakita ng puno na talagang mahalaga.

**Pamahalaan.** Nag-ulat ang digital team ng pambansang serbisyong pangkalusugan ng "mga module na
naihatid laban sa statement of work" para sa pangmaramihang-taong modernisasyon ng talaan ng pasyente.
Iba ang tinanong ng komiteng tagapagbantay: mas kaunti ba ang oras na ginugugol ng mga clinician sa
administratibong pag-encode. Idinagdag ng team ang outcome metric, median na minuto ng administratibong
oras bawat pagharap sa pasyente, at natuklasang pinataas pa ng mga naunang module ang oras na ito dahil
sa gusot sa daloy ng gawain, kahit tinamaan ang bawat milestone ng paghahatid. Muling idinisenyo ang
mga sumunod na module sa paligid ng outcome metric mismo, at lumipat ang pampublikong ulat ng programa
mula sa checklist ng paghahatid tungo sa paghahambing ng kinalabasan bago at pagkatapos.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng pagbibigay-bigat sa kinalabasan ay naiwasang aksaya: ang organisasyong halos agad na
nakikitang hindi gumagalaw ng anumang kinalabasan ang isang agos ng output ay makapaglilipat ng
pamumuhunan bago pa maubos ang isang buong siklo ng badyet sa mahirap na pagkatuto. Ang
nangingibabaw na nakatagong gastos sa malalaking organisasyong engineering ay hindi kakulangan sa
pamumuhunan, kundi mahusay na naisagawang gawaing hindi dapat pinondohan dahil hiwalay sa anumang tunay
na kinalabasan, at hindi makikita ng dashboard na output lang ang pagkahiwalay na iyon.

Mas mataas ang kabuuang gastos ng pagsukat sa kinalabasan kaysa sa output, dahil talagang mas mahirap
tukuyin, iugnay, at i-instrument ang kinalabasan, at ang pagbuo ng tunay na metric tree ay
nangangailangan ng sadyang pagsusuri sa halip na tanggapin ang anumang default na ini-export ng tool.
Sulit bayaran ang gastos na iyon sa anumang inisyatibang higit sa katamtamang laki, dahil ang kapalit,
na matuklasan pagkatapos na walang tunay na halaga ang isang taong kumpiyansang naiulat na output, ay
higit na mas mahal kaysa sa paunang pagsusuri.

## Mga anti-pattern at patibong

- **Dashboard na puro output tile:** sumusukat ng aktibidad at ipinipresenta itong pagganap.
- **Pagpapanagot nang buo sa team sa kinalabasang hindi nila kontrolado:** nagbubunga ng pagkabigo at
  nag-aanyaya ng paggi-game para ipagtanggol ang sarili sa di-makatarungang sisi.
- **Walang leading indicator para sa nahuhuling kinalabasan:** nalalaman ng team na mali sila kapag
  masyado nang mahal ayusin.
- **Pagdiriwang ng wikang output sa mga review habang sinasabing kinalabasan ang pinahahalagahan:**
  nagkakaiba ang ipinahayag na priyoridad at ang isinasabuhay na insentibo, at nananalo ang huli.
- **Patag na listahan ng sukatan na walang istrukturang puno:** walang pahiwatig ang gumagalaw na
  pangunahing numero kung saan titingin.
- **Pagturing sa pagsukat ng kinalabasan na masyadong mahirap subukan:** permanenteng ibinabalik ang
  organisasyon sa madaling bilanging input at output.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Halos puro input at output ang mga sukatan; walang makapangalan sa outcome
  metric ng organisasyon o makapagtunton ng linya patungo rito.
- **Antas 2, Pagpapaunlad:** Impormal na natukoy ng ilang team ang mga outcome metric, pero walang
  pinagsasaluhang metric tree at pare-parehong leading indicator.
- **Antas 3, Pag-iistandardisa:** Ikinakabit ng nakadokumentong metric tree ang pinagsasaluhang
  north-star na kinalabasan sa mga output na pag-aari ng team, na pare-parehong inilalapat sa buong
  organisasyon.
- **Antas 4, Pamamahala:** Sabay sinusubaybayan at sinusuri ang mga leading at nahuhuling indicator;
  pinapapanagot ang team sa kontrolado lang nila, at aktibong pinaglalaanan ang pagsukat ng kinalabasan.
- **Antas 5, Pag-oorkestra:** Direktang bahagi ng pagpopondo at pag-priyoridad ang pagsukat ng
  kinalabasan; regular na inililipat ng organisasyon ang pamumuhunan palayo sa gawaing mataas ang
  output at mababa ang kinalabasan bago matapos ang isang buong siklo ng badyet.

## Mga ideyang pag-uusapan

1. Pangalanan ang pinakamahalagang outcome metric ng aming organisasyon. Magkakasundo ba ang lahat?
2. Ano ang pinakamalaki naming kasalukuyang pamumuhunan sa output na hindi pa maiugnay sa anumang kinalabasan?
3. Saan pinarurusahan ng aming istruktura ng pananagutan ang team sa kinalabasang hindi nila kontrolado?
4. Ano ang magiging hitsura ng dashboard kung buburahin ang bawat purong output tile?
5. Gaano katagal ngayon bago namin malaman kung nakatulong nga ang naipadalang feature?

## Mahahalagang punto

- Uriin ang bawat sukatan bilang **input, output, o outcome**, at sadyang bigyang bigat ang hanay sa
  kinalabasan.
- Bumuo ng **metric tree** sa ilalim ng iisang **north-star metric** para ang gumagalaw na pangunahing
  numero ay tumuro sa sanhi.
- Papanagutin ang team sa **kontrolado** nila (input, output); subaybayan ang kinalabasan bilang
  pinagsasaluhang senyales na sama-samang iniimpluwensiyahan ng buong organisasyon.
- Iparis ang bawat nahuhuling **outcome metric** sa mas mabilis na **leading indicator** para
  makapagmaniobra bago patunayan ng mabagal na numerong mali kayo.
- Ang dashboard na output lang ay sumusukat ng aktibidad at tinatawag itong pagganap; ituring itong
  babala, hindi ginhawa.

## Mga sanggunian at karagdagang babasahin

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (pagsukat ng paghahatid batay sa kinalabasan).
- *Lean Analytics*, by Alistair Croll and Benjamin Yoskovitz (ang One Metric
  That Matters at ang pagkakaiba ng input, output, at outcome sa konteksto ng startup).
- *Measure What Matters*, by John Doerr (pagtatakda ng layuning nakatuon sa kinalabasan at ang diin
  ng OKR framework sa resulta kaysa aktibidad).
- *The Lean Startup*, by Eric Ries (maikikilos laban sa vanity metric at pagpapatunay ng kinalabasan).
- *Key Performance Indicators*, by David Parmenter (pagbuo ng istrukturang KPI o metric tree sa
  ilalim ng north-star na sukat).
