# 2.6 Cycle time at ang mga bahagi nito

## Pangkalahatang-ideya at motibasyon

Ang **cycle time** ay panloob na paghimay ng flow time ng pagbabago (paksa 2.4) sa mga bumubuong yugto sa
engineering: oras ng pag-code, oras ng review, oras ng pagsubok, at oras ng deploy, na minsan ay lalo pang
hinahati sa pickup time (gaano katagal naghihintay ang pagbabago bago may magsimulang gumawa) at active time
(gaano katagal kapag may gumagawa na). Iisang numero ang ibinibigay ng flow time kung gaano katagal ang
pagbabago mula dulo hanggang dulo sa buong value stream, habang sinasabi ng
[cycle time](https://en.wikipedia.org/wiki/Cycle_time) kung saan talaga napupunta ang oras pagdating sa
engineering, ang suson ng diagnosis na ipinangako ng paksa 2.4 na nasa ilalim ng sarili nitong buod na
numero.

Mahalaga ang pagkakaibang ito dahil hindi maikikilos nang mag-isa ang "masyadong mahaba ang lead time". Iba
ang interbensiyong kailangan ng team na oras ng pag-code ang nangingibabaw sa lead time kaysa sa team na
tatlong-araw na pila ng review ang nangingibabaw, at iba na naman sa team na nauubos ang karamihan ng oras
sa marupok at mabagal na test suite. Kung wala ang paghimay ng cycle time, karaniwang hinuhulaan ng mga team
ang bara, at sapat na madalas na mali ang hula kaya nasasayang ang tunay na pagsisikap sa pag-ayos ng maling
yugto habang hindi nagagalaw ang aktuwal na hadlang.

Sa malalaking team, ang paghimay ng cycle time ang nagpapalit sa paglala ng lead time sa buong organisasyon
mula misteryo tungo sa tiyak at matutugunang problema. Kapag dose-dosenang team ang nagsasalo sa iisang
imprastruktura, maaaring sabay-sabay na hinihila pababa ng iisang bara sa review o mabagal na
pinagsasaluhang pipeline ng CI ang lead time ng bawat team, at tanging paghahambing ng cycle time sa mga team
ang naglalantad ng pinagsasaluhang ugat na iyon, sa halip na mag-isa-isang hulaan ng bawat team ang sariling
lokal na paliwanag.

## Mga pangunahing prinsipyo

- **Ipinaliliwanag ng cycle time ang lead time; hindi ito pumapalit.** Iulat nang magkasama, cycle time bilang
  diagnosis at lead time bilang buod.
- **Karaniwang oras ng paghihintay ang nangingibabaw sa active time.** Karamihan ng pagkaantala sa paghahatid
  ng software ay gawang nakatengga sa pila, hindi aktibong pagsisikap (direktang saklaw ng paksa 2.5 sa flow
  efficiency).
- **Himayin ayon sa yugto bago magpanukala ng lunas.** Nasasayang ang pagsisikap ng lunas na nakatutok sa
  maling yugto at maaaring makasira ng loob ng team na pinagsasabihang "magtrabaho nang mas mabilis" kung
  nasa iba ang tunay na bara.
- **Pagkakataon sa pamumuhunan sa platform ang barang pinagsasaluhan ng maraming team,** hindi lang serye ng
  problema ng bawat team.
- **Lantad ang datos ng cycle time sa parehong panganib ng paggi-game gaya ng flow time** (paksa 2.4):
  bantayan ang mga hangganan ng yugtong tahimik na lumilipat para pagandahin ang numero.

## Mga rekomendasyon

### Hayag na i-instrument ang bawat hangganan ng yugto

Hatiin ang paglalakbay ng pagbabago sa mga pinangalanang yugtong may malinaw at nai-instrument na hangganan:
pag-code (unang commit hanggang pagbukas ng pull request), pickup (pagbukas ng pull request hanggang unang
review), review (unang review hanggang pag-apruba), at deploy (pag-apruba hanggang production). Awtomatikong
kunin ang timestamp ng bawat paglipat mula sa mga pangyayari sa version control at CI/CD, hindi mula sa
sariling iniulat na pagsubaybay ng yugto, inilalapat ang parehong prinsipyo ng
instrumentasyon-kaysa-sariling-ulat mula sa paksa 1.5.

### Paghiwalayin ang oras ng paghihintay at active time sa loob ng bawat yugto

Sa loob ng review, halimbawa, ihiwalay ang oras na nakatengga ang pull request sa paghihintay na magsimula
ang reviewer (wait time) sa oras ng aktibong usapan sa review kapag nagsimula na (active time). Karaniwang
inilalantad ng pagkakaibang ito na pila, hindi pagsisikap, ang nangingibabaw na gastos, na tumuturo sa
lubhang ibang lunas (dagdag na kapasidad ng reviewer, mas mahusay na abiso, mas maliliit na pull request)
kaysa sa lunas na nagpapabilis sa mismong usapan sa review.

### Hanapin muna ang pinagsasaluhang bara bago mag-diagnose team-by-team

Kapag maraming team ang nagpapakita ng parehong yugto bilang nangingibabaw na pagkaantala, mabagal na
pinagsasaluhang CI pipeline, sobrang-kargang pinagsasaluhang pool ng review, madalang na pinagsasaluhang
release train, pagkakataon sa pamumuhunan sa antas ng platform ang pinagsasaluhang sanhing iyon, hindi serye
ng magkakahiwalay na lokal na problema. Pagsamahin ang datos ng cycle time sa mga team para sadyang hanapin
ang padrong ito bago ipalagay na natatangi sa bawat team ang bara nito.

### Gamitin ang cycle time para magtakda ng makatotohanan at pang-yugtong target ng pagbuti

Sa halip na iisang target na "bawasan ng 20% ang lead time", na walang gabay sa team kung saan tututok,
gamitin ang paghimay para magtakda ng target bawat yugto: "bawasan ang median na paghihintay sa review mula
dalawang araw tungo sa apat na oras". Mas madaling kilusan ang tiyak at pang-yugtong layunin at mas madaling
patunayang nakamit sa tunay na pagbabago ng proseso at hindi sa di-kaugnay na paglipat sa ibang lugar.

### Bantayan ang paggi-game sa hangganan ng yugto

Gaya ng maaaring paglihis ng simula at dulo ng flow time (paksa 2.4), maaaring lumipat ang hangganan ng bawat
yugto sa paraang nagpapaganda sa numero ng tiyak na yugto nang walang tunay na pagbuti, halimbawa, pagmarka
na "nagsimula" ang review sa sandaling italaga ang reviewer sa halip na kapag talagang binasa na ang
pagbabago. Pana-panahong i-audit ang instrumentasyon ng hangganan laban sa nakadokumentong kahulugan.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Magaspang na cycle time (dalawa o tatlong yugto) | Madaling i-instrument at ipaliwanag | Maaaring hindi maituro nang sapat na tumpak ang aktuwal na bara |
| Pinong cycle time (maraming yugto, hati ng paghihintay at aktibo) | Tumpak na diagnosis, maikikilos na pang-yugtong target | Mas maraming pagsisikap sa instrumentasyon; mas maraming numerong pananatilihin |
| Pagsusuri ng cycle time team-by-team | Nakaangkop sa aktuwal na daloy ng bawat team | Maaaring makaligtaan ang pinagsasaluhang bara sa likod ng magkakahawig na lokal na numero |
| Pinagsamang pagsusuri sa mga team | Naglalantad ng pinagsasaluhang bara sa antas ng platform | Kailangan ng standardisadong kahulugan ng yugto para maging makabuluhan |

Ang pangunahing tensiyon ay **katumpakan ng diagnosis laban sa gastos ng instrumentasyon**. Mas maikikilos
ang diagnosis ng mas pinong pagsubaybay pero mas mahal buuin at panatilihin, at mas maraming numerong
kailangang maunawaan at pagkatiwalaan ng team. Lutasin ito sa pagsisimula sa magaspang (pag-code, review,
deploy) at pagdaragdag ng pinong hati, paghihintay laban sa aktibo sa isang yugto, kapag nakumpirmang tunay
at umuulit na bara ang yugtong iyon na sulit sa dagdag na pamumuhunan.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Kung lumala ang lead time ngayon, masasabi ba namin sa loob ng isang oras kung aling yugto ang may sala,
   gamit ang datos at hindi hula?** Ito ang pangunahing pagsubok kung talagang nagsisilbi sa diagnosis ang
   instrumentasyon ng cycle time. Kung hindi ang tapat na sagot, sulit isara ang puwang bago ang susunod na
   paglala.

2. **Sa loob ng nangingibabaw na baradong yugto, gaano ang paghihintay laban sa aktibong oras?** Karamihan ng
   team ay ipinapalagay na aktibong pagsisikap ang hadlang bago tingnan, kung karaniwang pila ang mas malaking
   gastos. Kunin ang aktuwal na hati ng pinakamabagal na yugto at tingnan kung totoo ang palagay.

3. **Maraming team ba ang may parehong nangingibabaw na bara, na nagpapahiwatig ng lunas sa antas ng platform
   at hindi ng team?** Pagsamahin ang datos ng cycle time at hayag na hanapin ang padron bago ipalagay na
   lokal ang sanhi ng kabagalan ng bawat team.

4. **Nagtakda ba kami ng target bawat yugto, o iisang pangkalahatang target sa lead time na walang gabay kung
   saan tututok?** Pinahuhula ng malabong target ang team kung saan mamumuhunan; hindi ng pang-yugtong target.
   Tingnan ang kasalukuyang layunin laban sa pagkakaibang ito.

5. **May hangganan ba ng yugto sa aming instrumentasyon na lumihis sa nakadokumentong kahulugan sa paglipas
   ng panahon?** Lantad ang hangganan ng yugto sa parehong paglihis ng kahulugan gaya ng flow time (paksa
   2.4). I-audit ang sample ng kamakailang paglipat laban sa nakasulat na kahulugan.

6. **Paano nag-iiba sa aming datos ng cycle time ang kulturang mabigat ang review at ang kulturang
   nagtitiwala?** Mas mahaba ang oras sa yugto ng review ng team na masinsin at maraming ikot kaysa sa team
   na nagtitiwala sa iisang pag-apruba; talakayin kung sadyang pagpili ba ang kasalukuyang balanse o default
   na di-nasuri.

## Pananaw ayon sa sektor

**Startup.** Karaniwang oras ng pag-code ang nangingibabaw sa cycle time, hindi review o deploy, dahil
kakaunti ang proseso. Habang lumalaki ang team lampas sa iilang inhinyero, bantayan lalo ang paghihintay sa
review, dahil karaniwang iyon ang unang yugtong bumabagal habang mas maraming gawa ang dumaraan sa mas
kaunting reviewer.

**Maliit na negosyo.** Karaniwang inilalantad na ng batayang analytics ng platform ng version control ang
sapat na oras sa antas ng yugto (oras hanggang unang review, oras hanggang merge) nang walang sariling
instrumentasyon. Tumutok muna sa yugto ng review, dahil ito ang pinakakaraniwang maagang bara at
pinakamadaling ayusin sa maliit na pagbabago ng proseso gaya ng pag-ikot ng reviewer.

**Malaking organisasyon.** Karaniwan at mataas ang pakinabang na mahanap ang barang pinagsasaluhan ng
dose-dosenang team: maaaring tahimik na binubuwisan ng iisang sobrang-kargang pila ng CI o sapilitang sentral
na hakbang ng review ang lead time ng buong organisasyon. Mamuhunan sa pagsasama ng cycle time sa mga team
para lumitaw ang mga pinagsasaluhang hadlang sa halip na mag-isa-isang mag-diagnose ang bawat team.

**Pamahalaan.** Matibay at kongkretong tool ang datos ng cycle time para bigyang-katwiran ang modernisasyon
ng proseso sa nagdududang stakeholder, dahil higit na mas mapanghikayat ang "apat na araw ang karaniwang
paghihintay sa review dahil sa iisang baradong papel sa pag-apruba" kaysa sa abstraktong "mabagal ang aming
proseso".

## Mga halimbawa

**Malaking organisasyon.** Napansin ng pamunuan ng engineering ng isang cloud infrastructure na kompanya na
sabay-sabay na umaakyat ang lead time sa halos bawat team. Inilantad ng pinagsamang cycle time na
paghihintay sa review, hindi aktibong oras ng review, ang nangingibabaw at pinagsasaluhang sanhi: naging bara
ang isang maliit at sentralisadong team ng pagsusuri sa seguridad habang mas mabilis dumami ang mga team na
nangangailangan ng pag-apruba nito kaysa sa paglaki ng team. Nalutas ang pinagsasaluhang bara ng pagpapalawak
at pagsasanay ng mas malawak na pool ng sertipikadong reviewer sa seguridad, sa halip na hingin sa bawat team
na mag-code o sumubok nang mas mabilis, at bumaba ang lead time sa lahat sa loob ng isang quarter.

**Pamahalaan.** Napilitan ang digital services team ng isang pamahalaang panlalawigan na bawasan ang lead
time, at una ay hiniling sa mga inhinyero na magtrabaho nang mas mabilis, likas pero sa huli ay
di-nakatutulong na kutob. Ipinakita ng paghimay na halos hindi nagbago ang aktibong oras ng pag-code taon-taon;
halos buong paglala ay mula sa lumalaking pila sa sapilitang yugto ng pagsusuri ng arkitektura na ipinakilala
labingwalong buwan bago nito bilang hakbang sa pagsunod. Muling idinisenyo ng team ang pagsusuring iyon bilang
mas magaang prosesong nakaantas sa panganib para sa mababang panganib na pagbabago, na malaking nagbawas sa
paghihintay sa review habang pinananatili ang buong higpit para sa tunay na mataas ang panganib.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng paghimay ng cycle time ay nakatutok at mabisang pamumuhunan: maaayos ng organisasyong eksaktong
nakaaalam kung aling yugto ang bara ang yugtong iyon sa halip na ikalat nang manipis ang pagsisikap sa buong
proseso sa pag-asang may makatulong. Karaniwan ang halimbawa ng pagsusuri sa seguridad sa itaas: nalutas ng
tumpak na nakatutok na lunas, pagpapalawak ng iisang tiyak na baradong resource, ang problema sa buong
organisasyon nang higit na mas mura kaysa sa malawak at di-nakapokus na inisyatibang "pabilisin ang
paghahatid".

Ang kabuuang gastos ay ang pagsisikap sa instrumentasyon para maaasahang makuha ang timestamp sa antas ng
yugto at ang tuluy-tuloy na disiplina ng pana-panahong pag-audit sa hangganan laban sa paglihis. Sulit ang
gastos dahil ang kapalit, paghuhula ng bara at pag-ayos ng maling yugto, ay nagsasayang ng higit na mas
maraming pagsisikap sa engineering sa paglipas ng panahon kaysa sa mismong instrumentasyon.

## Mga anti-pattern at patibong

- **Pagtugon sa paglala ng lead time nang walang diagnosis ng cycle time:** madalas humahantong sa pag-ayos ng
  maling yugto.
- **Pag-aakalang aktibong pagsisikap, hindi paghihintay, ang nangingibabaw:** karaniwang mali; pila ang
  nangingibabaw sa karamihan ng tunay na pipeline (paksa 2.5).
- **Pagkaligta sa pinagsasaluhang bara dahil team-by-team lang ang pagsusuri:** naiiwang di-natutuklasan ang
  lunas sa platform na mataas ang pakinabang.
- **Pagtatakda ng malabong pangkalahatang target sa lead time na walang gabay bawat yugto:** pinahuhula ang
  team kung saan tututok.
- **Paglihis ng kahulugan ng hangganan ng yugto:** pinagaganda ang numero ng tiyak na yugto nang walang tunay
  na pagbuti.
- **Pag-instrument ng bawat posibleng pinong yugto bago kumpirmahin kung alin ang tunay na bara:** nasasayang
  ang pagsisikap sa detalyeng wala pang pinababatirang desisyon.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Hindi hinihimay ang cycle time; hinuhulaan ng mga team ang bara kapag lumala ang
  lead time.
- **Antas 2, Pagpapaunlad:** Impormal na sinusubaybayan ng ilang team ang magaspang na oras sa yugto, pero
  walang pare-parehong instrumentasyon o paghahambing sa mga team.
- **Antas 3, Pag-iistandardisa:** Pare-parehong na-instrument sa buong organisasyon ang hangganan ng yugto, na
  nakahiwalay ang paghihintay sa aktibong oras sa mga nangingibabaw na baradong yugto.
- **Antas 4, Pamamahala:** Aktibong inilalantad ng pinagsamang cycle time ang mga pinagsasaluhang bara;
  pumapalit ang pang-yugtong target sa malabong pangkalahatang layunin sa lead time.
- **Antas 5, Pag-oorkestra:** Direktang nagtutulak ng pag-priyoridad sa pamumuhunan sa platform ang datos ng
  cycle time, at makapagtuturo ang organisasyon ng tiyak at nakatutok na lunas, pinalawak na pool ng review,
  mas mabilis na pinagsasaluhang pipeline, na masusukat na nagpabuti sa lead time ng maraming team nang sabay.

## Mga ideyang pag-uusapan

1. Ano ang kasalukuyan naming nangingibabaw na baradong yugto, at gaano kami kasigurado sa sagot?
2. Gaano sa oras ng baradong yugtong iyon ang paghihintay laban sa aktibo?
3. May mga team ba kaming nagsasalo sa parehong bara, na nagpapahiwatig ng lunas sa antas ng platform?
4. Kailan kami huling nagtakda ng pang-yugto, hindi pangkalahatan, na target sa pagbuti ng paghahatid?
5. May kahulugan ba ng hangganan ng yugto sa aming tooling na nagbago nang walang dokumentasyon?

## Mahahalagang punto

- **Hinihimay ng cycle time ang flow time** sa mga yugto sa engineering, pag-code, review, pagsubok, deploy,
  at ang suson ng diagnosis sa ilalim ng buod na numerong iyon.
- Paghiwalayin ang **oras ng paghihintay at aktibong oras** sa bawat yugto; karaniwang pila ang nangingibabaw
  sa aktibong pagsisikap (paksa 2.5).
- Hanapin ang **pinagsasaluhang bara sa mga team** bago ipalagay na partikular sa team ang pagbagal; madalas
  pagkakataon sa pamumuhunan sa platform ang pinagsasaluhang sanhi.
- Magtakda ng **pang-yugtong target ng pagbuti**, hindi malabong pangkalahatang layunin, para malaman ng team
  kung saan eksaktong tututok.
- Lantad ang hangganan ng yugto sa parehong panganib ng **paglihis ng kahulugan** gaya ng flow time; i-audit
  nang pana-panahon.
- Ibinibigay ng paksa 2.7 ang pinagbabatayang matematika, ang batas ni Little, kung bakit sabay gumagalaw ang
  work in process at cycle time.

## Mga sanggunian at karagdagang babasahin

- *The Principles of Product Development Flow*, by Donald G. Reinertsen
  (teorya ng pila at pangangatwiran sa laki ng batch sa likod ng pagsusuri ng cycle time).
- *Actionable Agile Metrics for Predictability*, by Daniel S. Vacanti
  (pagsukat ng cycle time at batay sa daloy para sa paghahatid ng software).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (lead time at ang ugnayan nito sa pagganap sa paghahatid).
- *The Goal*, by Eliyahu M. Goldratt (theory of constraints, at ang prinsipyo ng paghahanap at pag-ayos ng
  aktuwal na bara sa halip na mag-optimize saanman).
