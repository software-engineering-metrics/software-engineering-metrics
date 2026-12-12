# 1.6 Kaalamang estadistikal para sa mga sukatan sa engineering

## Pangkalahatang-ideya at motibasyon

Hindi kailangan ng digri sa estadistika para patakbuhin nang mahusay ang programa ng pagsukat, pero
kailangang iwasan ang iilang tiyak at karaniwang pagkakamali na ginagawang aktibong mapanlinlang ang
mga sukatang maayos ang pamamahala at instrumentasyon. Maaaring gawin ng team ang lahat nang tama,
pangalanan ang malinaw na desisyon, iwasan ang batas ni Goodhart, bigyang bigat ang kinalabasan,
pamahalaan ang pagmamay-ari, mag-instrument nang maaasahan, at mali pa rin ang kongklusyon dahil bumasa
ng average kung saan percentile ang kailangan, napagkamalang takbo ang ingay, o nahulog sa
pagkakataong nagbibihis bilang sanhi. Ang paksang ito ang pinakamababang paghatol sa estadistika na
ipinapalagay ng aklat na taglay na ng mambabasa ng bawat susunod na paksa.

Ang pinakaubod na problema ay karaniwang maingay, nakakiling, at maliit ang sample ng mga sukatan sa
engineering ayon sa pamantayan ng pormal na estadistika. Hindi makinis na kurbang kampana ang
lingguhang bilang ng deploy ng isang team; iilang punto ito ng datos na may paminsan-minsang malalaking
outlier (malaking release, sunod-sunod na rollback dahil sa insidente). Kapag inilapat sa ganitong datos
ang payak na intuwisyong hinubog para sa malalaki at maayos na dataset, regular na lumilikha ito ng
kumpiyansa pero maling kongklusyon. Hindi opsiyonal na higpit ang pagkatutong makita kung masyadong
maingay ang numero para pagkatiwalaan, kung nagsisinungaling ang average, at kung walang sinasabi
tungkol sa sanhi ang dalawang bagay na sabay gumagalaw; ito ang naghihiwalay sa programang nagtuturo ng
totoo sa organisasyon mula sa nagtuturo ng kapani-paniwala pero mali.

Sa lawak ng malaking organisasyon at pamahalaan, nagkakapatong ang pagkakamali sa estadistika dahil ang
mapanlinlang na kongklusyon, kapag tinanggap ng pamunuan, ay ikinikilos sa maraming team bago pa may
makaisip na suriin muli ang pinagbabatayang analisis. Ang payak na paghahambing sa estadistika ng
dalawang dibisyon, o bago at pagkatapos ng malaking reorganisasyon, ay maaaring humubog ng desisyon sa
resources nang ilang taon batay lang sa ingay o sa nakalilitong salik na walang kumontrol. Umiiral ang
paksang ito para gawing mas malabo ang pagkabigong iyon.

## Mga pangunahing prinsipyo

- **Karaniwang mas marami ang sinasabi ng median o percentile kaysa average.** Madalas nakakiling ang
  datos sa engineering dahil sa mga outlier na sinisipsip ng average pero hindi ng percentile.
- **Lumilikha ng maingay na numero ang maliliit na sample.** Malaki ang pag-ugoy ng porsiyentong
  kinalkula sa iilang pangyayari sa mga dahilang walang kinalaman sa tunay na pagbabago.
- **Palaging nalilinlang ang mga tao ng regression to the mean.** Ang di-karaniwang mabuti o masamang
  pagbasa ay karaniwang sinusundan ng mas normal, may interbensiyon man o wala.
- **Hindi sanhi ang korelasyon, at nasa lahat ng dako ang mga nakalilitong salik.** Ang dalawang sukatang
  sabay gumagalaw ay maaaring may nakatagong ikatlong sanhi sa halip na ang isa ang nagtutulak sa isa.
- **Mas mahusay ang [control chart](https://en.wikipedia.org/wiki/Control_chart) kaysa sa iisang
  paghahambing ng bago at pagkatapos.** Ang pagtanaw sa normal na saklaw ng pagbabago-bago ang
  nagpapakilala sa tunay na paglipat mula sa ingay.

## Mga rekomendasyon

### Gawing default ang median at percentile para sa nakakiling na datos

Halos laging nakakiling pakanan ang mga sukatang batay sa oras, lead time, oras ng pagbangon sa
insidente, latency ng tugon: karamihan ng halaga ay nagkukumpol sa mababa, may mahabang buntot ng
paminsan-minsang malalaking outlier. Ang average na hinihila ng buntot ay maaaring magpinta ng larawang
hindi hitsura ng anumang karaniwang kaso. Iulat ang **median** (gitnang halaga, kung saan kalahati ang
nasa itaas at kalahati ang nasa ibaba) kasama ang **ika-90** o **ika-95 percentile** (halaga kung saan
90% o 95% ng obserbasyon ang nasa ibaba), na magkasamang nagpapakita ng karaniwang kaso at ng
pinakamasamang buntot na talagang nararanasan ng team. Ipinapalagay ang kaugaliang ito ng paksa sa KPI
ng kapatid na aklat na `software-engineering-guide`, at ng bawat paksa sa sukatan ng paghahatid sa
Bahagi 2 ng aklat na ito.

### Alamin kung kailan masyadong maliit ang sample para pagkatiwalaan

Hindi makabuluhang senyales ang change failure rate na kinalkula sa tatlong deploy sa mabagal na linggo;
iisang pagpalya ang nagpapalipat ng porsiyento mula 0% tungo sa 33% magdamag sa mga dahilang maaaring
walang kinalaman sa tunay na panganib. Bago tumugon sa sukatang porsiyento, tingnan ang pinagbabatayang
bilang. Bilang praktikal na tuntunin, ituring na maingay at nangangailangan ng mas mahabang panahon ng
pagmamasid ang antas na kinalkula sa mas kaunti sa humigit-kumulang dalawampu hanggang tatlumpung
pangyayari, at sabihin ito nang hayag sa dashboard sa halip na iharap ang pabagu-bagong porsiyento ng
maliit na sample nang may kumpiyansang kapantay ng matatag na malaking sample.

### Bantayan ang regression to the mean bago bigyang-puri ang interbensiyon

Kung ang pinakamasamang linggo ng team sa insidente ay sinundan ng pansin ng pamunuan at ng pagbuti,
nakatutuksong ipagkaloob ang puri sa interbensiyon. Madalas, mangyayari pa rin ang bahagi ng pagbuti,
dahil ang di-karaniwang sukdulang pagbasa ay karaniwang sinusundan ng mas tipikal bilang purong
artipakto sa estadistika, ang tinatawag na **regression to the mean**. Magbantay laban dito sa paghahambing
sa mas mahabang batayang kasaysayan sa halip na sa iisang sukdulang punto na umagaw ng pansin, at maging
mapagpakumbaba tungkol sa kung gaano sa naobserbang pagbuti ang iuugnay sa tiyak na kilos.

### Hanapin ang mga nakalilitong salik bago angking sanhi ng kinalabasan ang sukatan

Kapag sabay gumagalaw ang dalawang sukatan, tumataas ang deployment frequency kasabay ng kasiyahan ng
customer, labanan ang biglang pag-angking sanhi ng isa ang isa bago isaalang-alang ang **nakalilitong
salik** (confounding variable): nakatagong ikatlong bagay na nagtutulak sa dalawa. Maaaring hiwalay na
pataasin ng paglunsad ng bagong feature ang dalas ng deploy (dahil sa mas maraming kasunod na ayos) at
ang kasiyahan (dahil sa feature mismo), nang walang sanhing ugnay ang dalawang sukatan. Bago iharap ang
korelasyon bilang ebidensiya ng sanhi, aktibong itanong kung ano pa ang nagbago sa parehong panahon na
makapagpapaliwanag sa dalawang paggalaw.

### Gumamit ng control chart, hindi iisang larawan ng bago at pagkatapos

Ipinaplot ng **control chart** ang sukatan sa paglipas ng panahon kasama ang hayag na normal na saklaw ng
pagbabago-bago, karaniwang mga banda sa paligid ng gitnang average. Sa gayon, naihihiwalay ang tunay na
paglipat, punto o tuluy-tuloy na serye sa labas ng normal na saklaw, mula sa karaniwang ingay na hindi
mapaghihiwalay ng iisang paghahambing ng bago at pagkatapos. Bago ideklarang "bumuti ang numero matapos
ang pagbabago", magplot ng sapat na datos sa kasaysayan para makita ang hitsura ng normal na
pagbabago-bago, at tingnan kung talagang nasa labas nito ang pagbasa matapos ang pagbabago.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Mga average | Simple, pamilyar, madaling kalkulahin | Binabaluktot ng outlier sa nakakiling na datos |
| Median at percentile | Matibay laban sa outlier, sabay ipinakikita ang karaniwang kaso at buntot | Bahagyang di-gaanong pamilyar sa di-teknikal na tagapakinig |
| Iisang paghahambing ng bago at pagkatapos | Mabilis, madaling maunawaan at iharap | Bulnerable sa regression to the mean at sa ingay |
| Control chart at mas mahabang batayan | Maaasahang naihihiwalay ang tunay na paglipat sa ingay | Kailangan ng mas maraming datos sa kasaysayan at paliwanag sa di-teknikal |

Ang pangunahing tensiyon ay **kasimplehan laban sa higpit**. Mas madaling kalkulahin at ipaliwanag ang
average at iisang paghahambing, kaya nangingibabaw sa kaswal na pag-uulat, pero sila rin ang dalawang
paraang pinakamalamang lumikha ng kumpiyansa pero maling kongklusyon sa maingay at nakakiling na datos
na nalilikha ng mga sukatan sa aklat. Lutasin ito sa paggawang default ng mas mahigpit na paraan, median,
percentile, control chart, sa anumang desisyong may tunay na bunga, at paglalaan ng mas simple sa mababa
ang nakataya at mapanuklas na pagtingin kung saan murang magkamali.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Alin sa mga tile ng aming dashboard ang nag-uulat ng average kung saan median o percentile ang
   magsasabi ng mas totoong kuwento?** Halos laging nakakiling ang sukatang batay sa oras, at maaaring
   mukhang ayos ang average habang iba ang kuwento ng karaniwang kaso o ng buntot. I-audit ang mga tile
   na batay sa oras para sa pamalit na ito.

2. **Gaano kaliit ang sample sa likod ng aming mga sukatang porsiyento, at pareho ba ang kumpiyansa namin
   sa sampung pangyayari at sa isang libo?** Inaanyayahan ng pabagu-bagong antas ng maliit na sample na
   iniharap nang walang bilang ang sobrang pagtugon sa ingay. Tingnan ang change failure rate at mga
   katulad na tile.

3. **May binigyan ba kami ng puri na interbensiyon sa pagbuting lilikhain din sana ng regression to the
   mean?** Isa ito sa pinakamadaling pagkakamali at pinakamahirap mapansin pagkatapos, dahil totoo namang
   naganap ang interbensiyon at pagbuti sa ganoong pagkakasunod. Balikan ang kamakailang kuwentong "naayos
   namin" at tapat na itanong kung sapat ba ang haba ng batayan para maalis ito.

4. **Saan kami nagpalagay na sanhi ng isang sukatan ang isa nang hindi sinusuri ang nakalilitong salik?**
   Karaniwan ang dalawang bagay na sabay gumagalaw; mas malakas na angkin ang pagiging sanhi na
   nangangailangan ng higit na ebidensiya. Pumili ng korelasyong pinaniniwalaan ng team at subukang
   pangalanan ang kapani-paniwalang salik na magpapaliwanag nang walang sanhing ugnay.

5. **Sapat ba ang aming datos sa kasaysayan para malaman ang normal na pagbabago-bago ng pinakamahalagang
   sukatan, o iisang punto ang inihahambing namin?** Kung walang pakiramdam sa normal na saklaw, nakakaba
   o nakapapanatag ang anumang pagbasa depende sa lagay ng loob at hindi sa ebidensiya. Talakayin kung
   naiplot na ba bilang control chart ang pinakabinabantayan.

6. **Paano namin kasalukuyang ipinararating ang kawalang-katiyakan sa di-teknikal na stakeholder, at
   nagpapahiwatig ba ang dashboard ng higit na katumpakan kaysa sinusuportahan ng datos?** Ang tsart na
   walang pahiwatig ng normal na pagbabago-bago o laki ng sample ay maaaring magpasobra ng tugon sa ingay
   o, kasindalas, magpabalewala ng tunay na senyales. Talakayin kung paano ito maipararating nang tapat
   nang hindi nagiging di-mabasa.

## Pananaw ayon sa sektor

**Startup.** Halos saanman ay maliit ang sample ng maliliit na team, kaya palaging mahalaga ang pag-iingat
ng paksang ito sa maliit na sample. Labanan ang matitibay na kongklusyon mula sa iisang masama o
napakagandang linggo; sa iilang punto ng datos, ang tapat na sagot sa "takbo ba ito" ay madalas "hindi pa
namin alam".

**Maliit na negosyo.** Madalas average at paghahambing ng iisang panahon ang default ng built-in na
dashboard ng mga yaring tool dahil pinakasimpleng kalkulahin at ipakita. Kung pinapayagan ng tool,
lumipat sa median para sa sukatang batay sa oras, at magduda sa anumang pamagat na "tumaas ng 40% ngayong
buwan" na kinalkula sa maliit na bilang.

**Malaking organisasyon.** Naiuukit sa mga desisyon sa resources at reorganisasyon na nakaaapekto sa
daan-daang tao ang pagkakamali sa estadistika sa ganitong lawak. Mamuhunan sa mga analyst o nakapaloob na
data practitioner na makabubuo ng tamang control chart at makasusuri ng nakalilitong salik bago iharap sa
pamunuan bilang tiyak na katotohanan ang paghahambing ng mga yunit o bago at pagkatapos ng malaking
pagbabago.

**Pamahalaan.** Maaaring may malaking bunga sa totoong mundo ang payak na paghahambing sa estadistika na
nagpapakain sa pampublikong ulat o katwiran sa badyet, at inaanyayahan ang mismong pagsisiyasat na
naglalantad sa publiko ng pabayang analisis. Ilapat ang mas mahigpit na paraan, control chart,
dokumentadong laki ng sample, pagsusuri sa nakalilitong salik, bilang tuluy-tuloy na gawi sa anumang
inilalathala sa labas, hindi paminsan-minsang pagsisikap.

## Mga halimbawa

**Malaking organisasyon.** Ipinagdiwang ng pamunuan ng isang kompanya ng software ang 25% na pagbuti sa
change failure rate isang buwan matapos ilunsad ang bagong patakaran sa code review, at direktang
ipinagkaloob ang puri sa patakaran. Sa masusing pagtingin, di-karaniwang masama pala ang buwang "bago",
dahil sa migrasyon ng isang team na nagkaproblema, at wala pang tatlumpung deploy sa buong kompanya ang
sample sa dalawang buwan. Ipinakita ng control chart na may labindalawang buwang kasaysayan na pasok sa
normal na pagbabago-bago ang bagong pagbasa, hindi tunay na hakbang na pagbabago, at ang tunay na epekto
ng patakaran, bagaman totoo, ay higit na mas maliit kaysa sa ipinahiwatig ng pangunahing numero.

**Pamahalaan.** Nag-ulat ang isang ahensiya ng pampublikong transportasyon ng malaking taunang pagbuti sa
pagiging nasa oras para sa bagong digital na sistema ng iskedyul, sa paghahambing ng iisang quarter na
"bago" sa iisang quarter na "pagkatapos". Natuklasan ng independiyenteng pagsusuri na tumapat ang
quarter na "bago" sa di-kaugnay na pagsasara dahil sa konstruksiyon na nagpababa ng pagganap sa buong
network, at ipinakita ng mas mahabang batayan na bumabawi na ang pagiging nasa oras bago pa ilunsad ang
bagong sistema. Gumamit ang binagong ulat ng ahensiya ng buong control chart ng ilang taon at iniugnay sa
bagong sistema ang mas katamtaman, pero mas naipagtatanggol, na pagbuti.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng kaalamang estadistikal ay naiwasang maling direksiyon: ang organisasyong tamang nag-uugnay
ng pagbuti, o tamang kumikilala sa ingay bilang ingay, ay gumugugol ng susunod na pamumuhunan kung saan
talagang makatutulong sa halip na humabol sa multong epekto. Karaniwan ang halimbawa sa itaas: ang
kompanyang naniniwalang patakaran sa review lang ang nagtulak ng 25% na pagbuti ay maaaring magkulang ng
pamumuhunan sa iba pang tunay na nag-ambag, o magpalabis sa halaga ng patakaran sa paraang lumilinlang
sa mga susunod na desisyon.

Karamihan sa kabuuang gastos ng higpit sa estadistika ay pagbabago ng kaugalian at hindi bagong tool:
pagpili ng median kaysa average, pagtingin sa laki ng sample bago tumugon, pagplot ng mas mahabang
batayan bago magdeklara ng tagumpay. Mura gawing kaugalian ang mga ito at pinipigilan ang higit na mas
malaki at mas mahirap mapansing gastos ng mga desisyong nakabatay sa kumpiyansa pero maling kongklusyon.

## Mga anti-pattern at patibong

- **Pag-uulat ng average sa nakakiling na datos sa oras:** itinatago ang karaniwang kaso at ang buntot sa
  likod ng iisang mapanlinlang na numero.
- **Pagtugon sa porsiyentong walang nakikitang laki ng sample:** itinuturing ang ingay mula sa iilang
  pangyayari na matatag at makabuluhang takbo.
- **Pagbibigay-puri sa interbensiyon nang hindi inaalis ang regression to the mean:** karaniwan, madaling
  magawa, at mahirap mapansing pagkakamali.
- **Pag-angkin ng sanhi mula sa korelasyon nang walang pagsasaalang-alang sa nakalilitong salik:**
  labis sa talagang sinusuportahan ng datos.
- **Paghahambing ng iisang bago at pagkatapos sa halip na magplot ng mas mahabang batayan:** hindi
  mapaghihiwalay ang tunay na paglipat sa karaniwang pagbabago-bago.
- **Pagpapahiwatig ng higit na katumpakan sa ulat sa pamunuan kaysa sinusuportahan ng datos:** nag-aanyaya
  ng sobrang pagtugon sa ingay o pagbalewala sa tunay na senyales.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Iniuulat ang mga sukatan bilang payak na average at iisang larawan ng bago at
  pagkatapos nang walang pansin sa laki ng sample, pagkakiling, o pagbabago-bago ng batayan.
- **Antas 2, Pagpapaunlad:** Impormal na naglalapat ng median o percentile ang ilang analyst, pero walang
  pare-parehong gawi sa organisasyon at bihirang suriin ang nakalilitong salik.
- **Antas 3, Pag-iistandardisa:** Median at percentile ang default sa nakakiling na sukatang batay sa oras;
  ipinakikita ang laki ng sample kasabay ng porsiyento sa buong organisasyon.
- **Antas 4, Pamamahala:** Pamantayan ang control chart na may batayang kasaysayan sa anumang angkin ng
  tunay na paglipat; aktibong isinasaalang-alang ang nakalilitong salik bago mag-angkin ng sanhi.
- **Antas 5, Pag-oorkestra:** Nakapaloob sa mismong tooling ang higpit, default na nagpapakita ng percentile
  at control band ang dashboard, at maipakikita ng organisasyon na naitama ang isang nakaraang desisyon dahil
  nahuli ang payak na pagbasa bago nito hinubog ang estratehiya.

## Mga ideyang pag-uusapan

1. Alin sa kasalukuyang pamagat ng aming dashboard ang magmumukhang iba kung papalitan ng median ang average?
2. May binago ba kaming desisyon dahil ang porsiyento pala ay batay sa mas maliit na sample kaysa sa akala?
3. Aling kamakailang kuwentong "pinabuti namin ang sukatang ito" ang dapat suriin muli para sa regression to the mean?
4. Saan maaaring magkaugnay ang dalawa naming sukatan dahil sa nakatagong ikatlong sanhi sa halip na ang isa ang nagtutulak sa isa?
5. Nagpapakita ba ang pinakamahalaga naming tsart ng normal na saklaw ng pagbabago-bago, o iisang linya ng takbo lang?

## Mahahalagang punto

- Piliin ang **median at percentile** kaysa average sa nakakiling na sukatang batay sa oras.
- Ituring na maingay ang **porsiyento mula sa maliit na sample**, at sabihin ito nang hayag sa halip na
  tumugon dito na parang matatag na takbo.
- Bantayan ang **regression to the mean** bago bigyang-puri ang interbensiyon sa pagbuting sumunod sa
  di-karaniwang masamang pagbasa.
- **Hindi sanhi ang korelasyon**; aktibong hanapin ang nakalilitong salik bago mag-angkin ng sanhi.
- Gumamit ng **control chart na may tunay na batayang kasaysayan**, hindi iisang larawan ng bago at
  pagkatapos, para mapaghiwalay ang tunay na paglipat sa karaniwang ingay.

## Mga sanggunian at karagdagang babasahin

- *The Signal and the Noise*, by Nate Silver (paghihiwalay ng tunay na senyales sa ingay sa di-perpektong
  datos).
- *How to Measure Anything*, by Douglas W. Hubbard (pangangatwirang estadistikal para sa pagsukat sa
  organisasyon).
- *Understanding Variation: The Key to Managing Chaos*, by Donald J.
  Wheeler (control chart at ang pagkakaiba ng karaniwang sanhi at espesyal na sanhi ng pagbabago-bago).
- *Thinking, Fast and Slow*, by Daniel Kahneman (mga pagkiling ng isip kasama ang regression to the mean at
  ang ilusyon ng salaysay ng sanhi).
- *The Visual Display of Quantitative Information*, by Edward R. Tufte
  (tapat at may mataas na integridad na presentasyon ng datos na kuwantitatibo).
