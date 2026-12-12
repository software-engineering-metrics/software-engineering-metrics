# 4.1 Mga sukatan ng kasalimuotan ng code

## Pangkalahatang-ideya at motibasyon

Ang **[cyclomatic complexity](https://en.wikipedia.org/wiki/Cyclomatic_complexity)**, na ipinakilala ni Thomas J.
McCabe noong 1976, ay bumibilang ng bilang ng independiyenteng landas sa control flow ng isang piraso ng code:
dumaragdag sa bilang ang bawat `if`, loop, at sanga. Ito pa rin ang pinakamalawakang ginagamit na sukatan ng
kasalimuotan ng code halos limampung taon matapos, kasama ang mga kamag-anak gaya ng cognitive complexity (na mas
mabigat na tinitimbang ang nakalupot at mahirap sundang control flow kaysa sa orihinal na linear na bilang ni
McCabe) at lalim ng pagkakalupot. May tunay at napatunayang kaalaman ang mga sukatang ito: ang code na mas maraming
independiyenteng landas ay mas mahirap subukin nang buo, mas mahirap pangatwiranan, at, sa dekada ng empirikal na
pananaliksik, masusukat na mas malamang magkaroon ng depekto.

Tinatrato ng paksang ito ang kaalamang iyon nang may tunay na paggalang habang kasingseryosong tinatrato ang mga
hangganan. Iisang tiyak na katangian ng code ang sinusukat ng mga sukatan ng kasalimuotan, at maaaring simple ang
codebase ayon sa bawat sukatan habang masama pa rin ang disenyo, masama ang pangalan, o magulo ang konsepto sa mga
paraang hindi matutuklasan ng anumang algorithm na bumibilang ng sanga. Sa kabilang banda, may mga problemang di
mababawasan ang kasalimuotan na talagang nangangailangan ng masalimuot na code para malutas nang tama, at ang team na
pinipilit paliitin ang marka ay maaaring lumikha ng code na mahusay ang marka pero mas mahirap maunawaan, na
ikinakalat ang likas na kasalimuotan sa mas maraming file at patong ng di-direksiyon sa halip na bawasan.

Sa malalaking team, kumikita ang mga sukatan ng kasalimuotan bilang tool sa triage: paraan para matagpuan, sa
libo-libong file, ang maliit na bahaging pinakamalamang magantimpala ng mas malapit na pagtingin, hindi bilang
nag-iisang hatol sa kalidad ng code. Umaasa ang malalaking organisasyon at pamahalaang nagpapanatili ng codebase na
masyadong malaki para nabasa nang buo ng sinuman sa tungkuling triage na ito para ituon ang kakaunting pagsisikap sa
refactoring at review kung saan pinakamabuti ang magagawa.

## Mga pangunahing prinsipyo

- **Hinuhulaan ng sukatan ng kasalimuotan ang hirap ng pagsubok at depekto; hindi nito direktang sinusukat ang
  kalidad.** Ituring na isang input, hindi hatol.
- **Nalalantad ang marka ng kasalimuotan sa paggi-game sa pamamagitan ng pagpapalabo, hindi lang tunay na
  pagpapasimple.** Ang paghati ng kasalimuotan sa mas maraming file ay maaaring magpababa ng marka nang hindi
  ginagawang mas madaling maunawaan.
- **Likas at hindi aksidental ang ilang kasalimuotan.** Ang talagang mahirap na problema ay maaaring mangailangan ng
  talagang masalimuot na code; ang layunin ay paliitin ang aksidental, hindi alisin lahat nang walang pinipili.
- **Gamitin ang mga sukatan ng kasalimuotan para sa triage, hindi bilang scorecard ng indibidwal o team.** Itinuturo
  nila kung saan titingin, hindi kung sino ang sisisihin.
- **Mas mahalaga ang takbo at mga outlier kaysa sa anumang ganap na hangganan.** Mas maikikilos ang tumataas na takbo o
  matinding outlier kaysa sa iisang average ng buong team.

## Mga rekomendasyon

### Gamitin ang mga sukatan ng kasalimuotan sa triage ng pagsisikap sa review at refactoring

Patakbuhin ang pagsusuri ng kasalimuotan sa codebase at gamitin ang resulta para unahin kung saan pinakamagbubunga
ang mas malapit na review ng tao o pamumuhunan sa refactoring: ang mga function o file na lubhang lampas sa
karaniwang saklaw ng codebase ang pinakamahalagang unang titingnan. Ang gamit na triage na ito, paghanap kung saan
titingin, ang pinakanaipagtatanggol at pinakamahalagang aplikasyon ng mga sukatan, higit kaysa sa paggamit bilang
ganap na pasado/bagsak na gate.

### Magtakda ng hangganan kaugnay ng sariling codebase, hindi unibersal na numero

Ang ganap na hangganang hiniram nang walang pagsusuri sa kumbensiyon ng industriya (madalas banggiting patakarang
hinlalaki ang markang sampu) ay maaaring masyadong maluwag o masyadong mahigpit depende sa domain: maaaring may
lehitimong mas mataas na batayang kasalimuotan ang parser o rules engine kaysa sa karaniwang CRUD service. I-calibrate
ang sariling hangganan laban sa aktuwal na distribusyon ng codebase, at ituring ang paglampas na udyok para tumingin
nang mas malapit, hindi awtomatikong pagbagsak ng build, maliban kung sadyang pinili ng team ang mas mahigpit na
patakarang iyon nang lubos na batid ang kapalit.

### Bantayan ang paggi-game sa pamamagitan ng paghihiwa-hiwalay nang walang tunay na pagpapasimple

Ang pinakakaraniwang paraan ng paggi-game sa marka ay ang padron ng pamamalit ng paksa 1.2 na inilapat dito: paghati
ng isang talagang masalimuot na function sa ilang mas maliit na function na bawat isa ay mahusay ang marka, habang
kasinghirap pa ring maunawaan ang kabuuang sistema, o minsan mas mahirap, dahil nakakalat na ang lohika sa mas
maraming file na may mas maraming di-direksiyon sa pagitan. Ipareha ang mga sukatan ng kasalimuotan sa kualitatibong
review kung talagang nilinaw ng paghihiwalay ang code, o inilipat lang ang kasalimuotan sa lugar na hindi na makikita
ng sukatan.

### Ihiwalay ang likas na kasalimuotan sa aksidental bago tumugon

Bago ituring na problemang aayusin ang mataas na marka, itanong kung talagang nangangailangan ng ganoong karaming
independiyenteng landas ang problema, lehitimong maraming sanga ang lohika ng pagkalkula ng buwis, halimbawa, o kung
galing sa maiiwasang dahilan ang kasalimuotan: malalim na nakalupot na kondisyon na maaaring patagin, dobleng lohika
na maaaring pagsamahin, o malabong hangganan ng responsibilidad na maaaring muling iguhit. Ang ikalawang kategorya
lang ang tunay na problema sa kalidad na dapat itulak ng sukatang ayusin.

### Subaybayan ang takbo at mga outlier, hindi lang average ng isang sandali

Bihirang maikikilos nang mag-isa ang bahagyang paggalaw ng average ng buong codebase; higit na kapaki-pakinabang na
senyales ang matinding pagtaas ng kasalimuotan ng tiyak na file sa ilang pagbabago, o kakaunting matinding outlier sa
codebase na maayos naman. Subaybayan kapwa ang takbo sa panahon at ang buntot ng outlier, at gamitin para magpasimula
ng tiyak at nakatutok na pagsisiyasat sa halip na malawak at walang-tutok na inisyatibang bawasan ang kasalimuotan.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Ganap na unibersal na hangganan | Simple, pare-pareho, madaling i-automate | Binabalewala ang lehitimong pagkakaiba ng domain; maaaring i-game sa paghihiwalay |
| Hangganang kaugnay ng codebase | Mas naka-calibrate sa aktuwal na konteksto | Kailangan ng higit na pag-setup at pana-panahong muling pag-calibrate |
| Kasalimuotan bilang awtomatikong gate sa build | Ipinatutupad ang pagkakapare-pareho nang walang gastos sa review ng tao | Maaaring harangin ang lehitimong masalimuot pero mahusay na code, o gantimpalaan ang pinalabong paghihiwalay |
| Kasalimuotan bilang senyales ng triage para sa review ng tao | Nahuhuli ang tunay na problemang hindi makikita ng paghihiwalay | Kailangan ng higit na oras ng review kaysa sa ganap na awtomatikong gate |

Ang pangunahing tensiyon ay **awtomasyon laban sa paghusga**. Mura at pare-pareho ang ganap na awtomatikong gate, pero
maaari nitong kapwa harangin ang lehitimong masalimuot at mahusay na code at gantimpalaan ang mababaw na
paghihiwalay na nagi-game ng marka nang walang tunay na pinasimple. Lutasin ito sa paggamit ng awtomatikong pagsusuri
para ilantad ang mga kandidato sa review, at pagreserba ng aktuwal na paghusga, likas ba o aksidental ang
kasalimuotang ito, talaga bang nilinaw o inilipat lang ng refactor, sa taong tagasuri sa halip na sa matigas na
awtomatikong gate lang.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Naka-calibrate ba sa aktuwal na distribusyon ng aming codebase ang mga hangganan, o hiniram nang walang pagsusuri
   sa generic na kumbensiyon?** Kunin ang tunay na distribusyon at tingnan kung may saysay ang kasalukuyang hangganan
   laban dito, sa halip na ipalagay na unibersal ang madalas banggiting numero.

2. **Nakakita na ba kami ng function na hinati sa ilang mas maliit nang hindi naging mas madaling maunawaan?** Ito ang
   pinakamalinaw na tanda ng padrong paggi-game sa paghihiwalay. Tingnan ang kamakailang refactor na pangunahing
   udyok ng marka at tapat na tasahin kung pinabuti ang tunay na pagkaunawa.

3. **Saan sa codebase likas sa problema ang kasalimuotan, at saan aksidental at maaaring ayusin?** Daanan ang
   pinakamatataas na outlier at hayag na pagpangkatin sa dalawang kategorya, dahil ang ikalawa lang ang tunay at
   maikikilos na problema.

4. **Ginagamit ba namin ang mga sukatan sa triage ng review, o bilang matigas na awtomatikong gate na walang paghusga
   ng tao?** Talakayin kung nag-iiwan ng puwang ang kasalukuyang pagpapatupad sa pagkakaibang likas-laban-aksidental,
   o pare-pareho ang turing sa bawat paglampas anuman ang konteksto.

5. **Ginamit na ba ang marka ng kasalimuotan, kahit impormal, para husgahan ang kalidad ng gawa ng isang inhinyero?**
   Nanganganib ito sa parehong patibong ng ebalwasyon sa indibidwal na babala ng paksa 3.4 sa aktibidad, inilapat sa
   code, at nag-aanyaya ng parehong tugon ng paggi-game.

6. **Ano ang hitsura ng takbo ng kasalimuotan sa nakaraang taon sa aming pinakakritikal at pinakamadalas baguhing
   file?** Ipagsama sa pagsusuri ng churn at hotspot ng paksa 4.3, dahil ang file na kapwa masalimuot at madalas
   baguhin ay karapat-dapat pansinin nang mas maaga kaysa sa masalimuot pero bihirang galawin.

## Pananaw ayon sa sektor

**Startup.** Karaniwang di-gaanong apurado ang mga sukatan sa lawak na ito; sapat na maliit ang codebase na madalas
pumapalit ang impormal na pamilyaridad sa pormal na pagsukat. Ang kaugaliang sulit tanggapin nang maaga ay ang
paminsan-minsang pagpapatakbo ng scan para mahuli ang tiyak na file na tahimik na nagiging di-mapamahalaan bago
lumaki ang team lampas sa impormal na pagpansin.

**Maliit na negosyo.** Iniuulat ng karamihan ng modernong static analysis tool ang mga sukatan bilang bahagi ng mas
malawak na libre o murang linting; gamitin ang output bilang pana-panahong senyales ng triage sa halip na mamuhunan sa
nakalaang tool. Ituon muna ang pansin sa mga pinakamadalas baguhing file.

**Malaking organisasyon.** Pinakamahalaga sa malaking lawak ang mga sukatan kapag ipinagsama sa datos ng churn (paksa
4.3) para unahin ang pamumuhunan sa refactoring sa codebase na masyadong malaki para manu-manong suriin ng sinuman.
I-calibrate ang hangganan bawat serbisyo o domain sa halip na iisang numero sa buong organisasyon, dahil malaki ang
pagkakaiba ng lehitimong kasalimuotan sa iba't ibang uri ng sistema.

**Pamahalaan.** Madalas unti-unting nag-iipon ng kasalimuotan ang matatagal na sistema ng pamahalaan sa mga taon o
dekada ng paunti-unting pagbabago ng kinakailangan, at maaaring mapanghikayat at kongkretong tool ang audit para
bigyang-katwiran ang modernisasyon o refactoring sa mga stakeholder na baka tingnan ang sistema na "gumagana" at kaya
hindi sulit pamumuhunan.

## Mga halimbawa

**Malaking organisasyon.** Nagpatakbo ang isang kompanya sa pagproseso ng bayad ng audit ng kasalimuotan sa buong
codebase sa unang pagkakataon at natagpuan ang iisang function ng pagpapatunay ng transaksiyon na may markang mahigit
sampung beses ng median. Natuklasan ng pagsisiyasat na halos ganap na aksidental ang kasalimuotan: naipon sa mga taon
ng paunti-unting idinagdag na paghawak ng espesyal na kaso para sa tiyak na tagapagbayad ang malalim na nakalupot na
kondisyon na maaaring ayusin sa mas malinis na strategy pattern na naghihiwalay ng lohika ng bawat tagapagbayad. Ang
refactor, na inuna dahil tinukoy ng audit na pinakamahalagang target sa codebase, ay nagbawas ng mahigit 80% sa marka
ng function at, mas mahalaga, masusukat na nagpababa ng antas ng depekto sa landas na iyon sa sumunod na dalawang
quarter.

**Pamahalaan.** Lubhang mataas ang marka ng ilang-dekadang engine ng pagkalkula ng benepisyo ng isang awtoridad sa
buwis sa halos bawat function, na nag-udyok ng unang palagay na kailangang isulat muli ang buong sistema. Natuklasan ng
mas malapit na pagsusuri bawat function, na naghihiwalay ng likas sa aksidental, na karamihan ng kasalimuotan ay
talagang sumasalamin sa pinagbabatayang legal na tuntunin, na talagang may ganoong karaming lehitimong sanga at
espesyal na kasong iniuutos ng batas, habang mas maliit na bahagi ang galing sa maiiwasang pagdodoble sa magkahawig
na landas ng pagkalkula. Tinarget lang ng team ang aksidental na bahagi, na naiwasan ang magastos at mapanganib na
ganap na muling pagsulat habang makabuluhang pinabuti ang talagang pinakaproblemang bahagi.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng mahusay na paggamit ng mga sukatan ng kasalimuotan ay nakatutok at mataas-ang-halagang pamumuhunan sa
refactoring: ipinakikita ng halimbawa ng kompanya sa bayad ang iisang mahusay na tinargetang ayos, na natukoy sa
pagsusuri, na masusukat na nagbawas ng depekto sa mismong pinakamapanganib na landas, sa bahagi lang ng gastos ng
malawak at walang-target na inisyatiba.

Mababa ang kabuuang gastos: awtomatikong kinakalkula ng karamihan ng modernong toolchain ang mga sukatan bilang bahagi
ng static analysis (paksa 4.4), at ang tunay na pamumuhunan ay ang oras ng paghusga ng tao para tamang mabigyang-kahulugan
ang resulta, paghiwalayin ang likas at aksidental, at hulihin ang paggi-game sa paghihiwalay, sa halip na malaking
bagong gastos sa tool.

## Mga anti-pattern at patibong

- **Pagturing sa marka ng kasalimuotan na direktang hatol sa kalidad:** iisang tiyak na katangian ang sinusukat, hindi
  kabuuang kalidad.
- **Paghati ng function para i-game ang marka nang walang tunay na pagpapasimple:** ang padrong paggi-game sa
  paghihiwalay na pinangalanan ng paksang ito.
- **Paglalapat ng unibersal na hangganan nang walang calibration sa sariling codebase:** lumilikha ng masyadong maluwag o
  mahigpit na pagpapatupad depende sa domain.
- **Paggamit ng mga sukatan para suriin ang indibidwal:** nag-aanyaya ng paggi-game at maling inilalapat ang sukatang
  para sa triage.
- **Pagturing sa lahat ng kasalimuotan na pare-parehong maaayos:** hindi depektong aalisin ang likas na kasalimuotan ng
  talagang mahirap na problema.
- **Pagbalewala sa takbo at outlier pabor sa patag na average:** nakaliligtaan ang pinakamaikikilos na senyales ng
  pamilyang ito.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Hindi sinusukat ang kasalimuotan, o sinusukat gamit ang di-nasuring generic na hangganan.
- **Antas 2, Pagpapaunlad:** Kinokolekta ang mga sukatan pero bihirang kilusan, at walang pagkakaiba sa likas at
  aksidental.
- **Antas 3, Pag-iistandardisa:** Naka-calibrate ang hangganan sa sariling distribusyon, at pare-parehong nagtutulak ng
  triage sa review at refactoring sa buong organisasyon.
- **Antas 4, Pamamahala:** Aktibong binabantayan ang takbo at outlier at ipinagsasama sa datos ng churn (paksa 4.3)
  para unahin ang pamumuhunan; binabantayan ang paggi-game sa paghihiwalay.
- **Antas 5, Pag-oorkestra:** Makapagtuturo ang organisasyon ng tiyak at masusukat na pagbuti sa antas ng depekto mula
  sa refactoring na pinabatiran ng kasalimuotan, at nakagawian at pinagkakatiwalaang input ito sa desisyon sa
  pamumuhunan.

## Mga ideyang pag-uusapan

1. Ano ang pinakamasalimuot naming function o file, at likas ba o aksidental ang kasalimuotan?
2. Na-game ba namin ang marka sa paghihiwalay nang walang tunay na pagpapasimple?
3. Naka-calibrate ba sa sariling codebase ang aming hangganan, o hiniram nang walang pagsusuri?
4. Saan nagpapatong ang mataas na kasalimuotan at mataas na churn sa aming codebase ngayon?
5. Napabatiran na ba ng datos ng kasalimuotan ang desisyon sa refactoring, o nakatengga lang?

## Mahahalagang punto

- Hinuhulaan ng mga sukatan gaya ng **cyclomatic complexity** ang hirap ng pagsubok at depekto; hindi direktang
  sinusukat ang kabuuang kalidad.
- Ihiwalay ang **likas na kasalimuotan** (mula sa mahirap na problema) sa **aksidental** (maiiwasan sa mas mahusay na
  disenyo) bago tumugon sa mataas na marka.
- Bantayan ang **paggi-game sa paghihiwalay**: paghati ng code para pababain ang marka nang walang tunay na pinasimple.
- Gamitin ang mga sukatan sa **triage**, para ituon ang review at refactoring, hindi bilang scorecard ng indibidwal o
  matigas na awtomatikong gate.
- I-calibrate ang hangganan sa **distribusyon ng sariling codebase**, at subaybayan ang **takbo at outlier**, hindi
  lang patag na average.

## Mga sanggunian at karagdagang babasahin

- McCabe, Thomas J., "A Complexity Measure," *IEEE Transactions on Software
  Engineering* (1976): ang orihinal na papel sa cyclomatic complexity.
- *Code Complete*, by Steve McConnell (praktikal na gabay sa pamamahala ng kasalimuotan sa pagbuo ng software).
- *Working Effectively with Legacy Code*, by Michael Feathers (mga teknik sa ligtas na pagbawas ng kasalimuotan sa
  umiiral at mahirap baguhing code).
- Campbell, G. Ann, "Cognitive Complexity: A New Way of Measuring
  Understandability" (SonarSource, 2018): ang sukatan ng cognitive complexity at pagkakaiba nito sa cyclomatic
  complexity.
