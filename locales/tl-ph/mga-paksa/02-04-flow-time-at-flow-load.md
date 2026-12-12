# 2.4 Flow time at flow load

## Pangkalahatang-ideya at motibasyon

Ang **flow time** ay kabuuang lumipas na oras mula sa pagpasok ng flow item (paksa 2.2) sa value stream
hanggang sa maihatid, sinusukat ang pagtugon sa buong daan mula sa pagtukoy ng pangangailangan ng negosyo
hanggang sa pagtanggap ng halaga ng customer. Ang **flow load** ay kabuuang bilang ng flow item na
kasalukuyang aktibo o naghihintay sa value stream sa anumang sandali, ang tawag ng Flow Framework sa
tinatawag ng paksa 2.5 na work in process. Ang dalawang ito ang mga flow metric na pinakadirektang
kumakabit sa matematika ng pila, dahil hindi lang basta kaugnay ng flow load ang flow time, matematikong
idinidikta nito.

Ang ugnayang iyon ay ang **[batas ni Little](https://en.wikipedia.org/wiki/Little%27s_law)**, patunay mula
sa teorya ng pila (buong saklaw sa paksa 2.7) na nagsasabing ang karaniwang bilang ng item sa matatag na
sistema ay katumbas ng karaniwang bilis ng pagdating na pinarami sa karaniwang oras na ginugugol ng bawat
item sa sistema. Kapag inilapat dito: flow load ay katumbas ng bilis ng pagdating na pinarami sa flow time.
Ito ang pinakakapaki-pakinabang na katotohanan sa paksang ito, dahil ginagawa nitong mapatutunayan at may
bilang ang dating kualitatibong pangangatwiran, "sobra ang karga namin, ang tagal ng lahat", na hindi
madaling iwaksi ng pinuno ng negosyo: kung patuloy na tumataas ang flow load habang pirmi ang bilis ng
pagdating, matematikong tiyak na tataas din ang flow time, hindi lang malamang.

Sa malalaking team, ito madalas ang pinakamapanghikayat na numero sa buong framework. Ang pinuno ng
negosyong lumalaban sa ideya ng pagtanggi sa bagong gawa, dahil mukhang makatwiran ang bawat hiling nang
isa-isa, ay madalas tumanggap na mapatutunayang pinababagal ng sobrang karga ang bawat item na naroon na,
kapag sinubaybayan ang flow load at ipinakita nang diretso ang ugnayan sa flow time sa halip na
pinagtalunan nang abstrakto. Umaasa sa patunay na ito, hindi lang sa intuwisyon sa likod nito, ang
malalaking organisasyong sabay-sabay ang maraming estratehikong inisyatiba at mga programa ng pamahalaang
may dose-dosenang sabayang daloy ng gawa para bigyang-katwiran ang pagtanggi sa pagsisimula ng higit pang
gawa nang sabay.

## Mga pangunahing prinsipyo

- **Matematikong idinidikta ng flow load ang flow time, sa batas ni Little.** Hindi ito korelasyon; patunay
  itong totoo sa anumang matatag na value stream.
- **Saklaw ng flow time ang buong value stream, hindi lang engineering.** Nagsisimula ito kapag natukoy ang
  pangangailangan ng negosyo, hindi kapag kinuha ng engineering ang gawa, na lalong hinihimay ng cycle time
  ng paksa 2.6.
- **Ang tumataas na flow load ang pinakamaagang babala ng tumataas na flow time.** Dahil mapatutunayan ang
  ugnayan, mababantayan ang flow load bilang leading indicator, hindi lang matutuklasan matapos humina na
  ang flow time.
- **Dapat takda at dokumentado ang punto ng pagpasok ng value stream.** Ang pagpili kung saan magsisimula
  ang orasan ng flow time ay lantad sa parehong paggi-game gaya ng anumang hangganan ng sukatan sa aklat.
- **Direktang makikilos ng pinuno ng negosyo ang flow load.** Hindi gaya ng flow time na nahuhuling sukat,
  pingga ang flow load: kilos na magagawa ngayon ang pagtanggi sa pagsisimula ng bagong gawa.

## Mga rekomendasyon

### Itakda at idokumento ang punto ng pagpasok ng value stream bago sukatin ang flow time

Magpasya nang hayag kung magsisimula ba ang flow time sa unang pagtukoy ng pangangailangan, sa pormal na
pag-apruba, o sa pagsisimula ng engineering, at idokumento iyon gaya ng inirerekomenda ng paksa 1.4 sa
anumang metrics charter. Tinutukoy ng iisang desisyong ito kung sinusukat ba ng flow time ang tunay na
pagtugon mula dulo hanggang dulo o ang mas makitid na bahaging kontrolado ng engineering, at ang pagbabago ng
kahulugan kalaunan nang walang paglalahad ang pangunahing paggi-game ng paksang ito.

### Subaybayan ang flow load nang tuluy-tuloy, hindi pana-panahon

Dahil leading indicator ang flow load, sa batas ni Little, ng flow time na darating pa, subaybayan ito
bilang buhay at patuloy na ina-update na numero sa halip na pana-panahong larawan. Ang flow load na ilang
linggo nang umaakyat bago may tumingin ay kasingtagal nang tahimik na nagpapahaba ng flow time, nang hindi
nakikita, bago humabol ang sukatan.

### Gamitin nang hayag ang batas ni Little kapag nangangatwiran para sa limitasyon sa WIP o dagdag na kapasidad

Kapag nangangatwiran na magsimula ng mas kaunting sabayang gawa o magdagdag ng kapasidad, ipakita ang
aktuwal na ekwasyon, hindi lang ang rekomendasyon: flow load ay katumbas ng bilis ng pagdating na pinarami
sa flow time, kaya kung halos pirmi ang pagdating, matematikong tiyak na mababawasan ang flow time kapag
binawasan ang flow load. Higit itong mas malakas sa nagdududang stakeholder kaysa sa walang bilang na
angking "masyado kaming abala", dahil mapatutunayan at hindi lang iginigiit.

### Paghiwalayin ang flow time sa mga sanhi ng flow load bago magpanukala ng lunas

Kapag mataas ang flow load, siyasatin kung aling uri ng flow item (paksa 2.2) ang talagang nagtutulak:
masyadong maraming sabayang feature na sinimulan, backlog ng di-natugunang depekto, o gawaing panganib na
naipit sa paghihintay ng pinagsasaluhang pag-apruba. Iba ang lunas sa bawat sanhi, at ang pagturing sa
"mataas ang flow load" bilang iisang di-hiwa-hiwalay na problema ay karaniwang lumilikha ng pangkalahatan at
di-mabisang tugon.

### Ihambing ang flow time sa cycle time para matukoy kung saan talaga ang pagkaantala

Dahil saklaw ng flow time ang buong value stream at ang bahaging engineering lang ang saklaw ng cycle time
(paksa 2.6), ihambing nang diretso ang dalawa. Ang malaking agwat ay nangangahulugang karamihan ng
pagkaantala ay nangyayari bago pa makita ng engineering ang gawa, sa mga pila ng pag-apruba, backlog ng
pag-priyoridad, o pagpasa sa pagitan ng team, na tumuturo sa lubhang ibang lunas kaysa sa agwat na nakatuon
sa loob ng engineering.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Pagsukat ng flow time mula lang sa pagkuha ng engineering | Simple, tumutugma sa umiiral na instrumentasyon ng cycle time | Nakaliligtaan ang pagkaantala bago ang engineering, minamaliit ang tunay na pagtugon |
| Pagsukat mula sa tunay na pagtukoy ng pangangailangan | Kinukuha ang tunay na pagtugon mula dulo hanggang dulo | Kailangang i-instrument ang mga yugtong labas sa direktang kontrol ng engineering |
| Pana-panahong larawan ng flow load | Murang kalkulahin paminsan-minsan | Nawawala ang halaga bilang leading indicator; matagal na di-napapansin ang tumataas na karga |
| Tuluy-tuloy na pagsubaybay sa flow load | Buhay at maikikilos na leading indicator | Kailangan ng tuluy-tuloy na integrasyon ng tool, hindi paminsan-minsang ulat |

Ang pangunahing tensiyon ay **saklaw laban sa abot ng instrumentasyon**. Higit na mas madaling i-instrument
ang pagsukat mula lang sa pagkuha ng engineering, dahil gumagamit ng datos ng cycle time na kinokolekta na
ng paksa 2.6, pero tahimik nitong minamaliit ang tunay na pagtugon sa pagbalewala sa lahat ng nangyayari
bago makita ng engineering. Lutasin ito sa pagsisimula sa mas makitid na pagsukat kung iyon lang ang kaya
ngayon, pero ituring na malapitang priyoridad, hindi permanenteng limitasyon, ang pagpapalawak ng panimulang
punto paitaas, sa pagtukoy ng pangangailangan at pag-priyoridad.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Saan talaga nagsisimula ang orasan ng aming flow time ngayon, at sang-ayon ba ang lahat na iyon ang
   tamang punto?** Karaniwan at tahimik na pinagmumulan ng kawalan ng tiwala ang di-pagtutugma ng inaakala
   ng stakeholder at ng aktuwal. Kumpirmahing tumutugma ang nakadokumentong kahulugan sa pinagsasaluhang
   pag-unawa.

2. **Nasubukan na ba naming tingnan kung natutugunan ng nasukat na flow load, bilis ng pagdating, at flow
   time ang batas ni Little?** Kung hindi man lang halos nagbabalanse, di-pare-pareho ang pagsukat ng isa sa
   tatlo. Lakarin nang magkakasama ang aktuwal na numero sa halip na ipalagay na papasa.

3. **Tuluy-tuloy ba ang pagsubaybay sa flow load, o ilang linggong hindi mapapansin ang tuluy-tuloy na
   pagtaas bago may tumingin?** Pumoprotekta lang ang leading indicator kung may talagang nagbabantay halos
   real time, hindi lang nagsusuri sa quarterly na ulat.

4. **Kapag tumaas ang flow load, masasabi ba namin kung aling uri ng flow item ang nagtutulak, o iisang
   di-hiwalay na numero?** Ang pangkalahatang diagnosis na "sobra ang karga" ay lumilikha ng pangkalahatan,
   madalas di-mabisang tugon. Tingnan kung kayang iugnay ng instrumentasyon ang pagtaas sa tiyak na sanhi.

5. **Gaano kalaki ang agwat ng flow time at cycle time, at ipinahihiwatig ba nitong karamihan ng pagkaantala
   ay bago o matapos makita ng engineering?** Madalas inilalantad ng paghahambing na ang pinakamalaking
   pagkakataong bumuti ay lubos na labas sa kontrol ng engineering.

6. **May tahimik na bang nagpakitid ng panimulang punto ng aming flow time para pagandahin ang numero, nang
   walang dokumento o paglalahad?** Ito ang pangunahing panganib ng paksa nang diretso. Tapat na itanong
   kung lumihis na ba nang ganito ang kahulugan.

## Pananaw ayon sa sektor

**Startup.** Karaniwang mababa ang flow load dahil kulang ang tao para magsimula ng maraming gawa nang sabay,
pero nalalapat pa rin ang parehong ugnayang matematikal sa sandaling maging personal na bara ang
tagapagtatag o lead engineer sa maraming sabayang inisyatiba. Subaybayan ang flow load nang impormal kahit
walang nakatalagang tooling, dahil totoo ang batas ni Little anuman ang lawak.

**Maliit na negosyo.** Karaniwang sapat ang simpleng pinagsasaluhang listahan ng lahat ng aktibo para
makalkula ang flow load nang walang nakatalagang software. Ang kapaki-pakinabang na kaugalian ay pagtingin
nang sapat na madalas para maagang mahuli ang tumataas na numero, hindi matuklasan kapag kita nang humina ang
flow time.

**Malaking organisasyon.** Dito nagbubunga ang batas ni Little bilang argumento, hindi lang sukatan:
magagamit ng malaking organisasyong may dose-dosenang sabayang estratehikong inisyatiba ang mapatutunayang
ugnayan ng flow load at flow time para sa nakabatay-sa-ebidensiyang kaso sa pagsasaayos ng pagkakasunod ng
gawa, bagay na bihirang makamit ng purong kualitatibong "masyado kaming abala" laban sa matinding presyon ng
stakeholder.

**Pamahalaan.** Karaniwang nag-iipon ang mga programang pangmaramihang-taon ng malaki at ipinahihiwatig na
flow load sa maraming daloy ng gawa, bawat isa makatwiran nang isa-isa, na walang nakikita ang buong
organisasyon sa kabuuan. Ang direktang paglalahad ng batas ni Little, na ipinakikitang matematikong
ipinaliliwanag ng sariling tumataas na flow load ang paglaki ng flow time ng programa, ay madalas
pinakamalinaw at pinakamapanghikayat na ebidensiya para sa pagsasaayos ng pagkakasunod sa halip na
patakbuhin ang lahat nang sabay nang walang hanggan.

## Mga halimbawa

**Malaking organisasyon.** Dalawampu't dalawang sabayang estratehikong inisyatiba ang pinatatakbo ng
platform na organisasyon ng isang media technology na kompanya na ang kapasidad ay makatotohanan lang sa
humigit-kumulang labindalawa, di-pagtutugmang walang nagbilang hanggang humingi nang diretso ng flow load
ang bagong VP ng engineering. Lumaki nang 40% sa nakaraang taon ang flow time ng median na inisyatiba,
takbong iniugnay ng pamunuan sa "humihirap ang gawa". Ipinakita ng paglalahad ng batas ni Little kasama ang
aktuwal na flow load at bilis ng pagdating na lubos na naipaliliwanag ang paglaki ng tumataas na flow load
lang, nang walang kailangang pagbabago sa hirap ng gawa. Inayos ng organisasyon ang pagkakasunod pababa sa
napananatiling flow load, at bumaba nang halos sangkatlo ang median na flow time sa loob ng dalawang quarter.

**Pamahalaan.** Nag-ipon ng flow load ang programa ng modernisasyon ng isang pederal na ahensiya sa
pamamahala ng grant sa dose-dosenang sabayang daloy ng gawa nang walang iisang sinusubaybayang kabuuan, at
naniniwala ang bawat tagataguyod na angkop ang resources ng sariling inisyatiba nang mag-isa. Ipinakita ng
analisis ng tanggapan ng programa gamit ang batas ni Little na halos eksaktong mahuhulaan ang pinagsamang
flow time ng programa, oras mula pag-apruba ng daloy hanggang paghahatid, mula sa pinagsamang flow load lang,
natuklasang nakakumbinsi sa mga tagataguyod na mahigit isang taon nang lumalaban sa pagbababa ng priyoridad.
Pinagtibay ng programa ang hayag na kisame sa flow load, at pumipila na ang mga bagong daloy sa halip na
agad magsimula anuman ang kasalukuyang karga.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng sabay na pagsubaybay sa flow load at flow time ay mapatutunayan, hindi lang mapanghikayat, na
kaso para sa pagsasaayos ng pagkakasunod sa halip na patakbuhin ang lahat nang sabay. Ang halimbawa ng
media technology sa itaas, na ipinaliwanag ang buong paglala ng flow time sa flow load lang, ang padrong
maaasahang nililikha ng kombinasyong ito: nagtatagumpay ang tiyak at may bilang na argumento kung saan
nabigo ang kualitatibong pakiusap na "masyadong abala" laban sa tunay na presyon na magsimula ng higit pa.

Mababa ang kabuuang gastos kumpara sa lakas ng panghihikayat: buhay na bilang lang ng aktibo at naghihintay
na item ang kailangan ng flow load, at pag-instrument ng punto ng pagpasok ang kailangan ng flow time,
gawaing nagbabayad sa sarili sa unang pagkakataong pigilan ang organisasyon na mangako sa mas maraming
sabayang inisyatiba kaysa sa kaya ng aktuwal nitong kapasidad.

## Mga anti-pattern at patibong

- **Tahimik na pagpapakitid ng panimulang punto ng flow time para pagandahin ang numero:** ang pangunahing
  daan ng paggi-game sa paksang ito. Ang paglipat ng simula ng orasan mula sa tunay na pagtukoy ng
  pangangailangan tungo sa mas huling punto, pagkuha ng engineering o pormal na pag-apruba, ay nagpapaliit
  sa flow time nang walang anumang pagbabago sa tunay na pagtugon, at maaaring mangyari nang dahan-dahan
  kaya walang iisang pagbabagong mukhang sadyang manipulasyon. Ang guardrail ay hayag na pagdodokumento ng
  punto ng pagpasok sa metrics charter (paksa 1.4) at pana-panahong pag-audit laban sa kahulugan, ang
  parehong disiplinang hinihingi ng aklat sa bawat hangganan ng sukatan.
- **Pana-panahong pagsukat lang ng flow load:** isinusuko ang halaga bilang leading indicator, dahil
  maaaring ilang linggong hindi mapansin ang tuluy-tuloy na pagtaas.
- **Pagturing sa flow load na iisang di-hiwalay na numero:** nakaliligtaan kung aling uri ng flow item ang
  nagtutulak ng sobrang karga, kaya pangkalahatan at hindi nakatutok ang tugon.
- **Pagbalewala sa agwat ng flow time at cycle time:** nakaliligtaan kung nakatuon ang pagkaantala bago o
  matapos ang engineering, na may lubhang magkaibang lunas.
- **Pangangatwiran para sa bawas na sabayang gawa nang hindi hayag na inilalahad ang batas ni Little:** higit
  na mas madaling iwaksi ng stakeholder ang kualitatibong pakiusap kaysa sa may bilang at mapatutunayang
  ugnayan.
- **Pag-aakalang sa malaking lawak lang nalalapat ang batas ni Little:** totoo ito sa anumang matatag na
  sistema anuman ang laki, kasama ang iisang sobrang-kargang indibidwal.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Hindi sinusubaybayan ang flow time o flow load; kuwento-kuwento ang usapan sa
  pagkaantala nang walang datos.
- **Antas 2, Pagpapaunlad:** Sinusubaybayan ang flow time mula lang sa pagkuha ng engineering, at
  pana-panahon at hindi tuluy-tuloy ang pagtingin sa flow load.
- **Antas 3, Pag-iistandardisa:** Sinusukat ang flow time mula sa dokumentado at pang-organisasyong punto ng
  pagpasok, at tuluy-tuloy na sinusubaybayan ang flow load bilang leading indicator.
- **Antas 4, Pamamahala:** Hayag na ginagamit ang batas ni Little para bigyang-katwiran ang kapasidad at
  pagkakasunod, at iniuugnay sa tiyak na uri ng flow item ang tumataas na flow load bago magpanukala ng
  lunas.
- **Antas 5, Pag-oorkestra:** Nagtatakda ang organisasyon ng hayag na kisame sa flow load sa mga value
  stream, at makapagtuturo ng tiyak na desisyon sa pagkakasunod, sinuportahan ng batas ni Little, na
  masusukat na nagpabuti sa flow time.

## Mga ideyang pag-uusapan

1. Saan talaga nagsisimula ang orasan ng aming flow time, at lumihis ba ang kahulugang iyon nang walang dokumentasyon?
2. Halos natutugunan ba ng nasukat na flow load, bilis ng pagdating, at flow time ang batas ni Little?
3. Sapat bang tuluy-tuloy ang pagsubaybay sa flow load para mahuli ang pagtaas sa loob ng mga araw, hindi buwan?
4. Ano ang agwat ng flow time at cycle time, at ano ang sinasabi nito kung saan talaga ang pagkaantala?

## Mahahalagang punto

- **Matematikong idinidikta ng flow load ang flow time**, sa batas ni Little: flow load ay katumbas ng bilis
  ng pagdating na pinarami sa flow time, sa anumang matatag na value stream.
- **Saklaw ng flow time ang buong value stream**, mula pagtukoy ng pangangailangan hanggang paghahatid,
  mas malawak sa saklaw na pang-engineering ng cycle time (paksa 2.6).
- Ang pangunahing paggi-game ng paksa ay **tahimik na pagpapakitid ng panimulang punto ng flow time**; ang
  guardrail ay dokumentado at naa-audit na kahulugan ng punto ng pagpasok.
- **Subaybayan ang flow load nang tuluy-tuloy**, hindi pana-panahon, para gumana bilang tunay na leading
  indicator at hindi nahuhuling pagtuklas.
- Gamitin ang batas ni Little **nang hayag**, hindi lang bilang intuwisyon, sa pangangatwiran para sa
  limitasyon sa WIP, dagdag na kapasidad, o pagsasaayos ng sabayang gawa.

## Mga sanggunian at karagdagang babasahin

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age
  of Digital Disruption with the Flow Framework*. IT Revolution Press,
  2018.
- Little, John D. C. "A Proof for the Queuing Formula: L = λW." *Operations
  Research*, 1961.
- Reinertsen, Donald G. *The Principles of Product Development Flow:
  Second Generation Lean Product Development*. Celeritas Publishing, 2009.
