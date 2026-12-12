# 1.1 Bakit susukatin ang software engineering

## Pangkalahatang-ideya at motibasyon

Lumalaban sa pagsukat ang software engineering sa paraang hindi ginagawa ng pagmamanupaktura.
Magkakapareho ang yunit na lumalabas sa linya ng pabrika, kaya may tunay na sinasabi ang
pagbilang sa mga ito. Lumilikha naman ang gawaing software ng mga bagay na iisa lang ang uri
sa ilalim ng patuloy na nagbabagong pangangailangan, kaya halos walang sinasabi tungkol sa
halagang naihatid ang payak na pagbilang ng commit, linya, o saradong ticket. Ang puwang sa
pagitan ng hirap ng pagsukat sa gawaing software at ng tunay na pangangailangang malaman kung
maayos ang takbo nito ang tinitirhan ng buong aklat na ito. Tungkol ang paksang ito sa tapat
na pagtulay sa puwang: hindi sa pagkukunwaring kasing bilang ng produkto ang gawaing software,
kundi sa pagiging tiyak kung ano ang kaya at hindi kaya ng pagsukat para sa isang
organisasyong engineering.

Umiiral ang pagsukat para sagutin ang mga tanong na hindi masasagot ng organisasyon nang may
kumpiyansa kung wala ito: bumibilis ba o bumabagal ang ating paghahatid, gumaganda ba o
sumasama ang kalidad, nauupos ba ang mga inhinyero, nagbubunga ba ang pamumuhunang ito. Kung
walang sukatan, ang sumasagot ay kung sino ang pinakamalakas ang loob magsalita sa silid,
karaniwan ang pinakasenyor o pinakamapanghikayat, at madalas mali ang sagot. Ang mga team ng
[software engineering](https://en.wikipedia.org/wiki/Software_engineering) na lumalaktaw sa
pagsukat ay hindi nakaiiwas sa paghusga sa sariling pagganap. Ginagawa lang nila iyon batay
sa pakiramdam, kuwento, at pinakahuling pangyayari sa halip na ebidensiya.

Sa malalaking team, hindi na ito maganda-lang-kung-meron kundi bahagi na ng istruktura. Ang
team na anim ay makapagbabahagi ng iisang larawan ng takbo ng mga bagay sa araw-araw na
usapan. Hindi iyon magagawa ng departamentong anim na raan na nakakalat sa mga time zone at
yunit ng negosyo. Sa ganoong lawak, ang pinagsasaluhan at pinagkakatiwalaang hanay ng mga
numero ang tanging praktikal na pamalit sa impormal na kamalayang libre sa maliit na team.
Kailangan ng pamunuan ng malaking organisasyon ang mga sukatan para hatiin ang pamumuhunan sa
dose-dosenang team na nag-aagawan sa iisang badyet. Kailangan naman ng mga organisasyong
engineering ng pamahalaan ang mga sukatan para ipakita sa lehislatura at publiko na ang pondong
inilaan ay nagbunga ng tunay na kakayahan, hindi lang aktibidad. Sa dalawang kalagayan, hindi
ebidensiya ang "nagsikap kami"; ang numerong maipagtatanggol ang ebidensiya.

## Mga pangunahing prinsipyo

- **Sumukat para matuto, hindi para humusga.** Ang pangunahing layunin ng sukatan sa
  engineering ay magbigay-kaalaman sa desisyon, hindi magmarka sa tao o team.
- **Palamuti lang ang numerong walang kakabit na desisyon.** Kung walang pagbasa ng sukatan na
  magbabago sa susunod ninyong gagawin, hindi ito nararapat sa dashboard.
- **Paraan ang pagsukat, hindi layunin.** Ang layunin ay mas mahusay na software, mas
  maaasahang naihahatid ng team na kayang magtagal. Para lang doon umiiral ang mga sukatan.
- **May gastos ang bawat sukatan.** May kapalit ang instrumentasyon, oras ng pagsusuri, at ang
  panganib ng pagbaluktot ng asal na tinalakay sa paksa 1.2. Dapat mabawi ng sukatan ang
  gastos na iyon.
- **Desisyon din ang pananahimik.** Ang pagpiling huwag sukatin ang isang bagay ay pagpiling may
  bunga, hindi walang kinikilingang default.

## Mga rekomendasyon

### Magsimula sa desisyon, hindi sa dashboard

Bago mag-instrument ng kahit ano, pangalanan ang desisyong pagbabatayan ng sukatan. Hugis-desisyon
ang tanong na "gusto naming malaman kung nabawasan ng bago naming deployment pipeline ang antas
ng insidente"; hindi ang "subaybayan natin ang lahat ng kayang i-export ng tool". Ang pagbalik
mula sa desisyon ay nagpapanatiling maliit ng hanay ng sukatan at naipagtatanggol ang bawat tile
kapag may nagtanong kung bakit ito naroon. Kung hindi ninyo mapangalanan ang desisyong
pagbabatayan ng isang sukatan, huwag muna itong buuin. Mas malalim na tinatalakay ng paksa 1.3
ang bersiyong kinalabasan-kaysa-output ng disiplinang ito.

### Ihiwalay ang gamit na pang-diagnose sa gamit na pang-ebalwasyon

Ibang-iba ang kilos ng sukatang ginagamit para mag-diagnose ng problema sa sistema (bakit
tumataas ang ating lead time) sa parehong sukatang ginagamit para husgahan ang tao o team (kanino
ang pinakamasamang lead time). Ang una ay nag-aanyaya ng pagsisiyasat at pagpapabuti. Ang ikalawa
ay nag-aanyaya ng pagtatago at paggi-game, dahil may kakabit nang bunga sa reputasyon o pera ang
numero. Magpasya nang malinaw at nakasulat kung alin ang gamit ng sukatan, at huwag hayaang
dumulas ang sukatang pang-diagnose tungo sa ebalwasyon nang hindi sadyang muling tinitimbang ang
panganib. Paulit-ulit lumilitaw ang pagkakaibang ito sa aklat at ginawang pormal sa seksiyon ng
mga hindi-layunin ng metrics charter na inilalarawan sa paksa 1.4.

### Ituring na hipotesis ang pagsukat, hindi katotohanan

Ang sukatan ay kinatawan ng isang bagay na talagang mahalaga sa inyo, hindi ang bagay mismo.
Kinatawan ng kakayahang maghatid ang deployment frequency, hindi ang kakayahang iyon mismo.
Ituring ang bawat sukatan na hipotesis na patuloy na sinusubok: sinusundan pa ba ng numerong ito
ang bagay na mahalaga sa atin, o nagbago na ang mundo at naiwan ang kinatawan? Balikan ang tanong
sa takdang dalas sa halip na ipalagay na mabuti pa rin ngayon ang sukatang mahusay na napili
dalawang taon na ang nakaraan, lalo na habang nagbabago ang mga kagamitan, istruktura ng team, o
(tingnan ang Bahagi 7) ang mismong uri ng gawain.

### Gawing nakikita ang kawalan ng pagsukat

Sa malalaking organisasyon, ang pinakamapanganib na puwang ay hindi masamang sukatan, kundi ang
larangang walang sinumang sumusukat dahil mahirap i-instrument: karanasan ng developer, gusot sa
pagdepende ng mga team, pagkaagnas ng kaalamang institusyonal. Pangalanan nang hayag ang mga
puwang na ito sa inyong metrics charter sa halip na hayaang di-nakikita bilang default. Mas
matatag ang organisasyong alam kung ano ang hindi nito sinusukat, at bakit, kaysa sa tahimik na
nakalimot na umiiral ang mga larangang iyon.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Mabigat na instrumentasyon, maraming sukatan | Malawak na pagtanaw, mas kaunting blind spot | Pagod sa dashboard, mas malaking puwang sa paggi-game, mas mataas na gastos sa pagpapanatili |
| Kakaunting sukatang hinihimok ng desisyon | Nakapokus, magaan, naipagtatanggol ang bawat sukatan | Panganib na hindi makita ang umuusbong na problema sa labas ng piniling hanay |
| Mga sukatang pang-diagnose lang | Nanghihikayat ng tapat na pag-uulat at pagsisiyasat | Maaari pa ring gamitin ng pamunuan nang impormal sa ebalwasyon |
| Mga sukatang nakakabit sa indibidwal na ebalwasyon | Mukhang may pananagutan, madaling ipaliwanag sa ehekutibo | Malakas na insentibo sa paggi-game; sumisira ng tiwala; karaniwang maling bagay ang sinusukat |

Ang pangunahing tensiyon ay **saklaw laban sa pokus**, at pinatatalas ito ng **diagnosis laban sa
paghusga**. Kapag kulang ang sukatan, nagkakaroon kayo ng blind spot na lumilitaw lang bilang
krisis; kapag sobra, walang makakikilos sa alinman, at ang bawat bigyan ninyo ng bigat sa
ebalwasyon ay nag-aanyaya ng pagbaluktot. Lutasin ito sa pamamagitan ng pagsisimula sa kakaunti
at hinihimok ng desisyon, pagdaragdag lang ng sukatan kapag kailangan ng tiyak at pinangalanang
desisyon, at hayagang pagtatanggol sa hangganang pang-diagnose-lang sa gawaing pamamahala ng paksa
1.4 sa halip na hayaang maagnas ito bilang default.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Sa bawat sukatan sa kasalukuyan naming dashboard, anong desisyon ang itutulak ng magandang
   pagbasa at ng masamang pagbasa?** Kung pareho ang kilos na ibubunga, o wala talaga, palamuti
   ang sukatan. Isa-isahin ang mga tile at pilitin ang tapat na sagot sa bawat isa. Karaniwang
   napapangalahati ng pagsasanay na ito ang lumobong dashboard sa isang upuan lang, dahil karamihan
   ng kalat ay naiipon mula sa mga sukatang walang nag-aalis kaysa sa mga sadyang idinagdag na may
   dahilang totoo pa hanggang ngayon.

2. **Alin sa aming mga sukatan ang ginagamit pang-diagnose, at alin ang tahimik nang naging
   pang-ebalwasyon?** Ang sukatang ginawa para maunawaan ang hadlang sa sistema ay maaaring
   dumulas tungo sa pagraranggo ng mga team o indibidwal nang walang sinumang sadyang nagpasya,
   madalas sa isang pahapyaw na komento sa pulong na nakaugalian. Kapag nangyari iyon, hindi na
   mapagkakatiwalaan ang numero, dahil may dahilan na ang mga tao para pagandahin ito sa halip na
   gawing tumpak. Isulat ang nilalayong gamit ng bawat sukatan at ihambing ang kasalukuyang gawi.

3. **Ano ang hindi namin sinusukat dahil mahirap i-instrument, at ano ang ikinagagastos namin
   dahil sa puwang na iyon?** Ang pinakamapanganib na blind spot ay ang mga hindi kailanman
   nakararating sa dashboard dahil mismo sa hirap sukatin: gusot sa pagdepende ng mga team,
   pagkaagnas ng kaalamang institusyonal, o tahimik na pag-iipon ng marurupok na workaround.
   Magdala ng listahan ng mga bagay na lihim na inaalala ng lahat pero walang sumusubaybay, at
   maging tapat kung bakit.

4. **Kung burahin namin ang sukatang ito bukas, sino ang makapapansin, at ano ang mawawala sa
   kanila?** Ang sukatang walang hahanap ay sukatang walang pinagbibigyang-kaalaman na desisyon.
   Inilalabas ng tanong na ito ang mga vanity tile na nabubuhay dahil lang sa nakagawian. Sa
   malaking organisasyong may dose-dosenang dashboard ng team, kasinghalaga ang disiplina ng
   pagtatabas gaya ng disiplina ng pagdaragdag.

5. **Magkano talaga ang gastos ng bawat sukatan sa dashboard para likhain at panatilihin, kasama
   ang oras ng engineering sa likod ng instrumentasyon?** Hindi libre ang mga sukatan. May
   paulit-ulit na gastos ang mga pipeline, dashboard, at oras ng pulong sa pagtalakay ng numero na
   madaling maliitin dahil nakakalat sa maraming maliliit na gawain sa halip na iisang nakikitang
   linya. Dalhin ang tunay ninyong pagsisikap sa instrumentasyon at pagpapanatili at timbangin ito
   laban sa halaga sa desisyon mula sa tanong 1.

6. **Saan naging pamalit sa paghatol ang pagsukat, at saan naging pamalit sa pagsukat ang
   paghatol?** Totoo ang dalawang pagkabigo. Ang team na ipinauubaya sa dashboard ang bawat
   desisyon ay nawawalan ng paghatol batay sa konteksto na nakahuhuli sa nalalampasan ng numero;
   ang team na binabalewala ang datos pabor sa pinakamalakas na boses ay inuulit ang mismong
   problemang binuksan ng paksang ito. Ang layunin ay mga sukatang nagpapabatid sa paghatol, hindi
   pumapalit dito.

## Pananaw ayon sa sektor

**Startup.** Sa iilang inhinyero, madaling iwasan ang karamihan ng babala ng paksang ito, gaya ng
pagdulas sa ebalwasyon, blind spot, at paglobo ng dashboard, dahil araw-araw nag-uusap ang lahat.
Kabaligtaran ang panganib: tuluyang paglaktaw sa pagsukat dahil parang dagdag na pasaning hindi
kaya ng team. Pumili ng dalawa o tatlong tanong na hugis-desisyon (sapat ba ang bilis ng ating
paghahatid, napananatili ba ang kalidad) at iyon lang ang i-instrument.

**Maliit na negosyo.** Kung walang nakatalagang platform o data team, sumandal sa anumang
iniuulat na ng kasalukuyan ninyong mga kagamitan sa halip na gumawa ng sariling instrumentasyon.
Karaniwang sakop na ng dashboard ng payment processor, mga sukatan ng pagtugon ng support tool,
at kasaysayan ng build ng CI provider ang pinakamahahalagang desisyon. Labanan ang tuksong bumili
ng nakatalagang platform ng engineering analytics bago ninyo mapatunayang kikilos kayo sa
sinasabi nito.

**Malaking organisasyon.** Ang pangunahing panganib ay ang mga sukatang tahimik na dumudulas mula
diagnosis tungo sa ebalwasyon habang umaakyat sa mga antas ng pamamahala, at mga dashboard na
lumalaki sa pagpapatong dahil walang may trabahong magtabas. Hindi opsiyonal sa lawak na ito ang
pamamahala (paksa 1.4). Iisahin ang mga kahulugan sa mga yunit ng negosyo, at isama sa mismong
programa ng pagsukat ang regular na pagsusuri para sa pagreretiro.

**Pamahalaan.** Madalas may bigat na ayon sa batas o badyet ang mga sukatan dito, kaya tumataas
kapwa ang halaga ng pag-ayos sa mga ito at ang kapalit ng pagkakamali. Kailangan ng numerong
iniuulat sa lehislatura o tagapagbantay na lupon ang nakadokumentong metodolohiya, matatag na
kahulugan sa bawat panahon ng pag-uulat, at katapatan tungkol sa mga limitasyon. Ituring ang
"hindi pa namin ito sinusukat" na sagot na maaaring kailangan ninyong ipagtanggol, hindi lihim na
pagkukulang na itatago.

## Mga halimbawa

**Malaking organisasyon.** Lumago ang organisasyong engineering ng isang pandaigdigang kompanya ng
seguro sa mahigit animnapung scrum team, bawat isa may sariling impormal na dashboard, walang
maihahambing sa iba. Hindi masagot ng pamunuan ang batayang tanong: alin sa sampu naming
estratehikong pamumuhunan sa platform ang talagang naghahatid ng mas mabilis na software. Ang
lunas ay hindi mas maraming sukatan kundi mas kaunti at mas mahusay: nagtakda ang organisasyon ng
pinagsasaluhang ubod ng mga sukatang DORA (paksa 2.10) na hinihimok ng desisyon at kinakalkula
nang magkakapareho saanman mula sa iisang datos ng pipeline, inireretiro ang apatnapung dashboard
ng team, at sa loob ng dalawang quarter ay naihambing na sa wakas ang mga larangan ng pamumuhunan
sa iisang batayan.

**Pamahalaan.** Hiniling ng isang komiteng tagapagbantay sa digital service team ng pambansang
ahensiya ng buwis na ipakita ang balik ng isang pangmaramihang-taong programa ng modernisasyon.
Pawang panloob at batay sa aktibidad ang mga sukatan ng team: natapos na story point, saradong
sprint. Wala sa mga iyon ang sumagot sa tunay na tanong ng komite. Sa halip, bumuo ang team ng
maliit na hanay ng sukatan ng kinalabasan, median na oras para malutas ang problema sa paghahain
ng mamamayan, antas ng paggamit sa digital na channel, at antas ng escaped defect sa bagong
sistema, at iniulat ang mga ito kada quarter na may nakadokumentong metodolohiya. Nagbago ang
mga tanong ng komite mula "patunayan ninyong nagtatrabaho kayo" tungo sa "paano namin ito
magagaya sa susunod na ahensiya", na siyang dapat ibunga ng mahusay na napiling hanay ng sukatan.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng sadyang pagsukat ay kalidad ng desisyon. Ang organisasyong makapagsasabi, nang may
ebidensiya, na "bumuti nang 30% ang aming lead time matapos ang pamumuhunan sa platform" ay
maipagtatanggol ang pamumuhunang iyon, mauulit ang gumana, at maititigil ang hindi. Hindi iyon
magagawa nang may kumpiyansa ng organisasyong umaasa sa kuwento, kaya paulit-ulit nitong
pinagtatalunan ang parehong argumento sa bawat siklo ng badyet dahil walang makaturo sa numerong
pinagkakatiwalaan ng dalawang panig.

Ang gastos ng pagsukat ay hindi ang dashboard. Ito ang tuluy-tuloy na disiplina: instrumentasyon,
pagpapanatili ng kahulugan, at ang pana-panahong pagtatabas na inirerekomenda ng paksang ito.
Totoo ang kabuuang gastos ng pagmamay-ari pero katamtaman kung ihahambing sa kapalit, na
malaking organisasyong gumagawa ng mga desisyong teknolohiyang milyon-milyon ang halaga batay sa
kung sino ang pinakamapanghikayat sa silid. Ang balik ng programa ng pagsukat ay hindi ang mga
sukatan mismo; ito ang mga desisyong humusay dahil sa mga ito.

## Mga anti-pattern at patibong

- **Pagsukat sa lahat ng nae-export ng tool:** ginagawang ingay ang dashboard at nag-aanyaya ng
  paggi-game sa malawak na puwang na walang katumbas na halaga sa desisyon.
- **Mga sukatang walang pinangalanang desisyon:** palamuting gumagastos sa pagpapanatili at walang
  sinasabing maikikilos kaninuman.
- **Tahimik na pagdulas mula diagnosis tungo sa ebalwasyon:** ang pinakamabilis na paraan para
  sirain ang tiwala sa numero.
- **Pagturing sa sukatan na katotohanan sa halip na hipotesis:** ang kinatawang tama dalawang taon
  na ang nakaraan ay maaaring mali na ngayon, at walang sumusuri.
- **Pagkalito sa kawalan ng masamang numero at pagkakaroon ng mabuti:** walang masasabi sa inyo
  ang sukatang hindi ninyo kailanman tinitingnan.
- **Pagbuo ng kakayahang sumukat bago magpasya kung ano ang pagpapasyahan:** instrumentasyong
  naghahanap ng tanong ay nag-aaksaya ng tunay na oras ng engineering.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Ang mga sukatan, kung mayroon man, ay pansamantala, pansarili ng
  gumawa, at walang makapagsabi kung anong desisyon ang pinababatiran ng alinman.
- **Antas 2, Pagpapaunlad:** May batayang hanay ng sukatan ang ilang team, karamihan kinopya sa
  framework o default ng tool, nang walang malinaw na ugnay sa desisyon.
- **Antas 3, Pag-iistandardisa:** May nakadokumentong layunin ang bawat sinusubaybayang sukatan at
  hayag na klasipikasyong pang-diagnose o pang-ebalwasyon, na pare-parehong inilalapat sa buong
  organisasyon.
- **Antas 4, Pamamahala:** Sinusuri ang mga sukatan sa takdang dalas laban sa mga desisyong
  pinababatiran nila; inireretiro ang mga hindi na nagbabalik ng halaga, at sinusukat ang buong
  hanay sa gastos at halaga.
- **Antas 5, Pag-oorkestra:** Buhay na kakayahan ang pagsukat: regular na tinutukoy ng
  organisasyon ang sariling blind spot, sinusubok kung sinusundan pa ng mga kinatawan ang
  realidad, at itinuturing ang mismong programa na pinabubuti, hindi lang pinananatili.

## Mga ideyang pag-uusapan

1. Aling sukatan sa aming dashboard ang pinakamahirap naming bigyang-katwiran kung tatanungin ngayon?
2. Anong desisyon sa nakaraang quarter ang ginawa namin gamit ang sukatan at hindi opinyon?
3. Saan sa aming organisasyon tahimik na naging pang-ebalwasyon ang sukatang pang-diagnose?
4. Ano ang kinatatakutan naming sukatin, at bakit?
5. Kung mawala bukas ang aming programa ng pagsukat, aling mga desisyon ang sasama?

## Mahahalagang punto

- Umiiral ang pagsukat para pagsilbihan ang mga **desisyon**, hindi para sa sarili; palamuti ang
  sukatang walang kakabit na desisyon.
- Ihiwalay nang nakasulat ang gamit na **pang-diagnose** sa gamit na **pang-ebalwasyon**, at
  bantayan ang tahimik na pagdulas sa pagitan ng dalawa.
- Ituring ang bawat sukatan na **hipotesis** tungkol sa kinakatawan nito, hindi tiyak na
  katotohanan, at balikan ito sa takdang dalas.
- Ang pananahimik, o pagpiling huwag sumukat, ay desisyong may bunga; gawing nakikita ang mga
  blind spot sa halip na hayaang nakatago bilang default.
- Totoo ang kabuuang gastos ng programa ng pagsukat; timbangin ito nang hayag laban sa halaga sa
  desisyon ng bawat sukatan.

## Mga sanggunian at karagdagang babasahin

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (ang pundasyong pananaliksik ng pagsukat sa engineering batay sa
  kinalabasan).
- *How to Measure Anything*, by Douglas W. Hubbard (pangkalahatang balangkas sa pagsukat ng mga
  bagay na mukhang hindi masusukat).
- *Measuring and Managing Performance in Organizations*, by Robert D. Austin
  (ang pundasyong pagsusuri sa pagkasira na maaaring ipasok ng pagsukat sa organisasyon).
- *Thinking, Fast and Slow*, by Daniel Kahneman (ang mga pagkiling ng isip na ginagawang hindi
  maaasahang pamalit sa pagsukat ang paghatol na walang tulong).
- Google's DevOps Research and Assessment (DORA) programme, [dora.dev](https://dora.dev/) (ang
  tuluy-tuloy na pananaliksik na State of DevOps na pinagbabatayan ng aklat na ito sa kabuuan).
