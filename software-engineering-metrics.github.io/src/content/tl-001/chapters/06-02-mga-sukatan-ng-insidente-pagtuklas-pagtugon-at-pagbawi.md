# 6.2 Mga sukatan ng insidente: pagtuklas, pagtugon, at pagbawi

## Pangkalahatang-ideya at motibasyon

Sinusukat ng paksang ito ang nangyayari kapag nagastos ang error budget ng paksa 6.1 sa aktuwal na pagpalya: **insidente**,
di-planadong pangyayaring nagpapahina o nagpuputol ng serbisyo. Apat na sukatan ang bumubuo sa karaniwang bokabularyo sa
pagsukat kung gaano kahusay itong hinahawakan ng organisasyon: **mean time to detect (MTTD)**, gaano katagal bago mapansin
ng organisasyon na may mali; **mean time to acknowledge (MTTA)**, gaano katagal bago may umako sa pagtugon; **mean time to
resolve** o **recover (MTTR)**, gaano katagal bago maibalik ang serbisyo, ang parehong konseptong sinaklaw ng paksa 2.10
partikular sa pagpalyang dulot ng deployment, ngayon ay pinalawak sa anumang insidente anuman ang sanhi; at **dalas ng
insidente**, simpleng gaano kadalas nangyayari ang mga insidente.

Ang pangunahing usapin ng paksa, na umaalingawngaw sa pagtrato ng paksa 2.10 sa change failure rate, ay kasing
mapagkakatiwalaan lang ang mga numerong ito ng kultura ng organisasyon sa tapat na pag-uulat at pag-uuri ng insidente. May
lahat ng insentibo ang team na takot sisihin sa insidente na magkulang sa pag-uulat, ipagpaliban ang pag-ako para hindi
"nakaorasan", o uriin ang seryosong pangyayari bilang maliit para protektahan ang sariling sukatan. Umiiral ang gawi ng
**[walang-paninising](https://en.wikipedia.org/wiki/Just_culture) postmortem**, pinangunahan sa mga organisasyong gaya ng
Etsy at pinormalisa sa panitikan ng SRE ng Google, mismo para alisin ang insentibong iyon, at itinuturing ito ng paksang
kinakailangan para sa mapagkakatiwalaang datos ng insidente, hindi opsiyonal na magandang kultura na nakapatong sa sukatan.

Sa malalaking team, inilalantad ng mga sukatan ng insidente kung ang kakayahan ng organisasyon sa pagtuklas at pagtugon, ang
tool sa rollback ng paksa 2.10 bukod sa iba pang pamumuhunan, ay talagang gumagana sa tunay at iba-ibang kalagayan, hindi lang
sa tiyak na senaryo ng pagpalyang dulot ng deployment na sinaklaw ng paksang iyon. Umaasa sa mga sukatang ito ang malalaking
organisasyon at pamahalaang nagpapatakbo ng kritikal na imprastruktura, sa loob, para itulak ang tunay na pagbuti sa
operasyon, at sa labas, para ipakita sa customer, tagapagregula, o publiko na mahusay na hinahawakan at bumubuti ang
pagtugon sa insidente.

## Mga pangunahing prinsipyo

- **Kinakailangan ang kulturang walang paninisi para sa mapagkakatiwalaang datos ng insidente**, hindi opsiyonal na dagdag;
  sinisira ng takot sa sisi ang pag-uulat, bilis ng pag-ako, at pag-uuri ng kalubhaan.
- **Magkakahiwalay na yugto na magkaiba ang lunas ang pagtuklas, pag-ako, at paglutas.** Maaaring itago ng mabagal na
  kabuuang pagbawi ang lubhang magkaibang problema depende sa aling yugto ang talagang mabagal.
- **Magkaparehang senyales ang dalas ng insidente at MTTR**, gaya ng change failure rate at oras ng pagbawi ng DORA (paksa
  2.10): walang nagsasabi ng buong kuwento nang mag-isa.
- **Kailangan ng pag-uuri ng kalubhaan ang parehong higpit ng pag-uuri ng nakalulusot na depekto** (paksa 5.1): pare-pareho at
  nakadokumentong pamantayan, hindi biglaang paghusga.
- **Nasa sistemikong pagkatuto, hindi sa paglikha ng numero, ang halaga ng postmortem.** Bunga ng mabuting gawi ang sukatan,
  hindi ang layunin nito.

## Mga rekomendasyon

### Himayin ang oras ng pagtugon sa insidente sa magkakahiwalay na yugto

Sukatin at iulat nang hiwalay ang oras ng pagtuklas (mula sa aktuwal na simula ng pagpalya hanggang may makapansin), oras ng
pag-ako (mula abiso hanggang may umako), at oras ng paglutas (mula pag-ako hanggang tunay na pagbawi), sa halip na iisang
pinaghalong kabuuan. Itinuturo ng bawat yugto ang magkaibang lunas: itinuturo ng mabagal na pagtuklas ang puwang sa
monitoring at alerto, ng mabagal na pag-ako ang problema sa proseso ng on-call o pag-escalate, at ng mabagal na paglutas ang
puwang sa tool, runbook, o kakayahan sa diagnosis (partikular itong sinaklaw ng paksa 2.10 para sa pagpalyang dulot ng
deployment).

### Bumuo at protektahan ang tunay na walang-paninising proseso ng postmortem

Sinisiyasat ng **walang-paninising postmortem** kung ano ang nangyari at bakit pinahintulutan ng sistema, na hayag na
iniiwasang iugnay ang kasalanan sa indibidwal para sa pagkakamaling maaaring kapani-paniwalang magawa ng sinumang
makatwirang tao sa parehong kalagayan na may parehong impormasyon. Aktibong protektahan ang disiplinang ito: pagpapakita ng
pamunuan ng di-mapaparusang tugon sa insidente, hayag na nakasulat na patakaran, at kaugaliang itanong na "ano sa sistema
natin ang nagpahintulot nito" sa halip na "sino ang may gawa" ay pawang kailangan at tuluy-tuloy na pamumuhunan, hindi
minsanang pahayag ng patakaran.

### Uriin ang kalubhaan gamit ang pare-pareho, nakadokumento, at na-audit na pamantayan

Ilapat sa pag-uuri ng kalubhaan ng insidente ang parehong disiplinang inirerekomenda ng paksa 5.1 sa nakalulusot na depekto:
nakapirmi at nakadokumentong iskala batay sa aktuwal na epekto sa customer o negosyo, pare-parehong inilalapat sa mga team,
pana-panahong ina-audit sa pag-anod. Ang di-pare-parehong pag-uuri, may team na mapagbigay at may mahigpit, ay ginagawang
kasing di-maaasahan sa paghahambing ang datos ng insidente sa buong organisasyon gaya ng di-pare-parehong inuring datos ng
depekto.

### Subaybayan nang magkasama ang dalas ng insidente at MTTR, hindi kailanman hiwalay

Ang bumubuting MTTR kasabay ng tumataas na dalas ay maaaring magpahiwatig ng team na gumagaling sa pag-apula ng sunog
habang humihina ang pinagbabatayang pagiging maaasahan; ang bumababang dalas kasabay ng lumalalang MTTR ay maaaring
magpahiwatig ng mas bihira pero mas malubha at mas mahirap i-diagnose na pagpalyang pumapalit sa madalas na maliit. Suriin
nang magkasama ang dalawa, eksaktong sinasalamin ang disiplina ng pagpareha ng bilis at katatagan ng mga sukatan ng DORA sa
Bahagi 2, para makuha ang tapat at pinagsamang larawan.

### Kunin at subaybayan ang sistemikong gawain mula sa postmortem, hindi lang sukatan

Ang tunay na halaga ng proseso ng postmortem ay ang tiyak at sistemikong gawaing nililikha nito: nawawalang alertong
idinagdag, pinabuting runbook, inalis na iisang punto ng pagkabigo. Subaybayan ang mga ito hanggang matapos nang may parehong
disiplina ng backlog ng teknikal na utang ng paksa 4.5, dahil sinasayang ng postmortem na lumilikha ng kaalaman pero walang
kasunod ang pagkatuto ng organisasyong dapat nitong makuha.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Pinaghalong iisang sukatan ng oras ng pagtugon | Simpleng iulat | Itinatago kung aling yugto, pagtuklas, pag-ako, paglutas, ang tunay na problema |
| Mga sukatan ng insidente na hinimay ayon sa yugto | Pang-diagnose, direktang itinuturo ang tamang lunas | Kailangan ng mas maingat na instrumentasyon sa bawat paglipat ng yugto |
| Pagsusuri ng insidente na nakatuon sa paninisi | Parang may pananagutan, tumutugon sa gustong magtalaga ng responsibilidad | Sumisira sa katapatan ng pag-uulat sa hinaharap at bihirang ayusin ang aktuwal na sistemikong sanhi |
| Gawi ng walang-paninising postmortem | Lumilikha ng tapat na datos at tunay na sistemikong ayos | Kailangan ng tuluy-tuloy na pamumuhunan sa kultura at disiplina ng pamunuan |

Ang pangunahing tensiyon ay **ang akit ng indibidwal na pananagutan laban sa praktikal na pangangailangan sa tapat na
pag-uulat**. Maaaring nakalulugod ang pagsisi sa indibidwal matapos ang insidente at mukhang tiyak na pamumuno, pero
maaasahang sinisira nito ang datos ng bawat susunod na insidente, dahil nagkukulang sa ulat, nagpapaliban sa pag-ako, o
nagkakamali sa pag-uuri ng kalubhaan ang tao kapag takot sa personal na bunga. Sadya at pare-parehong lutasin ang tensiyon
pabor sa gawing walang paninisi, nauunawaang ang tunay na pananagutan ay galing sa pag-ayos ng sistemang nagpahintulot sa
pagpalya, hindi sa pagparusa sa indibidwal na nagkataong naroon nang mangyari.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Hinihimay ba namin ang oras ng pagtugon sa pagtuklas, pag-ako, at paglutas, o iisang pinaghalong numero lang ang
   sinusubaybayan?** Kung pinaghalo lang, pumili ng kamakailang malaking insidente at subuking buuin muli ang paghimay ng
   yugto para makita ang ilalantad sana.

2. **Talaga bang paniniwalaan ng team na walang paninisi ang aming proseso, o hinuhubog pa rin ng takot sa bunga kung paano
   iniuulat at pinag-uusapan ang insidente?** Itanong nang direkta at tapat; hindi lumilikha ng mapagkakatiwalaang datos ang
   sinasabing patakarang hindi naman isinasabuhay.

3. **Pareho bang uuriin ng dalawang magkaibang team ang kalubhaan ng iisang insidente?** Pumili ng tunay at malabong
   insidente sa nakaraan at hayaang hiwalay na uriin ng kinatawan ng magkaibang team, saka ihambing.

4. **Sinusuri ba namin nang magkasama ang dalas at MTTR, o mas pinapansin ang isa?** Tingnan ang aktuwal na gawi sa pag-uulat
   at pagsusuri para sa pagparehang ito, na sumasalamin sa disiplinang inirerekomenda ng paksa 2.10 sa katatagan ng DORA.

5. **Ilang porsiyento ng mga gawain mula sa postmortem sa huling anim na buwan ang talagang natapos?** Kung hindi ito
   sinusubaybayan, sulit pangalanan ang puwang; lumilikha ng kaalamang walang kasunod ang prosesong mababa ang antas ng
   pagtapos.

6. **Naging dahilan ba kailanman ang takot sa sisi para ipagpaliban ang pag-uulat o pag-ako ng insidente?** Di-komportable
   pero mahalagang tanong ito; higit na mahalaga sa kalusugan ng proseso ang tapat na "oo, at ito ang nangyari" kaysa
   awtomatikong "hindi".

## Pananaw ayon sa sektor

**Startup.** Kadalasang impormal dahil sa pangangailangan ang pagtugon sa insidente sa maliit na team, at maaaring
di-kailangan sa simula ang pormal na paghimay ng yugto. Ang kaugaliang sulit tanggapin nang maaga ay pamantayan ng
talakayang walang paninisi mula sa pinakaunang insidente, dahil higit na mas madaling mapanatili ang maagang naitatag na
kultura kaysa idagdag kapag nakaugat na ang padrong mapanisi.

**Maliit na negosyo.** Ang simple at pinagsasaluhang talaan ng insidente, kahit impormal, na may batayang pag-uuri ng
kalubhaan at maikling walang-paninising retrospective sa anumang mahalaga, ay nakakukuha ng karamihan ng halaga ng paksa nang
walang sopistikadong tool o nakalaang platform.

**Malaking organisasyon.** Kapwa mas mahirap mapanatili sa malaking lawak ang pare-parehong pag-uuri at tunay na kulturang
walang paninisi, at kapwa mahalaga para sa mapagkakatiwalaan at maihahambing na datos sa dose-dosenang team. Mamuhunan sa
nakadokumentong pamantayan, pana-panahong audit, at aktibong pagpapakita ng pamunuan ng tugong walang paninisi, dahil
dahan-dahang pumapasok ang pag-anod tungo sa paninisi nang walang sadya at tuluy-tuloy na pagsalungat.

**Pamahalaan.** Madalas humaharap sa panlabas na pagsisiyasat, atensiyon ng media, o pormal na imbestigasyon ang insidenteng
nakaaapekto sa serbisyong pampubliko o kritikal na imprastruktura, na lumilikha ng malakas na presyon tungo sa paghahanap ng
masisisi na maaaring direktang magpahina sa panloob na gawing walang paninisi kung hindi aktibong pinamamahalaan. Panatilihin
ang malinaw na panloob na disiplina para sa tunay na sistemikong pagkatuto, hiwalay sa anumang panlabas na proseso ng
pananagutan matapos ang seryosong insidente, at malinaw na ipaalam sa kawani ang pagkakaibang iyon.

## Mga halimbawa

**Malaking organisasyon.** Ilang taon nang impormal na itinuturing ng kultura sa engineering ng isang kompanya sa bayad ang
insidente na dapat iwasang agad akuin para hindi magmukhang may sala, na humantong sa pare-parehong mahinang oras ng
pagtuklas at pag-ako na unang iniuugnay ng pamunuan sa kulang na tool sa monitoring. Ang paglipat sa tunay na walang-paninising
postmortem, pati hayag at tiyak na pagpuri ng pamunuan sa mabilis at tapat na pag-ako ng insidente sa halip na sa mabilis na
paglutas lang, ay lumikha ng masusukat na pagbuti sa oras ng pagtuklas at pag-ako sa loob ng dalawang quarter, na naglantad na
kultural pala, takot sa sisi, ang orihinal na bara sa halip na teknikal, kulang na tool, gaya ng unang ipinalagay.

**Pamahalaan.** Sa kasaysayan, inuri ng operations centre ng isang ahensiya sa pampublikong transportasyon ang halos bawat
pagkaantala ng serbisyo na "maliit" sa panloob na talaan, padrong naghinala ang bagong direktor sa kaligtasan dahil sa
patuloy at impormal na reklamo ng kawani sa field tungkol sa seryosong umuulit na problema. Inilantad ng pagsisiyasat na
naiiwasan ng pag-uuring "maliit" ang mabigat na pormal na proseso ng pag-uulat na kailangan sa mas mataas na kalubhaan, na
lumikha ng di-sinasadyang insentibo na mag-uri pababa. Pinasimple ng ahensiya ang pormal na kinakailangan sa pag-uulat para
sa lahat ng kalubhaan at hayag na pinrotektahan ang kawani sa sisi para sa tapat na pag-uulat, at ipinakita ng sumunod na
datos ang mas tumpak, at lubhang mas mataas, na antas ng talagang mahahalagang pagkaantala, na sa wakas ay nagbigay sa
pamunuan ng tapat na larawan para unahin ang pamumuhunan sa imprastruktura.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng tunay na walang-paninisi, mahusay na inuri, at hinimay-sa-yugto na mga sukatan ng insidente ay tapat na datos na
talagang nagtutulak ng sistemikong pagbuti, sa halip na nakapapanatag pero huwad na larawang likha ng kulang na pag-uulat o
maling pag-uuri dahil sa takot. Kongkreto itong ipinakikita ng halimbawa sa bayad: ayos sa kultura, hindi pamumuhunan sa tool,
ang lumutas sa maling na-diagnose ng pamunuan na teknikal na problema sa pagtuklas.

Karamihan ng kabuuang gastos ay pamumuhunan sa kultura at proseso: tuluy-tuloy na pangako ng pamunuan sa gawing walang
paninisi, nakadokumento at na-audit na pamantayan sa kalubhaan, at disiplina ng pagsubaybay sa gawain ng postmortem hanggang
matapos. Mas mura ang pamumuhunang iyon kaysa sa kapalit, programa ng sukatan ng insidente na lumilikha ng kumpiyansang
maling datos dahil sinira ng takot ang bawat input.

## Mga anti-pattern at patibong

- **Pagsusuri ng insidente na nakatuon sa paninisi:** sumisira sa katapatan ng pag-uulat, bilis ng pag-ako, at pag-uuri ng
  bawat susunod na insidente.
- **Pagsubaybay ng pinaghalong numero ng oras ng pagtugon lang:** itinatago kung aling yugto talaga ang problema.
- **Di-pare-parehong pag-uuri ng kalubhaan sa mga team:** ginagawang di-maaasahan sa paghahambing ang datos sa buong
  organisasyon.
- **Pagsusuri ng dalas at MTTR nang hiwalay:** nakaliligtaan ang pinagsama at tapat na larawan ng magkaparehang senyales.
- **Prosesong postmortem na lumilikha ng kaalaman pero walang natatapos na gawain:** sinasayang ang pagkatuto ng
  organisasyon.
- **Sinasabing patakarang walang paninisi na hindi isinasabuhay ng pamunuan:** lumilikha ng parehong pagkasira ng datos dahil
  sa takot gaya ng hayag na mapanising kultura.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Impormal ang pagtugon, di-pare-pareho ang pag-uulat, at aktibong pinahihina ng kulturang mapanisi
  ang tapat na pag-uulat.
- **Antas 2, Pagpapaunlad:** May kaunting pagsubaybay, pero di-pare-pareho ang pag-uuri at sinasabi pero hindi pare-parehong
  isinasabuhay ang gawing walang paninisi.
- **Antas 3, Pag-iistandardisa:** Sinusubaybayan sa buong organisasyon ang mga sukatang hinimay sa yugto na may pare-pareho at
  nakadokumentong pag-uuri, na may tunay na walang-paninising postmortem.
- **Antas 4, Pamamahala:** Sinusuri nang magkasama ang dalas at MTTR, sinusubaybayan ang gawain ng postmortem hanggang matapos,
  at pana-panahong ina-audit ang pag-uuri.
- **Antas 5, Pag-oorkestra:** May naipakita at tuluy-tuloy na kasaysayan ang organisasyon ng gawing walang paninisi na
  lumilikha ng tapat na datos at tunay na sistemikong ayos, at direkta at maaasahang nagpapabatid ang mga sukatan sa
  pamumuhunan sa pagiging maaasahan.

## Mga ideyang pag-uusapan

1. Makatatagal ba sa tapat na pagsubok kung tunay na walang paninisi ang aming proseso ng postmortem?
2. Ano ang paghimay sa yugto, pagtuklas, pag-ako, paglutas, ng pinakamabagal naming kamakailang insidente?
3. Pareho bang uuriin ng dalawang team ang kalubhaan ng huling malaking insidente?
4. Ilang porsiyento ng kamakailang gawain ng postmortem ang talagang natapos?
5. Hinubog ba kailanman ng takot sa sisi kung paano iniulat o pinag-usapan ang insidente sa team?

## Mahahalagang punto

- **Kinakailangan ang kulturang walang-paninising postmortem** para sa mapagkakatiwalaang datos; sinisira ng takot sa sisi ang
  pag-uulat, bilis ng pag-ako, at pag-uuri.
- Himayin ang oras ng pagtugon sa **pagtuklas, pag-ako, at paglutas**, na bawat isa ay nagtuturo ng magkaibang lunas.
- Uriin ang kalubhaan gamit ang **pare-pareho, nakadokumento, at na-audit na pamantayan**, na sumasalamin sa disiplina ng
  nakalulusot na depekto ng paksa 5.1.
- Suriin nang magkasama ang **dalas ng insidente at MTTR**, hindi kailanman hiwalay, ang parehong disiplina ng pagpareha sa
  katatagan ng DORA.
- Subaybayan ang **gawain ng postmortem hanggang matapos**; bunga ng mabuting gawi ang sukatan, hindi ang layunin.

## Mga sanggunian at karagdagang babasahin

- *Site Reliability Engineering: How Google Runs Production Systems*, by
  Betsy Beyer, Chris Jones, Jennifer Petoff, and Niall Richard Murphy, eds.
  (gawi ng walang-paninising postmortem at mga sukatan ng insidente).
- *The Site Reliability Workbook*, by Betsy Beyer, Niall Richard Murphy,
  David K. Rensin, Kent Kawahara, and Stephen Thorne, eds. (praktikal na gabay sa pagtugon sa insidente at postmortem).
- *The Field Guide to Understanding Human Error*, by Sidney Dekker (ang pangunahing kaso para sa sistemiko at walang-paninising
  pagsisiyasat ng pagkabigo).
- Allspaw, John, "Blameless PostMortems and a Just Culture," Etsy
  Engineering Blog (2012): maaga at maimpluwensiyang pagpapahayag ng gawing walang paninisi sa operasyon ng software.
