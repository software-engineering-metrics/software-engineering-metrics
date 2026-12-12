# 8.2 Tanawin ng mga tool: bumuo laban sa bumili

## Pangkalahatang-ideya at motibasyon

Ang bawat organisasyong nagpapatupad ng gabay ng aklat na ito ay kalaunang humaharap sa praktikal na desisyon sa imprastruktura:
bumuo ng tool sa sukatan sa loob, bumili ng komersiyal na platform ng analytics sa engineering, o, pinakakaraniwan sa praktika,
kombinasyon ng dalawa. Tinatrato ng paksang ito ang desisyong iyon nang may parehong higpit na inilalapat ng paksa 5.5 sa
anumang ibang pamumuhunan sa engineering: tapat na pagsusuri ng gastos at pakinabang na tiyak sa lawak ng organisasyon,
umiiral na pinagkukunan ng datos, at mga tiyak na sukatan ng aklat na talagang balak subaybayan, sa halip na default na sagot na
pare-parehong nalalapat anuman ang konteksto.

Lubhang nahinog na ang merkado ng komersiyal na tool sa analytics ng engineering, at maraming platform na ang nag-aalok ng
matibay at karamihang awtomatikong instrumentasyon para sa mga sukatang DORA (Bahagi 2), datos ng pull request at review (paksa
2.9), at, dumarami, imprastruktura ng survey sa karanasan ng developer (paksa 3.7). Inilipat ng pagkahinog na ito ang kalkulasyon
para sa maraming organisasyon tungo sa pagbili ng kahit pundasyong antas, pero hindi inalis ang tunay na kalamangan ng pagbuo
para sa tiyak at iniakmang pangangailangan, lalo sa paligid ng telemetry ng kinalabasan na iginigiit ng paksa 7.4 na ngayon ay
kailangang sentro ng programa ng sukatan, na madalas ang pinakakulang sa istandard at pinakatiyak-sa-organisasyong kategorya ng
pagsukat na saklaw ng aklat.

Sa malalaking team, may tunay at tuluy-tuloy na bunga sa badyet at kapasidad sa engineering ang desisyong ito. Madalas kailangan
ng malalaking organisasyong isama ang tool sa sukatan sa talagang magkakaibang tanawin ng luma at modernong sistema, na lubhang
humuhubog sa kalkulasyon ng pagbuo laban sa pagbili; ang mga pamahalaan ay madalas humaharap sa limitasyon sa procurement at
rekisito sa soberanya o seguridad ng datos na lubhang nakaaapekto sa kung aling komersiyal na opsiyon ang magagawa man lang, na
kung minsan ay inihihilig ang desisyon tungo sa pagbuo o sa tiyak at sinuring vendor anuman ang imumungkahi ng purong pagsusuri
ng gastos at pakinabang.

## Mga pangunahing prinsipyo

- **Bihira itong desisyong lahat-o-wala.** Pinagsasama ng karamihan ng hinog na programa ang biniling tool para sa mahusay na
  iistandardisadong sukatan at itinayong tool para sa telemetry ng kinalabasang tiyak sa organisasyon.
- **Bumili para sa iistandardisado at malawakang kailangang sukatan; bumuo para sa talagang tiyak-sa-organisasyon.** Komoditi na
  ang mga sukatang DORA at analytics ng pull request; karaniwang hindi ang tiyak na ugnayan ninyo sa kinalabasan sa negosyo
  (paksa 5.3).
- **Kasinghalaga ng paghahambing ng feature ang pagmamay-ari at pagkalipat ng datos.** Matibay na panganib, hindi lang abala, ang
  tool na nagkukulong sa datos ng sukatan.
- **Madalas minamaliit ang gastos sa integrasyon** sa pagsusuri ng pagbuo laban sa pagbili, sa parehong opsiyon.
- **Maaaring daigin ng limitasyon sa procurement, seguridad, at soberanya ng datos ang purong kalkulasyon ng gastos at
  pakinabang**, lalo sa mga pamahalaan.

## Mga rekomendasyon

### Bumili para sa komoditing antas: imprastruktura ng DORA, review, at survey

Para sa pamilya ng sukatang may hinog at malawakang komersiyal na tool, instrumentasyon ng mga sukatang DORA (Bahagi 2),
analytics ng pull request at code review (paksa 2.9), at platform ng survey sa karanasan ng developer (paksa 3.7), ang pagbili
ay karaniwang mas mabuting pagpili sa ekonomiya para sa karamihan ng organisasyong mas mababa sa isang lawak, dahil inuulit ng
pagbuo ng katumbas na imprastruktura ang pagsisikap sa engineering na mabigat nang ipinuhunan ng maraming vendor, na limitado ang
tunay na pagkakaibang makukuha sa pagbuo ng sariling bersiyon.

### Bumuo para sa telemetry ng kinalabasang talagang tiyak sa organisasyon

Para sa mga sukatan ng kinalabasang iginigiit ng paksa 7.4 na dapat maging sentro ng bigat ng programa, pag-uugnay ng
kinalabasan sa negosyo (paksa 5.3), pagtanggap ng feature na nakatali sa tiyak na produkto (paksa 5.2), unit economics na
nakatali sa tiyak na istruktura ng gastos (paksa 5.4), higit na kulang sa istandard ang komersiyal na tool at madalas hindi
makuha ang tiyak na lohika sa negosyo at modelo ng datos ng organisasyon nang walang malawak at mahal na pag-aangkop na maaaring
humantong sa mas mahal kaysa pagbuo ng katumbas na kakayahan sa loob nang may buong kontrol sa resulta.

### Suriin ang pagmamay-ari at pagkalipat ng datos bago mangako sa vendor

Bago pumirma ng komersiyal na kontrata, kumpirmahing ma-e-export ang buong kasaysayang datos ng sukatan sa magagamit at
karaniwang format, at unawain ang mangyayari sa datos at kasaysayan kung magpalit ng vendor o itigil ang serbisyo. Ang ugnayang
vendor na nagiging mahirap labasan dahil sa [pagkakakulong](https://en.wikipedia.org/wiki/Vendor_lock-in) ng datos ay matibay na
panganib sa organisasyon, hindi lang abala, at nararapat sa parehong kaseryosohan ng anumang ibang mahalaga at maraming-taong
pangako sa imprastruktura.

### Magbadyet nang makatotohanan para sa gastos sa integrasyon sa magkabilang panig ng desisyon

Bumuo man o bumili, ang gastos sa integrasyon, pagkonekta ng tool sa aktuwal na version control, CI/CD, pagsubaybay ng insidente,
at sistema sa negosyo, ay madalas minamaliit sa paunang pagpaplano ng alinmang landas. Hayag na magbadyet para sa pagsisikap na
ito bilang hiwalay at mahalagang linya sa pagsusuri ng pagbuo laban sa pagbili, sa halip na ipalagay na gagana agad ang
komersiyal na tool nang may kaunting setup, o maliit na dagdag lang sa gastos ng pagbuo ang integrasyon ng sariling solusyon.

### Hayag at maagang isaalang-alang ang limitasyon sa procurement, seguridad, at soberanya

Para sa mga pamahalaan at kinokontrol na malalaking organisasyon, maaaring lubhang pakitirin o alisin ng rekisito sa soberanya ng
datos, pangangailangan sa sertipikasyon sa seguridad, at proseso ng procurement ang ilang komersiyal na opsiyon anuman ang
kalidad ng feature, na kung minsan ay inihihilig ang desisyon tungo sa pagbuo o sa mas maliit na hanay ng partikular na sinuring
vendor. Tukuyin nang hayag at maaga sa proseso ng ebalwasyon ang mga limitasyong ito, sa halip na matuklasan lang matapos mapunta
ang malaking pagsisikap sa opsiyong lumalabas na di-magagawa dahil sa mga dahilang walang kaugnayan sa aktuwal nitong kakayahan.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Bumili ng komersiyal na tool | Mabilis ipatupad, hinog na hanay ng feature, pinananatili ng vendor | Di-gaanong maiaangkop sa sukatan ng kinalabasang tiyak sa organisasyon; posibleng pagkakakulong |
| Bumuo ng panloob na tool | Lubos na iniakma, buong pagmamay-ari at kontrol sa datos | Malaki at tuluy-tuloy na pamumuhunan sa engineering; inuulit ang pagsisikap sa komoditing sukatan |
| Hybrid: bumili ng komoditing antas, bumuo ng antas ng kinalabasan | Binabalanse ang tipid at tunay na pag-aangkop kung saan pinakamahalaga | Kailangan ng gawaing integrasyon para magkaugnay ang biniling at itinayong bahagi |
| Bumili ng lahat, pati telemetry ng kinalabasan, sa malawak na pag-aangkop ng vendor | Iisang ugnayan sa vendor, posibleng mas simpleng procurement | Maaaring maging kasingmahal ng pagbuo, na mas kaunti ang huling kontrol sa resulta |

Ang pangunahing tensiyon ay **pangangailangan sa pag-aangkop laban sa gastos sa pagbuo**. Ang mga sukatang pinakanakikinabang sa
pag-aangkop, telemetry ng kinalabasang nakatali sa negosyo, ay siya ring pinakamahal itayo nang mahusay; ang pinakamurang bilhin,
DORA at analytics ng review, ay siya ring pinakakaunti ang halaga ng tunay na pag-aangkop. Lutasin ito sa tuwirang pagtugma ng
desisyon sa padrong ito: bumili kung mahusay ang istandardisasyon, bumuo kung talagang hinihingi ng tiyak na konteksto, at
magbadyet nang makatotohanan para sa integrasyon sa magkabilang panig ng hating iyon.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Sa bawat pamilya ng sukatang saklaw ng aklat, talaga bang makikinabang kami sa pag-aangkop, o kasinghusay na magsisilbi ang
   iistandardisadong komersiyal na tool?** Daanan nang hayag ang Bahagi 2 hanggang 6 at iuri ang bawat pamilya sa kolum ng bumili
   o bumuo batay sa tiyak na pagsubok na ito.

2. **Sinuri na ba namin ang mga opsiyon sa pag-export at pagkalipat ng datos ng kasalukuyan o nililigawang vendor, o ipinapalagay
   na madaling makaaalis kung kailangan?** Direktang tingnan ito sa halip na ipalagay; madalas natutuklasan ang pagkakakulong
   kapag talagang sinubukang lumipat.

3. **Makatotohanan bang isinaalang-alang ng orihinal na pagsusuri ang gastos sa integrasyon, o pangunahing tumutok sa bayad sa
   lisensiya laban sa oras ng pagbuo?** Balikan ang kamakailang desisyon sa tool at tingnan kung talagang tinantiya o lubhang
   minaliit ang gastos.

4. **May limitasyon ba kami sa procurement, seguridad, o soberanya ng datos na mag-aalis ng ilang komersiyal na opsiyon anuman ang
   kalidad?** Hayag na tukuyin ang mga limitasyon bago, hindi pagkatapos, gumugol ng malaking pagsisikap sa opsiyong maaaring
   lumabas na di-magagawa.

5. **Sadyang hybrid ba ang kasalukuyang tanawin ng tool, na itinutugma ang pagbuo at pagbili sa kung saan may saysay ang bawat isa,
   o naipon dahil sa ad hoc at indibiduwal na makatwirang desisyon sa paglipas ng panahon?** Maging tapat kung aling padron ang
   talagang naglalarawan ng kasalukuyan.

6. **Magkano ang magagastos, sa pagsisikap at panganib, kung ngayon ay lilipat ng vendor ng tool sa sukatan?** Sinusubok ng
   kongkretong tanong na ito ang aktuwal na pagkalantad sa panganib ng pagkakakulong ng datos, lampas sa anumang pangakong nasa
   kontrata.

## Pananaw ayon sa sektor

**Startup.** Bumili ng komoditing tool bilang default sa ganitong lawak; bihirang magandang paggamit ng kakaunting maagang
kapasidad sa engineering ang pagbuo ng pasadyang imprastruktura ng sukatan kung may hinog at murang komersiyal na opsiyon para sa
DORA at sukatan ng review. Ilaan ang anumang pagbuo para sa iisang sukatan ng kinalabasan (paksa 5.3) na pinakadirektang
sumasalamin sa ubod na halaga ng produkto.

**Maliit na negosyo.** Makatwirang umaangkop sa maliit at abot-kaya ang presyo ng karamihan ng komersiyal na opsiyon; halos laging
tamang pagpili ang pagbili ng komoditing antas, at bihirang mabigyang-katwiran ang anumang pasadyang pagbuo hanggang lubhang lumaki
ang organisasyon at magkaroon ng talagang tiyak na pangangailangan.

**Malaking organisasyon.** Kumikita ng kasalimuotan ang hybrid na paraan dito: bumili ng komoditing antas sa malawak na lawak
(madalas may makabuluhang puwersa sa negosasyon para sa paborableng kondisyon), at sadyang mamuhunan sa pagbuo ng antas ng
telemetry ng kinalabasang tiyak sa organisasyon, dahil ang kasalimuotan ng lohika sa negosyo at modelo ng datos sa ganitong lawak
ay karaniwang lampas sa kayang akomodahan ng pangkalahatang komersiyal na tool nang walang malawak at mahal na pag-aangkop.

**Pamahalaan.** Madalas mas nangingibabaw sa desisyong ito ang proseso ng procurement, rekisito sa sertipikasyon sa seguridad, at
limitasyon sa soberanya ng datos kaysa sa imumungkahi ng purong paghahambing ng feature o gastos. Maagang isangkot ang mga
stakeholder sa procurement at seguridad sa proseso ng ebalwasyon, at maging handang mas kaakit-akit dito ang pagbuo kaysa sa
katulad na konteksto sa pribadong sektor, partikular dahil sa mga limitasyong ito at hindi dahil likas na mas mahusay ang pagbuo.

## Mga halimbawa

**Malaking organisasyon.** Unang sinubukan ng isang kompanya ng software na bumuo ng ganap na pasadyang platform ng sukatan na
sumasaklaw sa bawat pamilya mula Bahagi 2 hanggang 6, maraming-taong pagsisikap na umubos ng malaking kapasidad sa engineering at
nahuhuli pa rin sa hinog na komersiyal na alok para sa iistandardisadong DORA at sukatan ng review. Ang binagong estratehiya ay
nagtibay ng komersiyal na platform para sa mga komoditing sukatang ito, na pinalaya ang panloob na platform team para tumutok
lang sa pagbuo ng pag-uugnay ng kinalabasan sa negosyo at telemetry ng unit economics (mga paksa 5.3, 5.4) na talagang tiyak sa
modelo ng negosyo ng kompanya, na walang komersiyal na tool ang makapagbibigay nang handa. Naghatid ang hybrid na paraang ito ng
mas kumpleto at tunay na mas kapaki-pakinabang na programa ng sukatan sa loob ng isang taon kaysa sa nakamit ng estratehiyang
puro-buo pagkalipas ng dalawa.

**Pamahalaan.** Natuklasan ng paunang ebalwasyon ng isang pederal na ahensiya sa mga komersiyal na platform ng analytics sa
engineering na wala sa mga magagamit na vendor ang tumutugon sa rekisito ng ahensiya sa soberanya ng datos, na nag-uutos na
manatili ang lahat ng datos ng sukatan sa engineering sa tiyak at sertipikadong data center ng pamahalaan. Sa halip na lubos na
talikuran ang opsiyon ng pagbili, tinukoy ng ahensiya ang mas maliit na hanay ng vendor na nag-aalok ng sertipikado ng
pamahalaan at sovereign-cloud na opsiyon, sa katamtamang dagdag na presyo kaysa karaniwang komersiyal, at matagumpay na
nagpatupad ng hybrid na programa: biniling tool para sa komoditing antas sa loob ng kinakailangang hangganan ng soberanya, at
itinayong panloob na tool para sa tiyak na pangangailangan ng ahensiya sa telemetry ng kinalabasan para sa mamamayan, na walang
magagamit na komersiyal na vendor ang tumugon anuman ang konsiderasyon sa soberanya.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng sadya at hybrid na estratehiya ng pagbuo laban sa pagbili ay pag-iwas sa dalawang paraan ng pagpalya na ipinakikita
ng mga halimbawa: ang nasayang na maraming-taong pamumuhunan sa engineering sa pagbuo ng komoditing kakayahang mura nang umiiral
sa merkado, at ang pagkabigo at kalaunang gastos sa pag-aangkop ng pagpilit ng talagang tiyak na pangangailangan sa di-akmang
komersiyal na tool. Kongkretong ipinakikita ito ng halimbawa ng malaking organisasyon: mas maraming tunay na halaga sa isang taon
ang naihatid ng hybrid kaysa sa puro-buo sa dalawa.

Kasama sa kabuuang gastos ng alinmang landas ang integrasyon, na madalas minamaliit, at, partikular sa biniling tool, ang
tuluy-tuloy na gastos-panganib ng posibleng pagkakakulong sa vendor maliban kung nakumpirma at naprotektahan nang maaga sa
kontrata ang pagkalipat ng datos. Ang makatotohanang pagbabadyet para sa dalawa, sa halip na makitid na tumutok sa bayad sa
lisensiya o oras ng pagbuo lang, ay lumilikha ng higit na tumpak na larawan ng kabuuang gastos ng alinman.

## Mga anti-pattern at patibong

- **Pagbuo ng pasadyang tool para sa iistandardisado at komoditing sukatan:** inuulit ang pagsisikap sa engineering na mabigat nang
  ipinuhunan ng maraming vendor.
- **Pagbili ng komersiyal na tool para sa telemetry ng kinalabasang talagang tiyak sa organisasyon nang hindi tinitingnan ang
  pagkaakma:** nanganganib sa mahal at di-akmang pag-aangkop o di-natugunang pangangailangan.
- **Walang pagsusuri sa pag-export at pagkalipat ng datos bago mangako sa vendor:** nanganganib sa matibay at mahal na pagkakakulong
  na natutuklasan lang kapag sinusubukang umalis.
- **Pagmaliit sa gastos sa integrasyon sa alinmang panig:** lumilikha ng di-tumpak na paghahambing ng kabuuang gastos at di-makatotohanang
  takdang panahon.
- **Pagbalewala sa limitasyon sa procurement, seguridad, o soberanya hanggang huli sa ebalwasyon:** sinasayang ang pagsisikap sa
  opsiyong lumalabas na di-magagawa dahil sa mga dahilang walang kaugnayan sa kakayahan.
- **Pagturing dito na iisang desisyong lahat-o-wala:** nakaliligtaan ang hybrid na paraang pinakatumutugma sa aktuwal at halo-halong
  pangangailangan ng karamihan.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Ad hoc ang desisyon sa tool, walang sadyang pagsusuri ng pagbuo laban sa pagbili o pagsasaalang-alang sa
  pagkalipat ng datos.
- **Antas 2, Pagpapaunlad:** May kaunting pagsusuri, pero palaging minamaliit ang gastos sa integrasyon at hindi sadyang
  isinasaalang-alang ang hybrid.
- **Antas 3, Pag-iistandardisa:** Pare-parehong itinutugma ng sadya at hybrid na estratehiya ang komoditing sukatan sa biniling tool
  at ang telemetry ng kinalabasang tiyak sa organisasyon sa itinayong tool.
- **Antas 4, Pamamahala:** Nakumpirma at naprotektahan sa kontrata ang pagkalipat ng datos sa lahat ng biniling tool, at hayag at
  maagang isinasaalang-alang ang limitasyon sa procurement, seguridad, at soberanya.
- **Antas 5, Pag-oorkestra:** Sumasalamin ang tanawin ng tool sa hinog at sadyang hybrid na estratehiya, regular na sinusuri habang
  umuunlad ang komersiyal na alok at pangangailangan, na may naipakitang halaga mula sa biniling at itinayong bahagi.

## Mga ideyang pag-uusapan

1. Alin sa kasalukuyang sukatan ang pinakamakikinabang sa pag-aangkop na hindi namin natatanggap ngayon?
2. Nakumpirma na ba naming ma-e-export ang buong kasaysayang datos ng sukatan kung kailangang lumipat ng vendor?
3. Makatotohanan bang isinaalang-alang ng huling desisyon sa tool ang gastos sa integrasyon?
4. Anong limitasyon sa procurement, seguridad, o soberanya ang maaaring minamaliit namin?
5. Ano ang magiging hitsura ng sadyang hybrid na estratehiya para sa tiyak naming hanay ng sukatan?

## Mahahalagang punto

- Bihira itong lahat-o-wala; **pinagsasama ng karamihan ng hinog na programa ang biniling tool para sa komoditing sukatan at
  itinayong tool para sa telemetry ng kinalabasang tiyak sa organisasyon**.
- **Bumili para sa iistandardisadong sukatan** (DORA, analytics ng review, imprastruktura ng survey); **bumuo para sa talagang
  tiyak-sa-organisasyon** na pagsukat ng kinalabasan.
- Suriin ang **pagmamay-ari at pagkalipat ng datos** bago mangako sa vendor; matibay na panganib ang pagkakakulong, hindi lang abala.
- **Magbadyet nang makatotohanan para sa integrasyon** sa magkabilang panig; madalas minamaliit.
- Maaaring daigin ng **limitasyon sa procurement, seguridad, at soberanya** ang purong kalkulasyon, lalo sa mga pamahalaan.

## Mga sanggunian at karagdagang babasahin

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (ang mga pamilya ng sukatang pinaglalapatan ng pagsusuri ng pagbuo laban sa pagbili ng paksang ito).
- *Cloud FinOps*, by J.R. Storment and Mike Fuller (mga prinsipyo ng pagsusuri ng gastos na nalalapat sa desisyon sa pamumuhunan sa
  tool).
- Ang FinOps Framework ng FinOps Foundation, [finops.org](https://www.finops.org/) (gabay ng praktisyuner sa pagsusuri at
  pamamahala ng gastos ng cloud at SaaS na tool).
- Dokumentasyon ng U.S. Federal Risk and Authorization Management Program (FedRAMP): awtoritatibong gabay sa mga rekisito ng
  seguridad at soberanya ng cloud tool sa pamahalaan.
