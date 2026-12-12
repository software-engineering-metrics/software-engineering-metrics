# 7.1 Ang pagbabago ng paradigma ng generative AI

## Pangkalahatang-ideya at motibasyon

Sa halos buong kasaysayan ng software engineering, sapat na mabagal at mabigat ang pagsulat ng code para ang payak na dami ng
output, linyang naisulat, commit na ginawa, feature na naipadala, ay kahit maluwag na kaugnay ng tunay na pagsisikap at,
di-perpekto, ng tunay na halaga. Hindi kailanman perpekto ang ugnayang iyon, naglaan ang paksa 3.4 ng buong paksa sa kung
bakit nanlilinlang ang sukatan ng aktibidad kahit sa mundo bago ang AI, pero sapat na matibay ito kaya maraming organisasyon
ang bumuo ng programa ng sukatan sa di-binabanggit na palagay na ang mas maraming nalikhang code ay karaniwang mas maraming
natapos na gawa. Tiyak na sinira ng mga coding assistant ng [generative AI](https://en.wikipedia.org/wiki/Generative_artificial_intelligence)
ang palagay na iyon: nakalilikha na ngayon ang tool ng malaki at mukhang kapani-paniwalang dami ng code sa ilang segundo, sa
bahagi lang ng dating gastos, at halos walang sinasabi ang daming iyon nang mag-isa kung gumagana, mapananatili, o
nagsisilbi sa anumang tunay na layunin ang resultang code.

Ang ubod na pahayag ng paksang ito ay pagbabago ito ng paradigma, hindi paunti-unting pagbabago ng tool. Binabago ng
pagbabago ng paradigma ang talagang sinusukat ng iyong umiiral na instrumento, hindi lang ang mga halagang iniuulat. Bilis pa
rin ang sinusukat ng speedometer matapos palitan ang makina ng kotse; ilang sukatan ng aklat na ito ang hindi nakatatawid
nang ganoon kalinis. Maaaring tumaas ang deployment frequency (paksa 2.10) dahil pinabilis ng AI ang talagang mahalagang
gawa, o dahil ginawa ng AI na napakadaling lumikha ng maraming maliit at mababang-halagang pagbabago; hindi na ito
maihihiwalay ng numero lang, sa paraang halos kaya noon, nang may angkop na pag-iingat. Mas matindi pang nalalapat ang
parehong lohika sa payak na bilang ng commit, linya ng code, at dami ng pull request, na lahat ay binalaan na ng paksa 3.4
bilang sukatan sa indibidwal, ngayon ay pinalaki bilang panganib na kaugnay din sa antas ng team at organisasyon.

Sa malalaking team, mas mabilis dumating ang pagbabagong ito kaysa kayang umangkop ng gawi sa pagsukat ng karamihan ng
organisasyon, at sa agwat ng bilis ng pagtibay at ng pag-angkop sa pagsukat nakatira ang tunay na panganib ng bahaging ito.
Ang malalaking organisasyong patuloy na nag-uulat ng mga sukatan ng aktibidad mula sa panahon bago ang AI nang walang
pag-aayos ay nanganganib na ipagdiwang ang sukatang tahimik nang tumigil na kaugnay ng halaga; ang mga pamahalaang
sumusuri ng pamumuhunan sa AI tool ay kailangan ng malinaw na pag-unawa kung aling sukatan ang mapagkakatiwalaan pa at alin
ang hindi na, bago mangako sa desisyon sa procurement o patakaran na nakabatay sa lumang palagay sa pagsukat.

## Mga pangunahing prinsipyo

- **Pagbabago ito ng paradigma sa sinusukat ng mga sukatan, hindi paunti-unting pagbabago.** May ilang umiiral na sukatang
  tahimik nang tumigil na mangahulugan ng dati.
- **Hindi kailanman maaasahang kinatawan ng halaga ang dami ng output, at aktibo na itong di-maaasahan ngayon.** Laging tama
  ang babala ng paksa 3.4; ginagawang higit na magastos ng pagbabagong ito ang pagbalewala.
- **Ang agwat ng bilis ng pagtibay sa AI at ng pag-angkop sa pagsukat ang tunay na panganib.** Mas mabilis pinagtitibay ng
  organisasyon ang tool kaysa muling isinasaalang-alang ang sukatan.
- **Hindi pare-parehong apektado ang bawat sukatan sa aklat na ito.** Higit na matatag laban sa pagbabagong ito ang mga
  sukatan ng kinalabasan (Bahagi 5) kaysa sa aktibidad at payak na output.
- **Sa buong industriya at tuluy-tuloy ang pagbabagong ito, hindi minsanang pag-aayos.** Asahan ang patuloy na pagbabago
  habang umuunlad ang tool at padron ng pagtibay.

## Mga rekomendasyon

### Hayag na i-audit ang kasalukuyang hanay ng sukatan para sa bisa sa panahon ng AI

Daanan ang kasalukuyang dashboard at, sa bawat sukatan, direktang itanong: magpapakita ba ng bumuting basa sa sukatang ito
ang team na mabigat na gumagamit ng tulong ng AI pero walang dagdag na tunay na halaga kaysa dati. Pinakanalalantad ang bilang
ng aktibidad, dalas ng commit, at payak na deployment frequency (nang walang kaparehang guardrail sa katatagan, paksa 2.10).
Kumpara, matatag ang mga sukatan ng kinalabasan sa Bahagi 5, antas ng nakalulusot na depekto, pagtanggap ng feature,
kinalabasan sa negosyo, dahil aktuwal na resulta ang sinusukat at hindi ang dami ng aktibidad na lumikha nito.

### Muling suriin partikular ang deployment frequency at lead time, na may mas mataas na pansin sa guardrail

Binalaan na ng paksa 2.10 ang paggi-game sa pamamalit, paghati ng makabuluhang gawa sa walang-saysay na deploy para palobohin
ang bilang. Lubhang pinamura at pinadali ng generative AI ang tiyak na padrong ito ng paggi-game, kahit di-sinasadya, dahil
halos libre nang likhain ang walang-saysay na pagbabagong tinulungan ng AI. Higpitan ang guardrail na change failure rate
(paksa 2.10) partikular na kaugnay ng kung gaano kabigat pinagtibay ng team ang pagbuong tinutulungan ng AI, at bantayan nang
mas malapit kaysa dati ang takbo ng laki ng deploy.

### Ituring ang kapasidad sa code review na bago at kritikal na bara

Kung lubhang pinalalaki ng tulong ng AI ang dami ng code na iminumungkahi sa review, ang yugto ng review (paksa 2.9), na madalas
nang pinakamalaking nag-aambag sa paghihintay sa delivery pipeline, ay nagiging mas matalas na hadlang. Ang tagasuring hinihiling
na suriin ang higit na mas maraming code na gawa ng AI sa parehong tulin ay di-maiiwasang magpapabagal sa pipeline o babawasan
ang lalim ng review, ang mismong panganib ng pagtatatak na binalaan na ng paksa 2.9, ngayon ay nasa higit na mas malaking
presyon. Bantayan ang lalim ng review at mga guardrail ng kalidad nang may mas mataas na pansin habang tumataas ang dami ng
code na gawa ng AI.

### Huwag ipalagay na pareho ang profile ng depekto ng code na gawa ng AI at ng tao

Nagpapahiwatig ang maagang ebidensiya at karanasan ng praktisyuner na maaaring magkaiba ang profile ng depekto ng code na
gawa ng AI: mukhang kapani-paniwala pero banayad na maling lohika, may-kumpiyansang nalikha pero maling paghawak ng edge case,
o code na pumapasa sa mababaw na review dahil mukhang karaniwan at makatwiran, pero hindi talaga pinag-isipan nang may tunay na
pag-unawa sa tiyak na konteksto ng sistema. Ituring itong hinuhang sulit aktibong subukin laban sa sariling datos ng
nakalulusot na depekto (paksa 5.1), na tina-tag ang depekto ayon sa kung malaking bahagi ng pinagmulang code ay gawa ng AI, sa
halip na ipalagay na totoo pa rin ang dating ugnayan ng antas ng depekto na pinagbatayan ng gawi ninyo sa kalidad.

### Hayag na i-update ang metrics charter at proseso ng pamamahala para sa pagbabagong ito

Ayon sa disiplina ng pamamahala ng paksa 1.4, huwag hayaang pasibong mangyari sa programa ng sukatan ang pagbabagong ito. Hayag
na balikan ang metrics charter, na pinangangalanan kung aling sukatan ang kailangan ng bagong guardrail, alin ang dapat
iretiro, at alin ang mapagkakatiwalaan pa, bilang sadyang desisyon sa pamamahala sa halip na di-nasuring pag-anod. Idokumento
ang pangangatwiran, dahil ito mismo ang uri ng pagbabago sa depinisyon at konteksto na babala ng paksa 1.4 na maaaring tahimik
mangyari at matuklasan nang higit na huli.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Patuloy na pag-uulat ng sukatan bago ang AI nang walang pagbabago | Walang gambala, pamilyar na pag-uulat | Nanganganib na ipagdiwang ang sukatang tahimik nang tumigil na kaugnay ng halaga |
| Buong audit ng hanay at sadyang pagbabago | Ibinabalik ang mapagkakatiwalaang pagsukat | Kailangan ng tunay na pagsisikap sa pagsusuri at pamamahala ng pagbabago sa organisasyon |
| Tuluyang pag-abandona sa sukatan ng aktibidad at output | Direktang inaalis ang pinakanalalantad na panganib | Nawawala ang ilang lehitimong kapaki-pakinabang na senyales ng konteksto (paunawa ng paksa 3.4) |
| Paghihigpit ng guardrail nang walang buong audit | Mas mabilis ipatupad | Maaaring makaligtaan ang sukatang di-gaanong halata ang pagkalantad |

Ang pangunahing tensiyon ay **pagpapatuloy ng pagsukat laban sa bisa ng pagsukat**. Nauunawaang gusto ng organisasyon na
patuloy na iulat ang pamilyar na sukatan sa pamilyar na paraan, dahil may tunay na gastos at gambala ang pagbabago ng programa.
Pero mas masama sa gambala ang patuloy na pag-uulat ng sukatang tahimik nang tumigil sumukat ng dati; aktibong panlilinlang ito.
Lutasin ito sa pagturing na ito ang mismong uri ng sadya at nakadokumentong pagbabago sa pamamahala na inilalarawan ng paksa
1.4, nakagagambala sa maikling panahon pero kailangan para manatiling tapat ang sukatan ng organisasyon.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Sa bawat sukatan sa dashboard, magpapakita ba ng bumuting basa ang team na mabigat sa tulong ng AI pero walang dagdag na
   tunay na halaga?** Daanan nang hayag ang mga sukatan sa pagsubok na ito; ang mga bumabagsak ang pinakamataas na kandidato sa
   binagong guardrail o pagreretiro.

2. **Tumaas ba ang deployment frequency o dami ng commit mula nang magtibay ng AI coding assistance, at tiningnan ba kung
   gumalaw nang katumbas ang change failure rate o antas ng depekto?** Kunin ang aktuwal na magkaparehang datos sa halip na
   ipalagay ang positibo o negatibong resulta.

3. **Nakasasabay ba ang kapasidad sa code review sa anumang pagdami ng code na tinulungan ng AI, o tahimik bang naaagnas ang
   lalim ng review sa dagdag na presyon?** Tingnan ang mga sukatan ng yugto ng review (paksa 2.9) para sa mga tanda ng tumitinding
   panganib ng pagtatatak.

4. **Tina-tag ba namin ang depekto ayon sa kung malaking bahagi ng pinagmulang code ay gawa ng AI, at kung oo, ano na ang
   ipinakikita ng datos?** Kung hindi pa, talakayin ang kailangan para masimulan, dahil direktang kaugnay ang datos na ito sa
   kung totoo pa ang dating palagay sa kalidad.

5. **Sadya na ba naming binalikan ang metrics charter (paksa 1.4) dahil sa pagbabagong ito, o nagpatuloy lang nang walang
   pagbabago ang gawi sa pagsukat?** Kung ang huli ang tapat na sagot, iyon mismo ang puwang na inirerekomendang unang isara.

6. **Ano ang magiging hitsura kung mahuli ang organisasyon nang di-handa sa pagbabagong ito, ipinagdiriwang ang sukatang hindi
   na pala nangangahulugan ng inaakala?** Ang kongkreto at bahagyang di-komportableng eksperimento sa isip na ito ay tumutulong
   magtulak sa audit na inirerekomenda ng paksa bago, hindi pagkatapos, mangyari ang senaryo.

## Pananaw ayon sa sektor

**Startup.** Karaniwan ang mabilis na pagtibay ng AI tool at madalas tunay na kalamangan sa kompetisyon, pero ang parehong
bilis na nagpapaakit dito ang nagpapadali sa di-nasuring pag-anod ng sukatan. Gawing kaugalian ang pagtingin sa sukatan ng
kinalabasan (Bahagi 5) kasabay ng anumang iniuulat na pakinabang sa kahusayan mula sa AI, sa halip na bilis lang ang iulat.

**Maliit na negosyo.** Makabuluhang mapalalawak ng AI coding assistance ang kapasidad ng maliit na team, pero labanan ang tuksong
iulat ang pagtaas ng payak na output bilang malinaw na tagumpay nang hindi tinitingnan ang guardrail ng kalidad; mas kaunti ang
kapasidad ng maliit na team na saluhin ang di-natuklasang problema sa kalidad kaysa sa mas malaking organisasyong may
kalabisan.

**Malaking organisasyon.** Lubhang nagkakapatong dito ang lawak ng panganib, dahil maaaring mailipat ng sabayang pagtibay ng AI sa
dose-dosena o daan-daang team ang bisa ng sukatan sa buong organisasyon bago mapansin ng anumang team ang padron. Gawin ang
inirerekomendang audit sa antas ng organisasyon, hindi lang bawat team, at i-update nang sentral at hayag ang pamamahala
(paksa 1.4).

**Pamahalaan.** Madalas mas maingat ang pampublikong sektor sa bagong teknolohiya, pero ang mga sukatan at benchmark sa pagsusuri
ng mga programang teknolohiya ng pamahalaan ay madalas galing o inihahambing sa datos ng pribadong industriya na gumagalaw rin
sa parehong presyon. Unawaing hayag kung aling benchmark ng industriya na pinaghahambingan ang naapektuhan ng pagbabagong ito
bago gamitin sa pagtatakda ng inaasahan o pagsusuri ng pagganap.

## Mga halimbawa

**Malaking organisasyon.** Napansin ng pamunuan ng engineering ng isang financial technology na kompanya na tumaas nang halos 40%
ang deployment frequency sa dalawang quarter matapos ang malawak na pagtibay ng AI coding assistant, at unang iniulat ito na
tuwirang tagumpay sa pagiging produktibo sa presentasyon sa lupon. Natuklasan ng mas maingat na kasunod na pagsusuri, na udyok ng
tanong ng mapagdudang kasapi ng lupon kung tiningnan ang kalidad, na tumaas halos kasabay ang change failure rate, na ganap na
kumontra sa mukhang pakinabang nang talagang suriin ang kaparehang sukatan ng katatagan. Hayag nang magkasamang inihahain ng
binagong pag-uulat ng kompanya ang deployment frequency at change failure rate tuwing may pahayag ng pagiging produktibong
tinulungan ng AI, na iniiwasan ang naunang halos naging publikong mapanlinlang na pahayag.

**Pamahalaan.** Natuklasan ng departamento ng IT ng isang pamahalaang estado na sumusubok ng AI coding assistance sa ilang team
na lubhang tumaas ang payak na output ng code bawat inhinyero, bilang na unang positibong binanggit sa panloob na pagsusuri ng
pilot. Tiningnan ng mas masusing pagsusuri, na udyok ng pagsasama ng gabay ng aklat na ito sa balangkas ng ebalwasyon ng
departamento, ang antas ng nakalulusot na depekto partikular sa gawang tinulungan at hindi tinulungan ng AI, at natagpuan ang
katamtamang mas mataas na antas sa cohort na tinulungan ng AI, na nakatipon sa paghawak ng edge case para sa di-karaniwang
kalagayan ng mamamayang hindi nalantad sa AI tool habang sinasanay. Hindi pinatigil ng natuklasan ang pilot pero humantong sa
tiyak at nakatargetang pagtaas ng higpit ng review para sa pagbabagong tinulungan ng AI na gumagalaw sa lohika ng edge case ng
pagiging karapat-dapat, na tinugunan ang aktuwal na panganib na hindi kailanman ilalantad ng payak na sukatan ng output lang.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng maagap na pagsasagawa ng audit na ito ay pag-iwas sa kahihiyan sa publiko o sa lupon mula sa pag-uulat ng sukatang
sa pagsisiyasat ay walang tunay palang sinukat, mismong senaryong muntik likhain ng halimbawa sa financial technology. Ang
organisasyong nauuna sa pagbabagong ito ay nagpapanatili ng kredibilidad sa stakeholder; ang nahuhuling nag-uulat ng hungkag na
sukatan ay nagbabayad ng tunay at karaniwang maiiwasang gastos sa reputasyon.

Ang kabuuang gastos ay ang pagsisikap sa pagsusuri para i-audit ang umiiral na hanay, higpitan ang guardrail, at i-update ang
dokumento sa pamamahala, minsan at katamtamang pamumuhunan kumpara sa tuluy-tuloy na panganib ng patuloy na pag-uulat ng
sukatang tahimik nang tumigil sumukat ng inaangkin. Umuulit din ang gastos sa mas mababang antas, dahil tuluy-tuloy ang
pagbabago at hindi minsanang pangyayari, at makatwiran at permanenteng dagdag sa ritmo ng pamamahala ng sukatan ang
pana-panahong muling pag-audit habang umuunlad ang tool at padron ng pagtibay.

## Mga anti-pattern at patibong

- **Patuloy na pag-uulat ng mga sukatan ng aktibidad bago ang AI nang walang pagbabago at pagsusuri:** nanganganib na ipagdiwang
  ang sukatang tahimik nang tumigil na kaugnay ng tunay na halaga.
- **Pag-uulat ng pagtaas ng deployment frequency o dami ng output nang walang kaparehang guardrail sa katatagan:** inuulit ang
  babala ng paksa 2.10 na higit na mas mataas ang pusta sa pagbuong tinutulungan ng AI.
- **Pagpapalagay na pareho ang profile ng depekto ng code na gawa ng AI at ng tao nang hindi tinitingnan:** di-nasubok na palagay
  na maaaring aktibong mali.
- **Pagpapabayang tahimik na maagnas ang lalim ng review sa dumaraming code na gawa ng AI:** ang panganib ng pagtatatak ng paksa
  2.9, pinatindi.
- **Pagturing sa pagbabagong ito na minsanang pag-aayos sa halip na tuluy-tuloy na usapin:** patuloy na umuunlad ang tool at padron
  ng pagtibay, at kailangang makasabay ang gawi sa pagsukat.
- **Paghahambing laban sa benchmark ng industriya nang hindi nauunawaan kung gumalaw rin ang mga iyon sa parehong presyon:**
  nanganganib sa huwad na pakiramdam ng kaugnay na pagganap.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Walang pagbabagong iniuulat ang mga sukatan bago ang AI, walang kamalayang maaaring naapektuhan ng
  pagtibay ng AI ang bisa.
- **Antas 2, Pagpapaunlad:** May kaunting kamalayan, pero walang sistematikong audit ng umiiral na hanay.
- **Antas 3, Pag-iistandardisa:** Naisagawa ang buong audit, na may hinigpitang guardrail at nakadokumentong apektado o matatag
  ang mga sukatan sa buong organisasyon.
- **Antas 4, Pamamahala:** Aktibong tina-tag at sinusubaybayan ang depekto at kinalabasan sa kalidad ayon sa antas ng tulong ng AI
  para subukin, hindi ipalagay, kung totoo pa ang dating ugnayan sa kalidad.
- **Antas 5, Pag-oorkestra:** May hinog at tuluy-tuloy na gawi ang organisasyon ng muling pagsusuri sa sukatan habang umuunlad ang
  tool at padron, at makapagtuturo ng tiyak na desisyong maagap na ginawa sa pamamahala bilang tugon sa halip na pagkatapos
  lumitaw ang problema.

## Mga ideyang pag-uusapan

1. Alin sa kasalukuyang sukatan ang pinakamambobola sa team na mabigat sa tulong ng AI pero walang dagdag na tunay na halaga?
2. Tumaas ba ang deployment frequency mula nang magtibay ng AI, at gumalaw ba kasama nito ang change failure rate?
3. Tina-tag ba namin ang kinalabasan sa kalidad ayon sa antas ng tulong ng AI, at ano ang ipakikita ng datos?
4. Nakasasabay ba ang kapasidad sa review sa anumang pagdami ng code na gawa ng AI?
5. Anong benchmark ng industriya ang pinaghahambingan namin ngayon, at gumalaw ba rin ito sa presyong ito?

## Mahahalagang punto

- **Pagbabago ng paradigma sa sinusukat ng ilang umiiral na sukatan** ang generative AI, hindi paunti-unting pagbabago ng tool;
  may ilang tahimik nang tumigil na mangahulugan ng dati.
- **Pinakanalalantad ang mga sukatan ng aktibidad at payak na output**; kumpara, matatag ang mga sukatan ng kinalabasan (Bahagi 5).
- **Higpitan ang guardrail, lalo ang change failure rate**, kaugnay ng pagtibay ng pagbuong tinutulungan ng AI.
- **Subukin, huwag ipalagay, kung iba ang profile ng depekto** ng code na gawa ng AI kaysa sa tao, gamit ang naka-tag na datos ng
  nakalulusot na depekto.
- Ituring itong **tuluy-tuloy, hindi minsanan, na usapin sa pamamahala** (paksa 1.4), dahil patuloy na umuunlad ang tool at padron ng
  pagtibay.

## Mga sanggunian at karagdagang babasahin

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (ang pundasyon ng pagsukat batay sa kinalabasan na iginigiit ng paksang ito na lalong, hindi
  nababawasan, mahalaga sa ilalim ng pagbabagong ito).
- Pananaliksik ng GitHub sa AI pair programming at pagiging produktibo ng developer (pananaliksik ng industriya sa masusukat na
  epekto ng pagbuong tinutulungan ng AI).
- Programa ng DevOps Research and Assessment ng Google Cloud, [dora.dev](https://dora.dev/) (tuluy-tuloy na pananaliksik na State
  of DevOps na nagsasama ng natuklasan sa pagtibay ng AI sa mga nakaraang taon).
- *The Tyranny of Metrics*, by Jerry Z. Muller (ang pangkalahatang kaso para sa pagdududa sa mga sukatang batay sa dami, direktang
  kaugnay habang nagiging mura ang dami ng output).
