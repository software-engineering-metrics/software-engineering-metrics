# 4.3 Code churn at pagsusuri ng hotspot

## Pangkalahatang-ideya at motibasyon

Sinusukat ng **code churn** kung gaano kadalas nagbabago ang isang file o module sa paglipas ng panahon, mga linyang
idinagdag, binago, at binura sa sunud-sunod na commit. Kapag mag-isa, mahinang senyales ang churn: may mga file na
madalas magbago dahil nasa aktibo at malusog na pagbuo, at may bihirang magbago dahil matatag at tama, hindi dahil
napabayaan. Ang tunay na lakas sa diagnosis ng paraan ng paksang ito ay galing sa pagsasama ng churn at kasalimuotan
(paksa 4.1): ang file na kapwa madalas magbago at lubhang masalimuot, ang **hotspot**, ay di-proporsiyonal na
malamang pagmulan ng depekto at pabigat sa tulin ng team, at pare-pareho itong pinatutunayan ng empirikal na
pananaliksik sa maraming codebase at organisasyon.

Ang **pagsusuri ng hotspot**, pinasikat ng gawa ni Adam Tornhill sa software analytics, ay partikular na mahalaga
dahil walang kailangang manu-manong survey o pansariling paghusga para matagpuan ang target. Nasa kasaysayan na ng
[version control](https://en.wikipedia.org/wiki/Version_control) ang lahat ng kailangan para awtomatikong kalkulahin
ang churn at, kasama ang static analysis tool, ang kasalimuotan ng bawat file sa codebase. Pinahihintulutan nito ang
team o organisasyon na tukuyin, gamit ang tunay na ebidensiya sa halip na kuwento o pinakamalakas na reklamo sa
retrospective, kung aling maliit na bahagi ng codebase ang unang karapat-dapat sa refactoring.

Sa malalaking team, nilulutas ng pagsusuri ng hotspot ang tunay na problema sa paglalaan: higit na mas maraming code
ang codebase na may daan-daang libong linya kaysa kayang i-refactor nang komprehensibo ng anumang team, at madalas
mali ang kutob tungkol sa kinalalagyan ng pinakamalalang problema, na kumikiling sa huling nagreklamo o sa file na
di-gusto ng isang senior na inhinyero. Umaasa ang malalaking organisasyon at pamahalaang namamahala ng malaki at
matagal nang codebase sa pag-uunang batay sa datos na ito para ituon ang talagang kakaunting badyet sa refactoring sa
code na magbibigay ng pinakamalaking balik.

## Mga pangunahing prinsipyo

- **Mahinang senyales ang churn lang; malakas ang churn na may kasalimuotan.** Ang kombinasyon, hindi alinman nang
  mag-isa, ang tumutukoy sa tunay na hotspot.
- **Walang kailangang manu-manong survey ang pagsusuri ng hotspot.** Nasa kasaysayan na ng version control ang lahat
  ng kailangan para awtomatikong kalkulahin.
- **Senyales sa pag-uuna ang hotspot, hindi awtomatikong hatol.** Kailangan pa rin ang paghusga ng tao sa kung anong
  pagkilos ang nararapat.
- **Hindi likas na masama ang madalas na pagbabago.** Sumasalamin ang ilang churn sa malusog at aktibong pagbuo sa
  halip na problema sa kalidad.
- **Lumalaki ang pagsusuring ito mismo kung saan pumapalya ang kutob**: sa malalaking codebase na masyadong malaki para
  suriin at unahin ng sinuman sa pakiramdam lang.

## Mga rekomendasyon

### Kalkulahin nang magkasama ang churn at kasalimuotan, at iranggo ayon sa kombinasyon

Kunin ang dalas ng pagbabago bawat file mula sa kasaysayan ng version control sa makabuluhang panahon, karaniwang anim
na buwan hanggang isang taon, at ipareha sa sukatan ng kasalimuotan (paksa 4.1) ng parehong file. Iranggo ang mga file
ayon sa kombinasyon, karaniwang produkto ng churn at kasalimuotan, sa halip na alinman nang mag-isa, dahil ang
kombinasyong ito ang pare-parehong iniuugnay ng pananaliksik sa mas mataas na antas ng depekto at gastos sa
pagpapanatili.

### Siyasatin ang mga nangungunang hotspot gamit ang paghusga ng tao bago kumilos

Tinutukoy ng niranggong listahan ang mga kandidato sa pansin, hindi awtomatikong listahan ng gagawin. Para sa bawat
nangungunang hotspot, siyasatin ng mata ng tao: talaga bang masama ang disenyo at kailangang i-refactor, o file na
lehitimong madalas magbago dahil nasa gitna ng aktibo at umuunlad na lohika ng negosyo, na ang priyoridad ay baka mas
mahusay na pagsubok o mas malinaw na dokumentasyon sa halip na muling pagsulat ng istruktura. Sinasalamin nito ang
pagkakaibang likas-laban-aksidental ng paksa 4.1, inilapat sa pinagsamang senyales.

### Iugnay ang mga hotspot sa datos ng insidente at depekto

Kung mayroon, tingnan kung tumutugma ang mga natukoy na hotspot sa aktuwal na insidente sa production (paksa 6.2) o
datos ng nakalulusot na depekto (paksa 5.1). Pinatutunayan ng malakas na ugnayan na talagang nakahuhula ang pagsusuri
para sa tiyak na codebase at pinatitibay ang kaso sa negosyo sa pagkilos; ang mahina o walang ugnayan ay
nagpapahiwatig ng problema sa kalidad ng datos o hindi ang churn at kasalimuotan, sa inyong konteksto, ang tamang
kombinasyon para mag-una.

### Subaybayan ang takbo ng hotspot sa sunud-sunod na pagsusuri, hindi lang isang sandali

Pana-panahong ulitin ang pagsusuri, karaniwan ang kada quarter, at subaybayan kung bumubuti, lumalala, o nalutas na
ang mga natukoy noon, at kung may bagong lumilitaw. Ang hotspot na nananatili sa maraming siklo kahit paulit-ulit na
inuulat ay nagpapahiwatig na hindi talaga inilapat ang pag-aayos o hindi tinugunan ng naunang pagtatangka ang tunay na
problema.

### Gamitin ang datos ng hotspot para pabatiran, hindi palitan, ang usapan sa pag-uuna ng team

Iharap ang pagsusuri bilang ebidensiya sa usapan sa pag-uuna, hindi awtomatikong utos na nananaig sa sariling
kontekstong paghusga ng team kung ano ang pinakamahalaga ngayon. Maaaring may mabuti at lehitimong dahilan ang team
para pansamantalang ibaba ang priyoridad ng kilalang hotspot, halimbawa, ang nakaplanong muling pagsulat ay ginagawang
sayang ang paunti-unting refactoring, at dapat pabatiran ng pagsusuri ang usapang iyon, hindi palitan.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Pag-uunang batay sa kutob | Mabilis, walang kailangang tool, ginagamit ang kontekstong kaalaman ng team | Kumikiling sa pinakahuli, personal na gusto, at pinakamalakas magreklamo |
| Churn lang | Simpleng kalkulahin | Mahinang senyales nang mag-isa; hindi likas na masama ang madalas na pagbabago |
| Churn kasama ang kasalimuotan (pagsusuri ng hotspot) | Malakas, batay sa ebidensiya, awtomatiko mula sa umiiral na datos | Kailangang pagsamahin ang dalawang pinagmulan at bigyang-kahulugan nang may paghusga |
| Pagsusuri ng hotspot na iniugnay sa datos ng insidente | Napatunayan, pinakamalakas na ebidensiya sa pag-uuna | Kailangan ng maaasahang pag-uugnay ng insidente sa code, na wala ang bawat organisasyon |

Ang pangunahing tensiyon ay **ebidensiya laban sa konteksto**. Nagbibigay ang pagsusuri ng hotspot ng obhetibo at
lumalaking ebidensiyang hindi matutumbasan ng kutob sa laki ng malaki, di-pamilyar, o matagal nang codebase, pero wala
itong kontekstong paghusga ng team kung bakit mahalaga, o hindi, ang isang hotspot ngayon. Lutasin ito sa pagturing sa
pagsusuri bilang batayang ebidensiya sa usapan sa pag-uuna, na ipinagsasama, hindi kailanman pumapalit, sa sariling
paghusga ng team tungkol sa tiyempo at kapalit.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Ano ang lima naming nangungunang hotspot ayon sa churn at kasalimuotan, at tutugma ba sa kutob ng team kung saan
   nakatira ang pinakamalalang problema?** Patakbuhin ang pagsusuri at ihambing sa mahuhulaan sana bago makita ang
   datos; madalas ang di-pagtugma ang pinakamahalagang natuklasan.

2. **Tumutugma ba ang mga hotspot sa aktuwal na insidente o datos ng nakalulusot na depekto?** Kung may datos para
   tingnan, direktang gawin; kung wala, sulit pangalanan ang puwang na bubuuin.

3. **Sa nangungunang hotspot ngayon, likas bang kasalimuotan na lehitimong kailangan ng madalas na pagbabago, o
   aksidental na talagang maaayos ng refactor?** Daanan nang magkasama ang file at hayag na husgahan sa halip na
   ipalagay ang alinman.

4. **May natukoy bang hotspot na nanatili sa maraming siklo kahit inuulat?** Kung mayroon, tapat na siyasatin kung
   bakit: hindi kailanman sinubukan ang pag-aayos, o hindi tinugunan ng naunang pagtatangka ang tunay na ugat.

5. **Inuuna ba namin ang refactoring batay sa ebidensiya, o sa huli o pinakamalakas magreklamo?** Maging tapat sa
   aktuwal na proseso ng pag-uuna at paano ito naihahambing sa imumungkahi ng pagsusuring batay sa ebidensiya.

6. **Magkano ang gastos, sa antas ng depekto o pagbagal ng paghahatid, kung iiwanan ang nangungunang hotspot nang isa
   pang taon?** Pinipilit ng tanong na ito ang kongkretong tantiya ng gastos na makaaangkla sa desisyon, sa halip na
   iwang abstrakto at madaling ipagpaliban.

## Pananaw ayon sa sektor

**Startup.** Karaniwang di-kailangan ang pormal na pagsusuri sa maliit at batang codebase na nasa isip pa ng buong
team. Nagiging mahalaga ang teknik kapag lumaki na ang codebase lampas sa kayang tukuyin ng sinuman mula sa memorya,
madalas sa loob ng unang isa o dalawang taon ng tuluy-tuloy na paglago.

**Maliit na negosyo.** Ang libre o murang tool ay direktang makakukuha ng datos ng churn mula sa umiiral na
kasaysayan ng version control sa kaunting pag-setup; ipagsama sa anumang datos ng kasalimuotang iniuulat na ng linter o
static analysis, sa halip na mamuhunan sa nakalaang komersiyal na software sa lawak na ito.

**Malaking organisasyon.** Dito pinakamalaki ang balik ng pag-uunang batay sa ebidensiya, dahil talagang pumapalya ang
kutob sa lawak ng codebase na may daan-daang serbisyo at libo-libong file. Mamuhunan sa regular na pagpapatakbo sa
buong codebase at pag-uugnay sa datos ng insidente para bumuo ng napatunayan at naipagtatanggol na kaso sa refactoring.

**Pamahalaan.** Likas na akma ang matatagal na sistema, minsan ilang dekada na, dahil nagbibigay ang naipong
kasaysayan ng version control ng mayaman at pangmatagalang senyales kung aling bahagi ang talagang napatunayang
problema. Mapanghikayat at kongkretong tool din ito para bigyang-katwiran ang pamumuhunan sa modernisasyon sa mga
stakeholder na kailangan ng higit sa impormal na opinyon ng inhinyero para aprubahan ang pondo.

## Mga halimbawa

**Malaking organisasyon.** Ang plataporma sa pagproseso ng claim ng isang kompanya ng seguro, na mahigit dalawang
milyong linya sa dose-dosenang serbisyo, ay nakaipon ng mga taon ng impormal na reklamo tungkol sa "module ng
pagpapatunay ng claim", pero walang pormal na pag-uunang sumunod. Tinukoy ng pagsusuri ng hotspot, na pinagsama ang
anim na buwang datos ng churn at marka ng kasalimuotan, ang lubos na ibang file, isang pinagsasaluhang utility sa
pagpapalit ng pera na nakabaon sa bihirang pag-usapang dependency, bilang tunay na nangungunang hotspot, na hindi
kailanman lumitaw sa anumang reklamo sa retrospective. Pinatunayan ng pag-uugnay sa datos ng insidente na sangkot ang
utility na ito sa di-proporsiyonal na bahagi ng depekto sa pagkalkulang pinansiyal sa nakaraang taon, at ang nakatutok
na refactor nito, sa halip na ng module na impormal na sinisisi ng lahat, ay lumikha ng masusukat na pagbaba ng
kaugnay na insidente sa sumunod na quarter.

**Pamahalaan.** Sumailalim sa pagsusuri ng hotspot ang ilang-dekadang sistema ng paglilisensiya ng ahensiya ng sasakyan
ng estado bilang bahagi ng kaso sa modernisasyon. Tinukoy ang maliit na kumpol ng file, wala pang 3% ng codebase, na
may di-proporsiyonal na bahagi ng churn at kasalimuotan, at ipinakita ng pag-uugnay sa talaan ng insidente ng ahensiya
na ang kumpol na ito ang pinagmulan ng halos 40% ng lahat ng iniulat na depekto sa nakaraang tatlong taon. Ang
kongkreto at batay-sa-ebidensiyang natuklasang ito, higit na mas mapanghikayat kaysa pangkalahatang sabing "luma na ang
sistema at kailangang i-modernize", ang naging sentro ng matagumpay na hiling sa badyet para sa nakatutok at paunti-unting
modernisasyong partikular sa kumpol sa halip na higit na mas mahal na ganap na pagpapalit ng sistema.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng pagsusuri ng hotspot ay nakatutok at batay-sa-ebidensiyang pamumuhunan: ipinakikita ng dalawang halimbawa
ang kasong inilihis ng pormal na pagsusuri ang pansin sa refactoring palayo sa itinuro ng impormal na reklamo at tungo
sa kung saan ipinakita ng datos na nakatira ang problema, na masusukat na mas mahusay ang balik kaysa sa walang-target o
kutob na pamumuhunan.

Mababa ang kabuuang gastos, dahil direktang galing sa umiiral na kasaysayan ng version control ang datos ng churn at
karaniwang magagamit na ang datos ng kasalimuotan mula sa static analysis (paksa 4.4); ang pangunahing pamumuhunan ay
ang pana-panahong pagsusuri at oras ng paghusga ng tao para bigyang-kahulugan at pagpasyahan ang nararapat na pagkilos
sa bawat hotspot.

## Mga anti-pattern at patibong

- **Paggamit ng churn lang nang walang kasalimuotan:** mahinang senyales na maaaring mag-flag ng malusog at aktibong
  binubuong code bilang huwad na positibo.
- **Pagturing sa ranggo ng hotspot na awtomatikong listahan ng gagawin na walang paghusga ng tao:** nakaliligtaan ang
  pagkakaibang likas-laban-aksidental na nagtatakda ng tamang tugon.
- **Pag-uuna ng refactoring ayon sa pinakamalakas na reklamo sa halip na ebidensiya:** madalas inililihis ang
  pagsisikap palayo sa ipinakikita ng datos.
- **Hindi kailanman pag-uugnay ng hotspot sa datos ng insidente o depekto:** nakaliligtaan ang hakbang ng
  pagpapatunay na nagpapatibay sa kaso.
- **Minsang pagpapatakbo lang ng pagsusuri:** nakaliligtaan kung gumagana ba ang pag-aayos sa paglipas ng panahon.
- **Pagbalewala sa paulit-ulit na inuulat na hotspot nang hindi sinisiyasat kung bakit hindi tumatagal ang pag-aayos:**
  nasasayang ang halaga sa diagnosis ng paulit-ulit na pagsusuri.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Kutob o dami ng reklamo ang nagtatakda ng priyoridad, walang datos ng churn o kasalimuotan.
- **Antas 2, Pagpapaunlad:** Impormal na tinitingnan ng ilang team ang datos, pero walang pare-pareho at
  pang-organisasyong gawi.
- **Antas 3, Pag-iistandardisa:** Regular na tumatakbo ang pagsusuri at pare-parehong nagpapabatid sa pag-uuna sa buong
  organisasyon.
- **Antas 4, Pamamahala:** Iniuugnay ang hotspot sa datos ng insidente at depekto para patunayan, at aktibong
  sinusubaybayan ang takbo sa mga siklo.
- **Antas 5, Pag-oorkestra:** Makapagtuturo ang organisasyon ng masusukat na pagbuti sa depekto o paghahatid mula sa
  refactoring na pinabatiran ng hotspot, at nakagawian at pinagkakatiwalaang input ito sa desisyon sa pamumuhunan.

## Mga ideyang pag-uusapan

1. Ano ang magiging hitsura ng nangungunang listahan kung patatakbuhin ang pagsusuri ngayon?
2. Tutugma ba o sasalungat sa kasalukuyang impormal na pakiramdam ng team sa pinakamalalang bahagi?
3. May datos ba kami para iugnay ang hotspot sa aktuwal na insidente?
4. May kilalang problemang bahagi ba na nanatili kahit sinubukang ayusin, at bakit?
5. Magkano ang gastos kung iiwanan ang nangungunang hotspot nang isa pang taon?

## Mahahalagang punto

- Higit na mas maaasahan ang **churn na may kasalimuotan** sa pagtukoy ng tunay na hotspot kaysa alinman nang mag-isa.
- **Walang kailangang manu-manong survey** ang pagsusuri; awtomatikong kalkulahin mula sa umiiral na datos ng version
  control at static analysis.
- Ituring ang ranggo na **ebidensiya sa pag-uuna**, hindi awtomatikong hatol; kailangan pa rin ang paghusga ng tao.
- **Iugnay ang hotspot sa datos ng insidente at depekto** para patunayan at patibayin ang kaso sa pagkilos.
- Subaybayan ang hotspot **sa sunud-sunod na siklo** para kumpirmahing gumagana ang pag-aayos, hindi lang minsan.

## Mga sanggunian at karagdagang babasahin

- *Your Code as a Crime Scene*, by Adam Tornhill (ang pangunahing teksto sa pagsusuri ng hotspot na pinagsasama ang
  churn at kasalimuotan mula sa datos ng version control).
- *Software Design X-Rays*, by Adam Tornhill (dagdag na teknik sa pagsusuri ng asal ng code gamit ang kasaysayan ng
  version control).
- Nagappan, Nachiappan, and Thomas Ball, "Use of Relative Code Churn
  Measures to Predict System Defect Density," *ICSE* (2005): empirikal na pananaliksik sa ugnayan ng churn at
  densidad ng depekto.
- *Refactoring: Improving the Design of Existing Code*, by Martin Fowler
  (mga teknik sa pagtugon sa aksidental na kasalimuotan kapag natukoy).
