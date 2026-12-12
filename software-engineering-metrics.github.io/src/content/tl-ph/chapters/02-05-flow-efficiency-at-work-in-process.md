# 2.5 Flow efficiency at work in process

## Pangkalahatang-ideya at motibasyon

Ang **flow efficiency** ay ratio ng aktibong oras sa kabuuang oras ng isang gawa: kung ang pagbabago ay
gumugol ng sampung oras sa aktibong pag-code, pag-review, at pagsubok, pero nakatengga sa mga pila nang
siyamnapung oras sa buong paglalakbay, 10% ang flow efficiency. Karamihan ng pipeline ng paghahatid ng
software, kapag tapat na sinukat, ay nasa pagitan ng 10% at 25%, na ikinagugulat ng mga umaasang
pagsisikap ang nangingibabaw. Ang nangingibabaw na gastos sa karamihan ng sistema ng paghahatid ay hindi
kung gaano katagal gawin ang gawa, kundi kung gaano ito katagal naghihintay na masimulan.

Ang **[work in process](https://en.wikipedia.org/wiki/Work_in_process)** (WIP) ay bilang ng item na
aktibong ginagawa sa anumang sandali, sa isang team o sistema, ang parehong dami na tinatawag ng paksa 2.4
na "flow load". Ang salungat sa intuwisyong natuklasan sa likod ng paksang ito, na sinuportahan ng ilang
dekadang pananaliksik sa pamamahala ng operasyon at pinormalisa para sa paghahatid ng software sa kanban at
teorya ng pila, ay ang paglilimita sa WIP ay karaniwang *nagpapataas* ng throughput, hindi nagpapababa,
dahil ang mas kaunting sabayang gawa ay nangangahulugang mas kaunting paglipat ng konteksto, mas maikling
pila, at mas mabilis na pagtapos bawat item, kahit parang mas kaunting output dapat ang ibunga ng paggawa
ng mas kaunti nang sabay.

Sa malalaking team, muling binabalangkas ng pag-unawa sa flow efficiency ang halos bawat problema sa
paghahatid mula "kailangang magtrabaho nang mas mabilis ang mga tao" tungo sa "kailangang mas kaunti ang
paghihintay ng gawa". Mahalaga iyon dahil nag-aanyaya ng presyon sa indibidwal ang unang balangkas, ang
mismong patibong na babala ng paksa 2.6, habang nag-aanyaya ng pagsisiyasat sa istruktura ng pila,
kapasidad sa review, at dami ng sabayang sinisimulan ang ikalawa, kung saan karaniwang nasa roon ang tunay
at napananatiling pagbuti. Lalong madaling magkaroon ng mataas na WIP at mababang flow efficiency ang
malalaking organisasyong sabay-sabay ang maraming inisyatiba sa pinagsasaluhang team, dahil laging parang
pag-usad ang pagsisimula ng bagong gawa kahit tahimik nitong pinababagal ang lahat ng nasa himpapawid na.

## Mga pangunahing prinsipyo

- **Oras ng paghihintay, hindi aktibong pagsisikap, ang nangingibabaw sa karamihan ng pipeline.** Karaniwan
  ang flow efficiency na mababa sa 25%, hindi tanda ng sirang team.
- **Karaniwang pinatataas ng paglilimita sa work in process ang throughput,** hindi pinabababa, sa
  pagbawas ng paglipat ng konteksto at pagpapaikli ng pila.
- **Parang pag-usad ang pagsisimula ng bagong gawa; ang pagtatapos ng gawa ang talagang naghahatid ng
  halaga.** Hindi magkapareho ang dalawa, at karaniwang napagkakamalan ng mga organisasyon.
- **Madalas di-nakikita ang mataas na WIP hanggang sukatin.** Maaaring mas marami ang sabayang hinahawakan
  ng team kaysa sa napapansin ninuman.
- **Sukatan ito sa antas ng sistema, hindi indibidwal.** Ang paggamit ng limitasyon sa WIP para parusahan
  ang indibidwal ay maling pagbasa sa buong punto ng pamamaraan.

## Mga rekomendasyon

### Sukatin ang flow efficiency bago ipalagay na pagsisikap ang bara

Kalkulahin ang ratio ng aktibong oras sa kabuuang lumipas na oras para sa kinatawang sample ng mga
kamakailang pagbabago, gamit ang datos ng yugto ng cycle time mula sa paksa 2.6. Karamihan ng team na unang
sumusukat nito ay nagugulat sa kung gaano kababa, at mahalaga ang gulat na iyon: inililipat nito ang pansin
mula sa "magsikap pa" tungo sa "bawasan ang pila", na halos laging mas produktibong pingga.

### Magtakda ng hayag na limitasyon sa work in process at ipatupad ito nang nakikita

Lagyan ng hangganan ang bilang ng item na maaaring sabay na ginagawa ng team o indibidwal, nakikita sa
pinagsasaluhang board (pisikal o digital na kanban board ang klasikong implementasyon). Kapag naabot ang
hangganan, ang susunod na kilos ng team ay tumulong tapusin ang nasa himpapawid na, hindi magsimula ng bago.
Ang iisang gawing ito, hiniram sa lean manufacturing at pinormalisa sa kanban, ay isa sa
pinakapare-parehong mabisang pagpapabuti sa daloy na magagamit ng software team, at halos walang gastos.

### Ituring ang limitasyon sa WIP na hangganan ng sistema, hindi quota ng indibidwal

Pinamamahalaan ng limitasyon sa WIP kung gaano karaming gawa ang sabay na hawak ng *sistema* (team,
pinagsasaluhang pila ng review, pinagsasaluhang environment), hindi kung gaano karami ang maaaring hawakan
ng isang tao. Ang paglalapat nito bilang quota sa pagganap ng indibidwal, "dalawang ticket lang ang maaari
mong buksan", ay maling gamit ng pamamaraan at nanganganib sa mismong paggi-game sa antas ng indibidwal na
binabalaan ng aklat sa kabuuan. Umiiral ang limitasyon para protektahan ang daloy sa buong sistema, at dapat
pamantayan ng team ang pagpapatupad, hindi personal na kisame.

### Siyasatin kung bakit nakatengga ang gawa, hindi lang kung gaano katagal

Kapag inilantad ng pagsusuri ng flow efficiency ang mahahabang paghihintay, itanong nang tiyak kung bakit:
naghihintay ba dahil walang reviewer, dahil naka-book ang pinagsasaluhang test environment, dahil hindi pa
dumating ang inaasahan sa ibang team. Iba ang lunas sa bawat isa. Ang pangkalahatang utos na "bawasan ang
paghihintay" na walang tiyak na pagsisiyasat ay karaniwang lumilikha ng pangkalahatan at di-mabisang tugon.

### Bantayan ang pag-akyat muli ng WIP matapos ang unang pagbuti

Madalas nakikita ng mga team na matagumpay na nagtibay ng limitasyon sa WIP na naaagnas ito sa paglipas ng
panahon habang bumabalik ang presyon na magsimula ng bago, "ngayon lang, kailangang simulan din natin itong
apurahan". Ituring ang bawat pagbubukod na sadya at nakikitang desisyon na may nakasaad na dahilan, hindi
tahimik at nakaugaliang pagsasantabi, para hindi tahimik na bumalik sa dati ang disiplina.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Walang limitasyon sa WIP | Parang may kakayahang umangkop; walang sagabal sa pagsisimula | Tahimik na pinababagal ng paglipat ng konteksto at pila ang lahat |
| Limitasyon sa WIP sa antas ng team | Masusukat na pinabubuti ang throughput at flow efficiency | Kailangan ng disiplina sa pagpapatupad, lalo sa presyon ng deadline |
| Quota ng WIP sa indibidwal | Simpleng sabihin | Maling gamit ng pamamaraan; panganib ng paggi-game ng indibidwal |
| Mahigpit at di-nababaluktot na limitasyon | Pinakamataas na pakinabang sa flow efficiency | Maaaring parang matigas sa tunay na apurahan at pambihirang sitwasyon |

Ang pangunahing tensiyon ay **kakayahang umangkop laban sa daloy**. Parang tumutugon ang pagsisimula ng
bagong gawa tuwing mukhang apurahan, pero pare-parehong ipinakikita ng pananaliksik sa flow efficiency at
WIP na kapalit nito ang pagtapos ng anuman nang mabilis, dahil ang mas maraming sabayang gawa ay mas
mahabang pila at mas maraming paglipat ng konteksto para sa lahat ng nasa himpapawid. Lutasin ito sa
pagtitibay ng limitasyon sa WIP sa antas ng team bilang default, na may sadya, nakikita, at bihirang
proseso ng pagbubukod para sa tunay na emerhensiya, sa halip na matigas na tuntuning walang pagbubukod o
walang hangganang malayang-para-sa-lahat.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Ano ang aktuwal naming flow efficiency, sinukat mula sa tunay na datos ng cycle time, at ikinagugulat
   ba namin ang numero?** Karamihan ng team ay hindi pa ito nakalkula at ipinapalagay na higit na mataas
   kaysa sa lalabas. Kumuha ng sample ng kamakailang pagbabago at tapat na kalkulahin bago talakayin ang iba
   pa sa paksang ito.

2. **Gaano karaming work in process talaga ang mayroon kami ngayon, sa buong team, at may nakaalam ba ng
   numero bago bilangin?** Madalas di-nakikita ang mataas na WIP hanggang hayag na sukatin, dahil ang sariling
   bahagi lang ang nakikita ng bawat isa. Bilangin ang lahat ng kasalukuyang ginagawa, kasama ang hindi
   aktibong hinahawakan ngayon.

3. **Kung magtitibay kami ng limitasyon sa WIP, ano ang kailangang magbago sa pagtugon namin sa bagong
   apurahang hiling?** Inilalabas ng tanong ang tunay na kaugalian ng organisasyon, ang kusang pagsisimula ng
   bago, na idinisenyong putulin ng limitasyon, at sulit talakayin bago, hindi pagkatapos, subukang
   ipatupad.

4. **Kapag nakatengga ang gawa sa aming pipeline, ano ang tiyak na dahilan, at pareho ba lagi?** Mas kaunti
   ang silbi ng pangkalahatang pakiramdam na "naghihintay ang mga bagay" kaysa sa tiyak at umuulit na sanhi:
   walang reviewer, naka-book na environment, pagdepende sa ibang team. Pangalanan ang aktuwal na padron mula
   sa tunay na kamakailang halimbawa.

5. **Nagtibay na ba kami ng limitasyon sa WIP at pinanood itong tahimik na maagnas sa mga pagbubukod?**
   Lubhang karaniwan ito at sulit talakayin nang tapat: anong presyon ang nagdulot ng unang pagbubukod, at
   naging bagong normal ba ang mga pagbubukod nang walang sinumang hayag na nagpasya.

6. **Kakailanganin ba sa aming konteksto ang limitasyon sa antas ng indibidwal, team, o pinagsasaluhang
   resource (gaya ng pila ng review o test environment)?** Iba ang antas na hinihingi ng iba't ibang bara, at
   maaaring mali ang gamit ng buong pamamaraan kapag nailapat sa maling antas, quota sa indibidwal sa halip na
   hangganan sa pinagsasaluhang pila.

## Pananaw ayon sa sektor

**Startup.** Sa kakaunting tao, madalas likas na mababa ang WIP dahil kulang ang inhinyero para magsimula ng
marami. Kabaligtaran ang panganib: tagapagtatag o lead engineer na personal na humahawak ng higit na mas
maraming sabayang inisyatiba kaysa sa napapansin niya, na sulit sukatin kahit walang pormal na kanban.

**Maliit na negosyo.** Sapat ang simpleng nakikitang board, pisikal o batayang digital na tool, na may hayag
na limitasyon sa kolum para makuha ang karamihan ng pakinabang nang hindi namumuhunan sa sopistikadong
tooling. Magsimula sa maluwag na limitasyon at unti-unting higpitan habang nasasanay ang team.

**Malaking organisasyon.** Lalong karaniwan at magastos ang mataas na WIP dito, dahil maraming sabayang
inisyatiba ang nag-aagawan sa parehong kapasidad, at laging parang pag-usad sa nagtaguyod ang pagsisimula ng
bago. Gawing nakikita ang WIP sa antas ng portfolio, hindi lang team, para makita ng pamunuan ang gastos ng
pagsisimula ng isa pang inisyatiba bago tapusin ang kasalukuyan.

**Pamahalaan.** Madalas nag-iipon ang mga programang pangmaramihang-taon ng napakalaking ipinahihiwatig na
WIP sa maraming daloy, bawat isa makatwiran nang isa-isa, na walang nakikita ang organisasyon sa kabuuan.
Ang pagpapakilala ng pagkakita sa WIP sa antas ng portfolio, kahit impormal, ay madalas pinakamapanghikayat
na argumento para sa pagsasaayos ng pagkakasunod sa halip na patakbuhin ang lahat nang sabay, dahil
kitang-kitang nagkakapatong ang gastos sa flow efficiency ng mataas na WIP kapag nasukat.

## Mga halimbawa

**Malaking organisasyon.** Labingwalong sabayang inisyatiba ang hinahawakan ng platform team ng isang
kompanyang pampinansiya na labindalawa lang ang inhinyero, ratio ng WIP sa kapasidad na walang talagang
nagkalkula hanggang humingi nang diretso ang bagong direktor ng engineering. Wala pang 12% ang flow
efficiency ng gawa ng team. Pinagtibay ng team ang hayag na limitasyon sa WIP na isang aktibong inisyatiba
bawat dalawang inhinyero, sadyang ipinahinto ang ilang mababa ang priyoridad sa halip na patuloy na
ikalat nang manipis ang kapasidad. Mahigit nadoble sa loob ng dalawang quarter ang throughput, sinukat bilang
tunay na natapos na inisyatiba bawat quarter, kahit kitang "mas kaunti ang ginagawa" ng team sa anumang
sandali.

**Pamahalaan.** Nag-ipon ng mahigit apatnapung sabayang daloy ng gawa sa portfolio ang programa ng digital
transformation ng isang pambansang ahensiya ng imprastruktura, bawat isa may sariling tagataguyod at
katwiran, nang walang iisang tanaw ng kabuuang work in process. Natuklasan ng pagsusuri ng flow efficiency sa
antas ng programa na wala pang 15% ng lumipas na oras ng median na daloy ang nasa aktibong pag-develop, at ang
natitira ay paghihintay sa pinagsasaluhang resources: maliit na sentral na team ng pagsusuri ng arkitektura,
pinagsasaluhang testing environment, at pag-apruba ng ibang ahensiya. Nagpakilala ang programa ng hayag na
limitasyon sa WIP sa antas ng portfolio, isinaayos ang pagkakasunod sa halip na patakbuhin ang apatnapu nang
sabay, at ipinakita ng sariling pagsubaybay ng ahensiya ang masusukat na mas mabilis na pagtapos ng mga
nanatiling aktibo, kahit matindi ang pagbaba ng kabuuang bilang ng sabay na tumatakbo.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Salungat sa intuwisyon pero mahusay ang dokumentasyon ng balik ng sadyang pamamahala sa flow efficiency at
WIP: karaniwang tumataas, hindi bumababa, ang throughput kapag mas kaunti ang sabay na ginagawa ng
organisasyon, dahil mas mabilis natatapos ang bawat gawa sa mas kaunting paglipat ng konteksto at mas
maikling pila. Karaniwang padron ang halimbawa sa pananalapi, dobleng throughput mula sa sadyang pagbawas ng
sabayang gawa, kapag talagang sinusukat at kinikilos ng organisasyon ang flow efficiency sa halip na
ipalagay na laging mas maraming pag-usad ang mas maraming sabay.

Karamihan pang-organisasyon, hindi teknikal, ang kabuuang gastos ng disiplinang ito: nakikitang board,
napagkasunduang limitasyon, at disiplinang tumanggi sa bagong gawa kapag naabot ang hangganan. Mas mahirap
panatilihin kaysa pagtibayin ang disiplinang iyon, kaya kasinghalaga ng paunang pagtitibay ang rekomendasyong
"bantayan ang pag-akyat muli ng WIP".

## Mga anti-pattern at patibong

- **Pag-aakalang aktibong pagsisikap ang nangingibabaw sa oras ng paghahatid nang hindi sinusukat ang flow
  efficiency:** karaniwang mali, at inililihis ang pagsisikap sa maling pingga.
- **Paglalapat ng limitasyon sa WIP bilang quota ng indibidwal sa halip na hangganan ng sistema:** maling
  gamit ng pamamaraan at panganib ng paggi-game.
- **Kusang pagsisimula ng bago dahil parang pag-usad:** ang ubod na kaugaliang idinisenyong putulin ng flow
  efficiency at limitasyon sa WIP.
- **Pagpapabayang maging nakaugalian at di-nakikita ang mga pagbubukod:** inaagnas ang disiplina pabalik sa
  dati nang walang sinumang sadyang nagpasya.
- **Pagsukat ng WIP sa antas ng team lang, nakaliligtaan ang sobrang karga sa portfolio:** karaniwan sa
  malalaking organisasyong maraming sabayang estratehikong inisyatiba.
- **Pagturing sa mababang flow efficiency na tanda ng masamang team:** karaniwan ito sa karamihan ng pipeline
  at panimulang punto ng pagsisiyasat, hindi hatol.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Hindi sinusubaybayan ang work in process; kusang nagsisimula ng bago ang mga team
  nang walang tanaw sa kabuuang sabayang karga.
- **Antas 2, Pagpapaunlad:** Gumagamit ng impormal na board ang ilang team, pero hindi pare-parehong
  ipinatutupad ang limitasyon at hindi kailanman kinakalkula ang flow efficiency.
- **Antas 3, Pag-iistandardisa:** May hayag at nakikitang limitasyon sa WIP sa antas ng sistema ang mga team,
  at pana-panahong sinusukat ang flow efficiency mula sa tunay na datos ng cycle time.
- **Antas 4, Pamamahala:** Sinusubaybayan bilang sadya at nakikitang desisyon ang mga pagbubukod; minamanmanan
  ang pagkaagnas ng flow efficiency at sinisiyasat kapag bumaba.
- **Antas 5, Pag-oorkestra:** Nakikita at pinamamahalaan ang WIP sa antas ng portfolio, hindi lang team, at
  makapagtuturo ang organisasyon ng tiyak na pagbuti sa throughput mula sa sadyang pagbawas ng sabayang gawa.

## Mga ideyang pag-uusapan

1. Ano ang aktuwal naming flow efficiency, tapat na kinalkula mula sa tunay na datos?
2. Gaano karaming work in process ang mayroon kami ngayon na walang nagbilang bago ang usapang ito?
3. Ano ang kailangan naming tanggihan para maipatupad ang tunay na limitasyon sa WIP?
4. Ano ang pinakakaraniwang iisang dahilan ng pagtengga ng gawa sa aming pipeline?
5. Saan sa aming organisasyon di-nakikita at malamang masyadong mataas ang WIP sa antas ng portfolio?

## Mahahalagang punto

- Ang **flow efficiency**, ratio ng aktibong oras sa kabuuang oras, ay karaniwang mababa sa 25% sa tunay na
  pipeline; paghihintay, hindi pagsisikap, ang nangingibabaw.
- **Karaniwang pinatataas ng paglilimita sa work in process ang throughput**, hindi pinabababa, sa pagbawas ng
  paglipat ng konteksto at pagpapaikli ng pila.
- Ilapat ang **limitasyon sa WIP bilang hangganan ng sistema**, hindi kailanman quota ng indibidwal.
- Siyasatin ang **tiyak na dahilan** ng pagtengga sa halip na maglabas ng pangkalahatang utos na "bawasan ang
  paghihintay".
- Bantayan ang **pagkaagnas ng limitasyon sa mga nakaugaliang pagbubukod**; ituring ang bawat pagbubukod na
  sadya at nakikitang desisyon.
- Tinatawag ng paksa 2.4 ang daming ito na **flow load** at pinopormalisa ng paksa 2.7 ang ugnayan bilang
  batas ni Little: work in process ay katumbas ng bilis ng pagdating na pinarami sa cycle time, sa anumang
  matatag na pila.

## Mga sanggunian at karagdagang babasahin

- *The Principles of Product Development Flow*, by Donald G. Reinertsen
  (teorya ng pila, laki ng batch, at limitasyon sa WIP sa pagbuo ng produkto).
- *Kanban: Successful Evolutionary Change for Your Technology Business*, by
  David J. Anderson (ang pundasyong teksto sa limitasyon sa WIP at daloy para sa mga software team).
- *Actionable Agile Metrics for Predictability*, by Daniel S. Vacanti
  (pagsukat ng flow efficiency at pagtataya batay sa daloy).
- *The Goal*, by Eliyahu M. Goldratt (theory of constraints at ang salungat sa intuwisyong ugnayan ng lokal na
  pagkaabala at throughput ng sistema).
