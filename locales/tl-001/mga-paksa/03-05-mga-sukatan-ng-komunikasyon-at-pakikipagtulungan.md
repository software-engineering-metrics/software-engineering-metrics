# 3.5 Mga sukatan ng komunikasyon at pakikipagtulungan

## Pangkalahatang-ideya at motibasyon

Ang **komunikasyon at pakikipagtulungan**, ang C sa SPACE (paksa 3.1), ay sumusukat kung paano talaga dumadaloy
ang impormasyon sa pagitan ng mga tao at team: gaano kadaling matagpuan ang dokumentasyon, gaano kapantay ang
pagkalat ng kaalaman sa team, gaano kahusay na naiuugnay ang pagdepende sa pagitan ng mga team, at kung paano
sumasali ang mga bagong kasapi sa daloy ng pinagsasaluhang pag-unawa. Madalas ito ang pinakakulang sa
instrumentasyon sa lima, mismo dahil mas mahirap obserbahan kaysa sa datos ng paghahatid at di-gaanong personal
kaysa sa datos ng kasiyahan, at pagkakamali ang puwang na iyon, dahil madalas ang pagkasira dito ang ugat ng mga
problemang lumilitaw, na mali ang pinag-uukulan, sa bawat ibang dimensiyon.

Ang tumataas na change failure rate (paksa 2.10) na mukhang problema sa pagsubok ay minsan problema pala sa
komunikasyon: team na hindi nakaalam ng pagbabago sa dependency hanggang masira sa production. Ang bumababang
takbo ng kasiyahan (paksa 3.2) na mukhang problema sa karga ay minsan problema pala sa pagkakahiwalay:
inhinyerong tahimik na naiwan sa mga usapang pinagpapasyahan ang mga bagay. Ang pangunahing argumento ng paksang
ito ay dapat direktang sukatin ang komunikasyon at pakikipagtulungan dahil nagbabalatkayo ang pagkabigo nito bilang
ibang problema, at ang team na humahabol sa maling ugat ay nagsasayang ng tunay na pagsisikap sa pag-ayos ng
maling bagay.

Sa malalaking team, istruktural na humihirap panatilihin ang dimensiyong ito habang lalong humahalaga. Sa
araw-araw na pagkakalapit nangyayari ang pag-uugnayan ng team na lima at halos walang kailangang sadyang pagsukat;
ang organisasyong limang daan na nakakalat sa mga sona ng oras at yunit ng negosyo ay umaasa sa dokumentasyon,
pagkamatatagpuan, at mga mekanismo ng pag-uugnayan sa mga team na kailangang sadyang idisenyo at aktibong
bantayan, dahil hindi na umaabot nang ganoon kalayo ang mga impormal na daluyang gumana sa maliit na lawak.

## Mga pangunahing prinsipyo

- **Madalas nagbabalatkayo bilang ibang problema ang pagkasira ng komunikasyon.** Maaaring may ugat sa
  pakikipagtulungan ang isyu sa kalidad o kasiyahan.
- **Ito ang dimensiyong pinakamahirap i-instrument nang awtomatiko**, at ang tukso ay tuluyan itong laktawan; sadyang
  labanan iyon.
- **Masusukat na panganib ang pagtitipon ng kaalaman, hindi lang malabong pag-aalala.** Subaybayan kung gaano kakitid
  ang may hawak ng kritikal na kaalaman.
- **Madalas di-nakikita ng mga kasangkot ang gusot sa pagdepende ng mga team** hanggang may direktang sumukat.
- **Direkta at masusukat na kinatawan ang bilis ng onboarding** kung gaano talaga kahusay dumadaloy ang
  pinagsasaluhang pag-unawa sa organisasyon.

## Mga rekomendasyon

### Direktang sukatin ang pagtitipon ng kaalaman

Subaybayan kung ilan ang may kakayahang mag-review, magbago, o magpatakbo ng bawat kritikal na bahagi ng sistema:
may **[bus factor](https://en.wikipedia.org/wiki/Bus_factor)** na isa ang bahaging iisa lang ang kwalipikado, malubha
at madalas di-nakikitang panganib (mas malalim itong saklaw ng paksa sa pagpapanatili ng mga sistemang
pangmatagalan sa kapatid na aklat na `software-engineering-guide`). Ang datos ng blame sa version control, na
ipinagsama sa talaan ng pag-ikot sa on-call, ay awtomatikong makapaglalantad ng pagtitipong ito: hanapin ang mga
bahaging iisang may-akda o iisang tagatugon sa on-call ang may di-proporsiyonadong bahagi ng pagbabago o pagtugon sa
insidente sa makabuluhang panahon.

### Sukatin ang gusot sa pagdepende ng mga team gamit ang direktang senyales

Subaybayan kung gaano katagal ang hiling sa ibang team, kailangang pagbabago sa API, update sa pinagsasaluhang
library, pinag-ugnay na release, mula pagtaas hanggang paglutas, kahawig sa diwa ng paghimay ng cycle time ng paksa
2.6 pero sadyang inilapat sa pag-uugnayan sa pagitan ng mga team at hindi sa loob. Ang team na palaging ilang linggo
naghihintay ng dependency na pag-aari ng ibang team ay may problema sa pakikipagtulungan na hindi malinis na
lilitaw sa sariling panloob na sukatan ng paghahatid ng alinman.

### Gamitin ang pagkamatatagpuan ng dokumentasyon, hindi lang pag-iral, bilang senyales

Ang wiki na puno ng luma o di-matagpuang pahina ay hindi patunay ng mahusay na komunikasyon dahil lang teknikal na
umiiral ang nilalaman sa kung saan. Kung maaari, subaybayan kung gaano kadalas talaga binubuksan ang dokumentasyon,
kung gaano kadalas nag-uulat ang bagong kasapi na hindi mahanap ang kailangang sagot, o kung gaano kadalas
paulit-ulit na itinatanong ang parehong tanong sa chat dahil ang sagot, kahit nakadokumento, ay hindi matagpuan.
Direktang ikinakabit nito ang kalidad ng dokumentasyon (paksa 4.6) sa usapin ng pakikipagtulungan ng dimensiyong ito.

### Subaybayan ang oras ng onboarding hanggang produktibong ambag bilang direktang kinatawan

Ang oras mula sa pagsali ng bagong kasapi hanggang sa unang makabuluhan at independiyenteng ambag ay matibay at
praktikal na kinatawan kung gaano talaga kahusay dumadaloy ang pinagsasaluhang pag-unawa: mabagal at di-mahulaan
ang onboarding ng team na nasa isip lang ang kaalaman; mas mabilis at mas pare-pareho ang team na talagang mahusay
ang dokumentasyon, malinaw ang pagmamay-ari, at madaling lapitan ang pagtuturo. Subaybayan nang hayag ang sukatang
ito at ituring ang mahaba o lubhang pabagu-bagong oras na senyales ng pakikipagtulungan, hindi lang usapin ng HR.

### Pana-panahong imapa ang aktuwal na network ng komunikasyon, hindi lang ang org chart

Inilalarawan ng organization chart kung sino ang dapat mag-ulat kanino; bihira nitong ilarawan kung sino talaga ang
kumakausap kanino para matapos ang gawa. Ang pana-panahon at magaang pagsusuri ng padron ng komunikasyon, mga network
ng code review (sino ang nagre-review ng gawa ng sino), o pagkakapatong ng pagdalo sa pulong, ay maaaring maglantad ng
tunay na istruktura ng pakikipagtulungan na lubhang naiiba sa pormal na chart, madalas naglalantad ng impormal na bara
(iisang taong dinaraanan ng lahat) o hiwalay na bulsa (subteam na lumihis na sa mas malawak na daloy ng impormasyon)
na kung wala ay mananatiling di-nakikita.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Walang direktang pagsukat ng pakikipagtulungan | Magaan | Napag-uukulan nang mali ang ugat sa ibang dimensiyon; nananatiling di-nakikita ang panganib |
| Pagsubaybay sa pagtitipon ng kaalaman | Direktang naglalantad ng tunay at malubhang panganib (bus factor) | Kailangang pagsamahin ang datos ng maraming sistema (version control, on-call) |
| Pagsubaybay sa gusot sa pagdepende ng mga team | Naglalantad ng problema sa pag-uugnayan na di-nakikita sa loob ng alinmang team | Kailangan ng sadyang instrumentasyon; hindi awtomatiko sa umiiral na tool |
| Pagmamapa ng network ng komunikasyon | Naglalantad ng tunay at impormal na istruktura sa likod ng org chart | Maaaring parang panghihimasok kung hindi hinawakan nang kasing-ingat ng datos ng kasiyahan |

Ang pangunahing tensiyon ay **hirap ng instrumentasyon laban sa halaga sa diagnosis**. Talagang mas mahirap sukatin
nang awtomatiko ang dimensiyong ito kaysa sa datos ng paghahatid o aktibidad, at ang hirap na iyon ang mismong dahilan
kung bakit maraming organisasyon ang lumalaktaw dito, kahit ang pagkabigo nito ay madalas ang nakatagong ugat ng mga
problemang iniuukol sa ibang dimensiyon. Lutasin ito sa pagsisimula sa mga senyales na pinakamataas ang halaga at
pinakamadaling hawakan, pagtitipon ng kaalaman at gusot sa pagdepende ng mga team, na kapwa halos nakukuha sa
umiiral na datos ng version control at pagsubaybay ng isyu, bago subukan ang mas ambisyosong pagsusuri ng network.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Alam ba namin ang bus factor ng bawat kritikal na bahagi ng sistema, o malalaman lang sa mahirap na paraan kapag
   wala ang iisang taong nakauunawa?** Kunin ang datos ng version control at on-call ng pinakakritikal na sistema at
   tapat na tingnan kung gaano katipon ang kaalaman.

2. **Gaano katagal malutas ang karaniwang hiling sa pagdepende ng mga team, at mapapansin ba ng alinmang kasangkot
   ang gusot kung hindi sadyang sinusukat?** Pumili ng kamakailang pagdepende at tuntunin ang aktuwal na timeline;
   madalas mas mahaba at mas di-nakikita ng mga kasangkot kaysa sa inaakala.

3. **Kapag may problema kami sa kalidad o kasiyahan kamakailan, maaari bang bahagi ng tunay na ugat ang pagkasira ng
   komunikasyon o pakikipagtulungan?** Balikan ang kamakailang insidente o pagbaba ng kasiyahan at itanong ito nang
   tiyak, sa halip na tanggapin ang una at mas halatang paliwanag.

4. **Gaano katagal bago makagawa ang bagong kasapi ng unang makabuluhan at independiyenteng ambag, at gaano
   pabagu-bago sa bawat tao?** Ang mahaba o lubhang pabagu-bagong onboarding ay direkta at masusukat na sintomas kung
   gaano kahusay dumadaloy ang pinagsasaluhang pag-unawa.

5. **Tumutugma ba ang impormal na network ng komunikasyon sa pormal na org chart, o may nabuong nakatagong bara o
   hiwalay na bulsa na walang nagpangalan?** Kung hindi pa kailanman direktang tiningnan, sulit talakayin ang
   kawalang iyon.

6. **Talaga bang matatagpuan ang aming dokumentasyon, o umiiral lang sa kung saang mahirap hanapin?** Tanungin ang
   kamakailang bagong kasapi, o sadyang subukang sagutin ang tunay na tanong gamit lang ang nakadokumentong
   resources, at tingnan kung paano ang karanasan.

## Pananaw ayon sa sektor

**Startup.** Likas na nangyayari ang komunikasyon sa pagkakalapit at araw-araw na usapan sa maliit na team, at
karaniwang di-kailangan ang pormal na pagsukat. Ang babantayan ay mapanganib na pagtitipon ng bus factor habang
lumalaki ang team lampas sa laki kung saan umaabot pa sa lahat ang impormal na pagsipsip, madalas mga walo hanggang
labindalawang tao.

**Maliit na negosyo.** Ang simple, pana-panahon, at tapat na usapan, "sino ang tanging nakauunawa sa sistemang ito",
ay madalas naglalantad ng pinakakritikal na panganib ng pagtitipon nang walang pormal na instrumentasyon. Unahing
idokumento ang dalawa o tatlong pinakamarupok at pinakatipong bahagi ng kaalaman.

**Malaking organisasyon.** Kapwa masamang lumalaki rito ang gusot sa pagdepende at pagtitipon ng kaalaman, dahil mas
maraming team ang mas malawak na ibabaw ng pag-uugnayan at mas maraming kritikal na sistema ang maaaring mapunta sa
lumiliit na pool ng beteranong eksperto. Sadyang mamuhunan sa instrumentasyong inirerekomenda ng paksa, dahil talagang
hindi kayang saklawin ng impormal na kamalayan ang organisasyon sa lawak na ito.

**Pamahalaan.** Maaaring lumikha ang matatagal na sistema at mahahabang panunungkulan sa pampublikong sektor ng
malubhang panganib ng bus factor sa likod ng mukhang katatagan, dahil ang sistemang hindi nagpalit ng kamay sa
sampung taon ay maaaring nakasalalay sa isa o dalawang malapit nang magretiro. Ituring ang pagsukat ng pagtitipon ng
kaalaman na usapin ng pagpapatuloy ng operasyon, hindi lang magandang gawi sa engineering.

## Mga halimbawa

**Malaking organisasyon.** Natuklasan ng platform team ng isang kompanyang logistics, matapos lang ang kritikal na
insidente habang nagbabakasyon ang isang pangunahing inhinyero, na isa ang epektibong bus factor ng ubod na routing
algorithm: ipinakita ng kasaysayan ng version control na iisang tao ang sumulat ng mahigit 90% ng kamakailang
pagbabago, at ipinakita ng talaan ng on-call na siya rin ang personal na lumutas ng bawat kaugnay na insidente sa
nakaraang dalawang taon. Nagpasimula ang team ng sadyang programa ng pagpapakalat ng kaalaman, mga sesyong
pagpapares at pag-ikot ng pagmamay-ari ng mga insidente, at ipinakita ng kasunod na pagsusuri makalipas ang walong
buwan na umakyat sa apat ang bus factor, na pinalaya ang orihinal na inhinyero para sa bago at mas mataas-ang-pakinabang
na gawa sa halip na manatiling permanenteng iisang punto ng pagkabigo.

**Pamahalaan.** Sa unang pagkakataon, sinukat ng engineering team ng isang ahensiya sa benepisyo ng estado ang gusot
sa pagdepende matapos ang paulit-ulit at impormal na napansing pagkaantala sa pinagsasaluhang serbisyo ng
pagpapatunay ng pagiging karapat-dapat. Ipinakita ng datos na labing-isang araw ang median na paghihintay sa pagbabago
mula sa team ng pinagsasaluhang serbisyo, higit na mas mahaba kaysa sa inakala ng alinmang team nang tinanong nang
impormal, at ang ugat pala ay malabo at di-dokumentadong proseso ng paghiling at hindi kakulangan sa kapasidad. Ang
paglalathala ng malinaw at simpleng proseso at nakapangakong target sa oras ng pagtugon ay nagpababa sa median sa wala
pang dalawang araw sa loob ng isang quarter, nang walang dagdag na tauhan.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng direktang pagsukat ng komunikasyon at pakikipagtulungan ay paghuli sa mga ugat na napag-uukulan nang mali
ng ibang dimensiyon: nagsasayang ng pagsisikap ang team na sinusubukang ayusin ng dagdag na pagsubok ang problema sa
kalidad na mukhang puwang sa pagsubok pero pagkasira pala ng komunikasyon, sa halip na ayusin ang pinagbabatayang
pag-uugnayan. Ipinakikita ng halimbawa ng bus factor ang pinakamatinding bersiyon ng balik na ito: ang organisasyong
maagap na nakatutuklas at nag-aayos ng malubhang panganib ng pagtitipon ay umiiwas sa kapahamakang gastos ng
pagtuklas nito sa totoong krisis, kapag talagang wala ang iisang taong nakauunawa sa kritikal na sistema.

Karamihan ng kabuuang gastos ay pagsisikap sa instrumentasyon, pagsasama ng datos ng version control, on-call, at
pagsubaybay ng isyu sa paraang hindi awtomatiko, kasama ang pana-panahong disiplina ng hayag na pagsusuri sa
pagtitipon ng kaalaman at gusot sa pagdepende. Katamtaman ang gastos kumpara sa tunay na krisis ng bus factor o
talamak at di-natugunang pagkabigo sa pag-uugnayan ng mga team.

## Mga anti-pattern at patibong

- **Paglaktaw sa dimensiyong ito dahil mahirap i-instrument nang awtomatiko:** naiiwang mali ang pinag-uukulan ng
  ugat sa ibang mas madaling sukating dimensiyon.
- **Pagturing sa org chart na tumpak na larawan ng tunay na komunikasyon:** madalas mali, at doon mismo nakatira ang
  mga nakatagong bara.
- **Pagbalewala sa bus factor hanggang pilitin ng krisis ang pagtuklas:** ang pinakamapinsalang pagkabigong binabalaan
  ng paksang ito.
- **Pag-aakalang ang pag-iral ng dokumentasyon ay pakinabang nito:** kaunti ang tunay na halaga sa komunikasyon ng
  luma o di-matagpuang nilalaman.
- **Pagsukat ng gusot sa mga team pero hindi pagkilos sa malinaw at naaayos na ugat kapag natagpuan:** nasasayang ang
  pamumuhunan sa diagnosis.
- **Pagturing sa mabagal at pabagu-bagong onboarding na purong usapin ng HR sa halip na senyales ng pakikipagtulungan
  sa engineering:** nakaliligtaan ang tunay na kapaki-pakinabang at masusukat na kinatawan.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Hindi sinusukat ang komunikasyon at pakikipagtulungan; sa krisis lang natutuklasan ang
  bus factor at gusot sa mga team.
- **Antas 2, Pagpapaunlad:** May impormal na kamalayan sa pagtitipon ng kaalaman, pero walang pare-parehong pagsukat o
  maagap na pagsisiyasat.
- **Antas 3, Pag-iistandardisa:** Pare-parehong sinusukat ang bus factor at gusot sa pagdepende para sa mga kritikal na
  sistema at pinagsasaluhang serbisyo sa buong organisasyon.
- **Antas 4, Pamamahala:** Pana-panahong naglalantad ang pagmamapa ng network ng nakatagong bara at hiwalay na bulsa,
  at sinusubaybayan ang oras ng onboarding bilang direktang kinatawan ng kalusugan ng pinagsasaluhang pag-unawa.
- **Antas 5, Pag-oorkestra:** Maagap na binabawasan ng organisasyon ang panganib ng pagtitipon at gusot bago magdulot
  ng insidente, at makapagtuturo ng tiyak na interbensiyon, sadyang pagpapakalat ng kaalaman, nilinaw na proseso ng
  pagdepende, na masusukat na nagpabuti sa dimensiyong ito.

## Mga ideyang pag-uusapan

1. Ano, nang tapat, ang bus factor ng pinakakritikal naming sistema?
2. Anong pagdepende ng mga team ang nagdulot ng pinakamaraming gusot sa nakaraang quarter, at sinukat ba namin?
3. Matatagpuan ba ng bagong kasapi ang aming dokumentasyon, o malalaman lang na teknikal itong umiiral sa kung saan?
4. Tumutugma ba ang impormal na network ng komunikasyon sa org chart?
5. Anong problema sa kalidad o kasiyahan ang maaaring may ugat sa pakikipagtulungan na hindi pa namin siniyasat?

## Mahahalagang punto

- Madalas **nagbabalatkayo bilang ibang problema** ang pagkabigo sa komunikasyon at pakikipagtulungan; nasasayang ang
  pagsisikap kapag mali ang pinag-ukulang ugat.
- Direktang subaybayan ang **pagtitipon ng kaalaman (bus factor)** gamit ang datos ng version control at on-call, sa
  halip na hintaying ilantad ng krisis.
- Sukatin nang hayag ang **gusot sa pagdepende ng mga team**; karaniwang di-nakikita ng mga kasangkot hanggang
  sukatin.
- Gamitin ang **oras ng onboarding hanggang produktibong ambag** bilang direkta at praktikal na kinatawan ng daloy ng
  pinagsasaluhang pag-unawa.
- Pana-panahong imapa ang **tunay na network ng komunikasyon**, dahil madalas lubhang naiiba sa pormal na org chart.

## Mga sanggunian at karagdagang babasahin

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021).
- *Team Topologies*, by Matthew Skelton and Manuel Pais (mga paraan ng pakikipag-ugnayan ng team at disenyo ng
  pagdepende).
- *Peopleware: Productive Projects and Teams*, by Tom DeMarco and Timothy
  Lister (impormal na istruktura ng komunikasyon at epekto sa pagiging produktibo).
- Conway, Melvin E., "How Do Committees Invent?" (1968): ang pinagmulan ng Conway's Law, tungkol sa ugnayan ng
  istruktura ng komunikasyon at istruktura ng sistema.
