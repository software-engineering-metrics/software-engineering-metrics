# 2.2 Mga flow item: feature, depekto, panganib, at utang

## Pangkalahatang-ideya at motibasyon

Ang **flow item** ang yunit ng gawa ng Flow Framework, at bawat flow item ay nabibilang sa eksaktong isa
sa apat na uri: **feature**, bagong halaga o kakayahan sa negosyo na naihahatid sa customer; **depekto**,
pag-ayos sa kalidad ng mga bug na natagpuan ng gumagamit o pagsubok; **panganib**, gawaing seguridad,
pagsunod, pagkapribado, at pamamahala na nagpoprotekta sa negosyo; at **utang**,
[teknikal na utang](https://en.wikipedia.org/wiki/Technical_debt), pagpapabuti ng arkitektura, at gawaing
imprastruktura na nagpapabilis sa hinaharap. Ipinakilala ng paksa 2.1 ang framework na kinabibilangan ng
apat na kategoryang ito; sumisisid ang paksang ito sa taksonomiya mismo, dahil naghahatid lang ng halaga
ang mga kategorya kung tapat at pare-parehong inuuri ng team ang gawa.

Ang pangunahing katangian ng flow item ay **zero-sum na laro** ang paglalaan sa apat na uri: may takdang
kapasidad ng engineering sa anumang panahon, at bawat oras sa feature ay oras na hindi nagugol sa utang,
panganib, o depekto. Hindi ito bagong katotohanan, alam ng bawat pinuno ng engineering na may hangganan
ang kapasidad, pero karamihan ng organisasyon ay walang pare-pareho at tapat na paraan para makita ang
aktuwal na hati. Story point ang binibilang ng sprint velocity anuman ang uri; magkamukha ang naubos na
backlog kung ang gawa sa likod ay bagong daloy ng pag-checkout o tatlong buwang di-kaakit-akit na
pag-ayos ng seguridad. Umiiral ang flow item para gawing nakikita ang di-nakikitang hating iyon.

Sa malalaking team, binabago ng pagkakitang ito ang uri ng usapan sa paglalaan. Sa halip na walang
numerong pangangatwiran ng pinuno na "kailangan namin ng dagdag na oras para sa teknikal na utang",
lumilikha ang pag-uuri ng tunay na numero, kinain ng utang ang 30% ng kapasidad noong nakaraang quarter,
na mapag-uusapan, maipagtatanggol, at sadyang maiaayos kasama ang stakeholder. Higit na nakadepende sa
ganitong naipagtatanggol at may bilang na kapalit, kaysa sa pribado at impormal na pakiramdam na
"masyadong maraming oras ang napupunta sa pagpapanatili", ang malalaking organisasyong maraming sabayang
linya ng produkto at mga ahensiya ng pamahalaang nagbabalanse ng bagong serbisyo sa mamamayan at
panganib ng lumang sistema.

## Mga pangunahing prinsipyo

- **Nabibilang sa eksaktong isang uri ang bawat flow item.** Ang pagpilit ng iisang pag-uuri, sa halip na
  payagan ang halo o malabo, ang nagpapagamit sa taksonomiya para sa pinagsamang ulat.
- **Zero-sum ang paglalaan, hindi pagdaragdag.** Ang mas maraming kapasidad sa feature ay tiyak na mas
  kaunti sa depekto, panganib, at utang sa parehong panahon.
- **Walang unibersal na malusog na distribusyon.** Dapat lang na nakakiling sa feature ang batang
  produktong lumalago; dapat lang na nakakiling sa utang at panganib ang hinog na sistemang may tunay na
  teknikal na panganib.
- **Palaging kulang ang ulat sa gawaing utang at panganib kung wala ang disiplinang ito.** Tahimik itong
  nangyayari, nahahalo sa pangkalahatang "gawaing engineering", hanggang pilitin ng pag-uuri na lumantad.
- **Tinutukoy ng kalidad ng pag-uuri ang buong halaga ng taksonomiya.** Lumilikha ng aktibong
  mapanlinlang na numero ang taksonomiyang di-pare-pareho ang paglalapat o ni-game pagkatapos.

## Mga rekomendasyon

### Uriin ang bawat item sa pagpasok, gamit ang nakasulat na kahulugan ng bawat uri

Magkasundo sa maikli at nakasulat na kahulugan ng feature, depekto, panganib, at utang sa inyong tiyak na
konteksto, at hingin na uriin ang bawat bagong gawa laban doon sa sandaling pumasok sa value stream, hindi
matapos makumpleto. Ang kahulugang napagkasunduan nang maaga ay lumalaban sa tuksong mag-uri nang paurong
batay sa naging hitsura ng gawa, ang mismong panganib ng paggi-game na tahasang pinangalanan sa ibaba.

### Iulat ang flow distribution bilang takbo, hindi iisang larawan

Mas kaunti ang sinasabi ng distribusyon ng isang panahon kaysa sa takbo sa ilang panahon. Higit na mas
malakas na senyales ang tuluy-tuloy na pagkiling sa isang uri, umaakyat ang feature habang tahimik na
lumiliit ang utang quarter-quarter, kaysa sa numero ng alinmang iisang panahon, at karaniwang iyon ang
padrong sulit itaas sa stakeholder bago maging krisis at hindi pagkatapos.

### Magtakda ng sadyang target na distribusyon kasama ang stakeholder ng negosyo, hindi lang engineering

Magpasya kasama ang pamunuan ng produkto at negosyo kung ano ang malusog na distribusyon para sa
kasalukuyang yugto ng inyong value stream, at pana-panahong balikan sa halip na hayaang lumihis bilang
default. Magkaiba ang lehitimong malusog na target ng batang produktong lumalago at ng hinog at matatag na
sistema, at dapat na napag-usapang desisyon ng negosyo ang target, hindi bagay na tahimik na pinagpapasyahan
ng engineering nang mag-isa.

### Ihambing ang pag-uuri ng flow item sa independiyenteng ebidensiya

Pana-panahong ihambing ang flow distribution sa mga sukatang hindi nakadepende sa sariling pag-uuri: antas
ng escaped defect (paksa 5.1), pagsukat ng teknikal na utang (paksa 4.5), at mga sukatan sa pamamahala ng
kahinaan (paksa 6.4). Kung tumataas ang depekto o kahinaan habang pirmi o lumiliit ang bahagi ng "depekto"
at "panganib", iyon ang pinakamalinaw na senyales na lumihis na sa realidad ang pag-uuri.

### Bantayan lalo ang padron ng feature factory

Kapag ipinakikita ng flow distribution na halos lahat ng kapasidad ay laging sinisipsip ng feature,
quarter-quarter, habang hindi umaangat sa pakunwaring bahagi ang utang at panganib, ang padrong iyon
(tinatawag minsang "feature factory") ay karaniwang nangangahulugang ginugutom ng kapasidad ang utang at
panganib, hindi dahil talagang walang kailangang pagpapanatili ang sistema. Komportable ito sa panandalian
at mahal kalaunan, na lumilitaw bilang krisis sa kalidad o seguridad na dumarating nang walang babala sa
tsart ng distribusyon, dahil hindi kailanman nakita ang pinagbabatayang pag-iipon.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Walang pormal na pag-uuri (pangkaraniwang backlog) | Walang dagdag na proseso | Nananatiling di-nakikita ang utang, panganib, at depekto; mahirap ipagtanggol ang paglalaan |
| Apat-na-uring pag-uuri ng flow item | Ginagawang nakikita at mapag-uusapan ang paglalaan ng kapasidad | Kailangan ng disiplina sa pagpasok at nakasulat na kahulugan ng bawat uri |
| Mas pinong pag-uuri (maraming subtype) | Mas detalyadong diagnosis | Mas maraming pagsisikap sa pag-uuri; mas maraming numerong ipaliliwanag |
| Paurong na pag-uuri | Mas madaling ilapat, walang paunang pagbabago sa proseso | Lubhang lantad sa paggi-game; lumilihis sa anumang mukhang pinakamaganda |

Ang pangunahing tensiyon ay **disiplina sa pag-uuri laban sa bigat ng proseso**. Sadyang magaspang ang
taksonomiyang apat na uri, sapat na magaspang na segundo lang ang pag-uuri at hindi debate, pero
tumatagal lang ang gaspang na iyon kung talagang napananatili ang disiplina ng pag-uuri sa pagpasok laban
sa nakasulat na kahulugan. Lutasin ito sa pagpapanatili ng eksaktong ganitong kasimplehan, apat na uri,
wala nang iba, at paglalaan ng anumang dagdag na higpit sa hakbang ng audit (paghahambing sa
independiyenteng ebidensiya) sa halip na sa mas masalimuot na iskema na naaagnas sa tunay na bigat.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Kung uuriin namin ang lahat ng naipadala ng team noong nakaraang quarter, ano ang magiging hitsura ng
   aktuwal na hati sa feature, depekto, panganib, at utang, at magugulat ba ang stakeholder?** Karamihan
   ng team ay hindi pa ito nagawa nang tapat. Subukan gamit ang tunay na datos bago ipalagay na alam na
   ninyo ang sagot.

2. **May nakasulat at napagkasunduang kahulugan ba kami ng feature laban sa utang laban sa panganib sa
   aming konteksto, o nakadepende ang pag-uuri sa kung sino ang naglalagay ng label?** Lumilikha ang
   impormal at di-pare-parehong kahulugan ng numerong mukhang tumpak pero hindi talaga maihahambing sa
   iba't ibang panahon.

3. **Tuluy-tuloy na bang lumihis tungo sa isang uri ang aming flow distribution nang walang sinumang
   sadyang nagpasya?** Madaling makaligtaan ang mabagal na paglihis sa bawat panahon pero halata kapag
   naiplot bilang takbo. Kumuha ng datos ng ilang panahon, kung mayroon, at tapat na hanapin ang padron.

4. **Ano ang magiging hitsura ng malusog na flow distribution sa kasalukuyang yugto ng aming produkto, at
   talaga bang napagkasunduan na namin ang target kasama ang stakeholder?** Karamihan ng organisasyon ay
   hindi pa ito ginawang hayag, kaya walang pinagsasaluhang batayan para mapansin ang paglayo ng aktuwal.

5. **Tumutugma ba ang aming flow distribution sa independiyenteng ebidensiya, gaya ng antas ng escaped
   defect o bilang ng bukas na kahinaan, o may di-pagtutugmang sulit siyasatin?** Ang di-pagtutugma rito
   ang pinakamalinaw na tanda na lumihis na ang pag-uuri sa tunay na gawa.

6. **May makatatawag bang feature, nang tahimik, sa gawaing utang o panganib sa ilalim ng presyon sa
   paghahatid, at mapapansin ba namin ngayon?** Ito ang pangunahing panganib ng paksa nang diretso.
   Talakayin kung mahuhuli nga ito ng kasalukuyang proseso, hindi lang kung may sadyang gagawa.

## Pananaw ayon sa sektor

**Startup.** Madalas parang pabigat ang pormal na pag-uuri kapag alam na ng buong team ang ginagawa ng
lahat. Ang kapaki-pakinabang na pinakamababa sa lawak na ito ay pagbanggit nang malakas sa apat na
kategorya sa pagpaplano, para hindi tahimik na ibaba ang priyoridad ng utang at panganib tuwing may
presyon ng deadline ng feature, padrong lumalala nang husto kapag lumaki ang codebase at team.

**Maliit na negosyo.** Sapat ang iisang custom field o label sa umiiral na tool sa pagsubaybay para
makuha ang uri ng flow item nang walang nakatalagang pamumuhunan. Higit na mahalaga ang disiplina ng
pare-parehong pag-uuri sa pagpasok kaysa sa anumang sopistikasyon ng tool.

**Malaking organisasyon.** Dito nagbubunga ang pag-uuri sa lawak, dahil walang ibang maaasahang pinagsamang
paraan ang malaking organisasyong maraming sabayang value stream para makita kung paano nahahati ang
kapasidad sa feature, depekto, panganib, at utang. Mamuhunan sa naka-tool na pag-uuri at pana-panahong
paghahambing sa independiyenteng ebidensiya; hindi nakaliligtas sa tunay na lawak ang manu-mano at
pansamantalang pag-uuri.

**Pamahalaan.** Nagbibigay ang flow distribution sa pinuno ng teknolohiya sa pampublikong sektor ng
naipagtatanggol at may bilang na sagot kapag tinanong kung bakit hindi dumarami ang bagong serbisyo sa
mamamayan, kung ang tapat na sagot ay kinakain ng panganib at utang ng lumang sistema ang tunay at
makatwirang bahagi ng kapasidad. Ang paggawang hayag at napag-usapan sa kapalit, sa halip na tahimik na
saluhin, ay karaniwang mas nagtatayo ng tiwala sa mga tagapagbantay kaysa sa walang bilang na pagsusumamo
sa "teknikal na pangangailangan".

## Mga halimbawa

**Malaking organisasyon.** Inakala ng e-commerce platform team ng isang malaking retail na kompanya, batay
sa sprint velocity, na tuluy-tuloy ang output nitong feature. Natuklasan ng unang tapat na pag-uuri na 40%
lang pala ng natapos na gawa ang "feature", at halos sangkatlo ng kapasidad ang kinakain ng utang, karamihan
nakakabit sa luma nang checkout system, nang hindi kailanman pinangalanang ganoon sa alinmang naunang ulat.
Sa paghaharap ng hati sa pamunuan ng produkto, kasabay ng tumataas na antas ng escaped defect na
nagpatunay sa pasanin ng utang, nakakuha sila ng nakalaang badyet sa modernisasyon na dalawang taon nilang
hinihiling nang walang tagumpay gamit ang mga argumentong kualitatibo lang.

**Pamahalaan.** Sa unang pagkakataon, inuri ng digital licensing team ng ahensiya ng sasakyang de-motor ng
isang estado ang backlog nito matapos ang pampublikong outage na nagpukaw ng pagsisiyasat sa katatagan ng
pinagbabatayang sistema. Inilantad ng pagsasanay na ang gawaing "panganib", pangunahing pag-patch ng
seguridad na paulit-ulit na ibinaba ang priyoridad pabor sa nakikitang feature para sa mamamayan, ay
lumiit sa wala pang 5% ng kapasidad sa nakaraang taon, padrong hindi kailanman nakita sa karaniwang ulat ng
team. Ginamit ng pamunuan ng ahensiya ang natuklasan para iutos ang pinakamababang paglalaan sa gawaing
panganib, na sinuportahan ng datos ng flow distribution at hindi ng pangkalahatang pahayag ng patakaran
lang.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng pag-uuri ng flow item ay naipagtatanggol at may bilang na batayan para sa mga desisyon sa
resources na dating pinagtatalunan nang kualitatibo at madalas natatalo ng gawaing pinakanakikita sa
stakeholder. Ang halimbawa ng retail sa itaas, pagkuha ng badyet sa modernisasyon gamit ang aktuwal na
datos ng kapasidad sa halip na pangkalahatang pakiusap, ang padrong maaasahang nililikha ng disiplinang
ito: higit na mas mahirap iwaksi ang tiyak na numero kaysa sa pangkalahatang impresyon na "kailangan namin
ng oras sa pagpapanatili".

Mababa ang kabuuang gastos kapag napagkasunduan na ang taksonomiya at mga kahulugan: segundo ang idinadagdag
ng pag-uuri sa pagpasok, hindi makabuluhang pasanin, at karaniwang iisang custom field o label lang ang
integrasyong kailangan. Ang tunay at tuluy-tuloy na gastos ay ang disiplina ng pagpapanatili ng tapat na
pag-uuri sa ilalim ng presyon, kaya kasinghalaga ng paunang paggamit ang pana-panahong paghahambing sa
independiyenteng ebidensiya.

## Mga anti-pattern at patibong

- **Pag-uuri ng gawa nang paurong, matapos malaman ang kinalabasan:** ang pangunahing daan ng paggi-game sa
  paksang ito. Sa presyon ng paghahatid, maaaring tahimik na lagyan ng label na feature ng team ang gawaing
  utang o panganib pagkatapos, o ibilog ang malabong item tungo sa uring mas maganda sa tsart, nang walang
  iisang desisyong mukhang hindi tapat sa sarili. Ang guardrail ay pag-uuri sa pagpasok laban sa nakasulat
  na kahulugan, kasama ang pana-panahong audit na naghahambing sa distribusyon sa independiyenteng ebidensiya
  gaya ng antas ng escaped defect (paksa 5.1) at mga sukatan ng kahinaan (paksa 6.4), ang parehong
  disiplina ng audit laban sa independiyenteng ebidensiya na hinihingi ng paksa 1.2 sa bawat sukatan sa
  aklat.
- **Pagpapabayang laging sipsipin ng feature ang halos lahat ng kapasidad (padrong feature factory):**
  tahimik na ginugutom ang utang at panganib hanggang lumitaw bilang krisis.
- **Pagturing sa distribusyon ng iisang panahon na buong larawan:** nakaliligtaan ang mabagal at naiipong
  paglihis na malinaw na ipinakikita ng tanaw sa takbo.
- **Pagtatakda ng target nang walang stakeholder ng negosyo:** isinusuko ang pangunahing halaga ng
  framework, ang pinagsasaluhan at napag-usapang pag-unawa sa kapalit.
- **Di-pare-pareho o di-dokumentadong kahulugan bawat uri:** lumilikha ng numerong mukhang tumpak pero
  hindi maihahambing sa paglipas ng panahon.
- **Sobrang pag-engineer ng taksonomiya na may maraming subtype:** nagdaragdag ng bigat na umaagnas ng
  disiplina nang walang katumbas na pananaw.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Pangkalahatang sinusubaybayan ang gawa, walang pag-uuri ng flow item; di-nakikita
  sa ulat ang utang at panganib.
- **Antas 2, Pagpapaunlad:** Impormal na nag-uuri ang ilang team, pero di-pare-pareho ang kahulugan at
  madalas paurong ang pag-uuri.
- **Antas 3, Pag-iistandardisa:** Lahat ng team ay nag-uuri sa pagpasok laban sa pinagsasaluhan at nakasulat
  na kahulugan, at sinusubaybayan ang flow distribution bilang takbo.
- **Antas 4, Pamamahala:** Pana-panahong inihahambing ang flow distribution sa independiyenteng ebidensiya,
  at sadyang itinatakda ang target kasama ang stakeholder ng negosyo.
- **Antas 5, Pag-oorkestra:** Direktang pinababatiran ng datos ng flow item ang mga desisyon sa resources at
  pamumuhunan sa organisasyon, at makapagtuturo ang pamunuan ng tiyak na desisyong nagawa dahil ginawang
  hayag ng pag-uuri ang dating di-nakikitang kapalit.

## Mga ideyang pag-uusapan

1. Ano ang ipakikita ng tapat na hati ng flow item sa gawa noong nakaraang quarter, at may magugulat ba?
2. May nakasulat ba kaming kahulugan ng bawat isa sa apat na uri, o nakadepende ang pag-uuri sa kung sino ang naglalagay ng label?
3. Lumihis na ba ang aming flow distribution tungo sa isang uri nang walang sadyang desisyon sa likod nito?
4. Anong independiyenteng ebidensiya ang maihahambing namin sa flow distribution ngayon?

## Mahahalagang punto

- Nabibilang ang **flow item** sa eksaktong isa sa apat na uri, feature, depekto, panganib, o utang, at
  **zero-sum** ang paglalaan ng kapasidad sa mga ito.
- **Walang unibersal na malusog na distribusyon**; nakadepende sa yugto ng produkto ang tamang halo at dapat
  sadya at napag-usapang target kasama ang stakeholder ng negosyo.
- Ang pangunahing paggi-game ng paksa ay **paurong na pag-uuri**, tahimik na pagtawag na feature sa gawaing
  utang o panganib pagkatapos; ang guardrail ay pag-uuri sa pagpasok at pana-panahong audit laban sa
  independiyenteng ebidensiya.
- Bantayan lalo ang **padron ng feature factory**, laging pagsipsip ng feature sa halos lahat ng kapasidad,
  na gumugutom sa utang at panganib hanggang lumitaw bilang krisis.
- Pinakamahalaga ang flow distribution bilang **takbo**, at pinakamalaki ang bunga kapag direktang ibinahagi
  sa stakeholder ng negosyo.

## Mga sanggunian at karagdagang babasahin

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age
  of Digital Disruption with the Flow Framework*. IT Revolution Press,
  2018.
- Kim, Gene, Kevin Behr, and George Spafford. *The Phoenix Project*. IT
  Revolution Press, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow:
  Second Generation Lean Product Development*. Celeritas Publishing, 2009.
