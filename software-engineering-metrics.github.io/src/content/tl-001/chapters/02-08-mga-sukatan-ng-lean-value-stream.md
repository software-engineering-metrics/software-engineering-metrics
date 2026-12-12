# 2.8 Mga sukatan ng Lean value stream

## Pangkalahatang-ideya at motibasyon

Ang bawat sukatang natalakay na ng bahaging ito, flow time, flow load, cycle time, paggamit, ay nagmula sa higit
na mas lumang kasangkapan: ang limang batayang sukat ng klasikong **[Lean](https://en.wikipedia.org/wiki/Lean_manufacturing)**
value stream mapping, na binuo sa Toyota at pinalawak sa pagmamanupaktura, operasyon, at serbisyo matagal bago
ginamit ng software. Ang **lead time (LT)** ay kabuuang oras sa orasan mula sa paghiling ng gawa hanggang sa
paghahatid. Ang **process time (PT)** ay aktuwal na oras ng paggawa sa iisang yunit. Ang **cycle time (CT)** ay
karaniwang oras na kailangan para matapos ang iisang node o yugto sa stream. Ang **percent complete and accurate
(%C/A)** ay porsiyento ng yunit na maipoproseso ng susunod na team nang hindi kailangang ulitin. Ang **takt
time** ay pinakamahabang katanggap-tanggap na oras sa pagtapos ng isang yunit para malinis na tumugma sa demand
ng customer.

Umiiral ang paksang ito dahil hindi inimbento ng software engineering ang mga ideyang ito, hiniram, at minsan ay
muling ginamit ang parehong salita para sa bahagyang magkaibang bagay. Ang sariling cycle time ng aklat (paksa
2.6) ay tiyak na sumusukat sa mga yugto sa engineering ng pagbabago, pag-code, review, pagsubok, deploy, habang
ang klasikong CT ng Lean ay mas pangkalahatang "karaniwang oras bawat node" na inilalapat sa anumang proseso.
Ang flow time (paksa 2.4) ang pangalan ng aklat sa tinatawag ng Lean na lead time. Mahalaga ang pagkaalam sa
pagmamapa dahil gagamitin ng mambabasang galing sa Lean Six Sigma, karaniwan sa pagmamanupaktura, logistics,
kalusugan, at operasyon ng pamahalaan, ang mga eksaktong terminong ito sa orihinal na kahulugan, at isinusuko ng
software team na hindi nagsasalita ng parehong wika ang madali at may ebidensiyang tulay sa mga kasamahang labas
sa engineering.

Sa malalaking team, ang %C/A ang pinakakulang sa gamit na sukatan ng paksang ito. Kinukuha nito ang hindi kaya ng
mga flow metric sa mga paksa 2.3 at 2.4: gaano sa nililikha ng isang yugto ang talagang magagamit ng susunod
nang hindi ibinabalik. Kapag pinagsama sa maraming-yugtong value stream, konseptong tinatawag ng pagmamanupaktura
na **rolled throughput yield**, inilalantad ng %C/A kung paano tahimik na nagkakapatong ang pag-uulit sa mga
pagpasa, padrong lalong madaling tamaan ang malalaking organisasyong may mahahabang pipeline ng maraming team at
mga programa ng pamahalaang maraming tarangkahan ng pag-apruba, na bihirang direktang sukatin.

## Mga pangunahing prinsipyo

- **Mas nauna sa software ang limang sukatang ito at lumalampas dito.** Karaniwang bokabularyo ang mga ito na
  matatas nang sinasalita ng stakeholder na sinanay sa Lean Six Sigma, karaniwan sa malalaking kompanya at
  operasyon ng pamahalaan.
- **Totoo at sulit pangalanan ang banggaan ng terminolohiya.** Magkaugnay pero hindi magkapareho ang cycle time
  ng aklat (paksa 2.6) at klasikong CT ng Lean; idokumento ang pagmamapa para hindi tahimik na hindi
  magkaintindihan ang usapang cross-functional.
- **Dapat pagsamahin ang %C/A sa bawat yugto, hindi minsan lang sa dulo.** Di-nakikita sa sukatang nasa huling
  paghahatid lang ang pag-uulit na ipinasok nang maaga at nahuli nang huli.
- **Binabalangkas ng takt time ang pagpaplano ng kapasidad sa demand, hindi sa pagsisikap.** Lumilipat ang
  tanong mula "gaano kabilis ang kaya" tungo sa "gaano kabilis ang kailangan", na direktang kumakabit sa paggamit
  (paksa 2.7) at flow load (paksa 2.4).
- **Mga sukatang pang-diagnose ang mga ito, hindi vanity.** Umiiral ang bawat isa para sagutin ang tiyak na tanong
  sa operasyon, hindi para lumikha ng kahanga-hangang numero sa dashboard.

## Mga rekomendasyon

### Imapa ang value stream gamit ang limang sukatan ng Lean bago gumamit ng framework na pang-software

Kalkulahin ang lead time, process time, cycle time, %C/A, at takt time para sa kinatawang sample ng gawang
dumaraan sa value stream bago ipatong ang sariling sukatan ng Flow Framework (mga paksa 2.3 at 2.4). Nagbibigay
ito ng batayang agad mauunawaan ng anumang stakeholder na marunong sa Lean Six Sigma, at madalas inilalantad ang
parehong pangingibabaw ng paghihintay na inilalarawan ng paksa 2.5, sa bokabularyong mas nauna at mas tatagal
kaysa sa anumang tiyak na framework ng software.

### Pagsamahin ang percent complete and accurate sa pagpaparami sa bawat yugto

Sukatin ang %C/A sa bawat yugto nang isa-isa, saka paramihin ang mga porsiyento para makuha ang rolled
throughput yield ng value stream. Ang tatlong yugtong tig-90% ay nagkakapatong sa humigit-kumulang 73% sa
kabuuan, numerong walang kahawig sa sariling ulat ng alinmang yugto at karaniwang mas tapat. Ang iisang
kalkulasyong ito ang pinakamabilis na paraan para ilantad kung gaano karaming pag-uulit ang talagang sinisipsip
ng maraming-yugtong pipeline.

### Itakda nang hayag ang takt time mula sa tunay na datos ng demand, hindi mula sa kapasidad

Kalkulahin ang takt time bilang magagamit na oras ng trabaho na hinati sa demand ng customer sa panahong iyon,
sadyang hiwalay sa kung gaano kabilis ang team ngayon. Ihambing ang nasukat na process time at cycle time sa
numerong ito: ang process time na komportableng mababa sa takt time ay nagpapahiwatig ng malusog na puwang,
habang ang cycle time na lumalampas sa takt time ay kongkreto at may bilang na ebidensiya ng kakulangan sa
kapasidad, hindi lang pakiramdam na nahuhuli.

### Idokumento ang pagmamapa ng mga termino ng Lean at ng sariling bokabularyo ng aklat

Kung may programang Lean Six Sigma na ang organisasyon sa labas ng software, o kung nag-uulat ang engineering sa
pamunuang matatas sa bokabularyong iyon, isulat nang hayag ang pagmamapa sa metrics charter (paksa 1.4): ang
flow time ng aklat ay lead time ng Lean, ang cycle time ng aklat (paksa 2.6) ay tiyak na aplikasyon ng mas
pangkalahatang CT ng Lean, at ang active time (paksa 2.5) ay process time ng Lean. Pinipigilan ng iisang
dokumentong ito ang paulit-ulit at walang-saysay na pagtatalo kung kaninong numero ang "totoo".

### Gamitin ang %C/A bilang guardrail kasabay ng flow velocity, hindi pamalit

Iparis ang rolled throughput yield sa flow velocity (paksa 2.3) gaya ng pagpapares ng aklat sa bawat sukatan ng
bilis sa guardrail ng katatagan. Ang tumataas na bilang ng item kasabay ng bumabagsak na pinagsamang %C/A ay
nangangahulugang mas maraming yunit ang inihahatid ng value stream na lalong kailangang ulitin, ang mismong
padron ng bilis na walang kalidad na binabalaan ng paksa 1.2 na bantayan ng bawat pamilya ng sukatan.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Klasikong sukatan ng Lean lang (LT, PT, CT, %C/A, takt time) | Unibersal na bokabularyo; gumagana sa software at di-software na team | Hindi partikular sa software; kailangan ng salin para sa mga yugtong pang-engineering |
| Sukatan ng Flow Framework lang (mga paksa 2.3, 2.4) | Sadyang para sa value stream ng software at pagkakita sa uri ng item | Di-pamilyar sa mga sinanay sa Lean Six Sigma sa labas ng engineering |
| Pareho, na may dokumentadong pagmamapa | Nagsasalita ng dalawang bokabularyo; pinakamatibay na tulay | Kailangan ng paunang disiplina ng pagsulat at pagpapanatili ng pagmamapa |
| %C/A na sinukat sa huling paghahatid lang | Simple, iisang numero | Itinatago ang pag-uulit na ipinasok at nahuli nang mas maaga |

Ang pangunahing tensiyon ay **pagkaunibersal laban sa pagkatiyak**. Agad nababasa ng sinumang may karanasan sa
pagmamanupaktura, operasyon, o Six Sigma ang klasikong sukatan ng Lean, pero hindi idinisenyo na isinasaisip ang
mga tiyak na yugto ng software, code review, awtomatikong pagsubok, pag-apruba sa deployment. Lutasin ito sa
paggamit ng sukatan ng Lean bilang pinagsasaluhang batayang bokabularyo sa usapang cross-functional at
ehekutibo, at ng sariling sukatan ng Flow Framework (mga paksa 2.3 at 2.4) sa araw-araw na diagnosis ng
engineering.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Makakalkula ba namin ang limang klasikong sukatan ng Lean para sa value stream ngayon, o ilan lang ang
   mayroon?** Karamihan ng software team ay may katumbas ng flow time at cycle time pero hindi pa hayag na
   nakalkula ang process time, %C/A, o takt time. Tukuyin kung alin sa lima ang talagang kulang bago ipalagay na
   maliit ang puwang.

2. **Pinagsama na ba namin ang %C/A sa bawat yugto ng value stream, o sinukat lang sa huling paghahatid?**
   Itinatago ng iisang sukat sa dulo ang nagkakapatong na pag-uulit na idinisenyong ilantad ng rolled throughput
   yield. Subukan ang pagsasama gamit ang tunay na datos.

3. **Alam ba namin ang takt time, mula sa aktuwal na demand, at paano ito naihahambing sa nasukat na cycle
   time?** Karamihan ng team ay hindi pa hayag na naghambing, kaya nananatiling pakuwento at walang bilang ang
   usapan sa kapasidad.

4. **Kung magtanong ang stakeholder na sinanay sa Lean Six Sigma sa labas ng engineering tungkol sa aming cycle
   time, sigurado ba kaming pareho ang ibig naming sabihin?** Magkaugnay pero hindi magkapareho ang dalawa.
   Talakayin kung nagdulot na ba ang pagkakaiba ng tunay na di-pagkakaintindihan.

5. **Naging makabuluhang mababa ba ang rolled throughput yield kaysa sa sariling iniulat na %C/A ng alinmang
   yugto?** Kung hindi pa nakalkula, talakayin ang inaasahan at tingnan sa tunay na datos.

6. **May programang Lean o Six Sigma na ba sa labas ng software na maaari naming tugmaan sa halip na
   magpanatili ng hiwalay at di-kaugnay na bokabularyo?** Marami nang malalaking kompanya at ahensiya ang may
   ganitong imprastruktura; tingnan kung nakakabit na ba ang engineering dito.

## Pananaw ayon sa sektor

**Startup.** Bihirang sulit ang seremonya ng buong Lean value stream mapping sa lawak na ito, pero sulit
maunawaan nang impormal ang takt time: ang pagkaalam kung gaano kabilis talaga kailangang kumilos para tumugma
sa tunay na demand, sa halip na arbitraryong panloob na tulin, ay pumipigil sa sobrang maagang pagbuo ng
kapasidad at sa kakulangan nang dumating ang paglago.

**Maliit na negosyo.** %C/A ang pinakaagad na kapaki-pakinabang sa lima, dahil direktang sumasagot sa "gaano sa
ipinapadala namin ang kailangang ulitin", tanong na matinding nararamdaman ng mga may-ari at maliit na team kahit
walang numerong nakakabit. Subaybayan nang impormal para sa isa o dalawang kritikal na proseso bago mamuhunan sa
mas masalimuot.

**Malaking organisasyon.** Dito nagbubunga ang klasikong bokabularyo ng Lean, dahil madalas may programang Lean
Six Sigma na ang malalaking kompanya sa operasyon, mga dibisyong malapit sa pagmamanupaktura, o pinagsasaluhang
serbisyo, at ang engineering na nagsasalita ng parehong wika ay agad nakakukuha ng kapani-paniwalang tulay sa
mga tungkuling iyon sa halip na magbigay-katwiran ng hiwalay na pang-software na hanay mula sa umpisa.

**Pamahalaan.** Madalas may umiiral na utos sa Lean o pagpapabuti ng proseso ang mga ahensiya, lalo ang may
ugat sa regulasyon, pagmamanupaktura, o logistics. Ang pagbalangkas ng value stream ng digital na serbisyo sa
parehong klasikong termino, lead time, process time, %C/A, takt time, na ginagamit na ng tanggapan ng
pagpapabuti ay madalas pinakamabilis na paraan para makuha ang tunay na suportang institusyonal para sa
modernisasyon ng software.

## Mga halimbawa

**Malaking organisasyon.** Ilang taong nahirapan ang panloob na dibisyon ng software ng isang kompanya sa
pagmamanupaktura na seryosohin ang mga sukatan nito ng pamunuan ng operasyon na matatas sa Lean Six Sigma mula sa
pabrika. Ang muling pagbalangkas ng pipeline gamit ang parehong limang klasikong sukatan, pagkalkula ng lead
time, process time, cycle time, %C/A, at takt time para sa value stream ng software, ay agad nagpabasa sa mga
numero ng dibisyon sa pamunuan ng operasyon sa unang pagkakataon. Inilantad ng rolled throughput yield sa apat na
yugto ang aktuwal na %C/A na 61%, higit na mababa sa iniulat ng alinmang yugto, na naging batayan ng ebidensiya
para sa inisyatibang magbawas ng pag-uulit na pinondohan ng pamunuan ng operasyon sa parehong quarter.

**Pamahalaan.** Hindi kailanman nakipag-ugnayan ang digital permitting team ng isang kagawaran ng transportasyon,
na nag-uulat sa ahensiyang may matagal nang tanggapan ng Lean na pagpapabuti ng proseso, sa tanggapang iyon dahil
gumagamit ang mga sukatan nito ng wikang partikular sa software na hindi nakikilala ng tanggapan. Matapos isalin
ang value stream ng permit sa lead time, process time, at %C/A, natukoy ng tanggapan na hindi bilis ng
engineering ang tunay na hadlang kundi isang yugto ng legal na pagsusuri sa ibaba na tumatakbo nang lubhang
mababa sa sarili nitong epektibong takt time kaugnay ng demand sa permit, natuklasang agad na kilusan ng tanggapan
dahil nakabalangkas sa pamilyar na termino.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng paggamit ng klasikong bokabularyo ng Lean kasabay ng mga sukatang pang-software ng aklat ay
kapani-paniwala at agad na tulay sa kadalubhasaan at pondo sa pagpapabuti ng proseso na madalas umiiral na sa
ibang bahagi ng malaking organisasyon. Ang halimbawa ng pagmamanupaktura sa itaas, pagkuha ng pondo sa parehong
quarter na naging malinaw ang kaso dahil sa muling pagbalangkas, ang padrong maaasahang nililikha ng paraang ito:
hindi bago ang pananaw, kundi ang bokabularyong nagpaposible ng pagkilos sa tamang tagapakinig.

Mababa ang kabuuang gastos: walang bagong instrumentasyong kailangan ang limang sukatan lampas sa kinokolekta na
ng mga paksa 2.4 hanggang 2.6, dagdag ang pag-uuri ng pag-uulit para sa %C/A na karaniwang simpleng karagdagan sa
umiiral na pagsubaybay ng depekto at flow item (paksa 2.2). Ang pangunahing pamumuhunan ay pagsasalin, pagsulat
ng pagmamapa ng mga termino ng aklat at ng klasikong Lean, na nagbabayad sa sarili sa unang pagkakataong
pigilan ang di-pagkakaintindihang cross-functional.

## Mga anti-pattern at patibong

- **Pagsukat ng %C/A sa huling paghahatid lang:** ang pangunahing daan ng paggi-game sa paksang ito. Maaaring
  mag-ulat ang team ng mataas na %C/A sa huling yugto habang tahimik na lumilikha ang mas maagang yugto ng
  pag-uulit na naaayos bago may sumukat, kaya mas malusog ang hitsura ng value stream kaysa sa totoo. Ang
  guardrail ay pagsamahin ang %C/A sa pagpaparami sa bawat yugto, ang rolled throughput yield, at pana-panahong
  i-audit ang kahulugan ng "kumpleto at tumpak" ng bawat yugto para hindi tahimik na kumitid.
- **Pag-aakalang eksaktong pareho ang cycle time ng aklat at klasikong CT ng Lean:** lumilikha ng tunay na
  kalituhang cross-functional kapag nagtagpo ang dalawang bokabularyo nang walang dokumentadong pagmamapa.
- **Pagtakda ng takt time mula sa kasalukuyang kapasidad sa halip na tunay na demand:** sinisira ang layunin ng
  sukatan, na ilantad ang puwang ng demand at kapasidad, hindi kumpirmahin ang umiiral na tulin.
- **Pagturing na lipas ang klasikong sukatan ng Lean kapag may framework na pang-software:** iwinawaksi ang
  kapani-paniwala at may ebidensiyang tulay sa kadalubhasaan sa pagpapabuti ng proseso na maaaring umiiral na.
- **Pagbalewala sa umiiral na programang Lean Six Sigma sa ibang bahagi:** isinusuko ang pondo, kadalubhasaan,
  at kredibilidad na institusyonal na mabubuksan ng muling pagbalangkas sa pinagsasaluhang wika.
- **Pag-uulat ng %C/A nang hindi ipinapares sa flow velocity:** hinahayaang itago ng tumataas na throughput ang
  lumalalang pag-uulit, ang parehong puwang sa guardrail na binabalaan ng aklat sa kabuuan.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Wala sa limang klasikong sukatan ang kinakalkula; pinag-uusapan ang paghahatid nang
  walang pagsangguni sa lead time, process time, o %C/A.
- **Antas 2, Pagpapaunlad:** Impormal na sinusubaybayan ang lead time at cycle time, pero hindi kinakalkula ang
  process time, %C/A, at takt time, at walang pagmamapa sa sariling bokabularyo ng aklat.
- **Antas 3, Pag-iistandardisa:** Pare-parehong kinakalkula ang limang sukatan, at dokumentado sa pinagsasaluhang
  metrics charter ang pagmamapa sa bokabularyo ng flow at cycle time ng aklat.
- **Antas 4, Pamamahala:** Kinakalkula ang rolled throughput yield sa bawat yugto, at inihahambing ang takt time
  sa nasukat na cycle time para hayag na bilangin ang puwang sa kapasidad.
- **Antas 5, Pag-oorkestra:** Ikinabit ng organisasyon ang mga sukatan ng paghahatid sa umiiral na programang
  Lean o Six Sigma sa ibang bahagi ng negosyo, at makapagtuturo ng tiyak na desisyon sa pamumuhunan o proseso
  dahil ginawang maikikilos ng pinagsasaluhang bokabularyo ang pananaw sa tagapakinig na labas sa engineering.

## Mga ideyang pag-uusapan

1. Makakalkula ba namin ang lead time, process time, cycle time, %C/A, at takt time para sa value stream ngayon?
2. Ano ang magiging rolled throughput yield kung paparamihin ang %C/A ng bawat yugto?
3. May programang Lean o Six Sigma ba ang organisasyon na hindi pa namin ikinabit sa mga sukatan ng engineering?
4. Paano naihahambing ang nasukat na cycle time sa takt time, mula sa tunay na demand ng customer?

## Mahahalagang punto

- Ang limang klasikong sukatan ng Lean, **lead time, process time, cycle time, percent complete and accurate, at
  takt time**, ay mas nauna sa software at nananatiling karaniwang bokabularyo ng mga sinanay sa Lean Six Sigma.
- Ang sariling **flow time at cycle time ng aklat ay tumutugma, pero hindi kapareho**, ng lead time at klasikong
  CT ng Lean; idokumento nang hayag ang pagmamapa para maiwasan ang kalituhan.
- Ang pangunahing paggi-game ng paksa ay **pagsukat ng %C/A sa huling paghahatid lang**; ang guardrail ay
  pagsasama sa pagpaparami sa bawat yugto bilang rolled throughput yield.
- **Binabalangkas ng takt time ang kapasidad sa tunay na demand**, hindi umiiral na tulin, at direktang kapares ng
  paggamit (paksa 2.7) at flow load (paksa 2.4).
- Madalas pinakamabilis na paraan para makakabit sa **umiiral na kadalubhasaan at pondo sa pagpapabuti ng
  proseso** ng malaking organisasyon ang muling pagbalangkas ng paghahatid ng software sa klasikong terminong Lean.

## Mga sanggunian at karagdagang babasahin

- Rother, Mike, and John Shook. *Learning to See: Value Stream Mapping to
  Create Value and Eliminate Muda*. Lean Enterprise Institute, 1999.
- Womack, James P., and Daniel T. Jones. *Lean Thinking: Banish Waste and
  Create Wealth in Your Corporation*. Free Press, 1996.
- Womack, James P., Daniel T. Jones, and Daniel Roos. *The Machine That
  Changed the World*. Free Press, 1990.
- George, Michael L. *Lean Six Sigma for Service: How to Use Lean Speed and
  Six Sigma Quality to Improve Services and Transactions*. McGraw-Hill,
  2003.
- Ohno, Taiichi. *Toyota Production System: Beyond Large-Scale Production*.
  Productivity Press, 1988.
