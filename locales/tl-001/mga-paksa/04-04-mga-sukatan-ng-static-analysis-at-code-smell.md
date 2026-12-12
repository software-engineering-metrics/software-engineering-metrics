# 4.4 Mga sukatan ng static analysis at code smell

## Pangkalahatang-ideya at motibasyon

Ang mga tool ng **[static analysis](https://en.wikipedia.org/wiki/Static_program_analysis)** ay sumusuri ng source
code nang hindi ito pinatatakbo, na nagfa-flag ng mga padrong kilalang kaugnay ng depekto, kahinaan sa seguridad, o
problema sa kakayahang mapanatili: di-maaabot na code, di-nasarang resource, kahina-hinalang pagpapalit ng uri, dobleng
lohika, at ang mas malawak na kategorya ng **code smell**, mga padrong istruktural na hindi naman kailangang bug pero
madalas nagpapahirap sa pag-unawa, pagsubok, o ligtas na pagbabago ng code. Ang static analysis ang awtomatiko at
tuluy-tuloy na patong sa ilalim ng mas nakatutok na sukatan ng ibang paksa sa bahaging ito, na tumatakbo sa bawat
commit at naglalantad ng isyu sa sandaling ipinasok sa halip na hintayin ang pana-panahong audit.

Ang pangunahing usapin ng paksang ito ay ang agwat ng iniuulat ng tool at ng talagang mahalaga. Maaaring mag-flag ang
tool ng libo-libong natuklasan sa malaking codebase, at mahinang sukatan ang bilang nang mag-isa, dahil pinaghahalo ang
walang-saysay na gusto sa estilo at tunay at malubhang panganib, at maaaring pababain sa pagsupil nang kasindali ng sa
tunay na ayos. Ang halaga ng static analysis ay hindi galing sa payak na bilang kundi sa kung gaano kahusay ang
organisasyon sa pag-triage ng kalubhaan, pagpigil sa pag-urong, at paglaban sa tuksong ituring ang paghusga ng tool na
pamalit sa review ng tao sa halip na kumplemento.

Sa malalaking team, ang static analysis ang tanging praktikal na paraan para ipatupad ang batayan ng kalidad at
kalinisan sa seguridad sa codebase na mas malaki kaysa kayang manu-manong i-review nang buo ng anumang team. Ang
malalaking organisasyon at pamahalaan, na madalas may kinakailangan sa pagsunod tungkol sa ligtas na pag-code, ay
umaasa sa static analysis bilang dokumentado at naa-audit na patunay na may batayang pagsisiyasat na pare-parehong
inilapat, hindi lang kapag nagkataong napansin ng tagasuri ang problema.

## Mga pangunahing prinsipyo

- **Mahinang sukatan ang payak na bilang ng natuklasan nang mag-isa.** Pinaghahalo ang walang-saysay at malubhang isyu,
  at maaaring i-game sa pagsupil sa halip na tunay na ayos.
- **Mas mahalaga ang triage ng kalubhaan kaysa dami.** Mas karapat-dapat pansinin ang kaunting kritikal na natuklasan
  kaysa maraming walang-saysay.
- **Kumukumplemento ang static analysis sa review ng tao; hindi ito pumapalit.** Padron ang nahuhuli ng tool; hindi
  nauunawaan ang layunin o konteksto ng negosyo.
- **Mas maikikilos ang takbo ng "bagong ipinasok na isyu" kaysa kabuuang bilang ng backlog.** Sinasabi nito kung
  bumubuti o umuurong ang kasalukuyang gawi.
- **Inuubos ng huwad na positibo ang tiwala sa tool.** Ang di-pinamahalaang antas nito ay humahantong sa pagbalewala
  ng team sa lahat ng natuklasan, pati ang totoo.

## Mga rekomendasyon

### Subaybayan ang natuklasang tinimbang ayon sa kalubhaan, hindi payak na bilang

I-configure ang tool na uriin ang natuklasan ayon sa kalubhaan (kritikal, mataas, katamtaman, mababa, o katumbas), at
subaybayan ang takbong tinimbang sa kalubhaan sa halip na patag na kabuuan. Ang codebase na zero ang kritikal at
limang daang mababang mungkahi sa estilo ay lubhang iba sa kalagayan ng may limampung kritikal at walang isyu sa
estilo, at itinuturing sila ng payak na bilang na halos magkapareho kahit hindi.

### Maglagay ng gate sa bagong ipinasok na natuklasan, hindi sa kabuuang lumang backlog

Karamihan ng matatag nang codebase ay may dalang lumang backlog na nauna sa kasalukuyang gawi at magiging napakamahal
ayusin nang sabay-sabay. Sa halip na harangin ang lahat ng gawa hanggang malinis ang buong backlog, lagyan ng gate ang
CI kung nagpapasok ba ang tiyak na pagbabago ng bagong natuklasan na lampas sa napagkasunduang hangganan ng kalubhaan,
hinahayaang unti-unting lumiit ang backlog sa karaniwang pagpapanatili habang pinipigilan ang dagdag na pag-iipon.
Sinasalamin nito ang rekomendasyong sahig sa coverage ng paksa 4.2: magprotekta laban sa pag-urong sa halip na humiling
ng di-makatotohanang sabay-sabay na ayos.

### Aktibong pamahalaan ang antas ng huwad na positibo

Pana-panahong suriin ang sample ng natuklasan, lalo ang anumang kategoryang mataas ang dami, at tingnan kung ilan ang
tunay na huwad na positibo, mga kasong nag-flag ang tool ng padrong hindi talaga problema sa konteksto. Ibagay ang
configuration ng tuntunin para supilin partikular ang talagang maingay at mababang-halagang kategorya, sa halip na
hayaang makagawian ng team na balewalain ang buong output dahil masyadong marami ang ingay. Ang mataas at
di-pinamahalaang antas ng huwad na positibo ang pinakamabilis na paraan para sirain ang kredibilidad ng programa.

### Gamitin ang natuklasan bilang udyok sa review, hindi awtomatikong hatol

Kahit ang lehitimo at di-huwad na natuklasan ay hindi laging nangangailangan ng awtomatiko at sapilitang ayos; may mga
na-flag na padron na katanggap-tanggap dahil sa tiyak na kontekstong hindi nakikita ng tool. Bumuo ng magaang proseso
para suriin ng tao at ayusin o hayag at nakikitang i-waive ang natuklasan na may nakadokumentong dahilan, sa halip na
bulag na ipatupad bilang sapilitan ang lahat o hayaan ang tahimik at di-dokumentadong pagsupil na umuubos sa halaga ng
tool sa paglipas ng panahon.

### Ipagsama ang static analysis sa ibang sukatan ng kalidad ng code sa bahaging ito

Magkakumplementong ebidensiya, hindi magkaribal na sukatan, ang natuklasan ng static analysis, marka ng kasalimuotan
(paksa 4.1), at datos ng hotspot (paksa 4.3). Lalong malakas na kandidato sa may-priyoridad na pansin ang file na may
mataas na konsentrasyon ng di-nalutas na natuklasan na hotspot din ng churn at kasalimuotan, dahil maraming
independiyenteng senyales ang nagtatagpo sa iisang kongklusyon.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Payak na bilang ng natuklasan bilang sukatan | Simpleng iulat | Pinaghahalo ang walang-saysay at malubha; madaling i-game sa pagsupil |
| Takbong tinimbang sa kalubhaan | Mas tumpak na sumasalamin sa tunay na panganib | Kailangan ng tuluy-tuloy na pagpapanatili ng pag-uuri ng kalubhaan |
| Gate sa buong lumang backlog | Pinakamataas na kalinisan ng code sa huli | Madalas di-praktikal sa matatag nang codebase; maaaring patigilin ang lahat ng gawa |
| Gate sa bagong natuklasan lang | Praktikal, pumipigil sa pag-urong, hinahayaang lumiit ang backlog | Mas matagal nananatili ang lumang isyu nang walang sadyang plano sa pag-aayos |

Ang pangunahing tensiyon ay **kaganapan laban sa pagiging praktikal**. Ganap pero karaniwang di-praktikal sa anumang
codebase na may tunay na kasaysayan ang patakarang humihiling na malutas ang buong lumang backlog bago magpatuloy ang
anumang bagong gawa, at sa presyong iyon, may gawi ang team na supilin nang maramihan ang natuklasan sa halip na tunay
na ayusin. Lutasin ito sa mahigpit na gate sa bagong natuklasan lang habang pinatatakbo ang hiwalay at sadyang
pinabagal na pag-aayos sa lumang backlog, na inuna gamit ang mga teknik sa kalubhaan at pag-uugnay na inirerekomenda
ng paksang ito at paksa 4.3.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Takbong tinimbang sa kalubhaan ba ang sinusubaybayan namin, o payak na kabuuang bilang lang?** Kunin ang aktuwal na
   dashboard at tingnan; karaniwan bilang default sa maraming tool ang payak na bilang at madalas kailangan ng sadyang
   configuration para ilantad nang tama ang kalubhaan.

2. **Ano ang kasalukuyang lumang backlog ng di-nalutas na natuklasan, at may sadya at pinabagal ba kaming plano para
   bawasan, o nag-iipon lang nang walang katapusan?** Karaniwan ang di-natutugunan at tahimik na lumalaking backlog, at
   sulit pangalanan nang tapat.

3. **Ano ang tinatayang antas ng huwad na positibo sa mga kategoryang pinakamaraming natuklasan, at naibagay ba namin ang
   configuration bilang tugon?** Kung hindi pa kailanman tiningnan, kumuha ng sample mula sa pinakamaingay na kategorya at
   tapat na tasahin kung ilan ang talagang maikikilos.

4. **Pinagkakatiwalaan ba ng mga inhinyero ang natuklasan ng static analysis, o natutunan nang balewalain dahil masyadong
   maingay?** Tuwiran at tapat na tanong itong sulit itanong sa team, dahil walang tunay na halaga ang tool na
   binabalewala anuman ang teoretikal nitong kakayahan.

5. **Paano namin hinahawakan ngayon ang lehitimong natuklasan na sa tingin ng team ay dapat i-waive dahil sa tiyak na
   konteksto?** Tingnan kung ginagawa ng proseso na nakikita at nakadokumentong desisyon ito, o nangyayari sa tahimik na
   pagsupil na umuubos sa senyales ng tool.

6. **Saan nagtatagpo sa iisang file o module ang natuklasan ng static analysis, marka ng kasalimuotan, at datos ng
   hotspot?** Hayag na pag-ugnayin ang tatlong senyales; mas malakas na senyales sa pag-uuna ang pagtatagpo ng maraming
   independiyenteng sukatan kaysa alinmang isa.

## Pananaw ayon sa sektor

**Startup.** Murang seguro ang magaan at libreng tool na isinama sa CI mula sa simula at maagang nahuhuli ang tunay na
isyu, bago pa magkaroon ng pagkakataong mag-ipon ang lumang backlog. Panatilihing nakatutok ang hanay ng tuntunin sa
mataas-ang-halaga at mababang-ingay na kategorya sa halip na paganahin agad ang bawat tuntunin.

**Maliit na negosyo.** Karamihan ng modernong ecosystem ng wika ay may mahusay na libreng tool; kaunti lang ang
pamumuhunan sa pagpapagana sa CI na may makatwirang default. Tumutok sa gate sa bagong natuklasan sa halip na subuking
lutasin nang sabay-sabay ang dati nang backlog.

**Malaking organisasyon.** Nagiging mahalaga sa lawak na ito ang sadyang pamamahala ng huwad na positibo at triage ng
kalubhaan, dahil babalewalain sa buong organisasyon ang mahinang naka-tune na tool na lumilikha ng labis na ingay sa
dose-dosenang team. Mamuhunan sa nakalaang may-ari ng mismong configuration, na itinuturing ang pag-tune ng tuntunin na
tuluy-tuloy na disiplina sa halip na minsanang setup.

**Pamahalaan.** Madalas direktang kaugnay sa kinakailangan sa pagsunod at audit ang natuklasan, lalo ang sa seguridad.
Panatilihin ang dokumentado at naa-audit na proseso kung paano tina-triage, inaayos, o pormal na wini-waive na may
nakatalang katwiran ang natuklasan, dahil madalas ang dokumentasyong ito mismo ang gustong makita ng panlabas na
auditor.

## Mga halimbawa

**Malaking organisasyon.** Ang dashboard ng static analysis ng isang kompanya ng software ay nakaipon ng mahigit
apatnapung libong di-nalutas na natuklasan matapos ang ilang taong walang triage na tinimbang sa kalubhaan, numerong
napakalaki na halos tumigil nang tumingin ang mga inhinyero sa dashboard. Inuri ng binagong paraan ang natuklasan ayon
sa kalubhaan, natagpuang wala pang dalawang daan ang talagang kritikal, at naglagay ng gate sa CI partikular sa bagong
kritikal at mataas na natuklasan habang hinahayaang unti-unting lumiit ang mababang backlog sa karaniwang
pagpapanatili. Sa loob ng anim na buwan, bumaba sa iisang digit ang kritikal, at, mas mahalaga, ipinakita ng survey ng
inhinyero ang nabagong tiwala sa output ng tool ngayong naglalantad ito ng napapamahalaan at talagang maikikilos na
senyales sa halip na napakalaki at binabalewalang backlog.

**Pamahalaan.** Hinihingi ng patakaran sa seguridad ng supply chain ng software ng isang ahensiya sa depensa ang static
analysis na zero ang di-nalutas na natuklasan bago ang anumang release, patakarang sa praktika ay nagtulak sa mga team
na supilin ang maraming natuklasan, pati ang ilang tunay na isyu sa seguridad, para lang matugunan ang deadline sa
di-kayang gate na lahat-o-wala. Hinihingi ng binagong patakaran ang zero na bagong kritikal o mataas na natuklasan sa
bawat release, kasama ang nakadokumento at sinusubaybayang plano at timeline sa pag-aayos ng lumang backlog, na
sinusuri kada quarter ng lupon sa pamamahala ng seguridad. Ang praktikal at may-yugtong paraang ito ay kapwa nagbalik
ng tunay na pagsisiyasat sa seguridad sa bagong code at gumawa ng tunay at masusukat na pag-unlad laban sa lumang
backlog sa labingwalong buwan, hindi gaya ng di-kayang naunang patakaran na karamihan ay pagsupil ang nilikha.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng mahusay na pinamahalaang static analysis ay paghuli sa tunay na depekto at kahinaan bago umabot sa
production, sa gastos na higit na mas mababa kaysa sa katumbas na pagsisikap ng review ng tao para sa parehong saklaw.
Ipinakikita ng halimbawa ng ahensiya sa depensa ang gastos ng maling paggawa: ang di-kayang patakarang lahat-o-wala ay
nagpababa pa ng tunay na pagsisiyasat sa seguridad sa pagtulak ng pagsupil, kabaligtaran ng layunin.

Kasama sa kabuuang gastos ang mismong tool, madalas libre o mura sa karaniwang ecosystem ng wika, at ang tuluy-tuloy na
disiplina ng triage ng kalubhaan, pamamahala ng huwad na positibo, at pagpaplano sa lumang backlog. Ang disiplinang
iyon, higit sa mismong tool, ang nagtatakda kung magbibigay ang programa ng tunay at pinagkakatiwalaang halaga o
mauuwi sa binabalewalang ingay.

## Mga anti-pattern at patibong

- **Pagturing sa payak na bilang ng natuklasan bilang sukatan:** pinaghahalo ang walang-saysay at malubha at madaling
  i-game sa pagsupil.
- **Paghiling na malutas ang buong lumang backlog bago magpatuloy ang bagong gawa:** karaniwang di-praktikal at
  nagtutulak ng pagsupil sa halip na tunay na ayos.
- **Pagbalewala sa antas ng huwad na positibo:** humahantong ang di-pinamahalaang ingay sa tuluyang pagbalewala ng
  output, pati ang tunay na natuklasan.
- **Tahimik at di-dokumentadong pagsupil sa lehitimong natuklasan:** inuubos ang senyales ng tool at walang iniiwang
  audit trail para sa pagsunod.
- **Pagturing sa natuklasan na awtomatikong hatol nang walang review ng tao:** nakaliligtaan ang kontekstong hindi
  nakikita ng tool.
- **Hindi kailanman pag-uugnay sa datos ng kasalimuotan at hotspot:** nakaliligtaan ang mas malakas na senyales sa
  pag-uuna mula sa nagtatagpong ebidensiya.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Hindi pinatatakbo ang static analysis, o nag-iipon ang natuklasan nang walang triage o
  pagsubaybay ng takbo.
- **Antas 2, Pagpapaunlad:** May static analysis sa CI, pero di-pare-pareho ang triage at di-pinamamahalaan ang huwad na
  positibo.
- **Antas 3, Pag-iistandardisa:** Tinimbang sa kalubhaan ang natuklasan at may gate sa CI sa bagong kritikal at mataas,
  sa buong organisasyon.
- **Antas 4, Pamamahala:** Aktibong tinu-tune ang huwad na positibo, may dokumentado at pinabagal na plano sa lumang
  backlog, at nakikita at nakadokumento ang mga waiver.
- **Antas 5, Pag-oorkestra:** Nakagawiang iniuugnay ang natuklasan, datos ng kasalimuotan, at hotspot para unahin ang
  pamumuhunan, at makapagtuturo ng masusukat na pagbuti sa depekto o seguridad mula sa programa.

## Mga ideyang pag-uusapan

1. Ano ang kasalukuyang takbong tinimbang sa kalubhaan, at bumubuti ba o lumalala?
2. Gaano kalaki ang lumang backlog, at may sadyang plano ba kami para bawasan?
3. Ano ang tinatayang antas ng huwad na positibo sa pinakamaingay naming kategorya?
4. Pinagkakatiwalaan o binabalewala ba ngayon ng mga inhinyero ang output?
5. Saan nagtatagpo ang natuklasan sa datos ng kasalimuotan o hotspot sa codebase?

## Mahahalagang punto

- Subaybayan ang **takbong tinimbang sa kalubhaan**, hindi payak na bilang na naghahalo ng walang-saysay at malubha.
- Lagyan ng gate ang CI sa **bagong ipinasok na natuklasan**, hindi sa buong lumang backlog, para pigilan ang pag-urong
  nang hindi humihiling ng di-praktikal na sabay-sabay na ayos.
- Aktibong pamahalaan ang **antas ng huwad na positibo**; sinisira ng di-pinamahalaang ingay ang tiwala at humahantong sa
  pagbalewala ng lahat.
- Ituring ang natuklasan na **udyok sa review ng tao**, na may nakikita at nakadokumentong waiver, hindi awtomatikong
  hatol o tahimik na pagsupil.
- Iugnay ang static analysis sa **datos ng kasalimuotan at hotspot** (mga paksa 4.1, 4.3) para sa nagtatagpo at mas
  malakas na ebidensiya sa pag-uuna.

## Mga sanggunian at karagdagang babasahin

- *Static Program Analysis*, by Anders Møller and Michael I. Schwartzbach
  (teoretikal at praktikal na pundasyon ng mga teknik ng static analysis).
- OWASP's guidance on static application security testing (SAST), bahagi ng mas malawak na resources ng OWASP
  Foundation sa ligtas na pagbuo ng software.
- *Refactoring: Improving the Design of Existing Code*, by Martin Fowler
  (ang katalogo ng code smell na pinagkukunan ng karamihan ng tool).
- *Working Effectively with Legacy Code*, by Michael Feathers (pamamahala ng lumang backlog ng isyu sa kalidad sa
  matatag nang codebase).
