# 2.10 Ang framework ng mga sukatang DORA

## Pangkalahatang-ideya at motibasyon

Ang **[mga sukatang DORA](https://dora.dev/guides/dora-metrics/)** ay mula sa programang
[DevOps](https://en.wikipedia.org/wiki/DevOps) Research and Assessment, pangmaraming-taong pananaliksik na
kalaunan ay inilathala bilang aklat na *Accelerate* nina Nicole Forsgren, Jez Humble, at Gene Kim, na
nag-survey sa sampu-sampung libong propesyonal sa engineering para malaman kung aling gawi sa paghahatid ang
kaugnay ng pagganap ng organisasyon. Apat na sukatan ang naging resulta, ipinares nang dalawahan: ang
deployment frequency at lead time for changes ay sumusukat ng bilis; ang change failure rate at failed
deployment recovery time, madalas paikliin na mean time to recovery (MTTR), ay sumusukat ng katatagan. Ang
natuklasang nagpahalaga sa framework ay sabay na mabilis at matatag ang mga piling mahuhusay, na binaligtad ang
palagay na nagpapalitan ang bilis at kaligtasan, at iyon pa rin ang pinakamalinaw na halimbawa sa aklat ng
prinsipyo ng pagpapares ng guardrail ng paksa 1.2: sukatan ng bilis na may insentibo, ipinares sa guardrail ng
katatagan, ang talagang ginagawa ng pinakamahuhusay.

Sadyang inilagay ng aklat ang DORA sa huli ng bahaging ito, hindi bilang pang-ayos na framework ng bahagi.
Hindi iyon pagtanggi sa pananaliksik, na nananatiling tunay na mahigpit at sulit gamitin. Sumasalamin ito sa
tiyak at tunay na limitasyon: sinusukat ng DORA kung gaano kabilis at kaligtas gumagalaw ang pipeline, pero
tahimik ito sa kung ano ang gumagalaw. Maaaring magpakita ang team ng mahuhusay na numerong DORA habang ang
tunay na output ay tahimik nang lumihis tungo sa pag-uulit ng depekto o ginutom na ang gawaing teknikal na utang
at seguridad, padrong sadyang idinisenyong ilantad ng Flow Framework ng mga paksa 2.1 hanggang 2.4 at hindi
nakikita ng DORA. Gamitin ang DORA ayon sa paghaharap ng paksang ito: mahusay ang pagpapatunay at mas makitid na
sukat ng sanggunian sa mekanika ng pipeline, hindi ang buong larawan ng kalusugan ng paghahatid.

Sa malalaking team, ang natitirang tunay na halaga ng DORA ay ang pagiging maihahambing. Ang sukatang
pare-parehong kinalkula mula sa datos ng pipeline at insidente ay nagpapahintulot sa organisasyon na ihambing
ang kakayahan sa paghahatid ng maraming team sa iba't ibang larangan nang walang problemang
mansanas-laban-sa-dalandan ng karamihan ng paghahambing. Ginagamit pa rin ito ng malalaking organisasyon para
i-priyoridad ang pamumuhunan sa platform; ginagamit pa rin ng mga pamahalaan para ipakita, gamit ang
ebidensiya, na masusukat na pinabuti ng programa ng modernisasyon ang mekanika ng paghahatid. Ituring iyon na
wasto at may hangganang trabaho ng DORA, at gamitin ang mga paksa ng Flow Framework sa mas maaga sa bahaging
ito para sa mas malawak na tanong kung ang tamang mga bagay ba ang inihahatid.

## Mga pangunahing prinsipyo

- **Pipeline ang sinusukat ng DORA, hindi ang halagang dumadaloy rito.** Direktang pinangalanan ng paksa 2.1 ang
  puwang na ito; gamitin ang flow distribution (paksa 2.3) para makita ang hindi kaya ng DORA.
- **Sabay sinusukat ang bilis at katatagan, hindi kailanman hiwalay.** Hindi talaga gumagamit ng framework ang
  dashboard na may DORA pero kulang ang isang kalahati.
- **Higit na mahalaga ang pagkakapare-pareho ng kahulugan kaysa sa payak na numero.** Tunay na senyales ang
  pag-angat ng team mula "medium" tungo "high" sa pare-parehong sukatan; hindi ang paghahambing ng dalawang team
  na magkaiba ang kalkulasyon.
- **Sistema ang sinusukat ng DORA, hindi indibidwal.** Ang paglalapat sa indibidwal na inhinyero ay sumisira sa
  batayang estadistikal ng framework at nag-aanyaya ng mismong paggi-game na babala ng paksa 1.2.
- **Kinatawan ang apat na sukatan, hindi layunin.** Kaugnay sila ng pagganap ng organisasyon; sinisira ang layunin
  ng framework ng paghabol sa mismong numero, hiwalay sa tunay na pagbuti ng paghahatid.

## Mga rekomendasyon

### I-instrument ang deployment frequency mula sa pipeline, release sa production lang ang binibilang

Sinusukat ng **deployment frequency** kung gaano kadalas matagumpay na nagre-release ang team sa production.
Bilangin lang ang matagumpay na deployment sa production, awtomatikong na-instrument mula sa datos ng pipeline
ng CI/CD, hindi kailanman sariling iniulat. Bantayan lalo ang paggi-game sa pamamalit, paghati ng isang
makabuluhang pagbabago sa ilang walang-kuwentang deploy para lang palobohin ang bilang, sa pagsubaybay sa laki
ng deploy kasabay ng dalas: ang lumiliit na karaniwang laki sa tabi ng tumataas na bilang ang pinakamalinaw na
tanda na nangyayari ito.

### I-instrument ang lead time for changes mula unang commit hanggang production

Sinusukat ng **lead time for changes** ang oras mula sa unang commit ng pagbabago sa code hanggang sa
matagumpay na deployment sa production. Iulat ang median at mataas na percentile, hindi lang mean, ayon sa
gabay ng paksa 1.6 sa nakakiling na datos sa oras, at bantayan ang paglihis ng kahulugan sa alinmang dulo, na
nagpapaganda ng numero nang walang tunay na pagbuti.

### Tukuyin nang nakasulat ang change failure rate bago maghambing sa mga team

Sinusukat ng **change failure rate** ang porsiyento ng deployment na nagdudulot ng pagpalyang nangangailangan ng
pag-ayos, rollback, hotfix, o insidente. Ito ang pinakamahirap tukuyin nang pare-pareho sa apat, dahil hindi
likas na obhetibo ang "pagpalya". Magkasundo sa nakasulat na kahulugan bago maghambing; kung wala, maaaring
lubhang manlinlang ang mukhang patas na paghahambing. Bantayan ang kahina-hinalang mabilis na pagbuti na walang
pinagbabatayang pagbabago sa proseso, ang pinakamalinaw na tanda ng paggi-game sa kahulugan at hindi tunay na
pag-usad.

### Sukatin ang oras ng pagbangon mula sa pagtuklas, hindi mula sa deploy

Sinusukat ng **failed deployment recovery time** kung gaano katagal bago maibalik ang serbisyo matapos magdulot
ng pagpalya ang deployment. Simulan ang orasan sa pagtuklas, hindi sa mismong deploy, para sumalamin ang numero
sa tunay na pagkaantala ng pagbangon at hindi sa puwang sa monitoring. Mamuhunan lalo sa awtomatikong kakayahan
sa rollback, ang pinakakaraniwang pingga para tunay na mapabuti ang sukatang ito sa halip na maagang ideklarang
nalutas ang insidente.

### Gamitin ang mga flow metric, hindi DORA, para i-diagnose kung bakit gumalaw ang numero

Kapag lumipat ang sukatang DORA, bihirang maipaliwanag ng apat na numero lang kung bakit. Gamitin ang paghimay
ng cycle time (paksa 2.6), flow load (paksa 2.4), at flow distribution (paksa 2.3) bilang suson ng diagnosis sa
ilalim ng buod na numero ng DORA, at huwag kailanman gamitin ang sukatang DORA sa pagsusuri ng pagganap ng
indibidwal, ang pinakamapinsalang maling gamit na lantad ang framework.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Buong framework ng DORA, ipinares ang apat | Pinatunayan ng pananaliksik, lumalaban sa paggi-game sa pagpapares, patas na paghahambing sa mga team | Tahimik sa uri ng inihahatid na halaga; kailangan ang Flow Framework para sa larawang iyon |
| DORA bilang tanging pang-ayos na hanay ng bahaging ito | Simple, pamilyar sa karamihan ng pinuno sa engineering | Lubos na nakaliligtaan ang tanong sa halo ng halaga, dahilan ng aklat sa pagbababa rito |
| DORA at Flow Framework nang magkasama | Kapwa nakikita ang mekanika ng pipeline at halo ng halaga | Kailangang panatilihin ang dalawang bokabularyo ng sukatan |
| DORA na inilapat sa antas ng indibidwal | Parang direktang maikikilos sa ilang manager | Sinisira ang bisang estadistikal; malakas na pagkalantad sa batas ni Goodhart |

Ang pangunahing tensiyon ay **higpit ng mekanika laban sa pagkabasa ng negosyo**. Tumpak na tinukoy at
pinatunayan ng pananaliksik ang apat na sukatan ng DORA, kaya mahusay sa paghahambing ng pagganap ng pipeline sa
mga team, pero makitid sa mismong pipeline ang katumpakang iyon at walang sinasabi kung ang tamang gawa ba ang
dumadaloy. Lutasin ito sa pagpapanatili ng DORA bilang suson ng sanggunian para sa kalusugan ng pipeline, ang
wastong puwesto ng paksa 2.10 sa istruktura ng aklat, habang ginagamit ang mga paksa ng Flow Framework sa mas
maaga sa bahaging ito para sa tanong sa halo ng halaga na nakaharap sa negosyo, sa halip na pilitin ang DORA na
sagutin ang tanong na hindi kailanman idinisenyo nitong sagutin.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Na-i-instrument ba namin ang apat na sukatang DORA mula sa pipeline, o sariling iniulat na tantiya ang
   ilan?** Nawawalan ng malaking halaga ang framework na nakatayo sa obhetibo at napatunayang pagsukat kapag
   naging pinakamahusay na hula ang numero. I-audit ang aktuwal na pinagmulan ng datos ng bawat sukatan (paksa
   1.5).

2. **Pareho ba ang kahulugan ng deployment, pagbabago, at pagpalya ng lahat ng team na inihahambing namin gamit
   ang DORA?** Hindi talaga paghahambing ang sa pagitan ng magkaibang kahulugan, at maaaring lumikha ng
   di-makatarungang hatol sa kaugnay na pagganap.

3. **May gumamit na ba sa organisasyon ng sukatang DORA sa pagsusuri ng pagganap ng indibidwal, pormal man o
   impormal?** Ito ang pinakamapinsalang maling gamit ng framework at madalas tahimik na nangyayari. Magtanong
   nang diretso at maging handa sa di-komportable pero kailangang sagot.

4. **Maaari bang mahusay ang aming mga numerong DORA habang tahimik nang lumihis ang flow distribution (paksa 2.3)
   tungo sa pag-uulit o palayo sa feature?** Ito mismo ang puwang na hindi makita ng DORA nang mag-isa. Pagsamahin
   ang dalawang hanay ng numero at tingnan kung magkakatugma ang kuwento.

5. **Kapag gumalaw ang isang sukatang DORA, may diagnosis ba kami sa flow metric para ipaliwanag kung bakit?**
   Sinasabi lang ng numerong DORA na may nagbago, hindi kung ano. Tingnan kung masasagot ng mga team ang "bakit
   tumaas ang lead time ngayong buwan" gamit ang datos, o haka-haka lang.

6. **Paano magbabago ang apat naming numerong DORA kung sadyang susubukan naming i-game ang bawat isa, at
   mapapansin ba namin?** Lakarin ang deployment frequency, lead time, change failure rate, at oras ng pagbangon
   nang isa-isa, ang praktikal na paglalapat ng ubod na disiplina ng paksa 1.2 sa framework na ito.

## Pananaw ayon sa sektor

**Startup.** Karaniwang likas na dumarating sa maliit na team na madalas nang mag-deploy ang mga sukatan ng bilis
ng DORA; mas mahirap na disiplina ang tapat na pag-instrument ng change failure rate at oras ng pagbangon sa
halip na ipalagay ang katatagan dahil wala pang malaking nasira. Ang maagang pagpapares ng DORA sa kahit
impormal na hati ng flow item (paksa 2.2) ay umiiwas sa huwad na pakiramdam ng kalusugan ng paghahatid na
nakabatay sa bilis ng pipeline lang.

**Maliit na negosyo.** Karamihan ng modernong platform ng CI/CD at version control ay nag-e-export ng datos ng
deployment frequency at lead time na kaunti ang setup; karaniwang mas manu-mano ang pagkakabit ng deploy sa
insidente para sa change failure rate. Magsimula sa dalawang sukatan ng bilis at idagdag ang pagsubaybay sa
katatagan kapag may impormal nang talaan ng insidente na mapagkakabitan.

**Malaking organisasyon.** Ang pinakamalaking natitirang halaga ng DORA sa lawak na ito ay patas at
pare-parehong paghahambing sa mga team para sa desisyon sa pamumuhunan sa platform. Iisahin ang kahulugan sa
buong organisasyon (paksa 1.4), awtomatikuhin nang sentral ang instrumentasyon, at iparis ang bawat ulat ng DORA
sa tanaw ng flow distribution para makita ng pamunuan ang bilis ng pipeline at halo ng halaga nang magkasama,
hindi isa nang wala ang isa.

**Pamahalaan.** Nagbibigay pa rin ang mga sukatang DORA sa programa ng modernisasyon ng naipagtatanggol at
sinuportahan ng pananaliksik na paraan para ipakita sa mga tagapagbantay ang pagbuti ng mekanika ng paghahatid.
Iulat ang apat nang magkakasama, huwag piliin ang magandang kalahati lang, at iparis sa flow distribution para
masagot din ng ulat ang mas mahirap at mas mahalagang tanong kung ano talaga ang inihahatid ng mas mabilis na
pipeline.

## Mga halimbawa

**Malaking organisasyon.** Pare-parehong in-instrument ng programa ng modernisasyon ng platform ng isang malaking
kompanya sa telekomunikasyon ang apat na sukatang DORA sa apatnapung product team at ipinakita ang tunay na
pag-angat mula mababa tungo sa mataas na pagganap sa loob ng labingwalong buwan, humigit-kumulang sampung ulit
ang pagtaas ng deployment frequency, bumaba ang lead time mula linggo tungo sa araw, pirmi ang change failure
rate. Nagtanong ang isang kasapi ng lupon, matapos ang presentasyon, na hindi masagot ng mga numerong DORA lang:
gaano sa mas mabilis na paghahatid ang bagong halaga sa customer laban sa pag-uulit. Walang sagot ang organisasyong
engineering hanggang pagtibayin ang pag-uuri ng flow item sa sumunod na quarter, na nagpakitang bumaba pala ang
bahagi ng feature sa kabuuang output kahit bumuti ang mga numero ng bilis ng DORA, natuklasang humubog muli sa
mga priyoridad ng programa sa sumunod na taon.

**Pamahalaan.** Pinagtibay ng tanggapan ng modernisasyon ng IT ng isang pamahalaang panlalawigan ang mga
sukatang DORA bilang kondisyon sa kontrata para ihambing ang kakayahan sa paghahatid ng ilang magkakaagaw na team
ng vendor, mabisang gamit ng pagiging maihahambing ng framework. Nang hingin kasabay ang change failure rate,
lumabas na kaugnay ng mataas na deployment frequency ng isang vendor ang antas ng pagpalyang halos tatlong ulit
ng mga kapantay, impormasyong direktang nagpabatid sa desisyon sa pag-renew ng kontrata. Kalaunan ay nagdagdag
ang tanggapan ng kinakailangang flow distribution sa parehong kontrata matapos matuklasang ang vendor na may
pinakamahusay na numerong DORA ang siya ring pinakakaunti ang inilalaang kapasidad sa pag-ayos ng seguridad na
tiyak na hinihingi ng kontrata.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng mahusay na paggamit ng DORA, sa loob ng wasto nitong saklaw, ay naipagtatanggol at nakabatay sa
ebidensiyang sagot sa "bumibilis at lumiligtas ba ang aming pipeline sa paghahatid", na nananatiling isa sa mas
natutugunang tanong sa engineering nang may kumpiyansa. Binibigyang-katwiran ng sagot na iyon ang pamumuhunan sa
platform at tooling gamit ang tunay na numero, at pinahihintulutan ang pamunuan na ihambing ang magkakaagaw na
pamumuhunan sa patas at pare-parehong batayan, gaya ng dati.

Ang kabuuang gastos ay ang gawaing integrasyon na nag-uugnay sa mga pangyayari ng deploy sa talaan ng insidente
para sa change failure rate at oras ng pagbangon, di-maliit sa malaki at halo-halong tooling. Maliit kung
ihahambing ang dagdag na gastos ng pagpapares ng DORA sa mga paksa ng Flow Framework sa mas maaga, dahil
kumbensiyon sa pag-uulat na nakapatong sa umiiral na gawa ang pag-uuri ng flow item, hindi kapantay na sistema ng
pagsukat, at sulit na sulit sa katamtamang dagdag na pamumuhunan ang balik, ang paghuli sa blind spot sa halo ng
halaga na ipinakikita ng halimbawa sa telekomunikasyon.

## Mga anti-pattern at patibong

- **Pagturing sa DORA na buong larawan ng kalusugan ng paghahatid:** ang daan ng paggi-game na idinisenyong
  kontrahin ng puwesto ng paksang ito. Maaaring magharap ang organisasyon ng tunay na mahuhusay na numerong DORA,
  mabilis, madalas, matatag na deployment, habang ang tunay na naihatid na halaga ay tahimik nang lumipat sa
  pag-uulit o palayo sa feature, at hindi kailanman ito ilalantad ng apat na sukatan lang dahil hindi idinisenyong
  sukatin. Ang guardrail ay iparis ang bawat ulat ng DORA sa flow distribution (paksa 2.3), para makita at hindi
  mapagkamalang tunay na kalusugan ang mabilis at matatag na pipeline na maling halo ang inihahatid.
- **Pag-uulat lang ng kalahati ng bilis ng DORA:** sinisira ang pangunahing natuklasan ng framework na sabay
  gumagalaw ang bilis at katatagan sa mga mahuhusay.
- **Paggamit ng sukatang DORA sa pagsusuri ng pagganap ng indibidwal:** sinisira ang bisang estadistikal at
  nag-aanyaya ng malakas na paggi-game.
- **Paghahambing ng mga team na di-pare-pareho ang kahulugan:** lumilikha ng paghahambing na mukhang patas pero
  hindi.
- **Sariling iniulat na numerong DORA sa halip na mula sa pipeline:** ipinapasok ang mismong pagkiling na
  idinisenyong alisin ng framework.
- **Pagturing sa DORA na diagnosis at hindi buod:** naiiwang hindi maipaliwanag ng team kung bakit gumalaw ang
  numero nang walang suson ng flow metric sa ilalim.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Kung sinusubaybayan man, sariling iniulat, di-pare-pareho ang kahulugan, at hindi
  ipinapares sa datos ng daloy ang mga sukatang DORA.
- **Antas 2, Pagpapaunlad:** May ilang team na nag-i-instrument mula sa pipeline, pero iba-iba ang kahulugan at
  walang katapat na flow distribution.
- **Antas 3, Pag-iistandardisa:** Pare-parehong na-instrument ang apat mula sa datos ng pipeline at insidente, may
  pinagsasaluhang kahulugan, at regular na ipinakikita kasabay ng flow distribution.
- **Antas 4, Pamamahala:** Sabay sinusuri ang DORA at flow metric bilang pamantayang pares sa bawat antas, at hindi
  kailanman ginagamit ang DORA sa ebalwasyon ng indibidwal.
- **Antas 5, Pag-oorkestra:** Makapagtuturo ang organisasyon ng tiyak na kasong nahuli ng flow distribution ang
  problema sa halo ng halaga na itinago ng mahuhusay na numerong DORA, at sadyang ginagamit ang dalawang framework
  para sa magkaibang tanong na sinasagot ng bawat isa.

## Mga ideyang pag-uusapan

1. Saan tayo talagang inilalagay ng apat nating sukatang DORA sa antas ng pagganap, nang tapat?
2. Maaari bang mukhang mahusay ang mga numerong DORA habang tahimik nang lumihis ang flow distribution? Nasuri na ba natin?
3. May gumamit na ba ng numerong DORA para husgahan ang indibidwal, kahit impormal?
4. Kung ilathala ng katunggali ang numero nila, maganda ba ang sa atin kung ihahambing, at sasabihin ba niyon kung sino ang naghahatid ng higit na tunay na halaga?

## Mahahalagang punto

- Ang apat na sukatan ng DORA, **deployment frequency, lead time, change failure rate, at oras ng pagbangon**, ay
  sadyang nagpapares ng bilis at katatagan at nananatiling tunay na pinatunayan ng pananaliksik.
- Inilalagay ng aklat ang DORA **sa huli ng bahaging ito** dahil pipeline ang sinusukat nito, hindi ang halagang
  dumadaloy; iparis sa flow distribution (paksa 2.3) para sa mas buong larawan.
- Ang pangunahing paggi-game ng paksa ay **pagkakamaling ituring na buong kalusugan ng paghahatid ang mahuhusay na
  numerong DORA**; ang guardrail ay laging iulat ang DORA kasabay ng flow distribution.
- **Huwag kailanman gamitin ang mga sukatang DORA sa pagsusuri ng indibidwal**; nakasalalay ang bisa ng framework sa
  pagsukat sa antas ng sistema.
- Gamitin ang **mga flow metric bilang suson ng diagnosis** sa ilalim ng buod na numero ng DORA kapag gumalaw ang
  isa.

## Mga sanggunian at karagdagang babasahin

- Forsgren, Nicole, Jez Humble, and Gene Kim. *Accelerate: The Science of
  Lean Software and DevOps*. IT Revolution Press, 2018.
- Google Cloud. DevOps Research and Assessment programme.
  [dora.dev](https://dora.dev/).
- Kim, Gene, Kevin Behr, and George Spafford. *The Phoenix Project*. IT
  Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois, and John Willis. *The DevOps
  Handbook*. IT Revolution Press, 2016.
- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age
  of Digital Disruption with the Flow Framework*. IT Revolution Press,
  2018.
