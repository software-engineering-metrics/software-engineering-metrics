# 2.3 Flow velocity at flow distribution

## Pangkalahatang-ideya at motibasyon

Ang **flow velocity** ay bilang ng flow item (paksa 2.2) na natapos sa isang panahon, ang sukat ng Flow
Framework sa [throughput](https://en.wikipedia.org/wiki/Throughput). Ang **flow distribution** ay
proporsiyon ng bawat uri ng flow item, feature, depekto, panganib, at utang, sa mga natapos sa parehong
panahon. Idinisenyo ang dalawa para basahin nang magkasama: ang velocity lang ay sumasagot sa "gaano
karami ang naipadala", at ang distribution lang sa "anong uri ng gawa iyon", pero halos walang kahulugan
ang alinman kung wala ang isa. Maaaring pataasin ng team ang velocity habang tahimik na lumilihis ang
distribution palayo sa feature at tungo sa pag-uulit ng depekto, na mukhang pagbilis sa tsart ng velocity
at sa katunayan ay sintomas ng bumababang kalidad.

Ang pagpapares na ito ang parehong disiplina na hinihingi ng paksa 1.2 sa bawat pamilya ng sukatan sa
aklat: huwag mag-ulat ng numero ng bilis nang walang guardrail na nagpapakita kung ano ang naging kapalit
ng bilis. Ang flow velocity ang pinakadirektang paglalahat ng bahaging ito sa sukatan ng throughput, mas
malapit sa diwa sa deployment frequency (paksa 2.10) kaysa sa anumang iisang numero sa aklat, pero may
kamalayan sa uri ng item sa paraang hindi kailanman nagawa ng deployment frequency. Sinasabi ng deployment
frequency kung gaano kadalas nakararating sa production ang code; sinasabi ng flow velocity, na ipinares sa
distribution, kung gaano kadalas nakararating ang halaga at anong uri ng halaga.

Sa malalaking team na maraming sabayang value stream, inilalantad ng pagpapares na ito ang padrong lubos
na itinatago ng iisang numero ng throughput: value stream na mukhang malusog ang velocity habang tahimik
nang lumihis ang distribution tungo sa halos purong feature, tahimik na ginugutom ang kapasidad para sa
utang at panganib na babala ng paksa 2.2 na kailangan ng sadyang proteksiyon. Kailangan ng malalaking
organisasyong naghahambing ng throughput sa mga linya ng produkto, at ng mga ahensiya ng pamahalaang
nag-uulat ng output sa tagapagbantay, ang pagpapares na ito para hindi mapagkamalang tunay at
napananatiling pag-usad ang payak na output.

## Mga pangunahing prinsipyo

- **Itinatago ng velocity na walang distribution ang talagang naipadala.** Walang sinasabi ang tumataas na
  bilang kung malusog, ni-game, o tahimik na nakakiling sa pinakamadaling gawa ang bilang na iyon.
- **Itinatago ng distribution na walang velocity ang lawak.** Kaunti ang ibig sabihin ng mukhang malusog na
  hating porsiyento kung hindi rin ninyo alam kung gaano karaming kabuuang gawa ang kinakatawan.
- **Laging iulat nang magkasama ang dalawa.** Direktang paglalapat ito ng prinsipyo ng pagpapares ng
  guardrail ng paksa 1.2 sa datos ng daloy.
- **Lantad ang velocity sa parehong paggi-game sa pamamalit gaya ng anumang sukatang bilang ng item.** Ang
  paghati ng mahirap na gawa sa maraming maliit at madaling item ay nagpapalobo ng bilang nang walang
  katumbas na dagdag na halaga.
- **Nakadepende sa konteksto ang malusog na distribusyon, hindi takdang target.** Malalim itong saklaw ng
  paksa 2.2; laging bigyang-kahulugan ang velocity at distribution laban sa targetng ipinahihiwatig ng
  kontekstong iyon.

## Mga rekomendasyon

### Iulat ang flow velocity bilang linya ng takbo, hindi numero ng iisang panahon

Maingay at madaling mabasa nang mali ang bilang ng item ng iisang panahon. Iplot ang flow velocity sa ilang
magkakasunod na panahon at tingnan ang takbo, hindi ang alinmang punto, ang parehong disiplinang
inirerekomenda ng paksa 1.6 sa anumang serye sa panahon na likas na nagbabago-bago.

### Huwag kailanman iharap ang flow velocity nang walang kasamang distribution

Ituring itong mahigpit na tuntunin sa anumang dashboard o ulat, hindi palamuti. Inaanyayahan ng tsart ng
velocity na mag-isa ang mismong maling pagbasa na pinagsimulan ng paksang ito: tumataas na throughput na sa
totoo ay lumalaking bahagi ng pag-uulit ng gawa o madaling feature na sumisiksik sa kapasidad para sa utang
at panganib. Ilagay ang dalawa sa iisang tanaw, palagi.

### Bigyang bigat ang velocity ayon sa laki o kasalimuotan kapag malaki ang pagkakaiba ng mga item

Itinuturing ng payak na bilang na magkapantay ang pagbabago ng isang-linyang configuration at ang
ilang-linggong migrasyon ng arkitektura, na nag-aanyaya ng parehong paggi-game sa pamamalit na pinangalanan
na ng aklat para sa deployment frequency (paksa 2.10): ang paghati ng mahirap na gawa sa maraming maliit na
item ay nagpapalobo ng bilang nang walang katumbas na dagdag na naihahatid. Kung malaki ang pagkakaiba ng
laki, bigyang bigat ang velocity ng magaspang na tantiya ng laki o kasalimuotan, o subaybayan ang karaniwang
laki ng item kasabay ng payak na bilang, para makita at hindi maitago ang lumiliit na karaniwang laki sa
tabi ng tumataas na bilang.

### Bantayan ang paglihis ng flow distribution, hindi lang ang kasalukuyang larawan

Bihirang ang eksaktong porsiyento ng panahong ito ang pinakakapaki-pakinabang na senyales sa distribution;
ang direksiyon ng pagbabago sa ilang panahon iyon. Ang tuluy-tuloy na paglihis, umaakyat ang feature habang
tahimik na lumiliit ang utang at panganib, ay sulit itaas sa stakeholder bago pa maging uri ng problema sa
kalidad o seguridad na babala ng paksa 2.2 na tahimik na naiipon sa ilalim ng padrong feature factory.

### Ihambing ang flow velocity sa mga value stream nang may tunay na pag-iingat lang

Ang dalawang value stream na magkaiba ang laki ng item, team, o yugto ng produkto ay hindi direktang
maihahambing sa payak na velocity lang, ang parehong problema sa pagkamakatarungan na pinangalanan ng paksa
2.10 para sa deployment frequency sa mga team. Gamitin muna ang velocity para sa sariling takbo ng value
stream, at subukan lang ang paghahambing kapag nakumpirmang talagang maihahambing ang kahulugan at laki ng
item.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Payak na velocity ayon sa bilang lang | Madaling kalkulahin at ipaliwanag | Lantad sa paggi-game sa pamamalit; itinatago ang uri ng naipadalang halaga |
| Velocity na ipinares sa distribution | Sabay ipinakikita ang lawak at halo ng halaga | Kailangan ng disiplinadong pag-uuri ng flow item (paksa 2.2) para maging makabuluhan |
| Velocity na tinimbang ayon sa laki | Lumalaban sa pamamalit sa paghati ng item | Kailangan ng pare-pareho at napagkasunduang paraan ng pagsukat ng laki |
| Paghahambing ng velocity sa mga value stream | Kapaki-pakinabang sa desisyon sa pamumuhunan sa portfolio | Madaling maging di-makatarungan kung hindi nakumpirma ang maihahambing na kahulugan |

Ang pangunahing tensiyon ay **kasimplehan laban sa paglaban sa paggi-game**. Ang payak na bilang ng item ang
pinakamadaling kalkulahin at ipaliwanag, pero pinakamadali ring palobohin sa paghati ng mahirap na gawa sa
maraming maliit na piraso. Lutasin ito sa pagpapanatiling simple ng pangunahing sukatan, payak na velocity
na ipinares sa distribution, at paglalaan ng pagtimbang ayon sa laki sa mga value stream na kilalang
lubhang magkaiba ang laki ng item kaya aktibong mapanlinlang na ang payak na bilang.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Kapag iniuulat namin ang flow velocity, laging kasama ba ang flow distribution, o minsan mag-isa ang
   velocity?** Ayon sa pangunahing prinsipyo ng paksa, kulang na larawan ang velocity na walang
   distribution. Tingnan ang aktuwal na dashboard at ulat para sa puwang na ito.

2. **Nagbago ba ang karaniwang laki ng aming item kasabay ng tumataas na velocity, at malalaman ba namin?**
   Ang lumiliit na karaniwang laki sa tabi ng umaakyat na bilang ang tiyak na tatak ng paggi-game sa
   pamamalit sa flow item. Kunin ang aktuwal na datos sa halip na ipalagay na wala ang padron.

3. **Inihambing na ba namin ang aming velocity sa ibang team nang hindi kinukumpirmang tumutugma ang
   kahulugan at laki ng item?** Ang di-makatarungang paghahambing dito ay maaaring magpresyon sa team na
   i-game ang sariling numero para magmukhang maihahambing, ang parehong panganib na pinangalanan na ng aklat
   para sa deployment frequency.

4. **Lumihis ba ang aming flow distribution sa isang direksiyon sa huling ilang panahon, at may sinumang
   sadyang nagpasya ba?** Madaling makaligtaan ang mabagal na paglihis sa bawat panahon. Iplot ang ilang
   panahon nang magkasama at tapat na hanapin ang takbo bago ipalagay na matatag ang kasalukuyang hati.

5. **Kung may gustong magpalobo ng flow velocity nang walang dagdag na tunay na gawa, ano ang pinakamadaling
   paraan, at mahuhuli ba ng kasalukuyang ulat?** Lakarin ang tiyak na mekanika ng paghati ng mahirap na item
   sa madadali, at talakayin kung ilalantad nga ng dashboard ang padron.

6. **Sabay bang nakararating sa stakeholder ng negosyo ang aming velocity at distribution, o ang pamagat ng
   velocity lang ang umaakyat?** Pumoprotekta lang ang pagpapares laban sa maling pagbasa kung talagang
   nakikita ng mga nagpapasya ang dalawang kalahati.

## Pananaw ayon sa sektor

**Startup.** Karaniwang madaling subaybayan nang impormal ang flow velocity sa lawak na ito, dahil may
pakiramdam na ang buong team sa throughput. Ang kapaki-pakinabang na disiplina ay ipares ito sa
distribution kahit impormal, para hindi mapagkamalan ng tagapagtatag na tunay na pag-usad ng feature ang
tumataas na bilang ng saradong ticket kung pag-ayos pala ng bug sa maagang yugto ang nangingibabaw.

**Maliit na negosyo.** Subaybayan ang velocity at distribution nang magkasama mula sa anumang magaang tool
na gamit na sa pag-uuri ng flow item (paksa 2.2); walang kailangang nakatalagang platform. Higit na
mahalaga ang kaugalian ng laging pagtingin sa dalawa nang magkatabi kaysa sa anumang sopistikasyon.

**Malaking organisasyon.** Nakatutukso sa lawak na ito ang paghahambing ng velocity sa mga value stream para
sa pag-priyoridad sa portfolio, at dito rin pinakamalaki ang panganib sa pagkamakatarungan, dahil
lehitimong magkaiba ang laki ng item ng iba't ibang linya ng produkto. Mamuhunan sa pagkumpirma ng
maihahambing na kahulugan bago gamitin ang paghahambing para bigyang-katwiran ang pamumuhunan.

**Pamahalaan.** Higit na mas matibay na batayan ng ebidensiya ang flow velocity na ipinares sa distribution
para sa pag-uulat sa tagapagbantay kaysa sa payak na throughput lang, dahil naipakikita nito hindi lang
kung gaano karami ang naipadala kundi sumasalamin din ang halo sa sadya at naipagtatanggol na paglalaan sa
bagong tungkulin, pag-ayos ng depekto, at pamamahala ng panganib.

## Mga halimbawa

**Malaking organisasyon.** Nag-ulat ang platform team ng isang vendor ng software ng tuluy-tuloy na
tumataas na flow velocity sa tatlong magkakasunod na quarter, takbong ipinagdiwang ng pamunuan bilang
bumibilis na paghahatid. Sa masusing pagtingin sa flow distribution, na hiniling lang matapos ang reklamo ng
customer tungkol sa paulit-ulit na bug, lumabas na bumaba ang bahagi ng "feature" mula 70% tungo sa 45% sa
parehong panahon, at pinunan ng mga item sa pag-ayos ng depekto ang puwang. Mas maraming item ang
naipapadala ng team, pero lumiliit na proporsiyon ang bagong halaga; ang natira ay pag-uulit ng gawang lubos
na itinago ng tsart ng velocity.

**Pamahalaan.** Flow velocity ang pangunahing sukatan ng paghahatid na sinubaybayan ng data platform team ng
pambansang ahensiya ng estadistika para sa taunang ulat sa lupong tagapagbantay. Nang itanong ng isang
kasapi ng lupon kung anong proporsiyon ng velocity ang bagong kakayahang nakaharap sa publiko, natuklasan ng
team na hindi pa nila kailanman hinimay ang numero ayon sa uri ng flow item at hindi direktang makasagot.
Pagkatapos ay pinagtibay ng ahensiya ang ipinares na pag-uulat, na naglantad na lehitimong kinain ng gawaing
panganib at pagsunod, dahil sa bagong regulasyon sa proteksiyon ng datos, ang lumalaking bahagi ng
kapasidad, naipagtatanggol na paglalaan na madaling tinanggap ng lupon nang ipakita nang hayag sa halip na
iwang ipinahihiwatig sa di-maipaliwanag na pagbaba ng velocity.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng pagpapares ng velocity sa distribution ay mas tapat at naipagtatanggol na ulat ng output kaysa
sa alinman nang mag-isa. Ang halimbawa ng vendor ng software sa itaas, na natuklasang bumababa pala ang
output ng feature sa likod ng tumataas na velocity, ay eksaktong uri ng maling pagbasa na pinipigilan ng
pagpapares, at higit na mas mura ang maagang paghuli sa padron kaysa sa pagtuklas lang kapag pinilit na ng
problema sa kalidad na nakaharap sa customer.

Kakaunti ang kabuuang gastos kapag nakapuwesto na ang pag-uuri ng flow item (paksa 2.2): tuwirang
pagsasama-sama ng naiuri nang item ang distribution, at kumbensiyon sa pag-uulat, hindi teknikal na
pamumuhunan, ang disiplina ng pagpapakita ng dalawa nang magkasama. Karamihan ng gastos ng mga
rekomendasyon ng paksang ito ay nabayaran na nang pagtibayin ng organisasyon ang tapat na pag-uuri ng flow
item.

## Mga anti-pattern at patibong

- **Pag-uulat ng flow velocity nang walang distribution:** ang pangunahing daan ng paggi-game sa paksang
  ito. Maaaring pataasin ng team na may presyon ang bilang sa pagpili ng maliit at madaling feature at
  pag-iwas sa mas mahirap na utang, panganib, o depekto, o sa paghati ng malalaking item sa maraming maliit,
  at babasahin ang velocity na mag-isa bilang pagbilis sa halip na ang aktuwal na paglipat ng inihahatid. Ang
  guardrail ay ang parehong disiplina ng pagpapares na hinihingi ng paksa 1.2 sa buong aklat: huwag
  kailanman ipakita ang velocity nang walang distribution, at pana-panahong tingnan ang karaniwang laki ng
  item para mahuli ang paghati.
- **Paghahambing ng velocity sa mga value stream na magkaiba ang laki ng item:** lumilikha ng di-makatarungan
  at mapanlinlang na paghahambing.
- **Pagturing sa distribusyon ng iisang panahon na matatag:** nakaliligtaan ang mabagal pero makabuluhang
  paglihis na tanaw lang sa takbo ang naglalantad.
- **Pagpapaabot lang ng pamagat ng velocity sa stakeholder ng negosyo:** isinusuko ang buong
  mapagprotektang halaga ng pagpapares.
- **Pagbalewala sa karaniwang laki ng item habang ipinagdiriwang ang tumataas na velocity:** nakaliligtaan
  ang tiyak na tatak ng paggi-game sa pamamalit.
- **Pagtatakda ng target na velocity nang walang pagsangguni sa distribution:** nag-aanyaya ng mismong
  paggi-game na pinangalanang babala ng paksa.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Kung sinusubaybayan man, mag-isang iniuulat ang flow velocity nang walang datos
  ng distribution, at walang tumitingin sa paggi-game sa pamamalit.
- **Antas 2, Pagpapaunlad:** May ilang team na sumusubaybay sa distribution, pero hindi pare-parehong
  ipinares sa velocity sa ulat o sinusuri bilang takbo.
- **Antas 3, Pag-iistandardisa:** Laging magkasamang iniuulat ang velocity at distribution, tinitingnan
  bilang takbo, at minamanmanan ang karaniwang laki ng item para mahuli ang pamamalit.
- **Antas 4, Pamamahala:** Maagap na sinisiyasat ang paglihis ng distribution bago maging problema sa kalidad
  o seguridad, at naghahambing lang ng velocity sa mga value stream matapos kumpirmahing maihahambing ang
  kahulugan ng item.
- **Antas 5, Pag-oorkestra:** Direktang pinababatiran ng velocity at distribution ang mga desisyon sa
  pamumuhunan sa portfolio, at makapagtuturo ang organisasyon ng tiyak na kasong nahuli at naitama ang
  paglihis bago ito nagdulot ng nakikitang pagkabigo.

## Mga ideyang pag-uusapan

1. Laging kasama ba ang distribution sa pag-uulat ng aming flow velocity, o may ipinakita na ba kaming isa nang wala ang isa?
2. Lumipat ba kamakailan ang karaniwang laki ng aming flow item kasabay ng pagbabago sa velocity?
3. Malalaman ba namin kung tuluy-tuloy na lumihis ang flow distribution sa huling ilang quarter?
4. Ano ang kakailanganin para palobohin ng isang tao ang velocity nang walang dagdag na tunay na halaga, at mapapansin ba namin?

## Mahahalagang punto

- Sinusukat ng **flow velocity** ang throughput; sinusukat ng **flow distribution** kung anong uri ng gawa
  ang kinakatawan nito. Laging iulat nang magkasama.
- Direktang paglalapat ng **prinsipyo ng guardrail** ng paksa 1.2 ang pagpapares: huwag magpakita ng numero
  ng bilis nang walang konteksto ng kapalit nito.
- Ang pangunahing paggi-game ng paksa ay **pag-uulat ng velocity nang mag-isa**, na maaaring magtago ng
  paglipat sa madaling feature o paghati ng item na nagpapalobo ng bilang nang walang katumbas na halaga.
- Pinakanakikita ang **paglihis ng distribution** bilang takbo sa ilang panahon, hindi sa larawan ng iisa.
- Kailangan ng talagang maihahambing na kahulugan ng item ang **paghahambing ng velocity sa mga value
  stream** para maging makatarungan; kung wala, mas nanlilinlang kaysa nagbibigay-kaalaman.

## Mga sanggunian at karagdagang babasahin

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age
  of Digital Disruption with the Flow Framework*. IT Revolution Press,
  2018.
- Forsgren, Nicole, Jez Humble, and Gene Kim. *Accelerate: The Science of
  Lean Software and DevOps*. IT Revolution Press, 2018.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*.
  Actionable Agile Press, 2015.
