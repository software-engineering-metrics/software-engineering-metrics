# 7.3 Mga panganib ng paglobo ng sukatan at paglabnaw ng kalidad

## Pangkalahatang-ideya at motibasyon

Direkta at tiyak na pinangangalanan ng paksang ito ang dalawang paraan ng pagpalya na binalaan ng paksa 7.1 na kailangang
bantayan ng buong balangkas ng aklat habang nagiging karaniwang gawi ang pagbuong tinutulungan ng AI: **paglobo ng sukatan**,
mga numerong tumataas nang walang katumbas na tunay na halaga, at **paglabnaw ng kalidad**, unti-unting pagkaagnas ng kalidad
ng code na nauunahan ang kasalukuyang kakayahan ng industriya na matuklasan ito sa umiiral na gawi sa review at pagsubok. Hindi
ito mga bagong kategorya ng panganib na hindi pa napapangalanan ng aklat, ang paglobo ng sukatan ay ang batas ni Goodhart ng
paksa 1.2 at ang paggi-game sa pamamalit ng paksa 1.2 na inilapat sa malawak na lawak, at ang paglabnaw ng kalidad ay ang
puwang ng coverage at bisa ng paksa 4.2 at ang usapin sa nakalulusot na depekto ng paksa 5.1, kapwa pinatindi. Ang bago ay ang
bilis at lawak ng kakayahan ng generative AI na likhain nang sabay ang dalawang paraan ng pagpalya, mas mabilis kaysa kayang
saluhin ng karamihan ng umiiral na guardrail ng organisasyon.

Banayad ang tiyak na mekanismong inaalala ng paksang ito: napakadalas mukhang tama ang code na gawa ng AI. Sumusunod ito sa
pamilyar na idioma, gumagamit ng kapani-paniwalang pangalan ng variable, at higit na maaasahang pumapasa sa mababaw na basa
kaysa sa talagang pabayang code na gawa ng tao, mismo dahil sinanay ito sa napakalaking koleksiyon ng code na mukhang tama.
Ginagawa nitong mas mahirap mahuli ng taong tagasuri ang depektong gawa ng AI sa uri ng review na pagtutugma ng padron at
mukha-bang-tama na nakahuhuli ng maraming bug na ipinasok ng tao, dahil ang bersiyong gawa ng AI ay partikular na
in-optimize, sa estadistikong diwa, na magmukhang tama, tama man ito o hindi.

Sa malalaking team, nagkakapatong sa lawak ang mga panganib ng paksang ito sa paraang dapat ikabahala partikular ng malalaking
organisasyon at pamahalaan: ang paglobo ng sukatan sa dose-dosenang team nang sabay ay maaaring lumikha ng huwad na senyales ng
pinabuting pagiging produktibo sa buong organisasyon na matagal at masusing pagsusuri bago makalas, mismong ipinakita ng
halimbawa sa financial technology ng paksa 7.1. Higit pang seryoso ang paglabnaw ng kalidad na nauunahan ang kakayahang
matuklasan sa mga kontekstong kinokontrol ng regulasyon, kritikal sa kaligtasan, o tiwala ng publiko, kung saan may bunga ang
di-natuklasang depektong umabot sa production na lampas sa agarang usapin sa engineering.

## Mga pangunahing prinsipyo

- **Pinatinding bersiyon ng mga panganib na napangalanan na ng aklat ang paglobo ng sukatan at paglabnaw ng kalidad**, hindi
  lubos na bagong kategorya; nalalapat pa rin ang umiiral na guardrail, pero kailangang magsikap nang higit.
- **Dahil sa "mukhang tama" na katangian ng code na gawa ng AI, partikular na mas mahirap itong mahuli ng review na pagtutugma
  ng padron ng tao.** Naiibang panganib ito sa karaniwang pagkakamali ng tao.
- **Maaaring maunahan ng bilis ng pagbabagong ito ang kakayahan ng organisasyong iangkop ang guardrail**, na lumilikha ng
  tunay at takdang-panahong puwang ng pagkalantad.
- **Mahalaga pa rin ang umiiral na sukatan ng kalidad (Bahagi 4) pero maaaring kailangan ng muling pagkakalibre**, hindi
  pamalit, dahil sa bagong profile ng panganib.
- **Kailangan ng sadyang pamumuhunan ang mismong kakayahang matuklasan**, dahil dinisenyo ang mga gawi sa review at pagsubok ng
  aklat bago umiral ang tiyak na panganib na ito sa ganitong lawak.

## Mga rekomendasyon

### Muling i-kalibre ang hangganan ng change failure rate at nakalulusot na depekto para sa gawang mabigat sa AI

Kung mabigat na pinagtibay ng team o bahagi ng code ang tulong ng AI, ilapat ang pagsubaybay na tinimbang sa kalubhaan ng paksa
2.10 at paksa 5.1 nang may mas mataas na pagkasensitibo, kahit hanggang makabuo ang organisasyon ng sapat na ebidensiya (paksa
7.2) para malaman kung totoo pa rin ang dating ugnayan ng mga sukatang ito at tunay na panganib para sa gawang tinulungan ng AI.
Ituring ang muling pagkakalibreng ito na pansamantalang tindig sa pangangalap ng ebidensiya, hindi permanente at di-nasuring
palagay sa alinmang direksiyon.

### Partikular na mamuhunan sa kakayahang matuklasan na lumalaban sa problemang "mukhang tama"

Partikular na pinahihina ang tradisyonal na code review, na mabigat na umaasa sa pagkilala ng padron ng tagasuri sa mukhang
tama, laban sa mukhang kapani-paniwala pero banayad na maling code na gawa ng AI. Kaugnay nito, mamuhunan nang higit sa mga
paraan ng pagtuklas na hindi umaasa sa biswal na pagtutugma ng padron: ang [mutation testing](https://en.wikipedia.org/wiki/Mutation_testing)
(paksa 4.2), na sinusubok ang aktuwal na asal sa halip na anyo, at ang pagsubok batay sa property o invariant, na nagpapatunay
ng lohikal na kawastuhan sa halip na mababaw na pagiging kapani-paniwala, ay kapwa nagiging di-proporsiyonal na mahalaga
partikular dahil sa pagbabagong ito.

### Bantayan ang paglobo ng sukatan sa buong delivery pipeline, hindi lang sa punto ng paglikha ng code

Hindi nakakulong sa yugto ng pag-code ang paglobo ng sukatan mula sa pagbuong tinutulungan ng AI; maaari itong kumalat sa buong
kadena ng cycle time (paksa 2.6): ang mas maraming pull request na gawa ng AI ay maaaring magpalobo ng sukatan ng throughput ng
pull request (paksa 2.9) kahit ang kapaki-pakinabang na senyales na orihinal na dinisenyong kunin ng sukatang iyon, tunay na
throughput ng team, ay nananatiling pantay o bumababa pa kapag maayos nang kinuwenta ang pasanin sa review at gastos sa pagwasto.
I-audit ang buong hanay ng sukatan para sa padrong ito ng pagkalat, hindi lang ang pinakahalata at direktang kaugnay ng AI.

### Bumuo ng hayag at takdang-panahong plano ng muling pagkakalibre sa halip na permanenteng tindig ng pagdududa

Angkop ang mas mataas na pagsisiyasat na inirerekomenda ng paksang ito sa aktibong panahon ng pagtibay at kawalang-katiyakan,
pero hindi dapat maging permanente at di-nasuring buwis sa gawang tinulungan ng AI nang walang hanggan. Habang bumubuo ng tunay na
ebidensiya ang organisasyon sa disiplina sa pagsukat ng paksa 7.2, baguhin ang hangganan at guardrail batay sa talagang
ipinakikita ng ebidensiya, higpitan pa kung kumpirmado ang panganib, luwagan kung hindi, sa halip na lubos na balewalain ang
panganib o tratuhin ang bawat piraso ng code na tinulungan ng AI nang may permanente at walang-pagkakaibang pagdududa anuman ang
naiipong ebidensiya.

### Ipaalam nang hayag ang panganib na ito sa halip na gawing dahilan para labanan ang pagtibay ng AI

Ibalangkas ang gabay ng paksang ito na pamamahala ng panganib para sa talagang mahalagang bagong kakayahan, hindi argumento laban
sa pagbuong tinutulungan ng AI sa pangkalahatan. Ang organisasyong malinaw na nagpapaalam ng mga tiyak at pinangalanang panganib
na ito at bumubuo ng proporsiyonal na guardrail, mismong inirerekomenda ng aklat sa bawat ibang sukatan at teknik, ay mas ligtas
at mas napananatiling nagtitibay ng tulong ng AI kaysa sa nagbabalewala ng panganib o ginagawa itong dahilan ng lubos na
paglaban sa talagang kapaki-pakinabang na mga tool.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Walang muling pagkakalibre, ituring ang gawang tinulungan ng AI na katulad ng code ng tao | Simple, walang pagbabago sa proseso | Nakaliligtaan ang tiyak na mas mataas na profile ng panganib na iminumungkahi ng ebidensiya |
| Lubos at permanenteng mas mataas na pagsisiyasat sa lahat ng code na tinulungan ng AI | Pinakamataas na bawas-panganib sa maikling panahon | Di-mapananatiling buwis sa talagang mahalagang kakayahan; binabalewala ang naiipong ebidensiya |
| Takdang-panahong muling pagkakalibre batay sa ebidensiya | Binabalanse ang pamamahala ng panganib at napananatiling pagtibay | Kailangan ng tuluy-tuloy na disiplina sa pagsukat (paksa 7.2) para malaman kung kailan luluwagan |
| Pamumuhunan sa pagtuklas na lumalaban sa depektong "mukhang tama" | Direkta at matibay na tinutugunan ang tiyak na bagong panganib | Kailangan ng paunang pamumuhunan sa imprastruktura ng mutation at property-based na pagsubok |

Ang pangunahing tensiyon ay **pag-iingat laban sa bilis ng pagtibay**. Sinasayang ng labis at permanenteng pag-iingat ang malaking
bahagi ng tunay na halaga ng pagbuong tinutulungan ng AI; nanganganib ang kulang na pag-iingat sa paglobo ng sukatan at paglabnaw
ng kalidad na pinangangalanan ng paksa, posibleng sa malaking lawak bago matuklasan. Lutasin ito sa takdang-panahon at
batay-sa-ebidensiyang paraang inirerekomenda ng paksa: mas mataas na pagsisiyasat ngayon, na ikinakalibre pababa o pataas habang
naiipon ang tunay na ebidensiya mula sa disiplina sa pagsukat ng paksa 7.2, sa halip na permanenteng lubos na patakaran o
di-nasuring palagay na walang nagbago.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Muli na ba naming ikinalibre ang hangganan ng change failure rate o nakalulusot na depekto para sa gawang mabigat sa AI, o
   walang pagbabagong inilalapat ang hangganang mula sa panahon bago ang AI?** Kung walang pagbabago, talakayin kung sumasalamin
   ito sa sadya at batay-sa-ebidensiyang desisyon o kawalan lang ng pansin sa tanong.

2. **May paraan ba kami ng pagtuklas, gaya ng mutation testing, na hindi umaasa sa biswal na pagtutugma ng padron ng tagasuri, o
   lubos na nakasalalay ang proseso ng review sa mata ng tao kung "mukhang tama" ang code?** Ito ang tiyak na kahinaang tinutukoy
   ng paksa; tapat na suriin ang kasalukuyang kakayahan laban dito.

3. **Kumalat na ba ang paglobo ng sukatan lampas sa yugto ng pag-code papunta sa sukatan ng pull request o deployment, at
   mapapansin ba namin ngayon kung nangyari?** Daanan ang buong kadena ng cycle time para hanapin ang padrong ito ng pagkalat,
   hindi lang ang pinakahalatang pinagmulan.

4. **Batay ba sa naiipong ebidensiya ang kasalukuyang mas mataas na pagsisiyasat sa code na tinulungan ng AI, kung mayroon, o
   di-nasuri at walang-hanggang default na hindi kailanman muling isinaalang-alang?** Talakayin kung anong ebidensiya ang dapat
   maipon bago pag-isipang luwagan o higpitan pa ang guardrail.

5. **Paano ipinaaalam sa loob ang mga panganib ng paksang ito: bilang dahilan sa pag-iingat at proporsiyonal na guardrail, o
   bilang pahiwatig na argumento laban sa pagtibay ng AI sa pangkalahatan?** Maging tapat kung paano talaga tumatama ang usapang
   ito sa team, dahil bihirang humantong sa proporsiyonal at batay-sa-ebidensiyang tugon ang mensaheng natanggap bilang lubos na
   paglaban.

6. **Ano ang magiging hitsura kung matuklasan ng organisasyon, pagkatapos lang ng malaking lawak, na sabay at di-natuklasang
   nangyayari ang paglobo ng sukatan at paglabnaw ng kalidad?** Sulit na hayag na pangalanan ang kongkreto at medyo
   di-komportableng senaryong ito bilang tiyak na pagpalyang pinipigilan ng mga guardrail ng paksa.

## Pananaw ayon sa sektor

**Startup.** Ang mabilis na pagtibay na may limitadong kapasidad sa review ay partikular na nagpapatalas ng mga panganib ng
paksang ito sa maliit na team; mas mahirap mahuli ang problemang "mukhang tama" ng mas kaunti at di-gaanong espesyalisadong
tagasuri. Mamuhunan nang maaga sa kahit magaang mutation testing sa pinakakritikal na daan ng code, kahit hindi pa magagawa ang
komprehensibong saklaw.

**Maliit na negosyo.** Malamang di-kailangan sa ganitong lawak ang pormal na proseso ng muling pagkakalibre, pero ang simple at
hayag na kamalayang dapat basahin nang bahagyang mas may pagdududa kaysa karaniwan ang code na gawa ng AI, partikular dahil
karaniwang mas mukhang tiyak na tama kaysa sa totoo, ay walang gastos at direktang tumutugon sa ubod na alalahanin ng paksa.

**Malaking organisasyon.** Lubhang nagkakapatong sa lawak ang paglobo ng sukatan at paglabnaw ng kalidad, dahil higit na mabigat
ang bunga at mas mahirap kalasin ang huwad na senyales o di-natuklasang problema sa kalidad sa dose-dosenang team nang sabay
kaysa sa isang team. Sadyang mamuhunan sa pang-organisasyong pag-upgrade ng kakayahang matuklasan (imprastruktura ng mutation
testing, pagtibay ng property-based na pagsubok) at sa takdang-panahong disiplina ng muling pagkakalibre na inirerekomenda ng
paksa, na sentral na sinusubaybayan.

**Pamahalaan.** Partikular na seryoso ang bunga ng di-natuklasang paglabnaw ng kalidad sa mga kontekstong kinokontrol ng
regulasyon, kritikal sa kaligtasan, o tiwala ng publiko na karaniwan sa mga sistema ng pamahalaan. Maglapat ng mas mataas at
batay-sa-ebidensiyang pagsisiyasat partikular sa pagbabagong tinulungan ng AI sa mga daan ng code na mataas ang bunga (kahawig
ang lohika ng pagtimbang sa pagkalantad at kakayahang mapagsamantalahan ng paksa 6.4), at maging handang ipakita sa auditor o
lupong tagapangasiwa kung anong kakayahan sa pagtuklas ang umiiral laban sa tiyak na panganib na ito.

## Mga halimbawa

**Malaking organisasyon.** Malawak na pinagtibay ng team sa engineering ng pagpoproseso ng claim ng isang kompanya ng seguro ang
AI coding assistance at, makalipas ang anim na buwan, napansin ang unti-unti pero masusukat na pagtaas ng nakalulusot na depekto
partikular sa masalimuot na kondisyonal na lohika, ang uri ng code kung saan ang banayad na maling paghawak ng edge case ay
pinakamadaling likhain ng AI tool na kapani-paniwala at pinakamahirap mahuli ng tagasuri sa pagsisiyasat lang. Kinumpirma ng
imbestigasyon ang padrong "mukhang tama" na inilalarawan ng paksa: pare-parehong gumamit ang depektibong code ng karaniwan at
pamilyar na padrong pumasa sa review nang hindi nagbubunsod ng uri ng pagsisiyasat na maaaring natanggap ng halatang
di-karaniwan o asiwang code na gawa ng tao. Itinuon ng tugon ng team ang mutation testing partikular sa masalimuot na
kondisyonal na lohika sa buong kompanya, paraan ng pagtuklas na lumalaban sa problema ng mababaw na pagiging kapani-paniwala,
at nasukat ang lubos na pagbaba sa tiyak na kategoryang ito ng depekto sa loob ng dalawang quarter.

**Pamahalaan.** Isinama ng isang awtoridad sa buwis na sumusubok ng pagbuong tinutulungan ng AI sa bahagi ng maintenance ng
calculation engine ang takdang-panahong disiplina ng muling pagkakalibre na inirerekomenda ng paksa mula sa simula, na nagtakda
ng hayag na anim-na-buwang panahon ng pangangalap ng ebidensiya na may mas mataas na rekisito sa review para sa pagbabagong
tinulungan ng AI sa lohika ng kalkulasyon. Ipinakita ng nakalap na ebidensiya na walang makabuluhang pagkakaiba sa estadistika
sa antas ng depekto para sa mahusay na nasaklawan at makitid na pagbabago, pero kinumpirma ang mas mataas na panganib para sa mas
malawak at arkitektural na makabuluhang pagbabagong tinulungan ng AI. Niluwagan ng nagresultang patakaran ang mas mataas na
pagsisiyasat sa kategorya ng makitid na pagbabago habang pinananatili at pinalakas pa sa arkitektural na makabuluhang pagbabago,
proporsiyonal at batay-sa-ebidensiyang kinalabasang hindi sana nalikha ng alinman sa sukdulang "walang muling pagkakalibre" o
"lubos at permanenteng pagsisiyasat".

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng sadyang pagbabantay laban sa paglobo ng sukatan at paglabnaw ng kalidad ay pag-iwas sa mismong senaryong ipinakikita
ng halimbawa ng kompanya ng seguro: di-natuklasan at unti-unting nagkakapatong na problema sa kalidad na higit na magastos
tuklasin at ayusin pagkatapos kaysa sa maagap na ginastos sana sa pagtuklas, imprastruktura ng mutation testing na partikular na
nakatuon sa pinakamapanganib na code.

Kasama sa kabuuang gastos ang pamumuhunan sa kakayahang matuklasan na inirerekomenda ng paksa at tuluy-tuloy na disiplina ng
muling pagkakalibre batay sa ebidensiya sa halip na alinmang sukdulan, permanenteng pagdududa o permanenteng kawalang-pansin.
Katamtaman at takdang-panahon ang gastos na iyon kumpara sa panganib na di-matuklasan ang malaki at malawak na problema sa
kalidad partikular dahil in-engineer ito, ayon sa likas na paraan ng paglikha ng code ng mga tool na ito, na magmukhang tama sa
mga proseso ng review na mayroon na ang organisasyon.

## Mga anti-pattern at patibong

- **Paglalapat nang walang pagbabago ng hangganan at paraan ng pagtuklas mula sa panahon bago ang AI:** nakaliligtaan ang tiyak
  na mas mataas na profile ng panganib na iminumungkahi ng ebidensiya.
- **Lubos na pag-asa sa review ng pagtutugma ng padron ng tao sa code na gawa ng AI:** partikular na bulnerable sa problemang
  "mukhang tama" na tinutukoy ng paksa.
- **Pagkaligta sa pagkalat ng paglobo ng sukatan lampas sa punto ng paglikha ng code:** maaaring kumalat ang huwad na senyales sa
  buong delivery pipeline nang di-natutuklasan.
- **Permanente at di-nasuring lubos na pagsisiyasat na walang muling pagkakalibre batay sa ebidensiya:** di-mapananatiling
  sinasayang ang malaking bahagi ng tunay na halaga ng pagbuong tinutulungan ng AI.
- **Pagpapaalam ng mga panganib ng paksa bilang lubos na paglaban sa pagtibay ng AI sa halip na proporsiyonal na pamamahala ng
  panganib:** pinahihina kapwa ang kaligtasan at pagtibay.
- **Walang pamumuhunan sa kakayahang matuklasan na partikular sa bagong profile ng panganib:** iniiwang umaasa ang organisasyon sa
  paraan ng review na ipinakita ng paksa na partikular na pinahihina laban dito.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Walang kamalayan sa panganib ng paglobo ng sukatan o paglabnaw ng kalidad na tiyak sa pagbuong
  tinutulungan ng AI; walang pagbabagong inilalapat ang umiiral na guardrail at paraan ng pagtuklas.
- **Antas 2, Pagpapaunlad:** May kaunting kamalayan, pero ad hoc ang muling pagkakalibre at walang pamumuhunan sa pagtuklas na
  tiyak sa panganib na ito.
- **Antas 3, Pag-iistandardisa:** Pare-parehong inilalapat sa gawang tinulungan ng AI ang muling nakalibreng hangganan at paraang
  lumalaban sa problemang "mukhang tama" (mutation at property-based na pagsubok).
- **Antas 4, Pamamahala:** Aktibong inaayos ng takdang-panahon at batay-sa-ebidensiyang disiplina ang pagsisiyasat ayon sa naiipong
  datos, at aktibong binabantayan ang pagkalat ng paglobo ng sukatan sa buong pipeline.
- **Antas 5, Pag-oorkestra:** May hinog, proporsiyonal, at patuloy na umuunlad na tindig sa pamamahala ng panganib ang
  organisasyon tungo sa pagbuong tinutulungan ng AI, hayag na ipinaaalam, na hindi sinasayang ang halaga sa labis na pag-iingat at
  hindi inilalantad ang organisasyon sa di-natuklasang paglabnaw ng kalidad.

## Mga ideyang pag-uusapan

1. May nakita na ba kaming maagang ebidensiya ng padrong depektong "mukhang tama" sa sariling code na tinulungan ng AI?
2. Anong paraan ng pagtuklas ang pinakadirektang tutugon sa tiyak na panganib ng paksang ito sa amin?
3. Kumalat na ba ang paglobo ng sukatan mula sa tulong ng AI sa alinman sa sukatan ng pipeline pababa ng agos?
4. Batay ba sa ebidensiya ang kasalukuyang pagsisiyasat sa code na tinulungan ng AI o di-nasuring default?
5. Paano talaga tinatanggap ng team ang gabay ng paksang ito: bilang pamamahala ng panganib o paglaban sa pagtibay ng AI?

## Mahahalagang punto

- **Pinatinding bersiyon ng mga panganib na napangalanan na ng aklat** ang paglobo ng sukatan at paglabnaw ng kalidad, na
  nangangailangang magsikap nang higit ang umiiral na guardrail, hindi lubos na bagong balangkas.
- Ang hilig ng code na gawa ng AI na **"magmukhang tama"** ay partikular na nagpapahina sa tradisyonal na review ng tao batay sa
  pagtutugma ng padron.
- Mamuhunan sa **paraan ng pagtuklas na lumalaban sa mababaw na pagiging kapani-paniwala**, lalo ang mutation at property-based
  na pagsubok.
- Maglapat ng tindig na **muling pagkakalibreng takdang-panahon at batay sa ebidensiya**, hindi permanenteng lubos na pagdududa o
  permanenteng di-nasuring tiwala.
- **Ipaalam ang panganib na ito na proporsiyonal na pamamahala ng panganib**, hindi argumento laban sa pagtibay ng AI, para
  suportahan kapwa ang kaligtasan at napananatiling paggamit.

## Mga sanggunian at karagdagang babasahin

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (ang disiplina ng magkaparehang bilis at katatagan na inilalapat ng paksang ito sa bagong kategorya
  ng panganib).
- Jia, Yue, and Mark Harman, "An Analysis and Survey of the Development of
  Mutation Testing," *IEEE Transactions on Software Engineering* (2011):
  ang paraan ng pagtuklas na iginigiit ng paksa na nagiging di-proporsiyonal na mahalaga.
- Pananaliksik ng GitHub sa AI pair programming at pagiging produktibo ng developer (datos ng industriya sa kinalabasan at
  panganib ng pagbuong tinutulungan ng AI).
- *The Tyranny of Metrics*, by Jerry Z. Muller (pagkahumaling sa sukatan at panganib ng paggi-game, direktang kaugnay ng usapin sa
  paglobo ng sukatan na pinangangalanan ng paksa).
