# 4.0 Panimula sa Bahagi 4: Mga sukatan ng code at kalidad

Sinukat ng Bahagi 2 at 3 kung paano gumagalaw ang gawa at kumusta ang mga taong gumagawa nito. Bumabaling ang
bahaging ito sa mismong artepakto: ang code, at kung ano ang masasabi at hindi masasabi ng sukatan tungkol sa
kalidad nito. Pinakamahaba sa aklat ang kasaysayan ng mga sukatan ng kalidad ng code, 1976 pa ang cyclomatic
complexity, at kasinghaba ang kasaysayan ng maling gamit. Sineseryoso ng bahaging ito ang kasaysayang iyon: bawat
paksa ay nagpapangalan ng tunay na kapaki-pakinabang na senyales kasabay ng tiyak at mahusay na nakadokumentong
paraan kung paano ito ni-game kapag naging target.

Ang nag-uugnay sa anim na paksang ito ay walang iisang sukatan ng code na nakakukuha ng kalidad nang mag-isa, at
aktibong nanlilinlang ang ilan sa pinakasikat kapag hinabol nang hiwalay. Ang mataas na porsiyento ng test coverage
ay maaaring sumabay sa mga pagsubok na walang pinatutunayang makabuluhan. Ang mababang marka ng kasalimuotan ay
maaaring sumabay sa code na teknikal na simple pero magulo ang konsepto. Ipinapareha ng bawat paksa ang pangunahin
nitong sukatan sa kumplementaryong pagsusuri na humuhuli sa tiyak nitong bulag na bahagi: kasalimuotan sa konteksto
ng kakayahang mapanatili, coverage sa mutation testing, churn sa pagsusuri ng hotspot, static analysis sa paghusga ng
tao, at teknikal na utang sa may-priyoridad na pag-aayos sa halip na patuloy na lumalaki at napababayaang backlog.

Sa malalaking team, ang mga sukatan ng code at kalidad ang nagpapaposible na pamahalaan ang codebase na masyadong
malaki para hawakan ng iisang tao sa isip. Makaaasa ang team na lima sa pinagsasaluhang tahimik na kaalaman kung
aling bahagi ng sistema ang marupok; ang organisasyong may limang daang inhinyero at dose-dosenang serbisyo ay
nangangailangan ng instrumentadong senyales para sistematikong matagpuan ang karupukang iyon. Ang malalaking
organisasyon at pamahalaan, na madalas may codebase na sinusukat sa dekada at hindi taon, ay umaasa sa mga sukatan ng
bahaging ito para unahin kung saan pinakamabuti ang magagawa ng limitadong pamumuhunan sa pagpapanatili.

## Mga paksa sa bahaging ito

- **4.1 Mga sukatan ng kasalimuotan ng code:** Cyclomatic complexity at mga kamag-anak nito, kung ano talaga ang
  hinuhulaan nila, at ang mahusay na nakadokumentong panganib ng paggi-game.
- **4.2 Test coverage at bisa ng pagsubok:** Kung bakit mas kaunti ang sinasabi ng porsiyento ng coverage kaysa sa
  inaakala, at kung paano isinasara ng mutation testing ang puwang.
- **4.3 Code churn at pagsusuri ng hotspot:** Paghanap sa tiyak at maliit na bahagi ng codebase na may
  di-proporsiyonal na bahagi ng depekto at gastos sa pagpapanatili.
- **4.4 Static analysis at mga sukatan ng code smell:** Awtomatikong senyales ng kalidad ng code, ang tunay nilang
  halaga, at ang hangganan nila laban sa paghusga ng tao.
- **4.5 Pagsukat ng teknikal na utang:** Paggawa sa di-nakikita at impormal na pinag-uusapang pananagutan na nakikita,
  may-priyoridad, at napapamahalaang portfolio.
- **4.6 Mga sukatan ng dokumentasyon at kaalaman:** Pagsukat kung talagang nakatutulong ang dokumentasyon, hindi lang
  kung umiiral ito.

## Paano nagkakaugnay ang mga paksang ito

Bumubuo ang anim na paksang ito mula sa pinakamaliit na yunit ng code palabas. Nagsisimula ang paksa 4.1 sa antas ng
iisang function o method; itinatanong ng paksa 4.2 kung talagang pinatutunayan ng mga pagsubok ang asal ng yunit na
iyon; lumalayo ang paksa 4.3 para mahanap kung aling file at module sa buong codebase ang unang dapat pagtuunan;
idinaragdag ng paksa 4.4 ang patong ng awtomatikong tool na tuluy-tuloy na sumusuri sa lahat ng ito; ginagawa ng
paksa 4.5 na pinamamahalaan at may-priyoridad na backlog ang naipong natuklasan ng apat sa halip na kalat at
di-natutugunang pag-aalala; at isinasara ng paksa 4.6 ang bahagi sa pagsukat kung talagang nakadokumento at
matatagpuan ang kaalamang kailangan para ligtas na mapanatili ang lahat ng ito.

Direktang kumokonekta ang bahaging ito pabalik sa mga sukatan ng katatagan ng Bahagi 2: ang change failure rate
(paksa 2.10) ay sa malaking bahagi bunga sa ibaba ng agos ng kalidad ng code na sinusukat ng bahaging ito sa itaas ng
agos. Kumokonekta rin ito pasulong sa mga sukatan ng produkto ng Bahagi 5, dahil madalas natutunton ang nakalulusot
na depekto (paksa 5.1) sa mismong mga hotspot ng kasalimuotan at puwang sa coverage na idinisenyong ilantad ng
bahaging ito bago pa umabot sa production.
