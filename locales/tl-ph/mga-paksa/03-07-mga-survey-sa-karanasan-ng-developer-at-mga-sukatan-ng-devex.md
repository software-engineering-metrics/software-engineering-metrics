# 3.7 Mga survey sa karanasan ng developer at mga sukatan ng DevEx

## Pangkalahatang-ideya at motibasyon

Isinasara ng paksang ito ang Bahagi 3 sa praktikal na mekanika na nagpapagawa sa datos ng sariling ulat ng bawat
naunang paksa na mapagkakatiwalaan: kung paano magdisenyo ng survey sa karanasan ng developer (DevEx) na lumilikha
ng tunay na senyales sa halip na paligsahan ng popularidad, at kung paano pagsamahin ang datos ng survey at
obhetibong instrumentasyon sa hanay ng sukatan na talagang maikikilos ng organisasyon. Umaasa ang bawat paksa sa
bahaging ito sa isang anyo ng sariling ulat, pinakadirekta ang kasiyahan at kagalingan (paksa 3.2), pero
nakikinabang din sa mahusay na survey ang pagganap, komunikasyon, at daloy, at sabay-sabay na pinahihina ng masamang
survey ang halaga ng lahat.

Ang **karanasan ng developer (DevEx)** ay ang mas malawak at mas bagong balangkas na umusbong sa parehong ubod na
ideyang pinormalisa ng SPACE: ang aktuwal at araw-araw na karanasan ng inhinyero sa pagtapos ng gawa, gusot, tool,
karga sa isip, at mga loop ng puna, ay masusukat at mapabubuting bagay, hindi lang malambot na usaping pangkultura.
Inaayos ng pananaliksik sa DevEx, lalo na ang framework na iminungkahi nina Abi Noda, Margaret-Anne Storey, Nicole
Forsgren, at Michaela Greiler, ang karanasang ito sa tatlong dimensiyon: mga loop ng puna, karga sa isip, at
kalagayan ng daloy, na malapit na tumutugma at nagpapalawak sa mga dimensiyon ng SPACE na malalim nang saklaw ng
bahaging ito.

Sa malalaking team, nasa mga detalye ng disenyo na saklaw ng paksang ito ang buong pagkakaiba ng survey na lumilikha
ng mapagkakatiwalaang senyales at ng lumilikha ng ingay o, mas masama, aktibong mapanlinlang na datos: salita ng
tanong, pagpili ng iskala ng sagot, pagsasampol at dalas, at kung paano ibinabalik sa mga tumugon ang resulta. Hindi
kayang magkamali rito ng malalaking organisasyon at pamahalaang nagpapatakbo ng ganitong survey sa libo-libong
inhinyero, dahil lumilikha ang may-depektong instrumento sa ganoong lawak ng kumpiyansang maling kongklusyon na
humuhubog sa tunay na desisyon sa resources.

## Mga pangunahing prinsipyo

- **Higit na tinutukoy ng kalidad ng disenyo ng survey kaysa sa haba o sopistikasyon ang pagiging mapagkakatiwalaan
  ng datos.** Laging tinatalo ng maikli at mahusay na survey ang mahaba at masama.
- **Senyales mismo ang antas ng pagtugon**, hindi lang sukatan sa pagkolekta; madalas nagpapahiwatig ang pagbaba ng
  nauubos na tiwala sa proseso.
- **Pagsamahin ang datos ng survey at obhetibong instrumentasyon** kung maaari, ayon sa prinsipyo ng instrumentasyon
  ng paksa 1.5; gamitin ang survey partikular sa hindi makukuha ng obhetibong datos.
- **Isara ang loop sa mga tumugon.** Tinuturuan ng survey na hindi kailanman nakikitang humahantong sa pagbabago ang
  mga tao na huwag na itong seryosohin.
- **Magkakumplemento ang DevEx at SPACE bilang balangkas ng parehong pinagbabatayang usapin**, hindi magkaribal na
  framework na pipiliin.

## Mga rekomendasyon

### Idisenyo ang mga tanong para sa linaw at iwasan ang nanunulak o dalawahang pagkakasulat

Sumulat ng mga tanong na iisang bagay lang ang tinatanong, sa payak na wika, nang walang nakapaloob na palagay sa
mismong tanong. Ang "Gaano ka kasiya sa aming tool at dokumentasyon?" ay dalawahang tanong na pinagsasama ang
posibleng lubhang magkaibang sagot sa iisang nakalilitong tugon. Hatiin sa dalawang tanong. Iwasan ang nanunulak na
pagkakasulat gaya ng "gaano napabuti ng aming kamakailang pamumuhunan sa tool ang karanasan mo?" na ipinapalagay na
naganap ang pagbuti sa halip na walang kinikilingang itanong kung nangyari nga.

### Gumamit ng pare-parehong iskala ng sagot at i-pilot ang bagong tanong bago ang malawak na paglulunsad

Iistandardisa ang pare-parehong iskala ng sagot (karaniwan at mahusay na napag-aralan ang lima o pitong puntong
iskalang [Likert](https://en.wikipedia.org/wiki/Likert_scale)) sa buong instrumento, para maihambing ang sagot sa
mga tanong at sa panahon. I-pilot ang bawat bagong tanong sa maliit na pangkat bago ilunsad sa buong organisasyon,
para mahuli ang malabong salita o di-inaasahang pagkaunawa bago nito sirain ang buong dataset.

### Ituring ang antas ng pagtugon na senyales sa diagnosis

Subaybayan ang antas ng pagtugon sa sunud-sunod na siklo, at ituring ang pagbaba na babalang sulit siyasatin nang
direkta, gaya ng senyales ng tiwala sa paksa 3.2. Madalas nagpapahiwatig ang bumababang pagtugon ng pagod sa survey,
nauubos na tiwalang humahantong sa pagkilos ang resulta, o lumalaking hinala na hindi talaga protektado ang pagiging
anonymous, at alinman dito ay karapat-dapat sa direktang pagsisiyasat sa halip na balewalain bilang abala sa
pagkolekta.

### Pagsamahin ang datos ng survey at obhetibong instrumentasyon ng DevEx

Ipareha ang sagot sa survey sa mga obhetibong senyales kung mayroon: oras ng build, oras ng pagtakbo ng test suite,
oras ng pag-setup ng lokal na kapaligiran sa pagbuo, at datos ng flow time at abala ng paksa 3.6. Higit na
maikikilos ang sagot na "masyadong mabagal ang aming build" kapag may kaparehang aktuwal na nasukat na takbo ng oras
ng build, at nahuhuli ng kombinasyon ang mga kasong nagkakaiba ang pananaw at obhetibong realidad sa alinmang
direksiyon, na sulit ding siyasatin.

### Isara ang loop: ilathala ang resulta at nakikitang kasunod na pagkilos

Matapos ang bawat siklo, maglathala ng tapat na buod ng resulta, kasama ang mga resultang baka ayaw itampok ng
pamunuan, at hayagang mangako ng kahit isang kongkretong pagkilos bilang tugon. Tinuturuan ng survey na walang
nakikitang kasunod ang mga tumugon na hindi mahalaga ang kanilang tapat na sagot, na pumipinsala kapwa sa antas at
katapatan ng pagtugon sa bawat susunod na siklo. Madalas ang disiplinang ito ng pagsasara ng loop ang pinakamalaking
nagtatakda kung mananatiling kapaki-pakinabang ang programa ng survey sa DevEx sa maraming taon o dahan-dahang
mabubulok tungo sa paglalagay lang ng tsek.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Mahaba at komprehensibong survey | Mayaman at detalyadong datos sa maraming paksa | Mas mababang pagtugon, mas malaking pagod, mas maraming puwang sa masamang tanong |
| Maikli at nakatutok na survey | Mas mataas na pagtugon, mas madaling idisenyo nang mahusay | Mas kaunting saklaw; maaaring makaligtaan ang umuusbong na isyu sa labas ng napiling tutok |
| Datos ng survey lang | Direktang nakukuha ang pansariling karanasan | Bulnerable sa pagkiling at hindi mapapatunayan laban sa obhetibong realidad |
| Survey na pinagsama sa obhetibong instrumentasyon | Nahuhuli ang pagkakaiba ng pananaw at realidad, mas maikikilos | Kailangan ng higit na pagsisikap sa pagsasama ng datos |

Ang pangunahing tensiyon ay **saklaw laban sa kalidad ng sagot**. Mas maraming nasasakop ang mas mahabang survey pero
pinabababa ang pagtugon at pinatataas ang panganib na makalusot ang masamang tanong; mas mahusay ang sagot sa maikli
at nakatutok pero may panganib na makaligtaan ang mahalagang bagay sa labas ng saklaw. Lutasin ito sa pagpapanatiling
maikli at mahusay na na-pilot ang ubod at paulit-ulit na survey, at paggamit ng paminsan-minsan at malinaw na
may-label na malalimang survey para sa tiyak na paksang kailangan ng mas detalyadong pagsusuri, sa halip na subuking
saklawin ang lahat sa bawat siklo.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Nag-pilot na ba kami ng bagong tanong sa survey sa maliit na pangkat bago ilunsad nang malawak, o diretso na sa
   buong survey?** Ang paglaktaw sa pilot ay karaniwang paraan para masira ng malabo o dalawahang tanong ang buong
   dataset bago pa mapansin ang salita.

2. **Ano ang ginawa ng aming antas ng pagtugon sa mga huling siklo, at siniyasat ba namin kung bumaba?** Ituring ang
   takbo bilang tunay na senyales na sulit talakayin, hindi lang abala sa pagkolekta na babanggitin nang pahapyaw.

3. **Pinagsasama ba namin ang datos ng survey sa anumang obhetibong instrumentasyon, o mag-isang nakatayo ang
   pansariling pananaw sa aming ulat?** Tukuyin ang kahit isang lugar kung saan magagawang mas maikikilos ang resulta
   ng pagpareha ng tanong sa obhetibong datos, oras ng build, deployment frequency.

4. **Anong kongkretong pagkilos ang ginawa bilang direkta at nakikitang bunga ng huling siklo, at ipinaalam ba namin
   ito sa mga tumugon?** Kung "wala namang nakikita" ang tapat na sagot, malamang inuubos na ng puwang na iyon ang
   tiwala sa instrumento, lumitaw man o hindi sa antas ng pagtugon.

5. **May nanunulak o dalawahan ba sa kasalukuyang tanong sa survey, at mapapansin ba namin kung mayroon?** Suriin
   bilang pangkat na ehersisyo ang aktuwal na mga tanong laban sa tiyak na pagsubok na ito.

6. **Paano naihahambing ang datos ng survey sa DevEx o SPACE sa mga obhetibong senyales kapag parang nagkakasalungat,
   at ano ang sinasabi ng di-pagkakasundo?** Madalas mas mahalaga sa diagnosis ang kasong nagkakaiba ang pananaw at
   obhetibong datos kaysa sa nagkakasundo, dahil may impormasyon ang mismong agwat.

## Pananaw ayon sa sektor

**Startup.** Karaniwang sapat sa lawak na ito ang simple at napakaikling pulse survey, minsan isa o dalawang tanong,
na impormal at madalas, at di-gaanong mahalaga ang higpit ng pormal na disenyo kapag makakausap pa nang direkta at
regular ng tagapagtatag ang halos lahat.

**Maliit na negosyo.** Ang libre o murang tool sa survey na may maikli at iniakmang hanay ng tanong, kada quarter, ay
nakakukuha ng karamihan ng halaga nang walang dalubhasa sa disenyo. Unahin ang disiplina ng pagsasara ng loop kaysa
sa sopistikasyon; nakikinabang kahit maliit na team sa nakikitang pagkilos sa inilalantad ng maikling survey.

**Malaking organisasyon.** Napakahalaga ng kalidad ng disenyo sa malaking lawak, dahil sabay-sabay na sinisira ng
may-depektong tanong o sirang garantiya ng pagiging anonymous ang datos ng libo-libong tumugon, at maaaring ilihis ng
kumpiyansang maling kongklusyon ang malalaking desisyon sa resources. Mamuhunan sa tunay na kadalubhasaan sa disenyo
ng survey, o makipagtulungan sa kinikilalang platform sa pagsukat ng DevEx, sa halip na gumawa ng instrumentong
biglaan sa loob.

**Pamahalaan.** Lalong marupok ang antas ng pagtugon at tiwala sa mga organisasyong maaaring mapagbantay na ang
kawani sa paggamit ng datos. Labis na mamuhunan sa hayag na garantiya ng pagiging anonymous at nakikitang kasunod na
pagkilos partikular para mabuo ang tiwalang nagpapaabot sa tapat na antas ng pagtugon sa kontekstong maaaring mas
mataas na ang pagdududa sa paggamit ng datos kaysa sa karaniwang pribadong sektor.

## Mga halimbawa

**Malaking organisasyon.** Kasama sa unang survey sa DevEx ng isang kompanya ng software ang tanong na humihiling sa
mga inhinyero na markahan ang "kasiyahan sa tool at proseso", dalawahang tanong na pinagsama ang dalawang lubhang
magkaibang usapin. Nang lumabas na katamtaman ang pinagsamang marka, hindi masabi ng pamunuan kung tool, proseso, o
pareho ang problema, at maling bahagi ang tinarget ng unang pag-aayos sa dalawang quarter. Inilantad ng paghahati ng
tanong sa kasunod na rebisyon na malakas pala ang marka ng tool at mahina ang proseso, na naglihis ng pamumuhunan sa
pagpapasimple ng mabigat na proseso ng pag-apruba ng release, na lumikha ng masusukat na pagbuti sa kasiyahan sa loob
ng isang quarter, hindi gaya ng naunang pagsisikap sa tool na halos walang epekto.

**Pamahalaan.** Wala pang 30% ang antas ng pagtugon sa unang survey sa DevEx ng isang pambansang ahensiyang digital,
at natuklasan ng panloob na pagsusuri na malawakang pinaniniwalaan ng kawani, na totoo pala, na nakikita ng bawat
manager kung sino ang tumugon at hindi, kahit dapat anonymous ang pinagsamang resulta. Lumipat ang ahensiya sa talagang
independiyenteng platform ng ikatlong panig na may beripikadong pagiging anonymous, hayag at paulit-ulit na ipinaalam
ang pagbabago, at naglathala ng malinaw na buod ng resulta ng nakaraang siklo kasama ang tatlong kongkretong pagkilos
bilang tugon. Umakyat sa mahigit 70% ang pagtugon sa loob ng dalawang siklo, at partikular na iniukol ng pamunuan ng
ahensiya sa kombinasyon ng tunay na pagiging anonymous at nakikitang pagkilos ang pagbawi ng tiwala sa instrumento.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng mahusay na programa ng survey sa DevEx ay mapagkakatiwalaan at maikikilos na datos tungkol sa
dimensiyong, karanasan ng developer, na kung wala ay di-nakikita hanggang lumitaw bilang pag-alis o pagbagal ng
paghahatid. Ipinakikita ng halimbawa ng kompanya ng software ang gastos ng maling disenyo: dalawang quarter ng
nailihis na pagsisikap dahil pinagsama ng iisang masamang tanong ang dalawang magkaibang usapin.

Kasama sa kabuuang gastos ang tool sa survey, ang disiplina sa disenyo at pilot na inirerekomenda ng paksa, at ang
tuluy-tuloy na pangakong isara ang loop sa nakikitang pagkilos bawat siklo. Ang pangakong iyon, higit sa anumang
gastos sa tool, ang nagtatakda kung mananatiling kapaki-pakinabang ang programa sa maraming taon o mabubulok tungo sa
paglalagay ng tsek na lumilikha ng datos na unti-unting di-mapagkakatiwalaan.

## Mga anti-pattern at patibong

- **Dalawahan o nanunulak na tanong:** pinagsasama ang magkaibang usapin o kumikiling ang sagot, at madalas di-nahuhuli
  nang walang pilot.
- **Paglaktaw sa pilot ng bagong tanong:** hinahayaang sirain ng malabong salita ang buong dataset.
- **Pagbalewala sa bumababang antas ng pagtugon:** nakaliligtaan ang mahalagang senyales ng tiwala.
- **Hindi kailanman pagsasara ng loop sa nakikitang pagkilos:** tinuturuan ang mga tumugon na hindi mahalaga ang tapat
  na sagot, na pinabababa ang kalidad ng datos sa hinaharap.
- **Pagturing sa datos ng survey na sapat nang mag-isa, walang obhetibong patunay:** nakaliligtaan ang mga kasong
  nagkakaiba ang pananaw at realidad.
- **Mahina o di-mapapatunayang garantiya ng pagiging anonymous:** ang pinakamabilis na paraan para bumagsak ang antas
  at katapatan ng pagtugon.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Biglaan at di-na-pilot ang mga tanong, hindi sinusubaybayan bilang senyales ang pagtugon,
  at bihirang humantong sa nakikitang pagkilos ang resulta.
- **Antas 2, Pagpapaunlad:** May disiplina sa disenyo, pero di-pare-pareho ang pilot at hindi maaasahang naisasara ang
  loop sa mga tumugon.
- **Antas 3, Pag-iistandardisa:** Naka-pilot ang tanong bago ilunsad, sinusubaybayan at sinisiyasat ang pagbaba ng
  pagtugon, at pare-parehong inilalathala ang resulta na may kahit isang kongkretong pagkilos.
- **Antas 4, Pamamahala:** Sistematikong pinagsasama ang datos ng survey at obhetibong instrumentasyon, at aktibong
  sinisiyasat ang pagkakaiba bilang senyales sa diagnosis.
- **Antas 5, Pag-oorkestra:** May hinog, pinagkakatiwalaan, at ilang-taong programa ang organisasyon na
  pare-parehong mataas ang pagtugon, may nakikitang pagkilos sa bawat siklo, at may kasaysayan ng paghuli at pagwasto
  sa masamang tanong bago nito sirain ang datos.

## Mga ideyang pag-uusapan

1. May tanong ba sa aming instrumento na nakalito o nakalinlang na sa isang tumugon?
2. Ano ang huling kongkretong pagkilos namin bilang direktang bunga ng datos ng survey?
3. Paano namin malalaman kung nasira, kahit di-sinasadya, ang garantiya ng pagiging anonymous?
4. Saan nagkakasundo o nagkakaiba ang datos ng survey at obhetibong instrumentasyon, at ano ang sinasabi nito?
5. Ano ang kakailanganin para doblehin ang kasalukuyang antas ng pagtugon?

## Mahahalagang punto

- Mas mahalaga kaysa sa haba o sopistikasyon ang **kalidad ng disenyo** ng survey, malinaw, iisang-konsepto, at walang
  kinikilingang tanong.
- **Senyales mismo ang antas ng pagtugon**; siyasatin ang pagbaba sa halip na ituring na simpleng abala.
- **Pagsamahin ang datos ng survey at obhetibong instrumentasyon** para mahuli ang pagkakaiba ng pananaw at realidad.
- **Isara ang loop**: ilathala ang resulta at nakikitang pagkilos bawat siklo, kung hindi ay mauubos ang tiwala sa
  instrumento.
- **Magkakumplemento ang DevEx at SPACE**, hindi magkaribal, na balangkas ng parehong usapin sa karanasan ng developer.

## Mga sanggunian at karagdagang babasahin

- Noda, Abi, Margaret-Anne Storey, Nicole Forsgren, and Michaela Greiler,
  "DevEx: What Actually Drives Productivity," *ACM Queue* (2023): ang DevEx framework ng mga loop ng puna, karga sa
  isip, at kalagayan ng daloy.
- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021).
- *Ask Your Developer: How to Harness the Power of Software Developers and
  Win in the 21st Century*, by Jeff Lawson (pamumuhunan ng organisasyon sa karanasan ng developer).
- *Designing and Conducting Survey Research: A Comprehensive Guide*, by
  Louis M. Rea and Richard A. Parker (pangkalahatang metodolohiya sa disenyo ng survey na nalalapat sa instrumento
  ng DevEx).
