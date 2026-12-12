# 2.7 Teorya ng pila

## Pangkalahatang-ideya at motibasyon

Ang **[teorya ng pila](https://en.wikipedia.org/wiki/Queueing_theory)** (queueing theory) ay pag-aaral sa
matematika ng mga hanay ng paghihintay. Parang kakatwa sa aklat tungkol sa mga sukatan sa software
engineering hanggang mapansin ninyo kung gaano karami sa pipeline ng paghahatid ang talagang pila: pull
request na naghihintay ng reviewer, commit na naghihintay ng CI runner, ticket na naghihintay makuha,
mensahe sa suporta sa customer na naghihintay ng tugon. Ipinakilala na ng paksa 2.4 ang flow load at flow
time at ipinakitang matinding pinababagal ng sobrang karga sa value stream ang paghahatid, at ipinakita ng
mga paksa 2.5 at 2.6 na oras ng paghihintay, hindi oras ng paggawa, ang karamihan ng oras ng paghahatid. Ang
teorya ng pila ang pinagbabatayang matematikang nagpapaliwanag kung bakit totoo ang lahat ng iyon, hindi lang
padrong naobserbahan.

Ang pinakakapaki-pakinabang na resulta ay ang **[batas ni Little](https://en.wikipedia.org/wiki/Little%27s_law)**,
teoremang pinatunayan ng mananaliksik sa operasyon na si John Little noong 1961: ang karaniwang bilang ng item
sa matatag na sistema ay katumbas ng karaniwang bilis ng pagdating ng mga item, na pinarami sa karaniwang oras
na ginugugol ng bawat item sa sistema. Ginamit na ito ng paksa 2.4 sa mga pangalan ng Flow Framework, flow load
ay katumbas ng bilis ng pagdating na pinarami sa flow time. Sa mas malawak na bokabularyo ng aklat, mababasa rin
ito bilang work in process (paksa 2.5) na katumbas ng bilis ng pagdating ng bagong gawa na pinarami sa cycle
time (paksa 2.6). Hindi ito tuntunin ng hinlalaki o korelasyong nakita sa ilang pag-aaral. Patunay ito na totoo
sa anumang matatag na pila, anuman ang pinoproseso o paano nagpapasya sa susunod.

Sa malaking team, ang pagkapangkalahatan na iyon ang punto. Nagbibigay ang batas ni Little ng pagsusuri sa
katinuan na gumagana nang magkapareho kung ang pila ay kanban board, message broker, o pinagsasaluhang CI
pipeline. Kung hindi man lang halos natutugunan ng nasukat ninyong work in process, bilis ng pagdating, at cycle
time ang ekwasyon, mali ang isa sa tatlong numero, karaniwang dahil sa di-pare-parehong kahulugan ng "ginagawa"
o "dumating". Sabay-sabay na nagpapatakbo ng dose-dosenang ganitong pila ang malalaking organisasyon at
pamahalaan, pinagsasaluhang pool ng code review, test environment, lupon ng pag-apruba, at ang batas ni Little
ang pinakamurang tool para mahuli ang masamang kahulugan ng sukatan bago ito magtulak ng masamang desisyon sa
tauhan o proseso.

## Mga pangunahing prinsipyo

- **Patunay ang batas ni Little, hindi heuristiko.** Ang work in process ay katumbas ng bilis ng pagdating na
  pinarami sa cycle time, sa anumang matatag na pila, at mabilis itong pagsusuri kung magkakatugma ang mga
  sukatan ng paghahatid.
- **Hindi tuwid ang paglaki ng oras ng paghihintay ayon sa paggamit.** Habang lumalapit sa buong paggamit ang
  pinagsasaluhang resource, matindi, hindi unti-unti, ang paglaki ng pagkaantala sa pila. Ang resource na 95%
  abala ay madalas maraming ulit na mas matagal ang paghihintay kaysa sa 80%, hindi lang "medyo mas malala".
- **Itinatago ng average ng pila ang pinakamasamang kaso.** Ang pag-uulat ng mean lang ay nagtatago ng mahaba at
  masakit na buntot malapit sa kapasidad, ang mismong babala ng paksa 1.6 tungkol sa paggamit ng percentile sa
  halip na average.
- **Kasingdaling i-game ng anumang sukatan ang pagtukoy sa pila.** Pagpili ang pagtuturing kung "dumating",
  "ginagawa", o "napagsilbihan" na, at maaaring isaayos para pagandahin ang dashboard nang walang pagbabago sa
  talagang nangyayari sa gawa.
- **Karaniwang pila ng mga pila ang pipeline.** Ikinakadena ng pipeline ng paghahatid ang ilang yugto, at ang
  pinakamabagal ang nagtatakda ng tulin ng buong kadena gaano man kabilis ang iba.

## Mga rekomendasyon

### Gamitin ang batas ni Little para suriin ang sariling numero bago pagkatiwalaan

Kunin ang nasukat na karaniwang work in process ng team, karaniwang bilis ng pagdating ng bagong item bawat
linggo, at karaniwang cycle time, at tingnan kung halos katumbas ng work in process ang bilis ng pagdating na
pinarami sa cycle time. Kapag hindi, huwag ipalagay na mali ang teorya. Hanapin ang tunay na sanhi: hangganan
ng yugtong di-pare-pareho ang bilang, gawang "naka-block" pero binibilang pa ring ginagawa, o bilis ng pagdating
na sinukat sa ibang panahon kaysa sa cycle time. Mas maraming masamang instrumentasyon ang nahuhuli ng iisang
pagsusuring ito kaysa sa natatagpuan ng karamihan ng team sa anumang ibang paraan.

### Direktang subaybayan ang paggamit ng bawat pinagsasaluhan at limitadong resource

Tukuyin ang mga resource na pinagsasaluhan ng maraming team sa pipeline, pool ng code review, CI cluster,
staging environment, at sukatin kung gaano kaabala ang bawat isa bilang proporsiyon ng kapasidad, bago
planuhing patakbuhin malapit sa hangganan. Ang pinagsasaluhang grupo ng reviewer na malapit sa buong kapasidad
ay lumilikha ng paghihintay sa pila ng review na higit na mas mabilis lumaki kaysa sa katamtamang pagtaas ng
demand na sanhi, ang mismong dinamika sa likod ng payo ng paksa 2.9 na bantayan ang oras hanggang unang review
bilang leading indicator.

### Paghiwalayin ang bilis ng pagdating, tagumpay, pagpalya, at paglaktaw

Labanan ang pagsasama ng lahat ng lumalabas sa pila sa iisang numero ng "throughput" o "service rate".
Subaybayan nang hiwalay ang apat: gaano kabilis dumating ang gawa, gaano karami ang matagumpay na natatapos,
gaano ang pumapalya at kailangang ulitin, at gaano ang tinalikuran o tahimik na ibinagsak bago matapos. Ang
pipeline na mukhang mabilis dahil tahimik na umakyat ang paglaktaw ay hindi talaga naghahatid ng higit, at
tanging hiwalay na pagsubaybay sa apat ang magpapakita niyon.

### Imodelo ang maraming-yugtong pipeline bilang pila ng mga pila

Ituring ang pipeline ng paghahatid, o anumang maraming-yugtong proseso, siklo ng insidente, pipeline ng
pagkuha ng tauhan, na kadena ng mga pila at hindi isang di-hiwalay na bloke ng "oras". Itinatakda ng unang
yugto ang kabuuang bilis ng pagdating, ng huli ang kabuuang bilis ng pagtapos, at ang kabuuang bilang ng mali at
laktaw ng pipeline ay kabuuan ng sa bawat yugto. Agad sinasabi ng balangkas na ito kung aling yugto ang sulit
pamuhunanan: ang may pinakamasamang kombinasyon ng mataas na paggamit at mataas na pagpalya o paglaktaw, hindi
ang pinakamadaling i-instrument.

### Magtakda ng tauhan at limitasyon sa WIP na isinasaalang-alang ang paggamit, hindi lang throughput

Kapag nagpapasya kung ilang reviewer o CI runner ang kailangan, huwag itugma nang eksakto ang kapasidad sa
karaniwang bilis ng pagdating. Halos walang hanggan sa praktika ang paghihintay sa pilang 100% ang karaniwang
paggamit, dahil di-pantay ang tunay na pagdating, hindi perpektong makinis. Sadyang maglaan ng puwang, at
ituring ang "halos laging abala ang aming mga reviewer" na babala ng darating na paghihintay, hindi patunay ng
mabisang paglalaan.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Walang pormal na modelo ng pila, pakiramdam sa tauhan | Mabilis magsimula; walang bagong bokabularyo | Palaging minamaliit ang pagsabog ng paghihintay malapit sa buong kapasidad |
| Batas ni Little bilang pagsusuri sa umiiral na sukatan | Mura, walang bagong tool, mabilis makahuli ng masamang kahulugan | Pagkakatugma lang ang sinusuri, hindi mag-isang nagda-diagnose ng sanhi |
| Buong simulasyon ng pila (distribusyon ng pagdating, maraming server) | Pinakatumpak na hula ng asal ng paghihintay sa ilalim ng karga | Kailangan ng tunay na kasanayan sa estadistika at pagpapanatiling hindi kayang tagalan ng karamihan |
| Pagsubaybay sa paggamit ng pinagsasaluhang resource nang walang mas malalim na modelo | Simple, maikikilos, nahuhuli ang pinakamalaking sanhi ng lumalalang paghihintay | Walang sinasabi kung bakit mataas ang paggamit o ano ang gagawin sa sanhi |

Ang pangunahing tensiyon ay **higpit laban sa paggamit**. Pinakatumpak ang buong simulasyon ng pila, pero halos
walang team sa engineering na bubuo at magpapanatili, at mas masama kaysa walang modelo ang modelong walang
nagtitiwala o nag-a-update. Nagsusuko ng kaunting katumpakan ang batas ni Little at batayang pagsubaybay sa
paggamit pero walang hinihinging espesyal na kasanayan at direktang kumakabit sa mga sukatang kinokolekta na
para sa mga paksa 2.4 hanggang 2.6. Gawing default ang murang pagsusuring ito, at ireserba ang buong simulasyon
sa bihirang kaso kung saan sapat na mahal ang iisang pinagsasaluhang resource, malaking CI fleet, espesyal na
pool ng review, para bigyang-katwiran ang pamumuhunan.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Talaga bang natutugunan ng nasukat naming work in process, bilis ng pagdating, at cycle time ang batas ni
   Little, at kung hindi, bakit?** Ito ang pinakamabilis na diagnosis ng masamang kahulugan ng sukatan. Lakarin
   nang magkakasama ang aktuwal na numero, at kung hindi halos tumutugma, tuntunin sa tiyak na di-pagkakapare-
   pareho ng kahulugan sa halip na iwaksi ang pagsusuri.

2. **Aling pinagsasaluhang resource sa aming pipeline ang tumatakbo malapit sa buong paggamit, at alam ba talaga
   namin ang numero?** Karamihan ng team ay makapagpapangalan ng resource na "laging mukhang abala" pero hindi
   pa ito direktang nasukat. Tukuyin ang dalawa o tatlong pinakalimitado at kumuha ng tunay na numero.

3. **Pinaghahalo ba namin ang tagumpay, pagpalya, at paglaktaw sa iisang throughput, at ano ang makikita kung
   paghihiwalayin?** Maaaring tumaas ang iisang bilang ng "natapos" kahit bumababa ang kalidad o tahimik na
   tinatalikuran ang gawa. Kalkulahin muli ang throughput ng kamakailang panahon bilang tatlong numero at
   talakayin ang inilalantad.

4. **Nasaan sa pipeline ang tunay na bara, ang pinakamabagal na yugtong nagtatakda ng tulin ng lahat sa ibaba?**
   Madalas namumuhunan ang team sa pagpapabilis ng pinakamadaling pabutihin sa halip na ng talagang humahadlang.
   Tukuyin ang yugtong may pinakamasamang kombinasyon ng mataas na paggamit at mataas na pagpalya o laktaw.

5. **Kung magdadagdag kami ng kapasidad sa pinakalimitado naming resource, bubuti ba talaga ang paghihintay, o
   lalaki lang ang demand para punan?** Pinaghihiwalay nito ang tunay na kakulangan sa kapasidad sa problema sa
   demand, at binabago ng sagot kung dagdag-tauhan, limitasyon sa WIP, o pagbabago sa pag-priyoridad bago
   pumasok sa pila ang tamang lunas.

6. **Binago ba namin ang kahulugan ng "ginagawa" o "dumating" sa paraang nagpaganda sa dashboard nang walang
   pagbabago sa talagang nangyari sa gawa?** Sulit itanong nang tapat at tiyak, na may tunay na halimbawa mula sa
   nakaraang taon, sa halip na ituring na hinuha lang.

## Pananaw ayon sa sektor

**Startup.** Sa iilang inhinyero, sapat na maikli ang karamihan ng pila kaya kalabisan ang pormal na pagsusuri.
Mas maliit ang kapaki-pakinabang na kaugalian: pansinin kapag ang isang tao, madalas pinakasenior, ay naging
de facto na pinagsasaluhang resource na hinihintay ng lahat, at ituring itong problema sa paggamit na sulit
pangalanan kahit walang pormal na modelo.

**Maliit na negosyo.** Bihirang mangailangan ang maliit na team ng higit sa pagsubaybay sa paggamit ng isa o
dalawang tunay na pinagsasaluhang resource, madalas iisang reviewer o iisang deploy pipeline, at pagbabantay sa
puntong ang "karaniwang available" ay tahimik na nagiging "karaniwang bara". Sapat ang spreadsheet; hindi
kailangan ang nakatalagang tool sa lawak na ito.

**Malaking organisasyon.** Mabilis dumami ang pinagsasaluhang resource sa lawak na ito: sentral na platform
team, pinagsasaluhang lupon ng pagsusuri sa seguridad, CI fleet na naglilingkod sa dose-dosenang product team.
Ito mismo ang mga resource kung saan nagbubunga ang pagsubaybay sa paggamit, dahil maaaring tahimik na pahinain
ng iisang sobrang-kargang resource ang oras ng paghahatid ng bawat umaasang team, at walang sukatan ng alinmang
team ang maglalantad ng sanhing nasa labas ng sariling pipeline.

**Pamahalaan.** Madalas idinaraan ng mga programang pangmaraming-ahensiya at vendor ang gawa sa mga
pinagsasaluhang lupon ng pag-apruba, proseso ng akreditasyon sa seguridad, at testing environment na walang
iisang team ang may kontrol o makapagbabago ng laki. Ang pagsusuri ng pila sa mga pinagsasaluhang tarangkahan
na ito, bilis ng pagdating, kapasidad, paggamit, ay madalas pinakamalinaw na ebidensiya para sa kaso sa negosyo
na magdagdag ng kapasidad o baguhin ang pagbabatch ng gawa bago makarating sa tarangkahan.

## Mga halimbawa

**Malaking organisasyon.** Napansin ng panloob na platform team ng isang cloud infrastructure na provider na
gumapang pataas ang lead time for changes (paksa 2.10) sa bawat product team na umaasa sa pinagsasaluhang CI
fleet nito, kahit walang iisang team na nagbago ng paraan ng paggawa. Natuklasan ng pagsusuri ng paggamit na
mahigit 90% abala ang fleet sa pangunahing oras, lampas na sa puntong hinuhulaan ng teorya ng pila na matindi at
hindi unti-unti ang paglaki ng paghihintay. Nagdagdag ng kapasidad sa CI ang platform team at nagpakilala ng
patakarang patas-na-bahagi sa pag-iskedyul para hindi masolo ng biglang aktibidad ng isang team ang pila. Mahigit
nakalahati ang median na paghihintay sa CI sa loob ng isang buwan, patunay na isang pinagsasaluhan at
di-nakikitang pila ang bara sa simula pa.

**Pamahalaan.** Dalawang taong sinubaybayan ng digital service team ng isang pambansang ahensiya sa permit ang
pagproseso ng aplikasyon bilang iisang throughput na "saradong kaso bawat linggo", at mukhang matatag ang numero.
Natuklasan ng mas masusing pagsusuri, sa paghati sa mga kasong inaprubahan, tinanggihan, at tinalikuran ng
aplikante matapos ang mahabang pagkaantala, na halos natriple ang antas ng pagtalikod sa parehong panahon habang
pirmi ang pag-apruba. Ipinakita ng batas ni Little, na inilapat sa pila ng caseworker, na higit na lumaki ang
work in process kaysa sa ipinahihiwatig ng nakasaad na karaniwang oras ng pagproseso, ibig sabihin tahimik na
naiipon ang mga kaso sa estadong hindi binibilang na "naghihintay". Muling inayos ng ahensiya ang kahulugan ng
pagsubaybay para tapat na bilangin ang bawat bukas na kaso at nagdagdag ng kapasidad ng caseworker na sukat
para manatiling mababa sa 85% ang paggamit, na sinusubaybayan na ngayon bilang tuluy-tuloy na target sa operasyon
kasabay ng throughput.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng batayang pagsusuri ng pila ay ginagawa nitong tiyak at naipagtatanggol na desisyon ang "parang
mabagal ang pipeline", magdagdag ng puwang sa pinagsasaluhang resource na ito, paghiwalayin ang halong
sukatang ito sa tunay na bahagi, sa halip na malabong pagtutulak na "magtrabaho nang mas mabilis" na
nakaliligtaan ang tunay na sanhi. Ang halimbawa ng cloud infrastructure sa itaas, nakalahating paghihintay mula
sa ayos sa kapasidad at pag-iskedyul at hindi sa anumang pagbabago sa asal ng mga team, ang padrong maaasahang
nililikha ng pagsusuring ito: halos laging mas mura ang lunas kaysa sa paghingi sa bawat team sa ibaba na mas
mabilis kumilos sa paligid ng barang hindi nila nakikita.

Talagang mababa ang kabuuang gastos. Walang bagong tool na kailangan ang batas ni Little at pagsubaybay sa
paggamit lampas sa hinihingi na ng mga paksa 2.4 hanggang 2.6: bilis ng pagdating, work in process, at cycle
time. Karamihan ng pamumuhunan ay disiplinang analitikal, paghahambing ng mga numero sa isa't isa at
pana-panahong pagsusuri sa paggamit ng pinagsasaluhang resource bago ito maging susunod na di-maipaliwanag na
paglala ng lead time.

## Mga anti-pattern at patibong

- **Pagsukat ng kapasidad ng pinagsasaluhang resource nang eksaktong tugma sa karaniwang bilis ng pagdating:**
  tiyak na mataas na paggamit at lumalalang paghihintay tuwing kahit saglit na di-pantay ang demand.
- **Pag-uulat ng mean na paghihintay lang, hindi kailanman percentile:** itinatago ang mahabang buntot na
  pinakamahalaga sa mga naghihintay roon.
- **Paghalo ng tagumpay, pagpalya, at paglaktaw sa iisang throughput:** ang pangunahing daan ng paggi-game sa
  paksang ito. Ang team na may presyon ay maaaring magpakitang malusog ang throughput sa tahimik na
  pagpapaakyat ng laktaw, tinalikurang ticket, tahimik na ibinagsak na hiling, gawang hindi kailanman
  binibilang na pagpalya. Ang guardrail ay subaybayan ang pagdating, tagumpay, pagpalya, at laktaw bilang apat
  na hiwalay at nakikitang numero, ang parehong disiplinang hinihingi ng paksa 1.2 sa bawat sukatan sa aklat,
  para hindi makapagtago ang umaakyat na laktaw sa likod ng patag na tsart ng throughput.
- **Pagturing na papuri ang "laging abala ang aming mga tao":** sintomas ito ng mataas na paggamit, ang
  pangunahing sanhi ng mahaba at di-mahulaang paghihintay.
- **Muling pagtukoy sa "ginagawa" para tahimik na paliitin ang work in process:** inililipat ang gawa sa
  estadong hindi binibilang, "naka-block", "nakahinto", nang hindi binabago kung gaano katagal matatapos, at
  sinisira ang pagsusuri ng batas ni Little na sana'y nakahuli.
- **Pag-aakalang hindi kailangang panatilihin ang modelo ng pila kapag nabuo:** palaging nagbabago ang padron ng
  pagdating at kapasidad, at lumilikha ng kumpiyansang maling hula ang lumang modelo.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Walang pilang hayag na sinusukat; pakuwento ang usapan sa paghihintay na "parang
  mabagal".
- **Antas 2, Pagpapaunlad:** Sinusubaybayan ang bilis ng pagdating, work in process, at cycle time sa kahit
  isang pipeline, pero hindi kailanman sinusuri laban sa batas ni Little o sa paggamit ng pinagsasaluhang
  resource.
- **Antas 3, Pag-iistandardisa:** Nakagawiang pagsusuri ng pagkakatugma ang batas ni Little sa mga pipeline, at
  hayag na sinusubaybayan ang paggamit ng pinakamahahalagang pinagsasaluhang resource.
- **Antas 4, Pamamahala:** Hiwalay na sinusubaybayan ang tagumpay, pagpalya, at laktaw sa bawat mahalagang pila,
  at target sa paggamit, hindi lang karaniwang demand, ang gamit sa desisyon sa kapasidad.
- **Antas 5, Pag-oorkestra:** Iminomodelo ng organisasyon ang pangunahing pipeline bilang pila ng mga pila,
  sistematikong tinutukoy ang tunay na bara, at makapagtuturo ng tiyak na pagbabago sa kapasidad o proseso dahil
  sa pagsusuri ng pila, na may nasukat na pagbuti sa paghihintay.

## Mga ideyang pag-uusapan

1. Pumili ng isa sa aming pipeline at tingnan kung natutugunan ng mga numero nito ang batas ni Little ngayon.
2. Pangalanan ang iisang pinagsasaluhang resource na sang-ayon ang karamihan na "laging abala", at alamin ang aktuwal na paggamit.
3. Ano ang magiging hitsura ng tsart ng throughput kung hahatiin sa tagumpay, pagpalya, at laktaw noong nakaraang quarter?
4. Kung magdadagdag ng kapasidad sa eksaktong isang pinagsasaluhang resource ngayong taon, alin, at anong ebidensiya ang magbibigay-katwiran?

## Mahahalagang punto

- Ang **batas ni Little**, work in process ay katumbas ng bilis ng pagdating na pinarami sa cycle time, ay
  patunay, hindi heuristiko, at pinakamurang pagsusuri kung magkakatugma ang mga sukatan ng paghahatid.
- **Matindi, hindi unti-unti, ang paglaki ng paghihintay habang lumalapit sa buong kapasidad ang paggamit.**
  Ituring na babala, hindi papuri, ang "laging abala".
- Subaybayan nang hiwalay ang **bilis ng pagdating, tagumpay, pagpalya, at paglaktaw**; ang paghalo sa iisang
  throughput ang pangunahing paggi-game ng paksa.
- Imodelo ang maraming-yugtong pipeline bilang **pila ng mga pila**, at mamuhunan sa yugtong may pinakamasamang
  kombinasyon ng mataas na paggamit at pagpalya o laktaw, hindi sa pinakamadaling pabutihin.
- Piliin ang mura at magagamit na pagsusuri, **batas ni Little at pagsubaybay sa paggamit**, kaysa sa buong
  simulasyon ng pila na kakaunting team ang kayang tagalan.

## Mga sanggunian at karagdagang babasahin

- Little, John D. C. "A Proof for the Queuing Formula: L = λW." *Operations
  Research*, 1961.
- Kleinrock, Leonard. *Queueing Systems, Volume 1: Theory*.
  Wiley-Interscience, 1975.
- Wescott, Bob. *The Every Computer Performance Book: How to Avoid and
  Solve Performance Problems on the Computer Systems You Work With*.
  CreateSpace Independent Publishing Platform, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow:
  Second Generation Lean Product Development*. Celeritas Publishing, 2009.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*.
  Actionable Agile Press, 2015.
