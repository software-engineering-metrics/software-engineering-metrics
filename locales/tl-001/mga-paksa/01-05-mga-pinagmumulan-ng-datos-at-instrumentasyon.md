# 1.5 Mga pinagmumulan ng datos at instrumentasyon

## Pangkalahatang-ideya at motibasyon

Kasingmapagkakatiwalaan lang ng sukatan ang datos sa ilalim nito, at karamihan ng programa ng
pagsukat ay gumugugol ng higit na pagsisikap sa pagdisenyo ng dashboard kaysa sa pagpapatunay ng
pipeline na nagpapakain dito. Baligtad ito. Ang magandang tsart na nakapatong sa di-pare-pareho,
sariling iniulat, o tahimik na sirang instrumentasyon ay mas masama kaysa walang tsart, dahil mukha
itong awtoritatibo habang mali. Tungkol ang paksang ito sa di-kaakit-akit na pundasyong ipinapalagay
ng natitirang aklat: saan talaga galing ang datos sa engineering, kailan pagkakatiwalaan ang
awtomatikong instrumentasyon kaysa sa sariling ulat, at ang mga pagkabigo sa kalidad ng datos na
tahimik na nagpapawalang-bisa sa sukatan bago may makapansin.

Galing sa iilang uri ng pinagmumulan ang datos sa software engineering, bawat isa may magkaibang
katangian ng pagiging maaasahan. Lumilikha ang version control at mga pipeline ng
[CI/CD](https://en.wikipedia.org/wiki/CI/CD) ng obhetibo, may timestamp, at mahirap pekehing talaan ng
talagang nangyari. Lumilikha ang mga issue tracker at tool sa pamamahala ng proyekto ng talaang
nakadepende sa tama at maagap na pag-update ng tao sa estado, na madalas di-pare-pareho. Lumilikha ang
survey ng sariling iniulat na datos na napakahalaga sa mga bagay na walang sistemang makaoobserba, gaya
ng kasiyahan, pero apektado ng pagkiling sa alaala at sa gustong magmukhang mabuti. Lumilikha ang mga
observability platform ng telemetry sa antas ng sistema na obhetibo pero sumasaklaw lang sa
na-instrument. Sa pagkaalam kung saang kategorya galing ang datos ng sukatan, malalaman kung gaano ito
pagkakatiwalaan at anong pagkabigo ang babantayan.

Sa lawak ng malaking organisasyon at pamahalaan, nagkakapatong ang problema sa kalidad ng datos dahil
lumalayo ang pinagmulan sa huling gamit sa dashboard sa pagdaan sa maraming sistema, integrasyon, at
pagbabago. Ang field na isang bagay ang ibig sabihin sa pinagmulang sistema ay maaaring iba na nang
bahagya pagdating sa antas ng pag-uulat, at walang nakapapansin sa ibaba dahil mukhang kapani-paniwala
pa rin ang numero. Hindi kasing-kapana-panabik ng tamang framework ang tamang instrumentasyon, pero ito
ang pundasyong kinatatayuan ng lahat ng iba pa sa aklat.

## Mga pangunahing prinsipyo

- **Piliin ang instrumentasyon kaysa sariling ulat saanman direktang maoobserba ng sistema ang
  pangyayari.** Mas mapagkakatiwalaan ang timestamp ng deploy mula sa pipeline kaysa sa bilang ng deploy
  na iniulat ng team.
- **Gamitin lang ang sariling ulat sa hindi direktang maoobserba.** Walang pamalit sa talaan ng sistema
  ang kasiyahan, nararamdamang hadlang, at kagalingan; magtanong nang diretso at idisenyo nang mahusay
  ang survey (paksa 3.7). Ilaan ang sariling ulat sa kategoryang iyon lang.
- **May pinagmulang sistema, paraan ng pagkolekta, at kilalang paraan ng pagpalya ang datos ng bawat
  sukatan.** Idokumento ang tatlo, hindi lang ang kahulugan.
- **Tahimik na bumababa ang kalidad ng datos.** Ang pipeline na tama isang taon na ang nakaraan ay
  maaaring tahimik nang sira ngayon, at patuloy na magpapakita ang dashboard ng maling numero nang
  walang reklamo.
- **Mag-instrument sa punto ng katotohanan, hindi sa ibaba ng isang pagsasalin.** Bawat hakbang sa
  pagitan ng pangyayari at dashboard ay pagkakataong lumihis ang kahulugan.

## Mga rekomendasyon

### Imapa ang bawat sukatan sa tunay nitong pinagmulang sistema bago pagkatiwalaan

Sa bawat sukatan sa dashboard, pangalanan ang tiyak na sistemang lumilikha ng pinagbabatayang
pangyayari: ang pipeline ng CI/CD para sa deploy, ang host ng version control para sa commit at merge,
ang incident tracker para sa talaan ng outage, ang platform ng survey para sa sariling iniulat na
kasiyahan. Kung hindi ninyo mapangalanan ang eksaktong sistema, hindi ninyo talaga alam kung saan galing
ang numero, at hindi ninyo masusuri ang pagiging maaasahan. Paunang kailangan ang pagmamapang ito sa
charter ng pamamahala sa paksa 1.4, hindi hiwalay na gawain.

### Mag-instrument sa pangyayari, hindi sa ulat

Ang pinakamaaasahang datos ay awtomatikong kumukuha ng pangyayari sa mismong sandali: itinatala ng
pipeline ang deploy sa sandaling matapos, itinatala ng version control ang merge sa sandaling lumapag.
Ang datos na nakadepende sa pag-alala ng tao na i-update ang status pagkatapos, markahang "tapos" ang
ticket, manu-manong itala ang deploy sa spreadsheet, ay humihina ang katumpakan habang lumalayo sa
aktuwal na pangyayari at habang lalong abala ang responsable. Saanman may awtomatikong pangyayari,
piliin ito kaysa sa kinatawang iniulat ng tao para sa parehong katotohanan.

### Ilaan ang mga survey sa tao lang ang makapagsasabi

May mga bagay na talagang hindi maoobserba sa telemetry: kung nararamdaman ba ng inhinyero na may
saysay ang gawa niya, kung nakakainis ba ang proseso, kung tumataas ba ang panganib ng burnout.
Kailangang itanong ang mga ito nang diretso, at tamang tool ang mahusay na survey (saklaw ng paksa 3.7
ang mekanika). Ang pagkakamali ay paggamit ng sariling ulat sa mga bagay na direktang maoobserba ng
sistema, gaya ng pagpapatantiya sa mga inhinyero ng sariling deployment frequency sa halip na kunin ito
sa pipeline, na nagpapasok ng di-kailangang ingay at pagkiling sa datos na sana'y obhetibo.

### Isama sa mismong pipeline ang mga pagsusuri sa kalidad ng datos

Tratuhin ang mga pipeline ng sukatan nang kasinghigpit ng production code: magdagdag ng awtomatikong
pagsusuring nagbababala kapag tumigil magpadala ang pinagmulan, kapag di-inaasahang nagbago ang
distribusyon ng field, o kapag biglang naging sero ang bilang. Ang dashboard na tahimik na nagpapakita
ng luma o sirang datos na parang kasalukuyan ay mas masama kaysa sa dashboard na hayag na nagsasabing
"walang datos", dahil ang una ay di-nakikitang umaagnas ng tiwala habang ang ikalawa ay nagsasabi man
lang ng totoo tungkol sa sariling limitasyon.

### Idokumento ang paraan ng pagkolekta kasabay ng kahulugan

Hindi buo ang kahulugan ng sukatan ("lead time for changes") kung wala ang paraan ng pagkolekta (sinukat
mula sa timestamp ng unang commit sa version control hanggang sa timestamp ng deploy sa production sa
pipeline, hindi kasama ang mga hotfix branch). Ang dalawang team na pareho ang kahulugan pero magkaiba
ang paraan ay lilikha pa rin ng mga numerong hindi maihahambing. Itala ang dalawa sa metrics charter ng
paksa 1.4, at ituring ang pagbabago sa alinman na pagbabagong nangangailangan ng parehong
nakadokumentong pagsusuri.

## Mga kapalit: kalamangan at kahinaan

| Uri ng pinagmulan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Awtomatikong instrumentasyon ng pipeline (CI/CD, version control) | Obhetibo, may timestamp, mahirap pekehin, kaunting tuluy-tuloy na pagsisikap | Kailangan ng paunang pamumuhunan sa engineering para mabuo at mapanatili |
| Datos ng issue tracker at pamamahala ng proyekto | Malawakang makukuha, pamilyar sa mga team | Nakadepende sa sipag ng tao; madalas di-pare-pareho sa mga team |
| Survey at sariling ulat | Tanging pinagmulan ng pansariling karanasan (kasiyahan, kagalingan) | Pagkiling sa alaala, sa gustong magmukhang mabuti, pagod sa pagsagot |
| Mga platform ng observability at telemetry | Mayaman, real-time, senyales sa antas ng sistema | Sakop lang ang hayag na na-instrument; maaaring mahal sa malaking lawak |

Ang pangunahing tensiyon ay **pagkaobhetibo laban sa saklaw**. Pinakamapagkakatiwalaan ang awtomatikong
instrumentasyon pero hindi makaoobserba ng pansariling karanasan, habang naaabot ng survey ang mismong
hindi maabot ng awtomasyon pero may tunay na panganib ng pagkiling. Lutasin ito sa paggamit ng
awtomatikong instrumentasyon saanman direktang maoobserba ang pangyayari, at paglalaan ng sariling ulat
sa talagang kailangang itanong sa tao lang, hindi kailanman tamad na pamalit sa datos na kayang ibigay
ng sistema.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Sa lima naming pinakamahalagang sukatan, mapapangalanan ba namin ang eksaktong pinagmulang sistema
   at paraan ng pagkolekta ng bawat isa, o nagpapalagay kami ng kahulugan nang hindi alam kung saan
   galing ang datos?** Nakagugulat na karaniwang puwang ito: ginagamit ang sukatan mula sa framework o
   default na dashboard ng vendor, at walang sinuman sa kasalukuyang team ang nakaaalam kung aling
   sistema ang lumilikha ng datos o kung paano. Tuntunin ang bawat isa sa pinagmulan bilang gawain ng
   grupo.

2. **Alin sa aming mga sukatan ang umaasa sa sariling ulat para sa bagay na direktang maoobserba ng
   sistema, at ano ang kakailanganin para palitan ng tunay na instrumentasyon?** Karaniwang halimbawa ng
   maling pinagmulan ang sariling iniulat na bilang ng deploy, oras ng trabaho, at tinantiyang cycle time
   para sa bagay na mas maaasahang makukuha ng awtomasyon. Tukuyin at unahin ang pinakamataas ang
   nakataya.

3. **Paano namin malalaman kung tahimik na nasira ang isa sa aming data pipeline?** Karamihan ng
   organisasyon ay natutuklasan lang ang sirang pipeline kapag may nakapansing di-kapani-paniwala ang
   numero, na maaaring umabot ng ilang buwan. Talakayin kung may awtomatikong health check ang alinman sa
   inyong mga pipeline ngayon, at kung wala, alin ang unang nangangailangan.

4. **Saan binago ng pagsasalin sa pagitan ng mga sistema ang ibig sabihin ng sukatan nang walang sinumang
   sadyang nagpasya?** Ang field na isang bagay ang ibig sabihin sa pinagmulan ay maaaring iba na nang
   bahagya matapos ang integrasyon o migrasyon, at ang numero ay maaaring mukhang kapani-paniwala habang
   mali. Lakarin ang buong daanan ng datos ng pinakamabigat na sukatan at hanapin ang mga punto ng
   pagsasalin.

5. **Idinodokumento ba namin ang paraan ng pagkolekta, hindi lang ang kahulugan, sa metrics charter?**
   Maaaring magkapareho ang pangalan at kahulugan ng sukatan ng dalawang team habang magkaiba ang
   paraan, kaya hindi talaga maihahambing ang numero. I-audit ang isang sample ng charter laban sa puwang
   na ito.

6. **Paano namin pinaghihiwalay ang tunay na takbo at ang artipakto ng kalidad ng datos kapag
   di-inaasahang gumalaw ang numero?** Ang biglang paglipat ay madalas unang senyales ng tunay na
   pagbabago o sirang pipeline, at kailangan ng sapat na pagkakilala sa pinagmulan para mabilis na
   masiyasat. Talakayin ang aktuwal na proseso ng team sa huling di-maipaliwanag na paglipat.

## Pananaw ayon sa sektor

**Startup.** Sa maliit na stack, karamihan ng sukatan ay maaaring direktang manggaling sa provider ng
CI/CD, host ng version control, at magaang tool sa survey, nang walang sariling pipeline. Ang panganib ay
paglaktaw kahit sa batayang health check dahil mabilis ang kilos ng team; murang seguro ang
limang-minutong awtomatikong pagsusuri na nagpapadala pa ng pangyayari ang pinagmulan laban sa tahimik
na paglipad nang bulag.

**Maliit na negosyo.** Sumandal sa built-in na ulat ng mga kasalukuyang tool sa halip na gumawa ng
sariling data pipeline na hindi ninyo kayang panatilihin. Maging hayag kung aling numero ang galing sa
awtomatikong sistema at alin ang tantiyang tina-type ng tao sa spreadsheet, dahil magkaibang-magkaiba ang
pagiging maaasahan ng dalawa, kahit nasa iisang pahina.

**Malaking organisasyon.** Nagkakapatong ang problema sa kalidad ng datos sa mga integrasyon, migrasyon,
at hangganan ng yunit. Mamuhunan sa sentralisado at mahusay na minamanmanang pipeline para sa
pinakamabibigat na sukatan, gawing pamantayan ang awtomatikong pagsusuri sa kalidad, at i-audit ang
paraan ng pagkolekta, hindi lang kahulugan, tuwing naghahambing sa mga yunit.

**Pamahalaan.** Maaaring may bigat na legal at pang-audit ang pinagmulan ng datos: maaaring kailangang
makaligtas sa panlabas na audit ang nailathalang numero hindi lang ang halaga kundi ang buong tanikala ng
pagkolekta. Idokumento nang hayag ang data lineage, panatilihin ang talaan ng dating paraan ng pagkolekta
kahit nagbago ang metodolohiya, at maging handang ipakita nang eksakto kung paano nagawa ang numero,
hindi lang kung ano ang nakasulat ngayon.

## Mga halimbawa

**Malaking organisasyon.** Dalawang taon nang sinusubaybayan ng pamunuan ng engineering ng isang
kompanyang pampinansiya ang "lead time for changes" bago nila natuklasang tahimik na inilipat ng migrasyon
ng data pipeline labingwalong buwan bago nito ang pinagmulan ng timestamp mula unang commit tungo sa
paglikha ng pull request, na nagpaikli sa lumilitaw na lead time nang ilang oras sa karaniwan sa bawat
team nang walang nakapansin o nag-apruba. Nagtatag ang lunas ng pagsusuri sa kalidad ng datos na
naghahambing sa distribusyon ng bawat sukatan linggo-linggo at nagtatakda ng kakatwang paglipat sa
estadistika para suriin ng tao, na nakahuli ng dalawa pang tahimik na problema sa pipeline sa sumunod na
taon.

**Pamahalaan.** Umasa ang pampublikong dashboard ng pagiging maaasahan ng serbisyo ng isang ahensiya ng
transportasyon sa halo ng awtomatikong telemetry ng sensor at manu-manong ulat ng insidente mula sa mga
panrehiyong tanggapan. Natuklasan ng audit na sistematikong kulang ang pag-uulat ng maliliit na insidente
ng mga rehiyong kapos sa tauhan, hindi dahil sa pandaraya kundi dahil nakikipag-agawan ang manu-manong
pag-encode sa mas apurahang gawain, kaya mas maganda ang nailathalang numero ng pagiging maaasahan kaysa
sa totoo sa mismong mga rehiyong pinakahindi kayang magpabaya sa kulang na pagpapanatili. Pinalitan ng
lunas ng ahensiya ang manu-manong pag-encode ng awtomatikong pagtatala mula sa sensor saanman posible at
nagdagdag ng nakadokumentong tantiya ng saklaw ng manu-manong pag-uulat kasabay ng nailathalang numero.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng matibay na instrumentasyon ay kumpiyansa: ang pamunuang nagtitiwala sa datos ay makakikilos
nang buo ang loob, habang ang team na napaso na ng tahimik na sirang pipeline ay nagsisimulang pagdudahan
ang bawat numero, na nagpapabagal sa bawat desisyong nakasalalay sa sukatan. Mahal at mahirap ayusin ang
pagkawala ng kumpiyansang iyon, at madalas mas matagal itayong muli kaysa sa gastos ng orihinal na
pamumuhunan sa instrumentasyon.

Kasama sa kabuuang gastos ng mahusay na instrumentasyon ang paunang gawaing engineering para sa
maaasahang pipeline at ang tuluy-tuloy na gastos ng pagmamanman sa kalidad ng datos, na kapwa madaling
kulangin ang pamumuhunan dahil walang sariling nakikitang tile sa dashboard ang alinman. Huwad na
pagtitipid iyon: ang gastos ng pagtuklas sa tahimik na sirang pipeline matapos ang ilang buwang desisyon
sa masamang datos ay higit na mas mataas kaysa sa paggawa ng health check na nakahuli sana sa unang araw.

## Mga anti-pattern at patibong

- **Pagtitiwala sa numero nang hindi alam ang pinagmulang sistema:** sukatang kinuha sa framework o
  default ng vendor na walang nagtuntunton kung saan galing ang datos.
- **Sariling pag-uulat sa bagay na direktang maoobserba ng sistema:** nagpapasok ng di-kailangang ingay
  at pagkiling.
- **Walang awtomatikong pagsusuri sa kalidad sa pipeline ng sukatan:** maaaring magpakita ang tahimik na
  sirang pipeline ng maling numero nang ilang buwan nang di-natutuklasan.
- **Kahulugan lang ang idinodokumento, hindi ang paraan ng pagkolekta:** maaaring magkaiba pa rin ang
  kalkulasyon ng dalawang team na pareho ang pangalan ng sukatan.
- **Dashboard na nagpapakita ng "0" o lumang datos na parang kasalukuyan, nang walang senyales ng
  pagkabigo ng pinagmulan:** mas masama kaysa sa hayag na "walang datos".
- **Kapos na rehiyon o team na sistematikong kulang ang ulat dahil sa pasanin ng manu-manong
  pag-encode:** puwang sa kalidad na tumutugma sa mismong mga lugar na pinakanangangailangan ng pansin.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Walang maaasahang makapagtunton ng sukatan sa pinagmulang sistema; walang
  health check ang mga pipeline at hindi napapansin ang pagpalya.
- **Antas 2, Pagpapaunlad:** May dokumentadong pinagmulan ang ilang sukatan, pero di-pare-pareho ang
  paraan ng pagkolekta at pansamantala lang ang pagsusuri sa kalidad.
- **Antas 3, Pag-iistandardisa:** Idinodokumento ng bawat pinamamahalaang sukatan ang pinagmulang sistema
  at paraan ng pagkolekta; pinipili ang awtomatikong pipeline kaysa sariling ulat saanman direktang
  maoobserba.
- **Antas 4, Pamamahala:** Minamanmanan ng awtomatikong pagsusuri ang bawat mabigat na pipeline,
  itinatakda ang anomalya para suriin, at dokumentado at naa-audit ang data lineage.
- **Antas 5, Pag-oorkestra:** Itinuturing ng organisasyon ang kalidad ng datos na pangunahing disiplina
  ng engineering na may sariling pagmamanman at pagtugon sa insidente, at maipakikita ang buong
  pinagmulan ng anumang nailathalang sukatan kapag hiningi.

## Mga ideyang pag-uusapan

1. Matutuntunton ba namin ang tatlo naming pangunahing sukatan sa eksaktong pinagmulan ngayon mismo, sa pulong na ito?
2. Alin sa mga sukatan namin ang umaasa sa sariling ulat para sa bagay na direktang masusukat ng sistema?
3. May awtomatikong health check ba ang alinman sa mga pipeline ng sukatan namin ngayon?
4. Kailan kami huling nakatuklas ng tahimik na sirang data pipeline, at gaano na ito katagal mali?
5. Saan lumilikha ang manu-manong pag-encode ng puwang sa pagitan ng iniulat at ng totoo?

## Mahahalagang punto

- Piliin ang **awtomatikong instrumentasyon** kaysa sariling ulat saanman direktang maoobserba ng
  sistema; ilaan ang sariling ulat sa talagang pansariling karanasan.
- Kailangan ng bawat sukatan ng dokumentadong **pinagmulang sistema at paraan ng pagkolekta**, hindi
  lang kahulugan.
- **Tahimik na bumababa** ang kalidad ng datos; isama ang awtomatikong pagsusuri sa mismong pipeline sa
  halip na matuklasan ang pagkasira nang di-sinasadya.
- Mag-instrument **sa pangyayari**, hindi sa ibaba ng pagsasalin, para mabawasan ang paglihis ng
  nangyari sa ipinakikita ng dashboard.
- Higit na mas mahal ang tahimik na sirang pipeline, mga buwang desisyon sa masamang datos, kaysa sa
  health check na nakahuli sana.

## Mga sanggunian at karagdagang babasahin

- *Observability Engineering*, by Charity Majors, Liz Fong-Jones, and George
  Miranda (mga prinsipyo sa disenyo ng instrumentasyon at telemetry).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (ang paraan ng instrumentasyon sa likod ng mga sukatang DORA).
- *Data Quality: The Accuracy Dimension*, by Jack E. Olson (mga konsepto sa kalidad ng datos na
  magagamit sa mga pipeline ng sukatan).
- *How to Measure Anything*, by Douglas W. Hubbard (mga paraan ng pagsukat sa mga dami na mukhang
  mahirap direktang obserbahan).
