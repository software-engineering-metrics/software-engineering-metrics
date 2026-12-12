# 1.2 Ang batas ni Goodhart at ang sikolohiya ng mga sukatan

## Pangkalahatang-ideya at motibasyon

Ang [batas ni Goodhart](https://en.wikipedia.org/wiki/Goodhart%27s_law), na ipinangalan sa
ekonomistang si Charles Goodhart, ay karaniwang sinasabi nang ganito: kapag naging target ang
isang sukatan, tumitigil itong maging mabuting sukatan. Tungkol sa patakarang pananalapi ang
orihinal na obserbasyon ni Goodhart noong 1975, pero ang mas huling pagpapahayag ng antropologong
si Marilyn Strathern ang bersiyong talagang kailangan ng mga team ng software, at iyon ang
pangungusap na kinatatayuan ng buong aklat na ito. May ganitong panganib ang bawat sukatan sa mga
susunod na paksa, ang deployment frequency, test coverage, at marka ng kasiyahan, at sa anumang
anyo, ang bawat rekomendasyon sa aklat ay estratehiya para pamahalaan ito.

Hindi mahiwaga ang mekanismo. Tumutugon ang mga tao sa insentibo, at insentibo ang sukatang
nakakabit sa gantimpala, pagsusuri, o reputasyon, sinadya man o hindi. Kapag alam ng team na
binabantayan ang "deployment frequency", hindi laging ang nilalayong paraan ang pinakamurang
pagpapagalaw sa numero: hatiin ang isang makabuluhang pagbabago sa limang walang-kuwentang deploy,
at tataas ang numero kahit walang tunay na humusay. Hindi ito kuwento tungkol sa masasamang tao.
Ganito mismo tumutugon ang mga karaniwang inhinyerong may mabuting hangarin sa masamang
pagkakadisenyong insentibo, dahil ang insentibo, hindi ang hangarin sa likod nito, ang humuhubog
ng asal sa ilalim ng presyon.

Sa malalaking organisasyon, mas mataas ang nakataya dahil lumalaki kasabay ng lawak ang agwat sa
pagitan ng nagdisenyo ng sukatan at ng taong ang asal ay hinuhubog nito. Ang team lead na gumawa
ng sukatan para sa sariling team na walo ay direktang makapagbabantay sa paggi-game at mabilis
makapagtutuwid. Ang sukatang inilunsad sa dibisyong anim na raan, o inilathala sa ulat ng pagganap
ng pamahalaan na binabasa ng lehislatura, ay dumaraan sa mga suson ng taong hindi kailanman
nakakilala sa may-akda at may lahat ng dahilan para ituring na layunin ang letra ng sukatan.
Lumalala ang pagbaluktot habang lumalayo, kaya sa paksang ito, hindi sa mas huli, inilalagay ng
aklat ang sentro ng grabidad nito.

## Mga pangunahing prinsipyo

- **Ipalagay na ma-game ang bawat sukatang may insentibo.** Magdisenyo laban dito mula sa unang
  bersiyon, hindi kapag natuklasan na ang pagbaluktot.
- **Makatwiran ang paggi-game, hindi masama ang loob.** Matino ang tugon ng mga tao sa insentibong
  ginawa ninyo; walang naaayos ang pagsisi sa kanila.
- **Pinalalaki ng layo sa may-ari ng sukatan ang panganib ng pagbaluktot.** Habang lumalayo ang
  numero sa taong nakauunawa sa hangarin nito, lalo itong nagiging letra ng patakaran at hindi diwa.
- **Mas lumalaban sa paggi-game ang mga ratio at saklaw kaysa sa payak na bilang.** Ginagantimpalaan
  ng payak na bilang ang dami; ang mahusay na napiling ratio ang gumagantimpala sa asal na gusto ninyo.
- **Hindi opsiyonal ang guardrail sa sukatang may insentibo.** Bawat sukatang kinakabitan ninyo ng
  gantimpala ay kailangan ng kapares na kontra-sukatan na hindi dapat sumama.

## Mga rekomendasyon

### Uriin ang bawat sukatan ayon sa pagkalantad sa insentibo

Bago ilathala ang sukatan sa anumang nakikitang lugar, itanong nang diretso: nakasalalay ba ang
gantimpala, pagsusuri, reputasyon, o badyet ng sinuman sa paggalaw ng numerong ito sa partikular na
direksiyon? Kung oo, sukatang may insentibo ito at kailangan ng guardrail (sa ibaba) bago ilunsad.
Kung hindi, sukatang pang-diagnose ito (paksa 1.1) na may mas mababang panganib ng paggi-game, pero
hindi kailanman sero, dahil maaari pa ring hubugin ng mga tao ang numerong inaasahan lang nilang
pagbabatayan ng paghusga sa hinaharap kahit walang pormal na insentibo ngayon.

### Piliin ang ratio, antas, at cohort kaysa sa payak na bilang

Ang payak na bilang gaya ng "saradong ticket" ay ma-game sa paggawa ng mas marami sa mababa ang
halaga. Ginagantimpalaan ng ratio gaya ng "porsiyento ng ticket na nalutas sa unang kontak" ang
pinagbabatayang asal sa halip na dami. Ang **cohort**, pangkat na tinutukoy ng iisang panimulang
punto gaya ng lahat ng deploy sa isang linggo, ay pumipigil sa masamang kamakailang takbo na
magtago sa loob ng nakalulugod na pangmatagalang kabuuan. Saanman kayo pumipili sa pagitan ng
bilang at antas na kumukuha sa parehong asal, piliin ang antas.

### Iparis ang bawat sukatang may insentibo sa guardrail

Ang **guardrail metric** ay kapares na kontra-sukatan na hindi dapat sumama habang bumubuti ang
pangunahing sukatan. Ipinapares ang deployment frequency sa change failure rate; ang lead time sa
antas ng nakalulusot na depekto; ang tagal ng paghawak ng support team sa kasiyahan ng customer.
Guardrail ang nagpapakitang mahal pala ang murang paggi-game: ang team na nagpapaganda ng numerong
may insentibo sa pagsira sa guardrail ay nahuhuli ng pagpapares, hindi ng suwerte. Idisenyo ang
guardrail kasabay ng pangunahing sukatan, hindi bilang pahabol kapag natuklasan na ang paggi-game.

### Bantayan ang apat na klasikong padron ng paggi-game

Karaniwang nauuwi sa iilang nakikilalang hugis ang pagbaluktot sa ilalim ng batas ni Goodhart.
**Paggi-game sa threshold** ang pag-optimize hanggang target at doon tumigil (ang target na 95% test
coverage ay lumilikha ng walang-kuwentang pagsubok para umabot nang eksakto sa 95%, hindi tunay na
saklaw). **Paggi-game sa kahulugan** ang pagbabago ng binibilang sa halip na ng nangyayari (muling
pagtukoy sa "nalutas" para alisin ang mahihirap na kaso). **Paggi-game sa oras** ang paglilipat ng
kung kailan itinatala ang gawa sa halip na kung kailan ito nangyari (pagtitipon ng mga deploy bago
magsara ang panahon ng pag-uulat). **Paggi-game sa pamamalit** ang paghahatid ng letra ng sukatan
habang tinatalikuran ang hangarin (paghati ng isang tunay na pagbabago sa maraming walang-kuwenta
para palobohin ang deployment frequency). Kapag hayag ninyong pinangalanan sa team ang mga padrong
ito, mas madali silang makita kapag lumitaw sa sarili ninyong mga numero.

### Ihiwalay ang pagsukat sa gantimpala saanman posible

Istruktural ang pinakamalakas na guardrail sa lahat: tanggalin ang kabit ng sukatan sa indibidwal
na gantimpala. Ang sukatang ginagamit lang para maunawaan ang sistema, na walang suweldo, marka, o
katayuan ng sinumang nakasakay sa direksiyon nito, ay humaharap sa mas mahinang presyon ng
paggi-game kaysa sa nakakabit sa ebalwasyon. Kaya napakahalaga sa gawa ng pagkakaiba sa paksa 1.1
ng pang-diagnose at pang-ebalwasyon: ang pagpapanatiling pang-diagnose ng sukatan ay madalas mas
mura at mas mabisa kaysa sa anumang dami ng guardrail na inhenyeriyang inilapat pagkatapos.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Payak na bilang | Madaling kalkulahin at ipaliwanag | Napakadaling i-game sa dami |
| Mga ratio at antas | Ginagantimpalaan ang tamang asal, lumalaban sa paggi-game sa dami | Maaaring itago ang problema ng lumiliit na panghati |
| Pagpapares ng guardrail | Ginagawang kapansin-pansing mahal ang murang paggi-game | Dinodoble ang sukatang tutukuyin, aangkinin, at pananatilihin |
| Pang-diagnose lang (walang indibidwal na gantimpala) | Pinakamababang presyon ng paggi-game sa lahat | Mas mahinang direktang pingga ng motibasyon para sa pamunuan |
| Mabigat ang insentibong mga sukatan | Malakas at mabilis na tugon sa asal | Mataas na panganib ng pagbaluktot, madalas sa loob ng isang siklo ng pag-uulat |

Ang pangunahing tensiyon ay **lakas ng motibasyon laban sa panganib ng pagbaluktot**. Ang mga
sukatang pinakamabilis magpagalaw ng asal, na direktang ikinakabit ang numero sa gantimpala, ay
siya ring pinakalantad sa batas ni Goodhart. Lutasin ito sa paglalaan ng malalakas na insentibo sa
mga sukatan ng kinalabasan na talagang mahirap i-game nang mura, at sa pagpapares ng anumang bigyan
ninyo ng insentibo sa guardrail na idinisenyo nang sabay, hindi ikinabit matapos ang unang
pagbaluktot.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Sa bawat sukatang pinagsasaligan ng gantimpala ng sinuman, ano ang pinakamurang paraan para
   i-game ito, at mahuhuli ba namin iyon ngayon?** Umupo at sadyang idisenyo ang pandaraya sa bawat
   numerong may insentibo sa inyong dashboard: paano ito pagagandahin ng makatwiran at may mabuting
   hangaring team nang hindi ginagawa ang totoong gawain? Kung wala kayong maisip na paraan para
   mahuli iyon, hindi pa kayo handang bigyan ng insentibo ang sukatan. Nakaaasiwa ang pagsasanay na
   ito, at iyon ang punto.

2. **Alin sa kasalukuyan naming mga sukatan ang dumulas na sa isa sa apat na padron, threshold,
   kahulugan, oras, o pamamalit, nang walang tumatawag-pansin?** Bihirang magpakilala ang
   pagbaluktot; lumilitaw ito bilang numerong napakaganda habang iba ang sinasabi ng mga reklamo,
   insidente, o puna ng customer. Ihambing ang dashboard sa bawat padron ayon sa pangalan at maging
   tapat sa mga tumutugma.

3. **May kapares bang guardrail ang bawat sukatang may insentibo sa aming dashboard, at idinisenyo
   ba ito kasabay ng sukatan?** Ang guardrail na idinagdag lang matapos matuklasan ang paggi-game ay
   pagkukumpuni, hindi pagpili sa disenyo, at karaniwang huli na para mapigilan ang unang bugso ng
   pinsala sa tiwala. I-audit ang mga sukatang may insentibo para sa pagpapares na ito.

4. **Gaano kalayo ang nilalakbay ng sukatang ito mula sa taong nakauunawa sa hangarin bago
   makarating sa taong ang asal ay hinuhubog nito?** Ang sukatang ginawa ng platform team at
   kinokonsumo tatlong antas ng pamamahala ang layo, o inilathala sa pampublikong ulat na binabasa ng
   mga taong hindi nakakita sa instrumentasyon, ay mas lantad sa paggi-game na letra-hindi-diwa kaysa
   sa idinisenyo ng team para sa sarili. Imapa ang layong iyon para sa pinakamabibigat ninyong sukatan.

5. **May sukatan ba kaming inalisan na ng insentibo matapos matuklasang ni-game, at magkano sa
   tiwala ang naging gastos para maayos?** Madalas natutuklasan ng mga organisasyon ang batas ni
   Goodhart sa mahirap na paraan, matapos ang isang quarter o taon ng baluktot na asal, at mas mahal
   ang pagkukumpuni kaysa sana sa pag-iwas. Magdala ng tunay na insidente, kung mayroon, at hayag na
   kunin ang aral sa halip na tahimik na lumipat sa iba.

6. **Saan namin ipinalagay na problema sa personal na integridad ang paggi-game sa halip na
   makatwirang tugon sa masamang insentibo?** Bihirang may maayos ang pagsisi sa indibidwal dahil sa
   inaasahang pagtugon sa insentibong kayo ang gumawa, at madalas lalo pang nasisira ang tiwala.
   Muling balangkasin ang bawat insidente ng paggi-game na naaalala ninyo bilang problema sa disenyo
   ng sukatan, hindi sa pagkatao, at itanong kung anong muling disenyo ang sana'y pumigil.

## Pananaw ayon sa sektor

**Startup.** Sa napakaliit na team, direktang usapan ang pinakamabilis na guardrail: nakikita ng
lahat ang numero at agad makapagtatanong ng "teka, bakit biglang tumaas iyan". Ang tunay na
panganib ay ang tagapagtatag na nagkakabit ng sukatan sa kuwento ng pangangalap ng pondo (paglago
anuman ang kapalit) nang walang kapares na guardrail, dahil ang mga mamumuhunan sa labas ang
naglalapat ng mismong uri ng malayo at mataas ang nakatayang presyon na nagpapakaakit sa paggi-game.

**Maliit na negosyo.** Madalas may default na dashboard ang mga yaring tool na nakabatay sa bilang
(saradong ticket, nasagot na tawag) dahil madaling kalkulahin ang bilang. Aktibong gawing antas ang
mga ito saanman pinapayagan ng tool, at labanan ang pagkakabit ng anumang iisang numero sa bonus o
pagsusuri nang hindi muna tinutukoy ang guardrail nito.

**Malaking organisasyon.** Layo ang nangingibabaw na panganib: ang sukatang idinisenyo ng platform
team para sa panloob na diagnosis ay pinupulot tatlong antas ng pamamahala kalaunan at ginagawang
KPI na hindi makikilala ng sinumang gumawa. Pamahalaan ito nang hayag (paksa 1.4): hingin ang
nakadokumentong guardrail bago aprubahan ang anumang sukatan para gamitin sa pagsusuri ng pagganap
o scorecard ng ehekutibo.

**Pamahalaan.** Ang mga nakalathalang sukatan ng pagganap ang humaharap sa pinakamalakas na presyon
ng paggi-game sa anumang kategorya sa aklat, dahil may bunga sa badyet o pulitika ang hindi naabot
na target. I-audit sa takdang dalas ang mismong kahulugan, hindi lang ang numero, dahil ang
klasikong padron sa pampublikong sektor ay tahimik na muling pagtukoy kung sino ang binibilang (ang
pila na "nalutas" sa muling pag-uuri kung sino ang naghihintay) sa halip na pagpapabuti ng
serbisyo.

## Mga halimbawa

**Malaking organisasyon.** Nagtakda ang isang retail technology na kompanya ng target na 99%
automated test coverage sa lahat ng serbisyo, na ikinabit sa marka ng kalidad ng team na ginagamit
sa quarterly na pagsusuri. Sa loob ng dalawang quarter, umabot sa 99% ang coverage, at tumaas ang
antas ng insidente. Natuklasan ng audit na sumusulat ang mga team ng walang-kuwentang pagsubok, na
tinitiyak lang na bumalik ang function nang walang error, para lang masiyahan ang coverage tool,
habang hindi humusay ni kaunti ang tunay na pagsubok sa mga gilid na kaso. Pinalitan ng lunas ang
payak na target ng coverage ng ipinares na sukatan: coverage kasama ang marka sa mutation testing
(paksa 4.2) na sumusukat kung talagang nahuhuli ng mga pagsubok ang itinanim na depekto, na higit
na mahirap i-game nang mura.

**Pamahalaan.** Sinukat ang ahensiya ng seguro sa kawalan ng trabaho ng isang estado sa median na
araw hanggang unang bayad, na inilalathala sa lehislatura nito. Sa presyong maabot ang target,
tahimik na sinimulan ng isang panrehiyong tanggapan na uriing "hindi kumpleto" ang mga claim na
mahirap iproseso at alisin ang mga ito sa panghati, kaya napakaganda ng nailathalang median habang
may mga naghahabol na naghintay nang higit na mas matagal kaysa sa ipinahihiwatig ng ulat.
Natuklasan ito ng independiyenteng audit ng mismong kahulugan, hindi lang ng numero. Inayos ng
ahensiya sa pagpirmi ng kahulugan, paglalathala ng pamantayan sa pag-alis, at pagdaragdag ng
guardrail na sumusubaybay sa mismong antas ng hindi kumpletong claim, para ang biglang pagdami ng
muling pag-uuri ay makita na sa halip na nakatago.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng pagseseryoso sa batas ni Goodhart ay ang naiwasang pag-uulit ng gawa. Ang
organisasyong nagdidisenyo ng guardrail mula sa simula ay gumugugol ng katamtamang dagdag na
pagsisikap sa pagtukoy ng ikalawang sukatan kasabay ng una. Ang lumalaktaw nito ay madalas
gumugugol ng isang buong quarter o higit pa ng maling direksiyon bago lumitaw ang pagbaluktot,
kasunod ang mas mabigat na gastos ng pagbawi sa na-game na asal at muling pagtatayo ng tiwala sa
numero. Karaniwan ang halimbawa ng retail sa itaas: murang pigilan, mahal ayusin.

Hindi libre ang kabuuang gastos ng pagmamay-ari ng guardrail: ikalawang sukatan ito na tutukuyin,
i-instrument, at susuriin. Pero maliit at takda ang gastos na iyon kung ihahambing sa walang
hangganang gastos ng insentibong tahimik na gumagantimpala sa maling asal nang ilang buwan bago may
makapansin. Isinasama ng bawat paksang kasunod nito ang kapalit na iyon, kaya lumilitaw ang
pagpapares ng guardrail bilang rekomendasyon sa buong natitirang aklat at hindi lang dito.

## Mga anti-pattern at patibong

- **Paglalathala ng sukatang may insentibo nang walang guardrail:** ang pinakakaraniwang ugat ng
  baluktot na dashboard sa aklat na ito.
- **Pagturing sa paggi-game na personal na pagkukulang:** sinisisi ang indibidwal sa makatwirang
  tugon sa masamang insentibo, at walang naaayos.
- **Pag-audit sa numero pero hindi kailanman sa kahulugan:** ang klasikong pagkabigo ng pampublikong
  sektor, kung saan mukhang ayos ang sukatan dahil tahimik na nagbago kung sino ang binibilang.
- **Pag-aakalang mananatiling ligtas ang sukatang gumana bilang pang-diagnose kapag naging
  pang-ebalwasyon:** nagbabago ang pagkalantad sa sandaling ikabit ang gantimpala, kahit walang
  ibang nagbago.
- **Pagdisenyo ng guardrail matapos lang ang unang insidente ng paggi-game:** pagkukumpuning
  dumarating kapag nangyari na ang pinsala sa tiwala.
- **Pagbalewala sa layo:** pag-aakalang babasahin ang sukatan ayon sa nilayon ng nagdisenyo matapos
  itong maglakbay nang ilang antas ng pamamahala o pampublikong ulat.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Pansamantalang binibigyan ng insentibo ang mga sukatan nang walang
  pagsasaalang-alang sa panganib ng paggi-game, at natutuklasan lang ang pagbaluktot kapag kita nang
  nagdusa ang kalidad o tiwala.
- **Antas 2, Pagpapaunlad:** Nakikilala ng ilang team ang paggi-game pagkatapos at impormal na
  nag-aayos, pero walang pare-parehong gawi ng pagdisenyo ng guardrail nang maaga.
- **Antas 3, Pag-iistandardisa:** Bawat sukatang may insentibo sa buong organisasyon ay
  nangangailangan ng nakadokumentong guardrail bago aprubahan, at pinangalanan at itinuturo ang apat
  na padron.
- **Antas 4, Pamamahala:** Aktibong minamanmanan ang panganib ng paggi-game: pana-panahong
  ina-audit ang mga kahulugan, sinusuri kung nakahuhuli pa ang mga pares ng guardrail, at
  sinusubaybayan ang mga insidente ng paggi-game bilang sariling sukatan.
- **Antas 5, Pag-oorkestra:** Itinuturing ng organisasyon ang batas ni Goodhart na tuluy-tuloy na
  hangganan sa disenyo, awtomatikong sinusuri tuwing may bagong ipinapanukalang sukatan, at
  makapagtuturo ng mga tiyak na muling disenyong pumigil sa pagbaluktot bago pa mangyari.

## Mga ideyang pag-uusapan

1. Ano ang pinakamabigat na sukatan sa aming organisasyon na walang guardrail ngayon?
2. Nakakita na ba kami ng numerong gumaganda habang lumalala ang realidad sa likod nito?
3. Sino ang makapapansin kung tahimik na nagbago ang kahulugan sa likod ng isa naming pampublikong sukatan?
4. Sa apat na padron (threshold, kahulugan, oras, pamamalit), saan pinakalantad ang aming organisasyon?
5. Magkano sa tiwala ang magagastos namin kung matuklasang isang taon nang ni-game ang isang pangunahing sukatan?

## Mahahalagang punto

- **Batas ni Goodhart:** ang sukatang nagiging target ay tumitigil na maging mabuting sukatan, at
  pinamamahalaan nito ang bawat sukatan sa aklat.
- Ang paggi-game ay **makatwirang tugon sa insentibo**, hindi depekto sa pagkatao; ayusin ang
  disenyo ng insentibo, hindi ang mga tao.
- Piliin ang **mga ratio, antas, at cohort** kaysa sa payak na bilang saanman pareho ang asal na
  kinukuha.
- Kailangan ng bawat sukatang may insentibo ang **guardrail**, na idinisenyo nang sabay at hindi
  idinagdag matapos matuklasan ang pagbaluktot.
- Bantayan ang apat na padron ayon sa pangalan: **paggi-game sa threshold, kahulugan, oras, at
  pamamalit**.
- Pinalalaki ng **layo** sa pagitan ng nagdisenyo at ng taong hinuhubog ang asal ang panganib ng
  pagbaluktot; panatilihing maikli ang layo hangga't kaya.

## Mga sanggunian at karagdagang babasahin

- Goodhart, C. A. E., "Problems of Monetary Management: The UK Experience"
  (1975): ang pinagmulan ng batas ni Goodhart.
- Strathern, Marilyn, "'Improving Ratings': Audit in the British University
  System" (1997): ang malawakang sinisiping muling pagpapahayag, "when a measure becomes a
  target, it ceases to be a good measure."
- *Seeing Like a State*, by James C. Scott (kung paano binabaluktot ng nababasang sukatan ang mga
  sistemang sinusukat nito, sa lawak ng mga bansa).
- *The Tyranny of Metrics*, by Jerry Z. Muller (buong aklat na pagtalakay sa pagkahumaling sa
  sukatan at ang gastos nito sa maraming propesyon).
- *Lean Analytics*, by Alistair Croll and Benjamin Yoskovitz (vanity laban sa maikikilos na
  sukatan, at disenyo ng guardrail sa konteksto ng startup).
- U.S. Government Accountability Office (GAO) guidance on performance
  measurement and the GPRA Modernization Act: pag-uulat ng pagganap sa pampublikong sektor at
  panganib ng paggi-game.
