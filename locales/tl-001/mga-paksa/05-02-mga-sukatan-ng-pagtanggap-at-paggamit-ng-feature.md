# 5.2 Mga sukatan ng pagtanggap at paggamit ng feature

## Pangkalahatang-ideya at motibasyon

Sinusukat ng **pagtanggap ng feature** (feature adoption) kung talagang ginagamit ito ng mga taong pinaglaanan, sa anong
antas, at kung nagpapatuloy ang paggamit sa paglipas ng panahon. Sa napakadirektang diwa, ito ang pagsubok sa realidad
ng lahat ng sinusukat ng Bahagi 2 hanggang 4 ng aklat na ito: maaaring madalas mag-deploy ang organisasyon,
panatilihing mahusay ang karanasan ng developer, at magpadala ng walang-dungis na nasubok na code, at bumubuo pa rin ng
mga bagay na walang may gusto. Sa datos ng pagtanggap natutuklasan ng organisasyong engineering kung nakakonekta ba sa
anumang tunay na kinalabasan ang output nito, na siyang pagkakaibang input-output-outcome na ipinakilala ng paksa 1.3 na
inilapat sa pinakakongkretong kaso sa aklat: tiyak at naipadalang feature.

Ang pangunahing usapin ng paksang ito ay ang datos ng pagtanggap, higit sa halos anumang pamilya ng sukatan sa aklat,
ay madaling sukatin sa paraang nambobola sa halip na nagpapabatid. Maaaring magpakita ang feature ng kahanga-hangang
paunang pagtanggap dahil lang sa pagkamausisa o sapilitang pagkalantad (modal na lumilitaw gusto man o hindi ng
gumagamit) habang ang tunay at tuluy-tuloy na paghahatid ng halaga, na sinusukat kung patuloy bang ginagamit matapos
kumupas ang pagkabago, ay lubos na iba ang kuwento. Ang pagtukoy sa tunay na pagtanggap mula sa pansamantalang bugso ang
ubod na teknikal na hamon ng paksang ito, at ang pagkakamali rito ay karaniwang humahantong sa pagdiriwang ng feature na
tahimik na pumapalya at pag-abandona sa mga nagsisimula pa lang makahanap ng tagasubaybay.

Sa malalaking team, ang datos ng pagtanggap ang nagpapagawa sa pag-uuna sa roadmap na batay sa ebidensiya sa halip na
sa kung sinong pinakamapanghikayat magtanggol sa gawa ng sariling team. Kailangan ng malalaking organisasyong namamahala
ng malaking portfolio ng produkto ang datos ng pagtanggap para matukoy kung aling pamumuhunan ang kumikita; kailangan ito
ng mga pamahalaang bumubuo ng digital na serbisyo sa mamamayan para ipakitang lumikha ang pampublikong pamumuhunan ng
serbisyong talagang ginagamit ng tao, hindi lang serbisyong teknikal na umiiral.

## Mga pangunahing prinsipyo

- **Magkaibang senyales ang paunang pagtanggap at tuluy-tuloy na pagtanggap.** Hindi pareho ang bugso dahil sa
  pagkamausisa o sapilitang pagkalantad sa tunay at pangmatagalang paghahatid ng halaga.
- **Sukatin ang pagtanggap laban sa manonood na pinaglaanan**, hindi sa buong base ng gumagamit nang walang pinipili.
- **Hindi awtomatikong pagkabigo ang feature na mababa ang pagtanggap.** Maaaring mahirap matagpuan, mali ang tinarget, o
  bago lang; magsiyasat bago maghinuha.
- **Mas mahalaga ang pananatili ng paggamit kaysa iisang sandali ng pagtanggap.** Subaybayan kung bumabalik ang mga
  sumubok.
- **Nalalantad ang datos ng pagtanggap sa paggi-game sa sapilitang pagkalantad o mapanlinlang na disenyo.** Hindi tunay
  na senyales ang numerong pinalobo ng feature na mahirap iwasan.

## Mga rekomendasyon

### Paghiwalayin ang paunang pagsubok at tuluy-tuloy na pananatili

Subaybayan ang dalawang magkahiwalay na numero: ang porsiyento ng target na manonood na sumubok sa feature kahit minsan
(paunang pagtanggap), at ang porsiyentong gumagamit pa rin makalipas ang makabuluhang panahon, gaya ng apat o walong
linggo (napanatiling pagtanggap). Ang feature na mataas ang paunang pagsubok at mababa ang pananatili ay nagpapahiwatig
na gumana ang pagkamatatagpuan pero hindi sapat ang halagang inihatid ng feature para pabalikin ang tao, lubhang ibang
diagnosis, at lubhang ibang lunas, kaysa sa mababang paunang pagsubok na mataas ang pananatili, na nagpapahiwatig ng
tunay na mahalagang feature na hindi sapat ang nakaaalam.

### Tukuyin nang tumpak ang target na manonood bago sukatin ang pagtanggap

Maaaring mapanlinlang ang pagtanggap na sinusukat laban sa buong base kung para lang sa tiyak na segment ang feature: ang
feature para sa mga administrator ng enterprise na sinusukat laban sa base na karamihan ay indibidwal ay laging mukhang
kahabag-habag ang pagtanggap, gaano man ito kahusay magsilbi sa pinaglaanan. Tukuyin nang hayag ang nilalayong manonood
bago ilunsad, at sukatin laban sa tiyak na denominador na iyon, hindi sa kabuuang bilang ng gumagamit.

### Siyasatin ang mababang pagtanggap bago maghinuhang pumalya ang feature

May ilang posibleng sanhi ang mababang numero na lubhang magkakaiba ang tugon: talagang walang halaga ang feature, may
halaga pero mahirap matagpuan (hindi alam ng gumagamit na umiiral), may halaga pero mahina ang paliwanag (nakikita pero
hindi nauunawaan ang layunin), o masyado lang maikli ang panahon ng pagsukat para sa feature na mabagal tanggapin para
matagpuan na ang manonood. Siyasatin kung alin ang nalalapat bago magpasyang mamuhunan pa, magdisenyo muli, o
ihinto.

### Bantayan ang pagtanggap na pinalobo ng sapilitang pagkalantad o [mapanlinlang na disenyo](https://en.wikipedia.org/wiki/Dark_pattern)

Ang numerong itinutulak ng feature na mahirap iwasan, nanghihimasok na onboarding, modal na kailangang isara, default na
mahirap baguhin, ay hindi sumusukat ng tunay na paghahatid ng halaga, at ang pagdiriwang dito na parang ganoon ay
inuulit ang padrong paggi-game sa pamamalit ng paksa 1.2 sa anyong produkto. Ipareha ang payak na bilang sa senyales ng
kasiyahan o estilong Net Promoter para sa tiyak na feature kung magagawa, para mahuli sa halip na ipagdiwang ang
sapilitang pagkalantad na hindi nauuwi sa tunay na kasiyahan.

### Ikabit ang takbo ng pagtanggap pabalik sa tiyak na desisyon sa produkto at engineering

Kapag di-inaasahang tumaas o bumaba ang pagtanggap, tuntunin ang pagbabago pabalik sa tiyak na desisyon, pagbabago sa
UI, pagbabago sa default na setting, kampanya sa marketing, pagbuti o pag-urong ng pagganap, sa halip na ituring na
hiwaga ang galaw. Ikinakabit nito ang datos ng pagtanggap sa maikikilos na pagkatuto sa produkto at engineering, na
isinasara ang loop ng tiyak na pagbabago at nasukat na epekto sa tunay na paggamit.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Pagsukat laban sa kabuuang base | Simple, iisang denominador | Mapanlinlang para sa feature na para sa tiyak na segment |
| Pagsukat laban sa tinukoy na target | Patas, tumpak na sumasalamin sa nilalayong abot | Kailangan ng sadyang pagtukoy ng manonood bago ilunsad |
| Paunang pagsubok lang | Mabilis na senyales, magagamit agad matapos ilunsad | Nakaliligtaan kung naghahatid ng pangmatagalang halaga |
| Paunang pagsubok at pananatili | Naghihiwalay ng pagkamausisa sa tunay na halaga | Kailangang maghintay (ilang linggo) bago mabuo ang larawan |

Ang pangunahing tensiyon ay **bilis laban sa katapatan**. Halos agad na magagamit ang datos ng paunang pagsubok at
tumutugon sa presyon ng organisasyon na mag-ulat ng maagang resulta, pero hindi mag-isang maihihiwalay ang pagkamausisa
o sapilitang pagkalantad sa tunay at pangmatagalang halaga. Lutasin ito sa maagang pag-uulat ng paunang pagsubok na
malinaw na may-label bilang paunang datos, habang hayag na nangangako ng kasunod na pagbasa ng pananatili sa nakapirming
at paunang itinakdang panahon, para hindi tumigas tungo sa di-nasuring kuwento ng tagumpay ang maagang sigla bago
makalitaw ang tunay na senyales.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Para sa pinakahuling naipadalang feature, alam ba namin nang hiwalay ang paunang pagsubok at napanatiling paggamit,
   o iisang pinagsamang numero lang?** Kung pinagsama lang, itinatago ng puwang ang mismong pagkakaibang
   pagkamausisa-laban-halaga na sentro ng paksa.

2. **Hayag ba naming tinukoy ang target na manonood bago ilunsad, at sinusukat ba laban sa pangkat na iyon?** Tingnan kung
   tugma ang denominador sa talagang pinaglaanan, o nalalabnaw ng di-kaugnay na mas malawak na populasyon.

3. **Para sa feature na mababa ang pagtanggap, siniyasat ba namin kung alin sa mga sanhi, mababang halaga, mahirap
   matagpuan, mahinang paliwanag, kulang na panahon, ang talagang nalalapat?** Daanan ang tiyak na listahang ito para sa
   tunay at kasalukuyang feature sa halip na ipalagay na "malamang walang halaga".

4. **May bahagi ba ng iniulat na numero na pinalobo ng sapilitang pagkalantad, nanghihimasok na default, o
   modal na kailangang isara, sa halip na tunay at kusang paggamit?** Maging tapat; karaniwan at madaling padron ito, lalo
   sa presyong magpakita ng maagang positibong resulta.

5. **Kapag lubhang gumalaw ang pagtanggap ng feature, natuntun ba namin sa tiyak na pagbabagong ginawa?** Kung karaniwang
   "hindi kami sigurado" ang sagot, nililimitahan ng puwang kung gaano talaga matututo ang organisasyon sa sariling datos.

6. **Ipinapareha ba namin ang pagtanggap sa senyales ng kasiyahan para sa parehong feature, o payak na paggamit lang?**
   Babalang lubos na makaliligtaan ng payak na paggamit ang mataas na pagtanggap na may mababang kasiyahan.

## Pananaw ayon sa sektor

**Startup.** Madalas pinakamahalagang senyales ng batang kompanya ang pagtanggap ng feature, malapit na nakakabit sa
product-market fit. Subaybayan partikular ang pananatili, hindi lang paunang pagsubok, mula sa unang paglulunsad, dahil
kritikal ang paghiwalay ng tunay na halaga sa maagang pagkamausisa kapag maaaring nakasalalay ang pag-iral ng kompanya sa
tamang diagnosis.

**Maliit na negosyo.** Iniuulat ng karamihan ng analytics platform ang batayang datos ng paggamit sa kaunting pag-setup;
ang pangunahing disiplina ay malinaw na pagtukoy ng target bago sukatin, sa halip na iulat laban sa buong base ng
customer anuman ang pinaglaanan ng feature.

**Malaking organisasyon.** Mahalaga ang datos sa lawak na ito para sa patas at batay-sa-ebidensiyang pag-uuna sa malaking
portfolio, at mas mahalaga pa rito ang disiplina ng paghiwalay ng paunang pagsubok sa pananatili, dahil kayang lumikha ng
sapat na laking base ng kahanga-hangang paunang bugso sa halos anumang paglulunsad anuman ang tunay na halaga.

**Pamahalaan.** Direkta at kongkretong sukatan ang pagtanggap ng digital na serbisyo sa mamamayan kung nauwi sa tunay na
pakinabang sa publiko ang pamumuhunan, at madalas higit na mapanghikayat sa tagapagbantay kaysa bilang ng paghahatid o
aktibidad. Sukatin laban sa populasyong talagang pinaglaanan, at maging tapat sa mga hadlang (kaalamang digital, akses,
kamalayan) na maaaring magpaliwanag ng mababang pagtanggap lampas sa disenyo ng serbisyo.

## Mga halimbawa

**Malaking organisasyon.** Naglunsad ang isang kompanya ng software sa pamamahala ng proyekto ng bagong feature sa
sabayang pag-edit at nagdiwang ng kahanga-hangang 60% na paunang pagsubok sa unang dalawang linggo. Ipinakita ng kasunod
na pagbasa ng pananatili sa ikawalong linggo na 8% lang ng mga unang sumubok ang regular pang gumagamit, na inilantad na
halos ganap na itinulak ang mataas na pagsubok ng kapansin-pansin at mahirap isarang onboarding tooltip sa halip na tunay
at tuluy-tuloy na interes. Inilantad ng pagsisiyasat ng kualitatibong puna ng mga sumubok na tumigil ang tiyak at
naaayos na problema sa usability, di-likas na padron ng pakikipag-ugnayan, na tinugunan ng nakatutok na muling disenyo,
at halos naging tatlong beses ang napanatiling paggamit matapos ang ayos, bagaman hindi kailanman lumapit sa mapanlinlang
na mataas na paunang pagsubok.

**Pamahalaan.** Naglunsad ang isang pambansang serbisyo sa trabaho ng bagong online na tool sa pagtutugma ng trabaho,
na unang nag-ulat ng pagtanggap laban sa buong rehistradong base ng ahensiya, na lumikha ng nakapanlulumong mababang
porsiyento na nagbanta sa patuloy na pondo ng programa. Ipinakita ng binagong pagsusuri, na sinukat ang pagtanggap laban
sa subset ng rehistradong gumagamit na aktibong naghahanap ng trabaho sa mga target na industriya ng tool, ang aktuwal na
nilalayong manonood, ang lubhang mas mataas at tumpak na antas. Kasama ang nakatargetang kampanya sa tinukoy na
manonood, at kasunod na pagbasa ng pananatili na nagpakita ng malakas na tuluy-tuloy na paggamit, nakuha ng programa ang
patuloy na pondo batay sa itinuwid at tapat na tinargetang sukatan sa halip na sa mapanlinlang at nalabnaw na orihinal.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng mahigpit na pagsukat ng pagtanggap ng feature ay pamumuhunan sa roadmap na batay sa ebidensiya: ang
organisasyong nakapaghihiwalay ng tunay at napanatiling halaga sa paunang pagsubok na udyok ng pagkamausisa ay
may-kumpiyansang makapamumuhunan pa sa talagang gumaganang feature at ililihis ang pagsisikap palayo sa hindi, sa halip
na habulin ang mapanlinlang na paunang bugso o abandonahin nang maaga ang talagang mahalaga pero mabagal matagpuang
feature.

Karamihan ng kabuuang gastos ay instrumentasyon sa analytics, karaniwang magagamit na sa modernong product analytics
platform, kasama ang disiplina ng hayag na pagtukoy ng target at pangako sa kasunod na pagbasa ng pananatili sa halip na
tumigil sa maaga at kulang na senyales. Mura ang disiplinang iyon at pinipigilan ang higit na mas mahal na pagkakamali ng
maling pagbasa sa huwad na tagumpay o huwad na pagkabigo.

## Mga anti-pattern at patibong

- **Paunang pagsubok lang ang iniuulat, hindi kailanman pananatili:** hindi maihihiwalay ang pagkamausisa o sapilitang
  pagkalantad sa tunay na halaga.
- **Pagsukat laban sa maling denominador:** nilalabnaw o pinalolobo ang senyales ng feature para sa tiyak na segment.
- **Paghinuhang pumalya ang feature nang hindi sinisiyasat ang tiyak na sanhi:** nanganganib abandonahin ang mahalaga
  pero mahirap matagpuan o maling tiyempong feature.
- **Pagdiriwang ng pagtanggap na pinalobo ng sapilitang pagkalantad o mapanlinlang na disenyo:** anyo sa produkto ng
  paggi-game sa pamamalit ng paksa 1.2.
- **Hindi kailanman pagtuntun ng galaw sa tiyak na desisyon:** nililimitahan ang pagkatuto ng organisasyon sa sariling
  datos.
- **Pagsubaybay ng paggamit na walang kaparehang senyales ng kasiyahan:** nakaliligtaan ang kasong sabay ang mataas na
  paggamit at mababang tunay na halaga o kasiyahan.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Hindi sinusukat ang pagtanggap, o iisang maaga at di-napanatiling numero ng pagsubok lang ang
  iniuulat.
- **Antas 2, Pagpapaunlad:** May kaunting pagsubaybay, pero hindi tumpak ang pagtukoy sa target at di-pare-pareho ang
  pagsukat ng pananatili.
- **Antas 3, Pag-iistandardisa:** Pare-parehong sinusubaybayan kapwa ang paunang pagsubok at napanatiling pagtanggap laban
  sa tumpak na target para sa bawat malaking feature.
- **Antas 4, Pamamahala:** Sistematikong sinisiyasat ang tiyak na ugat ng mababang pagtanggap bago magpasyang muling
  idisenyo o ihinto; ipinapareha sa datos ng kasiyahan.
- **Antas 5, Pag-oorkestra:** Direkta at nakagawiang nagpapabatid ang datos ng pagtanggap sa pag-uuna at pamumuhunan sa
  roadmap, at may-kumpiyansang natutunton ng organisasyon ang tiyak na galaw sa tiyak na desisyon.

## Mga ideyang pag-uusapan

1. Anong kamakailang feature ang nagkuwento ng lubhang magkaiba ang paunang pagsubok at napanatiling pagtanggap?
2. Tumpak bang natukoy ang target ng huling feature bago ilunsad, o pagkatapos na lang?
3. Anong feature na mababa ang pagtanggap ang karapat-dapat sa tapat na pagsisiyasat ng ugat bago pagpasyahan?
4. May bahagi ba ng kasalukuyang pag-uulat na pinalobo ng sapilitang pagkalantad?
5. Ano ang ilalantad ng pagpareha ng pagtanggap sa kasiyahan sa pinakaginagamit naming feature?

## Mahahalagang punto

- Paghiwalayin ang **paunang pagsubok at tuluy-tuloy na pananatili**; hindi tunay at pangmatagalang halaga ang bugso mula
  sa pagkamausisa o sapilitang pagkalantad.
- Sukatin laban sa **tumpak na tinukoy na target na manonood**, hindi sa di-kaugnay na mas malawak na base.
- **Siyasatin ang tiyak na sanhi** ng mababang pagtanggap bago maghinuhang pumalya; may ilang lubhang magkaibang sanhi na
  iba-iba ang tugon.
- Bantayan ang pagtanggap na **pinalobo ng sapilitang pagkalantad o mapanlinlang na disenyo**, at ipareha sa **senyales ng
  kasiyahan** para mahuli.
- **Tuntunin ang galaw sa tiyak na desisyon** para gawing tunay na pagkatuto ng organisasyon ang datos.

## Mga sanggunian at karagdagang babasahin

- *Lean Analytics*, by Alistair Croll and Benjamin Yoskovitz (maikikilos laban sa vanity na sukatan na inilapat sa datos
  ng paggamit ng produkto).
- *Continuous Discovery Habits*, by Teresa Torres (pagkabit ng desisyon sa produkto sa ebidensiya ng kinalabasan ng
  customer, pati datos ng pagtanggap).
- *Hooked: How to Build Habit-Forming Products*, by Nir Eyal (pananatili at pagbuo ng kaugalian, at ang etikal na
  hangganan ng tunay na halaga at mapanlinlang na disenyo).
- *Measure What Matters*, by John Doerr (pagtatakda ng layuning nakatuon sa kinalabasan na nalalapat sa target ng
  pagtanggap).
