# 5.4 Gastos at unit economics ng engineering

## Pangkalahatang-ideya at motibasyon

Hayag na ginagawang pinansiyal ng paksang ito ang Bahagi 5: paano ipahayag ang gastos sa engineering sa mga terminong
direktang magagamit ng stakeholder sa pananalapi, at paano bumuo ng **unit economics**, gastos na ipinahahayag bawat
makabuluhang yunit ng output o paggamit, sa halip na malabo at pinagsamang linya ng badyet ng departamento. Karaniwang
pinakamalaking nakokontrol na linya ng gastos ang engineering sa organisasyong pinatatakbo ng software, at madalas
gayunman pinakakaunti ang nauunawaan ng finance, iniuulat bilang iisang malaking numero na kaunti ang pagkakita sa kung
ano ang nagtutulak nito o kung paano lumalaki kasabay ng paglago. Umiiral ang paksang ito para isara ang puwang na iyon,
dahil ang pinuno ng engineering na hindi makasagot ng "magkano ang pagpapatakbo ng sistemang ito" o "paano lumalaki ang
gastos habang lumalago tayo" sa kongkretong terminong pinansiyal ay talagang dehado sa bawat usapan sa badyet.

Ang tiyak na disiplinang inirerekomenda ng paksang ito, ang unit economics, ay nangangahulugang ipahayag ang gastos bawat
deployment, bawat customer na pinagsilbihan, bawat transaksiyong naproseso, o ibang yunit na talagang mahalaga sa negosyo,
sa halip na kabuuang gastos sa tauhan o kabuuang gastos sa cloud lang. Direktang ikinakabit ng muling pagbabalangkas na
ito ang prinsipyong kinalabasan kaysa output ng paksa 1.3: hindi awtomatikong mabuti ang bumababang kabuuang gastos kung
galing sa mas kaunting customer na pinagsilbihan, at hindi awtomatikong masama ang tumataas kung galing sa
proporsiyonal na mas marami. Ang unit economics ang nagpapagawa sa takbo ng gastos na mabigyang-kahulugan, hindi lang
makita.

Sa malalaking team, ang disiplina ng paksang ito ang nagpapagawa sa pananalapi ng engineering mula itim na kahon tungo sa
nababasa at napapamahalaang sistema. Ginagamit ng malalaking organisasyon ang unit economics para patas na paghambingin
ang pagiging matipid ng magkakaibang produkto, platform, o team; ginagamit ng mga pamahalaan ang parehong disiplina para
ipakita ang pananagutang pananalapi at bumuo ng kasong batay sa ebidensiya para sa pamumuhunan sa imprastrukturang
magpapababa ng gastos bawat mamamayang pinagsisilbihan sa paglipas ng panahon.

## Mga pangunahing prinsipyo

- **Hindi mabibigyang-kahulugan ang kabuuang gastos lang nang walang denominador.** Ginagawa ng unit economics, gastos
  bawat makabuluhang yunit, na maikikilos na takbo ang malabong numero.
- **Pumili ng yunit na sumasalamin sa tunay na halaga sa negosyo o misyon**, hindi arbitraryo o madaling i-game na
  denominador.
- **May maraming sangkap ang gastos: tao, imprastruktura, at tool.** Subaybayan nang hiwalay, dahil magkaiba ang
  nagtutulak at panghawak sa bawat isa.
- **Dinadala ng mga gawi ng FinOps sa gastos sa cloud ang parehong higpit na dinadala ng aklat na ito sa sukatan ng
  paghahatid at kalidad.** Ituring ang gastos na masusukat at mapamamahalaan, hindi di-maiiwasan at malabong bagay.
- **Hindi awtomatikong mabuti ang bumababang kabuuang gastos, at hindi awtomatikong masama ang tumataas**, nang hindi
  tinitingnan ang nangyari sa sukat bawat yunit sa parehong panahon.

## Mga rekomendasyon

### Pumili ng yunit na sumasalamin sa tunay na halagang naihatid, hindi arbitraryong denominador

Pumili ng yunit para sa unit economics na talagang sumusubaybay sa halaga sa negosyo o misyon: gastos bawat customer,
bawat transaksiyon, bawat deployment, o bawat pakikipag-ugnayan ng mamamayan para sa serbisyong pampubliko. Iwasan ang
denominador na masyadong madaling palobohin para gumanda ang ratio, gaya ng panloob at karamihan ay nasa pagpapasyang
bilang na hindi tumutugma sa anumang tunay na panlabas na yunit ng halaga.

### Paghiwalayin ang gastos sa tao, imprastruktura, at tool

May kahit tatlong magkakaibang sangkap ang gastos sa engineering na magkaiba ang nagtutulak at panghawak: tao (sahod,
benepisyo, halos nakapirmi sa maikling panahon), imprastruktura (gastos sa cloud, halos pabagu-bago kasabay ng paggamit at
direktang ma-o-optimize sa gawi sa engineering), at tool at lisensiya (madalas nakapirmi bawat upuan o antas ng
paggamit). Subaybayan nang hiwalay sa halip na iisang pinaghalong kabuuan, dahil ang tumataas na kabuuan dahil sa
imprastrukturang lumalaki kasabay ng tunay na paglago ay nangangailangan ng lubhang ibang tugon kaysa sa parehong pagtaas
dahil sa di-pinamahalaang pagdami ng tool.

### Ilapat ang disiplina ng FinOps partikular sa gastos sa imprastrukturang cloud

Ang **[FinOps](https://en.wikipedia.org/wiki/FinOps)** ay ang disiplina ng pagdadala ng pananagutang pananalapi sa
pabagu-bagong gastos sa cloud sa pakikipagtulungan ng engineering, finance, at negosyo. Direktang ilapat ang ubod na
gawi: i-tag ang resources ayon sa team at serbisyo para maiugnay ang gastos, regular na suriin ang gastos laban sa badyet,
at ituring ang pagiging matipid ng imprastruktura (gastos bawat yunit ng aktuwal na paggamit) na sukatan sa engineering na
sulit sadyang i-optimize, hindi di-maiiwasan at nakapirming gastos na tatanggapin na lang.

### Subaybayan ang takbo ng gastos bawat yunit, at hayag na siyasatin ang galaw

Di-gaanong kapaki-pakinabang ang iisang sandali ng gastos bawat yunit kaysa sa takbo: bumababa ba ang gastos bawat
customer habang humihinog at lumalaki ang platform (tanda ng tunay na pagtitipid), o tumataas (tanda ng naiipong
kawalang-kahusayan, teknikal na utang na nagpapataas ng gastos sa pagpapanatili, o paglipat ng halo ng customer tungo sa
mas mabigat sa resources). Hayag na siyasatin ang malaking pagbabago sa takbo sa halip na iulat ang numero nang walang
paliwanag.

### Ikabit ang datos ng gastos sa teknikal na utang at sukatan ng kalidad sa iba pang bahagi ng aklat

Ang tumataas na gastos sa imprastruktura o pagpapanatili bawat yunit ay minsan direkta at masusukat na bunga ng naipong
teknikal na utang (paksa 4.5) o pagdami ng hotspot ng kasalimuotan (paksa 4.1, paksa 4.3): ang di-mahusay na landas ng
code, paulit-ulit na imprastruktura, at mahinang na-optimize na query ay lumilitaw kalaunan bilang mataas na gastos bawat
yunit. Gamitin ang tumataas na gastos bilang isang input, kasabay ng senyales ng churn at kasalimuotan sa Bahagi 4, sa
usapan sa pag-uuna ng utang, dahil mas matibay na kaso sa pamumuhunan sa pag-aayos ang utang na may naipakita at
masusukat na epekto sa gastos kaysa di-nasukat na reklamo sa kalidad lang.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Pag-uulat ng kabuuang gastos lang | Simple, tugma sa karaniwang paglalaan ng badyet | Hindi mabibigyang-kahulugan nang walang denominador; itinatago ang takbo ng kahusayan |
| Unit economics na may mahusay na piniling denominador | Mabibigyang-kahulugan, maikikilos, maihahambing sa panahon at team | Kailangan ng ingat sa pagpili ng tunay na makabuluhan at mahirap i-game na yunit |
| Pinaghalong pag-uulat ng gastos (tao, imprastruktura, tool) | Simpleng iisang numero | Itinatago kung aling tiyak na nagtutulak ang talagang nagbabago at bakit |
| Hiwalay na mga sangkap ng gastos | Inilalantad ang tamang panghawak sa takbo ng gastos | Kailangan ng mas detalyadong pag-uugnay at imprastruktura sa pagsubaybay |

Ang pangunahing tensiyon ay **kasimplehan laban sa pagiging maikikilos**. Madaling iulat at tugma sa paglalaan ng badyet ng
maraming organisasyon ang iisang kabuuang numero, pero itinatago kapwa kung ano ang nagtutulak ng pagbabago at kung
tunay na kahusayan o tunay na paglago ang sinasalamin. Lutasin ito sa pamumuhunan sa bahagyang mas masalimuot na
unit economics at hiwalay na pag-uulat na inirerekomenda ng paksa, dahil sulit ang katamtamang dagdag na pagsubaybay sa
pagiging maikikilos, alam nang eksakto kung anong panghawak ang hihilahin kapag gumalaw ang gastos, para sa anumang
organisasyong lampas sa pinakamaliit na lawak.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Sinusubaybayan ba namin ang gastos sa engineering bawat makabuluhang yunit (customer, transaksiyon, deployment), o
   bilang malabong kabuuan lang?** Kung kabuuan lang, tukuyin kung anong yunit ang magpapagawa sa takbo na tunay na
   mabibigyang-kahulugan at talakayin ang kakailanganin para masimulan.

2. **Mahihiwalay ba namin ang kasalukuyang gastos sa tao, imprastruktura, at tool, at alam ba kung alin ang nagtutulak
   ng kamakailang pagbabago?** Kunin ang aktuwal na paghimay kung mayroon at tingnan kung sapat ang detalye para
   may-kumpiyansang masagot.

3. **Nailapat ba namin ang pag-tag at pag-uugnay ng FinOps sa gastos sa cloud, o iisang di-nakaugnay na linya?** Kung
   hindi maiuugnay ang gastos sa tiyak na team o serbisyo, talakayin ang unang hakbang tungo sa tunay na pag-uugnay.

4. **Lubhang gumalaw ba kamakailan ang takbo ng gastos bawat yunit sa alinmang direksiyon, at alam ba namin kung bakit?**
   Siyasatin ang tunay at kamakailang galaw, kung mayroon, at tingnan kung maipaliliwanag nang may kumpiyansa o hiwaga pa.

5. **Kaugnay ba ng takbo ng gastos sa imprastruktura ang alinman sa senyales ng teknikal na utang o hotspot ng
   kasalimuotan sa Bahagi 4?** Hayag na pag-ugnayin ang mga pinagmulang ito at tingnan kung may lilitaw na koneksiyong
   magpapatibay sa kaso sa pag-aayos ng utang.

6. **Kung itanong bukas ng stakeholder sa pananalapi "magkano ang magsilbi sa isa pang customer", masasagot ba namin nang
   may kumpiyansa?** Sinusubok ng kongkreto at praktikal na tanong na ito kung talagang nabuo at handa ang unit economics,
   o teoretikal na hangarin lang.

## Pananaw ayon sa sektor

**Startup.** Napakahalaga nang maaga ng unit economics, dahil kailangang malaman ng mga mamumuhunan at tagapagtatag kung
tumutungo sa pagpapanatili o sa modelo ng negosyong hindi makalalaki ang gastos ng pagsisilbi sa bawat dagdag na
customer. Subaybayan mula sa napakaaga, kahit magaspang na tantiya, sa halip na hintaying lumaki ang kompanya para
bigyang-katwiran ang pormal na tool sa FinOps.

**Maliit na negosyo.** Karaniwang nagbibigay ng sapat na batayang pagkakita sa gastos ang dashboard ng billing ng cloud
provider nang walang nakalaang tool; ang pangunahing disiplina ay pagpili ng makatwirang yunit (gastos bawat customer o
transaksiyon) at pana-panahong pagtingin sa takbo, sa halip na sa kabuuang bill lang.

**Malaking organisasyon.** Mahalaga sa lawak na ito ang gawi ng FinOps at hiwalay na pagsubaybay ng sangkap, kung saan
maaaring napakalaki at madalas kulang sa pagsisiyasat ang linya ng cloud na nakakalat sa maraming team. Mamuhunan sa
tamang tag sa pag-uugnay at nakalaang ritmo ng pagsusuri ng gastos, at gamitin ang unit economics para patas na
paghambingin ang kahusayan sa gastos ng magkakaibang linya ng produkto o platform.

**Pamahalaan.** Direktang kaugnay sa pagbibigay-katwiran sa badyet at pananagutan sa publiko ang pananagutang pananalapi at
naipakikitang kahusayan sa gastos. Madalas higit na mapanghikayat at mabibigyang-kahulugan sa komite sa badyet ang unit
economics bilang gastos bawat mamamayang pinagsilbihan o transaksiyong naproseso kaysa payak na kabuuang gastos, at
direktang sinusuportahan ang kaso sa pamumuhunan sa imprastrukturang nagpapababa ng gastos bawat yunit sa paglipas ng
panahon.

## Mga halimbawa

**Malaking organisasyon.** Naalarma ang finance team ng isang software-as-a-service na kompanya sa tumataas na kabuuang
gastos sa cloud nang ilang magkakasunod na quarter, na unang ipinalagay na kawalang-kahusayan o pag-aaksaya. Ipinakita ng
pagsusuri ng unit economics, gastos bawat aktibong customer, na patuloy palang bumababa ang gastos bawat yunit kahit
tumataas ang kabuuan, dahil mas mabilis lumaki ang bilang ng customer kaysa gastos sa imprastruktura, tunay na pagbuti sa
kahusayan na natakpan ng pagtingin sa kabuuan lang. Inilipat ng muling pagbabalangkas na ito ang usapan sa finance mula sa
"bakit mas gumagastos ang engineering" tungo sa "paano mapananatili ang mahusay na paglaking ito", higit na mas
produktibong talakayan na nakaiwas sa di-kailangan at posibleng mapinsalang utos ng pagtitipid na tatarget sana sa
malusog na gastos na udyok ng paglago.

**Pamahalaan.** Hiniling sa ahensiya ng digital na serbisyo ng isang pamahalaang estado na bigyang-katwiran ang tuloy na
pamumuhunan sa cloud sa komite sa badyet na naghahambing ng gastos sa pinapalitang lumang on-premises na sistema.
Ipinakita ng pagsusuri ng unit economics, gastos bawat transaksiyon ng mamamayan, na lubhang mas mababa ang gastos bawat
yunit ng bagong sistemang cloud kaysa sa luma, kahit mas mataas ang nominal na kabuuan, dahil humahawak ang bagong sistema
ng higit na mas maraming transaksiyon sa parehas o mas mababang kabuuang badyet sa imprastruktura. Ang paghahambing na ito
ng gastos bawat yunit, sa halip na mas mahirap bigyang-kahulugang paghahambing ng kabuuan, ang naging sentrong ebidensiya
sa matagumpay na kaso para sa tuloy at pinalawak na pamumuhunan sa cloud.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng mahigpit na unit economics ay naipagtatanggol at mabibigyang-kahulugang sagot sa tanong na kalaunan ay
itinatanong ng bawat stakeholder sa pananalapi: mahusay ba ang paggastos na ito, at napananatili ba ang paglaki.
Ipinakikita ng halimbawa sa malaking organisasyon ang panganib ng pagkakamali: halos nagpasimula ang tanaw na kabuuan lang
ng di-kailangan at kontraproduktibong utos ng pagtitipid laban sa gastos na, bawat yunit, humuhusay pala at hindi
lumalala.

Kasama sa kabuuang gastos ang tool sa pag-uugnay ng gastos (pag-tag ng FinOps) at disiplina sa pagsusuri para paghiwalayin
ang sangkap at subaybayan ang takbo bawat yunit. Katamtaman ang pamumuhunang iyon kumpara sa panganib ng malaking desisyon
sa badyet, pagbawas ng gastos na mahusay naman, o pagkabigong mahuli ang gastos na talagang nagiging di-mahusay, batay lang
sa kulang sa impormasyong tanaw ng kabuuang gastos.

## Mga anti-pattern at patibong

- **Pag-uulat ng kabuuang gastos na walang denominador:** hindi mabibigyang-kahulugan at itinatago kung mahusay o di-mahusay
  ang paglaki.
- **Pagpili ng madaling i-game o arbitraryong yunit:** lumilikha ng ratio na nambobola sa halip na nagpapabatid.
- **Paghahalo ng gastos sa tao, imprastruktura, at tool sa iisang numero:** itinatago kung aling nagtutulak ang talagang
  nagbabago at anong panghawak ang tutugon.
- **Walang pag-uugnay ng gastos sa cloud (pag-tag ng FinOps):** naiiwang epektibong di-pinamamahalaan at walang pananagutan
  sa antas ng team o serbisyo ang gastos.
- **Pagtugon sa pagbabago ng kabuuan nang hindi tinitingnan ang takbo bawat yunit:** maaaring magpasimula ng di-kailangang
  utos ng pagtitipid laban sa mahusay at udyok-ng-paglagong gastos.
- **Hindi kailanman pagkabit ng takbo ng gastos sa datos ng teknikal na utang o kasalimuotan:** nakaliligtaan ang sinusukat
  at pinatibay na kaso sa pamumuhunan sa pag-aayos ng utang.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Malabong kabuuan lang ang iniuulat na gastos, walang unit economics o paghihiwalay ng sangkap.
- **Antas 2, Pagpapaunlad:** May kaunting paghimay, pero di-pare-pareho ang unit economics at halos walang pag-uugnay ng
  gastos sa cloud.
- **Antas 3, Pag-iistandardisa:** Pare-parehong sinusubaybayan ang unit economics na may mahusay na denominador, na
  hiwalay ang tao, imprastruktura, at tool sa buong organisasyon.
- **Antas 4, Pamamahala:** May gawi ng pag-uugnay at pagsusuri ng FinOps, at aktibong sinisiyasat at ikinakabit sa teknikal
  na utang at kalidad ang takbo bawat yunit.
- **Antas 5, Pag-oorkestra:** May-kumpiyansang nasasagot ng organisasyon ang detalyadong tanong sa gastos bawat yunit mula
  sa finance, at direktang nagpapabatid ang datos kapwa sa pamumuhunan sa engineering at pagbibigay-katwiran sa badyet sa
  pinakamataas na antas.

## Mga ideyang pag-uusapan

1. Anong yunit ang magpapagawa sa takbo ng gastos na mabibigyang-kahulugan, at sinusubaybayan ba namin?
2. Mahihiwalay ba ang kamakailang pagbabago sa gastos sa sangkap na tao, imprastruktura, at tool?
3. May bahagi ba ng gastos sa imprastruktura na hindi nakaugnay sa tiyak na team o serbisyo?
4. Gumalaw ba kamakailan ang takbo ng gastos bawat yunit, at alam ba namin kung bakit?
5. Saan maaaring sintomas ng di-natugunang teknikal na utang ang tumataas na gastos bawat yunit?

## Mahahalagang punto

- Ginagawa ng **unit economics**, gastos bawat makabuluhang yunit ng halaga, na mabibigyang-kahulugan at maikikilos na
  takbo ang malabong kabuuang gastos.
- Pumili ng yunit na sumasalamin sa **tunay na halaga sa negosyo o misyon**, at iwasan ang madaling i-game o arbitraryo.
- Paghiwalayin ang gastos sa **tao, imprastruktura, at tool**, dahil magkaiba ang nagtutulak at panghawak sa bawat isa.
- Ilapat ang **disiplina ng FinOps** partikular sa gastos sa cloud, pati pag-tag sa pag-uugnay at regular na pagsusuri.
- **Hindi awtomatikong mabuti** ang bumababang kabuuang gastos, at **hindi awtomatikong masama** ang tumataas, nang hindi
  tinitingnan ang takbo bawat yunit.

## Mga sanggunian at karagdagang babasahin

- *Cloud FinOps*, by J.R. Storment and Mike Fuller (ang pangunahing teksto sa mga gawi ng FinOps sa pamamahala ng gastos sa
  cloud).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (ugnayan ng kahusayan sa paghahatid at gastos).
- *Site Reliability Engineering*, by Betsy Beyer, Chris Jones, Jennifer
  Petoff, and Niall Richard Murphy, eds. (gastos bilang hayag na kapalit sa reliability engineering).
- Ang FinOps Framework ng FinOps Foundation, [finops.org](https://www.finops.org/) (gabay ng mga praktisyuner at modelo ng
  pagkahinog sa pamamahalang pinansiyal ng cloud).
