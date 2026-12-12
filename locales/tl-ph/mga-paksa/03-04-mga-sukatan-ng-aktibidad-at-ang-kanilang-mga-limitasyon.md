# 3.4 Mga sukatan ng aktibidad at ang kanilang mga limitasyon

## Pangkalahatang-ideya at motibasyon

Ang **aktibidad**, ang A sa SPACE (paksa 3.1), ay bumibilang ng dami ng gawaing engineering na maoobserba mula sa
telemetry ng sistema: commit, binuksang pull request, nabagong linya ng code, iniwang komento sa review. Ito ang
pinakamadaling sukatin na dimensiyon ng SPACE, dahil awtomatiko nang naitatala ang bawat pangyayaring ito ng mga
tool na araw-araw ginagamit ng mga engineering team, at ang mismong dali ng pagsukat ang gumagawa rito bilang
pinakamapanganib na labis na timbangin. Tunay at lehitimong senyales ang aktibidad kapag maingat na ginamit. Kapag
ginamit na nag-iisang kinatawan ng pagiging produktibo, ito ang pinakani-game at pinakamapanlinlang na pamilya ng
sukatan sa buong kasaysayan ng pagsukat sa [software engineering](https://en.wikipedia.org/wiki/Software_engineering).

Ang ubod na problema ay galaw, hindi halaga, ang sinusukat ng aktibidad. Hindi pinaghihiwalay ng bilang ng commit
ang commit na eleganteng lumutas ng mahirap na problema at ang commit na naghati ng isang makabuluhang pagbabago sa
lima para magmukhang mas produktibo (ang paggi-game sa pamamalit ng paksa 1.2, direktang inilapat dito).
Ginagantimpalaan ng nabagong linya ng code ang kaligoyan kaysa sa higit na mahalagang kasanayan ng pagbura ng
di-kailangang code. Ang inhinyerong gumugol ng buong araw sa malalim at walang-abalang pag-iisip bago sumulat ng
sampung elegante at mahusay na nasubok na linya ay mukhang di-gaanong "aktibo" sa mga sukatang ito kaysa sa
nagko-commit ng mababaw at di-na-review na pagbabago tuwing dalawampung minuto, kahit madalas higit na mas maraming
tunay na halaga ang nililikha ng una.

Sa malalaking team, palagi at mahusay na nakadokumento ang tuksong gamitin ang mga sukatan ng aktibidad sa
ebalwasyon ng indibidwal, dahil madaling iugnay ang aktibidad sa tiyak na tao at awtomatikong kalkulahin, hindi
gaya ng mas mahirap at mas tapat na senyales sa ibang dimensiyon ng SPACE. Umiiral ang paksang ito para pangalanan
ang tuksong iyon at bigyan ang mga team ng wika at ebidensiya para labanan ito, dahil kapag nagsimulang iranggo ng
organisasyon ang mga inhinyero ayon sa bilang ng commit o linya ng code, mahusay na nakadokumento at mahirap
baligtarin ang pinsala sa pagtutulungan, kalidad ng code, at moral.

## Mga pangunahing prinsipyo

- **Galaw, hindi halaga, ang sinusukat ng aktibidad.** Lehitimong senyales ito ng konteksto, hindi kailanman
  nag-iisang kinatawan ng pagiging produktibo.
- **Ito ang pinakaabusadong pamilya ng sukatan sa kasaysayan ng pagsukat sa software engineering.** Ituring na
  babala, hindi pagkakataon, ang kasaysayang iyon.
- **Halos laging nakasasama ang pagraranggo ng indibidwal ayon sa aktibidad.** Pinipinsala ang pagtutulungan,
  ginagantimpalaan ang nakikitang pagkaabalang walang saysay, at halos agad na nag-aanyaya ng paggi-game.
- **Pinakakapaki-pakinabang ang datos ng aktibidad kapag pinagsama, bilang konteksto sa ibang dimensiyon,** hindi
  bilang hiwalay na senyales tungkol sa iisang tao o team.
- **Madalas mukhang tahimik sa dashboard ng aktibidad ang malalim at mahalagang gawa.** Istruktural na nakakiling
  ang pamilyang ito laban sa mismong uri ng pag-iisip na lumilikha ng pinakamahusay na kinalabasan.

## Mga rekomendasyon

### Huwag kailanman iranggo o suriin ang indibidwal ayon sa payak na bilang ng aktibidad

Ito ang pinakamahigpit at pinakamahalagang tuntunin ng paksang ito. Hindi dapat lumitaw ang bilang ng commit, linya
ng code, at bilang ng pull request sa pagsusuri ng pagganap ng indibidwal, paghahambing na ranggo, o anumang
kontekstong nakasalalay sa numero ang sahod, katayuan, o reputasyon ng inhinyero. Direktang sumusunod ito sa
prinsipyo ng pagkalantad sa insentibo ng paksa 1.2: sa sandaling maging sukatang may insentibo sa indibidwal ang
aktibidad, halos agad na sumusunod ang paggi-game, at ang resultang asal, pagpapalaman ng commit, paghati ng
pagbabago nang walang saysay, pag-iwas sa malalim at di-kaakit-akit na gawang kakaunti ang nakikitang pangyayari, ay
aktibong nakasasama sa organisasyon.

### Gamitin ang datos ng aktibidad nang pinagsama, bilang konteksto, hindi hatol

Nagiging tunay na kapaki-pakinabang ang datos ng aktibidad kapag pinagsama sa antas ng team at binasa kasabay ng
ibang dimensiyon ng SPACE: ang matinding pagbaba ng aktibidad sa commit ng team na tumapat sa pagtaas ng kasiyahan
ay maaaring nagpapahiwatig na sa wakas ay nagkaroon ng puwang ang team para mag-isip nang malalim at magbayad ng
teknikal na utang, positibong padron at hindi negatibo. Kapag mag-isang binasa, nakaaalarma ang parehong pagbaba.
Ang konteksto ng ibang dimensiyon ang nagpapagawa sa datos ng aktibidad na mabigyang-kahulugan sa halip na
manlinlang.

### Piliin ang mga senyales ng aktibidad na malapit sa kalidad kaysa sa payak na dami

Kung kapaki-pakinabang man ang datos ng aktibidad, piliin ang mga senyales na iniakma sa kalidad kaysa sa payak na
bilang: laki ng pull request kaugnay ng lalim ng review (paksa 2.9), o ang ratio ng bagong code sa inalis, na
naglalantad kung nag-iipon ng kasalimuotan ang team o aktibong nagpapasimple. Datos pa rin ito ng aktibidad pero
lumalaban sa pinakamagaspang na paggi-game na inaanyayahan ng payak na bilang.

### Bantayan lalo ang padron ng paggi-game sa pamamalit sa datos ng aktibidad

Ang pinakakaraniwang paraan ng paggi-game sa mga sukatan ng aktibidad ay mismong padron ng pamamalit ng paksa 1.2:
paghati ng tunay na makabuluhang gawa sa maraming maliit at walang saysay na pangyayari para palobohin ang bilang.
Kung tumataas ang dalas ng commit o pull request habang matinding bumababa ang kasalimuotan o laki ng pagbabago,
siyasatin bago bigyang-puri ang tunay na pagbuti sa pagiging produktibo, gamit ang parehong disiplina sa diagnosis
na inirerekomenda ng paksa 2.10 para sa deployment frequency.

### Hayag na pangalanan at pahinain ang teatro ng aktibidad

Ang **teatro ng aktibidad** (activity theater) ay gawang ginagawa, sadya man o hindi, pangunahin dahil nakikita at
nabibilang kaysa sa dahil mahalaga: madalas na maliliit na commit, kapansin-pansing aktibidad sa gabi, o nakikitang
pagkaabala sa mga pinagsasaluhang channel. Ang hayag na pagpapangalan ng padrong ito sa team, at pagiging hayag na
hindi ginagamit ng pamunuan ang payak na aktibidad para husgahan ang ambag, ay nag-aalis ng malaking bahagi ng
insentibo nito sa simula pa lang.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Pagraranggo ng indibidwal ayon sa aktibidad | Simple, madaling kalkulahin, parang direktang maikikilos | Halos agad na ni-game; pinipinsala ang pagtutulungan at moral; maling bagay ang sinusukat |
| Walang anumang pagsukat ng aktibidad | Lubos na naiiwasan ang panganib ng maling gamit | Nawawala ang tunay na kapaki-pakinabang na senyales ng konteksto sa pagkita ng padron sa team |
| Pinagsamang aktibidad sa antas ng team, binasa sa konteksto | Kapaki-pakinabang na konteksto nang walang panganib sa indibidwal | Kailangan ng disiplina na basahin kasabay ng ibang dimensiyon |
| Mga senyales ng aktibidad na iniakma sa kalidad | Lumalaban sa pinakamagaspang na paggi-game | Mas masalimuot kalkulahin at ipaliwanag kaysa simpleng bilang |

Ang pangunahing tensiyon ay **pakinabang laban sa panganib ng maling gamit**. Ang datos ng aktibidad, kapag maingat
na binasa nang pinagsama at may konteksto, ay tunay na kapaki-pakinabang sa pagkita ng padron gaya ng di-napananatiling
tulin o team na tahimik na nagkakapuwang para sa teknikal na utang. Ang parehong datos, na ginamit na scorecard ng
indibidwal, ay halos pare-parehong nakasasama. Lutasin ito hindi sa tuluyang pag-iwas sa datos ng aktibidad kundi sa
pagtatayo ng mahigpit na tuntunin ng organisasyon laban sa gamit sa indibidwal, habang pinahihintulutan at
hinihikayat pa ang mapag-isip at may-kontekstong gamit sa antas ng team.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **May sinuri na ba sa aming organisasyon, pormal man o impormal, gamit ang payak na bilang ng aktibidad gaya ng
   commit o linya ng code?** Itanong nang diretso at maging handa sa di-komportable pero kailangang sagot; madalas
   tahimik na nangyayari ang maling gamit na ito, sa pahapyaw na komento ng manager, nang hindi kailanman nagiging
   opisyal na patakaran.

2. **Ano ang magiging hitsura ng teatro ng aktibidad sa aming team, at nakakita na ba kami ng mga tanda?** Ang
   pagpapangalan ng tiyak at kapani-paniwalang anyo sa sariling team ay nagpapadali nang husto sa pagkilala kapag
   nagsimulang mangyari.

3. **Kapag gumalaw ang datos ng aktibidad ng team, binibigyang-kahulugan ba namin ito kasabay ng ibang dimensiyon
   ng SPACE, o mag-isa?** Nakababahala ang pagbaba ng aktibidad kapag mag-isang binasa; ang parehong pagbaba kasabay
   ng pagbuti sa kasiyahan o pagganap ay maaaring mukhang tunay na positibong padron. Tingnan ang aktuwal na gawi
   laban sa pagkakaibang ito.

4. **Nakakita na ba kami ng pagtaas ng dalas ng commit o pull request na may kasamang lumiliit na karaniwang laki ng
   pagbabago, na nagpapahiwatig ng walang-saysay na paghati sa halip na tunay na pagbuti?** Kunin ang tunay na datos
   at tingnan ang padrong ito ng paggi-game sa pamamalit.

5. **Paano namin pinag-uusapan ngayon kung "sino ang pinakamalaki ang ambag" sa team, at tahimik bang sumasandal ang
   usapang iyon sa datos ng aktibidad kahit walang pormal na sukatan?** Maaaring hubugin ng impormal at di-nasukat
   na pagkiling sa nakikitang pagkaabala ang pananaw at gantimpala kahit walang hayag na patakarang batay sa
   aktibidad; ilabas ito nang tapat.

6. **Ano ang hitsura sa aming team ng tunay na mahalaga pero tahimik na gawa, malalim na pag-iisip, maingat na
   disenyo, pagtuturo, at paano namin tinitiyak na kinikilala ito kahit kakaunti ang nakikitang datos ng
   aktibidad?** Ito ang positibong kapareha ng mga naunang tanong: ang pagpapangalan ng mabuti at tahimik na gawa ay
   tumutulong para hindi ito makaligtaan pabor sa mas maingay at mas nabibilang.

## Pananaw ayon sa sektor

**Startup.** Sa maliit at matalik na nagtutulungang team, karaniwang nakikita ang datos ng aktibidad kahit walang
dashboard, at mas malabo ang panganib ng pagraranggo ng indibidwal dahil alam na ng lahat ang ginagawa ng isa't isa.
Ang panganib ay ang tagapagtatag na di-namamalayang kumikiling sa nakikitang "abalang" asal sa maagang desisyon sa
pagkuha o equity.

**Maliit na negosyo.** Ayos lang sulyapan ang datos ng aktibidad mula sa umiiral na tool para sa pangkalahatang
pakiramdam ng throughput ng team, pero labanan ang paggamit nito para direktang paghambingin ang mga kasapi; madalas
nakatipon ang tunay na halaga ng maliit na team sa iilang taong gumagawa ng tahimik at mataas-ang-pakinabang na gawa
na sistematikong minamaliit ng tanaw ng bilang ng commit.

**Malaking organisasyon.** Dito pinakamalakas at pinakamapinsala ang tuksong magranggo ng indibidwal, dahil datos ng
aktibidad ang pinakamadaling senyales na kunin para sa prosesong pagsusuri ng libo-libong inhinyero, at totoo ang
presyong maghanap ng *kahit anong* mabibilang na input. Bumuo ng hayag, ipinaalam, at ipinatutupad na patakaran laban
sa pagraranggo ayon sa aktibidad, at pana-panahong i-audit ang gawi sa pagsusuri ng pagganap para tiyaking sinusunod
talaga sa praktika at hindi lang nakasaad.

**Pamahalaan.** Nakatutuksong banggitin ang sukatan ng aktibidad sa pampublikong ulat bilang patunay ng pagiging
produktibo ("sampung libong commit ngayong taon"), pero halos walang saysay ang ganitong pamagat at maaaring
mag-anyaya ng mismong maling pagsisiyasat kapag itinuro ng marunong na tagasuri na walang sinasabi ang payak na
aktibidad tungkol sa kinalabasan. Iulat sa halip ang datos ng kinalabasan at pagganap (paksa 3.3), at iwasan ang
bilang ng aktibidad sa anumang komunikasyong nakaharap sa labas.

## Mga halimbawa

**Malaking organisasyon.** Nang walang pormal na patakaran, nagsimulang impormal na banggitin ng pamunuan ng
engineering ng isang kompanya ng software ang datos ng dalas ng commit ng indibidwal sa mga usapan sa promosyon.
Natuklasan ng panloob na pagsusuri, na udyok ng di-kaugnay na proyekto sa pagsusuri ng pag-alis, na ang mga
inhinyerong gumagawa sa pinakamasalimuot at pinakamahalagang sistema, na nangangailangan ng mahahabang panahon ng
maingat na disenyo bago sumulat ng code, ay may sistematikong mas mababang bilang ng commit kaysa sa mga nasa mas
simple at paunti-unting sistema, at tahimik silang napapasama sa usapan sa promosyon dahil dito. Naglabas ang pamunuan
ng hayag at ipinaalam na patakarang nagbabawal sa pagbanggit ng bilang ng aktibidad sa usapan sa pagganap at
promosyon, at inilipat ang ebidensiya sa promosyon sa maraming-senyales na paraan ng pagganap ng paksa 3.3.

**Pamahalaan.** Sa presyong patunayan ang pagiging produktibo sa komiteng tagapagbantay sa lehislatura, unang
iminungkahi ng isang ahensiya ng digital na serbisyo na iulat ang kabuuang commit at linya ng code na naisulat sa
programa bilang patunay ng naihatid na halaga. Tumutol ang isang panloob na teknikal na tagapayo, tamang
sinasabing inaanyayahan ng balangkas na iyon ang mismong maling pagsisiyasat, dahil madaling ituro ng kasapi ng
komite na marunong sa teknolohiya na walang sinasabi ang payak na dami ng code kung gumana o mahalaga ito. Sa halip,
gumamit ang binagong ulat ng mga sukatan ng kinalabasan (paksa 5.3): pagbawas ng maling iniulat ng mamamayan at
pagtaas ng matagumpay na self-service, na higit na mas nakatagal sa pagtatanong ng komite kaysa sa mga numero ng
aktibidad.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng tamang paggamit sa mga sukatan ng aktibidad, bilang konteksto at hindi scorecard ng indibidwal, ay
naiwasang pinsala: ang mga organisasyong nagraranggo ng inhinyero ayon sa aktibidad ay maaasahang nakakakita ng
paggi-game, nabawasang pagtutulungan (pinoprotektahan ng inhinyero ang sariling nakikitang output sa halip na
tumulong sa kasama), at sistematikong pagkiling laban sa malalim at mataas-ang-pakinabang na gawa na madalas lumikha
ng pinakamaraming halaga habang pinakakaunti ang nakikitang aktibidad. Talagang mahirap at mabagal baligtarin ang
pinsala kapag nakaugat na sa kultura ng pagsusuri.

Karamihan ng kabuuang gastos ng pag-iwas sa patibong ay disiplina ng organisasyon: hayag na patakaran, pare-parehong
ipinatutupad, laban sa pagraranggo ayon sa aktibidad, at pangakong mamuhunan sa mas mahirap at mas tapat na pagsukat
ng pagganap ng paksa 3.3. Mas mura ang disiplinang iyon kaysa sa mga nailihis na desisyon sa promosyon, nasirang
pagtutulungan, at paggi-game na maaasahang nililikha ng mga sukatan ng aktibidad ng indibidwal sa paglipas ng panahon.

## Mga anti-pattern at patibong

- **Pagraranggo ng indibidwal ayon sa bilang ng commit o linya ng code:** ang pinakamapinsala at
  pinakakaraniwang maling gamit sa kasaysayan ng buong aklat na ito.
- **Teatro ng aktibidad:** gawang pangunahin para makita kaysa sa halaga, lubos na inaasahang tugon sa ebalwasyong
  batay sa aktibidad.
- **Pagbasa sa pagbaba ng aktibidad ng team nang mag-isa, nang hindi tinitingnan ang ibang dimensiyon ng SPACE:**
  maaaring mapagkamalang nakababahala ang tunay na positibong padron.
- **Pagbanggit ng payak na bilang ng aktibidad sa komunikasyong panlabas o sa pamunuan:** nag-aanyaya ng mismong
  maling pagsisiyasat at kaunti ang sinasabi tungkol sa halaga.
- **Sistematikong pagmamaliit sa malalim at maingat na gawang kakaunti ang nakikitang pangyayari:** istruktural na
  pagkiling na nakatanim sa buong pamilyang ito.
- **Impormal at walang-patakarang pagkiling sa aktibidad na pumapasok sa usapan sa promosyon o pagsusuri:**
  mapinsala kahit walang opisyal na sukatan.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Ginagamit ang mga sukatan ng aktibidad, pormal man o impormal, para suriin o iranggo ang
  indibidwal, nang walang kamalayan sa panganib.
- **Antas 2, Pagpapaunlad:** May kaunting kamalayan sa panganib, pero walang hayag na patakarang pumipigil sa datos
  ng aktibidad na impormal na makaimpluwensiya sa pagsusuri o promosyon.
- **Antas 3, Pag-iistandardisa:** May hayag at ipinaalam na patakaran sa buong organisasyon na nagbabawal sa
  pagraranggo ayon sa aktibidad, at pinagsama at may kontekstong antas ng team lang ginagamit ang datos.
- **Antas 4, Pamamahala:** Pana-panahong ina-audit ang gawi sa pagsusuri at promosyon para tiyaking sinusunod, at
  pumapalit ang mga senyales na iniakma sa kalidad sa payak na bilang kung ginagamit man.
- **Antas 5, Pag-oorkestra:** Kitang inilipat ng organisasyon ang kultura ng ebalwasyon mula sa aktibidad tungo sa
  maraming-senyales na paraan ng paksa 3.3, na may nakikitang pagbuti sa pagtutulungan at nabawasang paggi-game.

## Mga ideyang pag-uusapan

1. May nakaramdam na ba rito na sinuri siya, kahit impormal, ayon sa kung gaano "kaabala" ang hitsura ng aktibidad?
2. Ano ang magiging hitsura ng teatro ng aktibidad sa aming team?
3. May hayag at nakasulat ba kaming patakaran laban sa pagraranggo ayon sa aktibidad, at sinusunod ba talaga?
4. Aling tahimik at mataas-ang-halagang gawa sa aming team ang pinakakaunti ang nakikitang datos ng aktibidad?
5. Paano namin muling ididisenyo ang ebidensiya sa pagsusuri ng pagganap para lubos na alisin ang bilang ng aktibidad?

## Mahahalagang punto

- Galaw, **hindi halaga**, ang sinusukat ng aktibidad; ito ang pinakaabusadong pamilya ng sukatan sa software
  engineering.
- **Huwag kailanman iranggo o suriin ang indibidwal** ayon sa payak na bilang ng aktibidad; ito ang pinakamahigpit at
  pinakamahalagang tuntunin ng paksa.
- Gamitin ang datos ng aktibidad **nang pinagsama, bilang konteksto** sa ibang dimensiyon ng SPACE, hindi kailanman
  hiwalay na hatol.
- Bantayan lalo ang **teatro ng aktibidad** at ang **padron ng paggi-game sa pamamalit** (paksa 1.2) sa pamilyang
  ito.
- Madalas lumilikha ng **pinakakaunting nakikitang datos** ang malalim at mataas-ang-halagang gawa; protektahan ito
  laban sa sistematikong pagmamaliit.

## Mga sanggunian at karagdagang babasahin

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021).
- *Peopleware: Productive Projects and Teams*, by Tom DeMarco and Timothy
  Lister (ang kaso laban sa pagsukat ng inhinyero sa nakikitang pagkaabala).
- *Deep Work: Rules for Focused Success in a Distracted World*, by Cal
  Newport (ang halaga ng tahimik at walang-abalang gawa na sistematikong kulang ang bilang sa mga sukatan ng
  aktibidad).
- *The Tyranny of Metrics*, by Jerry Z. Muller (ang pagkahumaling sa sukatan at ang gastos, direktang nalalapat sa
  ebalwasyong batay sa aktibidad).
