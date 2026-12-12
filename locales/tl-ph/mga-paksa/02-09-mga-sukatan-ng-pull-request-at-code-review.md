# 2.9 Mga sukatan ng pull request at code review

## Pangkalahatang-ideya at motibasyon

Karaniwang ang [code review](https://en.wikipedia.org/wiki/Code_review) ang nag-iisang pinakamalaking
pinagmumulan ng oras ng paghihintay sa loob ng paghimay ng cycle time sa paksa 2.6, at ito rin ang yugtong
pinakadirektang kontrolado ng team para mapabuti, hindi gaya ng pinagsasaluhang bara sa platform o panlabas na
pagdepende. Saklaw ng paksang ito ang mga tiyak na sukatang nasa loob ng yugto ng review: oras hanggang unang
review, laki ng pull request, bilang ng ikot ng review, at distribusyon ng karga ng reviewer, at kung paano
gamitin ang mga ito para mapabilis ang review nang hindi isinasakripisyo ang tunay na pakinabang sa kalidad na
dapat ibigay ng review.

Ang panganib na pinakabinabantayan ng paksang ito ay hindi pa direktang natalakay ng aklat: maaaring tahimik na
agnasin ng pag-optimize sa bilis ng review ang kalidad nito kapag pabaya. Ang team na nakalahati ang oras
hanggang unang review sa pag-apruba sa lahat nang walang tunay na pagtingin ay nagpaganda ng sukatan habang
sinisira ang tunay na halaga ng gawain. Isinulat ang bawat rekomendasyon dito na isinasaisip ang kapalit na
iyon, dahil ang mga sukatan ng pull request ay kabilang sa pinakamadaling i-game sa aklat sa paraang maganda sa
dashboard habang masusukat na pinalalala ang pinagbabatayang codebase.

Sa malalaking team, inilalantad ng mga sukatan ng review ang problema sa pagbabalanse ng karga na hindi
makikita kung wala ang mga ito: iilang senior na inhinyero na sumisipsip ng di-proporsiyonadong bahagi ng karga,
tiyak na team o bahagi ng codebase kung saan palaging natitigil ang review, o padron ng sobrang-laking pull
request na ginagawang praktikal na imposible ang masinsing review gaano man kasipag ang reviewer. Higit na
nagkakapatong ang mga padrong ito sa lawak kaysa sa maliit na team, kung saan direktang nakikita ng lahat ang
di-pagkabalanse nang walang kailangang sukatan.

## Mga pangunahing prinsipyo

- **Karaniwang pinakamalaking pingga ang oras hanggang unang review, hindi ang pagkamasinsin ng review.**
  Karamihan ng pagkaantala ay mula sa pull request na naghihintay na tingnan, hindi sa matagal na usapan sa
  review kapag nagsimula na.
- **Mas mabilis at mas masinsin ang review sa maliliit na pull request, hindi lang mas mabilis.** Pingga ang
  laki para sa bilis at kalidad nang sabay.
- **Hindi awtomatikong magkasalungat ang bilis at kalidad ng review, pero maaaring pabayang ipagpalit.** Hayag
  na magbantay laban sa palitang iyon.
- **Karaniwan at madalas di-nakikita nang walang sukatan ang di-pagkabalanse ng karga.** Madalas iilang tao ang
  sumisipsip ng di-proporsiyonadong bahagi.
- **Lantad ang mga sukatang ito sa paggi-game ng tatak-lang na pag-apruba.** Sinisira ng mabilis na pag-apruba
  na walang tunay na pagsusuri ang buong layunin ng review.

## Mga rekomendasyon

### Subaybayan ang oras hanggang unang review bilang pangunahing sukatan ng bilis

Sukatin ang pagitan mula sa pagbukas ng pull request hanggang sa unang makabuluhang komento o pag-apruba ng
reviewer, awtomatikong na-instrument mula sa platform ng version control. Karaniwang ito ang nangingibabaw na
pinagmumulan ng paghihintay sa yugto ng review (paksa 2.5, paksa 2.6), at ang pagpapabuti nito, sa mas malinaw na
pamantayan sa pagtatalaga, gawi sa abiso, o nakalaang oras para sa review, ay karaniwang nagbibigay ng
pinakamalaking iisang pagbuti sa kabuuang cycle time na magagamit ng team.

### Subaybayan ang laki ng pull request at aktibong hikayatin ang mas maliliit na pagbabago

Sukatin ang nabagong linya o nagalaw na file bawat pull request, at ituring na senyales na sulit tugunan nang
direkta ang palaging malaking median. Mas mabilis at mas masinsin ang review sa maliliit (kayang hawakan ng
reviewer sa isip ang buong pagbabago), at mas madaling ibalik kung may mali, na direktang kumakabit sa prinsipyo
ng laki ng batch sa likod ng deployment frequency sa paksa 2.10. Hikayatin ang paghati ng malalaking pagbabago
sa serye ng mas maliliit at hiwalay na masusuring pull request saanman pinapayagan ng gawa.

### Hayag na bantayan ang distribusyon ng karga ng reviewer

Subaybayan ang bilang ng natapos na review bawat tao sa gumugulong na panahon, at bantayan lalo ang iilang
taong sumisipsip ng di-proporsiyonadong bahagi. Karaniwan ang padrong ito, madalas bumabagsak sa pinakasenior o
pinakapinagkakatiwalaang inhinyero, at lumilikha kapwa ng bara (nililimitahan ng kanilang pagkaabot ang
throughput ng review ng buong team) at panganib ng burnout (mas malalim ang paksa 3.2 sa mga sukatan ng
kagalingan). Sadyang paikutin ang responsibilidad sa review sa halip na hayaang magtipon bilang default sa
pinakamabilis tumugon.

### Hayag na magbantay laban sa paggi-game ng tatak-lang na pag-apruba

Iparis ang oras hanggang unang review sa senyales ng kalidad: antas ng depekto o insidenteng natunton sa
pagbabagong inaprubahan nang walang komento, o antas ng pag-ayos matapos ang merge na kailangan ng kamakailang
na-review na code. Ang team na nagpapabilis sa pag-apruba nang walang tunay na pagsusuri ay dapat makitang
humihina ang guardrail na ito, na mismong prinsipyo ng pagpapares ng paksa 1.2 na inilapat sa pamilyang ito.
Huwag kailanman habulin ang bilis ng review nang wala sa tanaw ang kontra-sukatang ito.

### Gamitin ang bilang ng ikot ng review para makita ang gusot, hindi para husgahan ang indibidwal

Ang bilang ng ikot ng review bago ma-merge ay maaaring magpahiwatig ng tunay na gusot, malabong kinakailangan,
di-pagkakasundo sa paraan, di-pare-parehong inaasahan sa estilo, na sulit siyasatin sa antas ng proseso. Iwasang
gamitin ang numero para direktang husgahan ang may-akda o reviewer; mas madalas na senyales ng sistema o
komunikasyon ang mataas na bilang kaysa personal, at ang pagturing dito na scorecard ng indibidwal ay
nanganganib sa mismong pagdulas tungo sa ebalwasyon na babala ng paksa 1.1.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Pag-optimize lang sa oras hanggang unang review | Mabilis at malinaw na senyales, madaling i-instrument | Maaaring mag-udyok ng mababaw at tatak-lang na review kung walang bantay |
| Pag-optimize lang sa pagpapaliit ng pull request | Sabay pinabubuti ang bilis at pagkamasinsin | Hindi lahat ng gawa ay malinis na nahahati sa maliliit |
| Pantay na pag-ikot ng karga ng review | Binabawasan ang bara at panganib ng burnout | Maaaring pabagalin ang review ng espesyal at mahirap na code na kailangan ng tiyak na kadalubhasaan |
| Pagtitipon ng review sa mga senior na inhinyero | Pare-parehong nailalapat ang malalim na kadalubhasaan | Lumilikha ng bara at panganib ng burnout sa paglipas ng panahon |

Ang pangunahing tensiyon ay **bilis laban sa lalim ng pagsusuri**. Ang bawat pamamaraan sa paksang ito para
pabilisin ang review, mas mabilis na unang tugon, mas maliliit na pull request, mas nakakalat na karga, ay may
panganib na ipagpalit ang tunay na pagsusuri kapag walang guardrail sa kalidad na inirerekomenda ng paksa.
Lutasin ito sa pagpapares ng bawat sukatan ng bilis sa senyales ng kalidad, sinusubaybayan sa parehong panahon,
para mapaghiwalay ng team ang tunay na pagbuti ng proseso sa tahimik na naaagnas na pamantayan ng review.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Ano ang aktuwal naming oras hanggang unang review, at gaano sa kabuuang cycle time ang kinakain ng yugto ng
   review?** Kunin ang tunay na numero sa halip na umasa sa impresyon; madalas mas malaki ang paghihintay sa
   review kaysa sa ipinapalagay, dahil madaling maliitin ang oras na ginugol sa paghihintay at hindi sa aktibong
   paggawa.

2. **Ano ang median na laki ng aming pull request, at gaano sa pagkaantala ng review ang liliit kung bababa
   iyon?** Mas mabagal at mas malamang na mababaw ang review ng malalaking pull request dahil hindi kayang
   hawakan ng reviewer ang lahat nang sabay sa isip. Tingnan ang aktuwal na distribusyon ng laki, hindi lang ang
   median.

3. **Nakatipon ba ang karga ng review sa iilang tao, at ano ang mangyayari sa throughput kung wala ang isa nang
   dalawang linggo?** Sabay inilalabas ng tanong ang panganib ng bara at ng burnout. Kunin ang aktuwal na datos
   ng karga sa halip na umasa sa impresyon.

4. **May napabuti na ba kaming sukatan ng bilis ng review sa paraang, kung iisipin, nagbawas ng tunay na
   pagsusuri?** Maging tapat; ito ang mismong panganib ng tatak-lang na pag-apruba na pinangalanan ng paksa, at
   madaling madulas dito nang walang sadyang desisyon.

5. **Ano ang karaniwang ipinahihiwatig ng mataas na bilang ng ikot sa aming team: tunay na di-pagkakasundo,
   malabong kinakailangan, o di-pare-parehong inaasahan sa estilo?** Tingnan ang sample ng pull request na
   kakatwang mataas ang ikot at i-diagnose ang aktuwal na padron, sa halip na ipalagay na masama ang ipinakikita
   sa may-akda o reviewer.

6. **May kapares ba kaming guardrail sa kalidad sa mga sukatan ng bilis, o bilis lang ang sinusubaybayan?** Kung
   wala ang tapat na sagot, puwang itong sulit isara bago itulak pa ang bilis, ayon sa prinsipyo ng pagpapares ng
   paksa 1.2.

## Pananaw ayon sa sektor

**Startup.** Madalas likas na mabilis ang review sa maliit na team, minsan halos sobrang bilis, iisang tagapag-
apruba na halos walang pagsusuri dahil nagtitiwala ang lahat sa lahat. Ang babantayan habang lumalaki ay ang
kalidad ng review na hindi lumalaki kasabay ng team, dahil hindi awtomatikong gumagana sa limampu ang impormal na
tiwalang gumana sa lima.

**Maliit na negosyo.** Karamihan ng platform ng version control ay likas na nag-uulat ng oras hanggang merge at
bilang ng review; gamitin ang mga ito sa halip na gumawa ng sariling instrumentasyon. Ang pangunahing disiplinang
sulit pagtibayin ay pagpansin kung tahimik nang nagtipon ang karga sa isa o dalawa habang lumalaki ang team.

**Malaking organisasyon.** Lalong karaniwan ang di-pagkabalanse ng karga at bara sa espesyal na kaalaman dito,
kung saan maaaring itipon ng malalim na kadalubhasaan sa kritikal na sistema ang review sa maliit na grupo anuman
ang laki ng team. Mamuhunan sa sadyang pagbabahagi ng kaalaman at pag-ikot ng review para ikalat ang
kadalubhasaan, na nagbabawas ng bara at ng panganib sa bus factor ng kadalubhasaang nasa kakaunting tao.

**Pamahalaan.** Madalas may bigat ng pagsunod ang proseso ng review rito kasabay ng layunin sa kalidad, na
maaaring sadyang magpalaki sa pull request at magpabagal sa review. Kung talagang hinihingi ng pagsunod ang
masinsing review, ituon ang pagsisikap sa pagbawas ng paghihintay (mas mabilis na pagtatalaga, mas malinaw na
triage) sa halip na ikompromiso ang lalim, at hayag na idokumento ang kapalit kung kailangang manatiling mabigat
ang pagsusuri dahil sa regulasyon.

## Mga halimbawa

**Malaking organisasyon.** Natuklasan ng organisasyong engineering ng isang kompanya sa cybersecurity na iilang
principal engineer ang tumatapos ng mahigit 40% ng lahat ng code review sa organisasyong dalawandaan katao,
di-pagkabalanseng walang direktang sumukat hanggang kunin ang datos ng karga. Bara ito, dahil nililimitahan ng
pagkaabot ng mga inhinyerong iyon ang throughput ng buong organisasyon, at panganib ng burnout na hiwalay na
itinaas ng survey sa engagement (paksa 3.2). Nagpakilala ang organisasyon ng istrukturadong programa ng pag-ikot
ng review na may nakatutok na sesyon ng pagbabahagi ng kaalaman, at sa loob ng dalawang quarter ay nakalat ang
karga sa higit na mas malawak na grupo, at bumuti ang oras hanggang unang review bilang direktang bunga ng
nabawasang bara.

**Pamahalaan.** Sa presyong pabilisin ang paghahatid, nagtakda ang engineering team ng isang awtoridad sa buwis
ng target na hatiin ang oras hanggang unang review. Sa loob ng isang quarter ay naabot, pero natuklasan ng
kasunod na audit sa kalidad ang matinding pagtaas ng pull request na pag-ayos ng depekto matapos ang merge, na
nakatuon sa mga pagbabagong inaprubahan nang may iisang maikling komento. Ipinares ng lunas ang target sa bilis
sa hayag na guardrail sa kalidad, antas ng pag-ayos na kailangan sa loob ng dalawang linggo matapos ang review, at
muling sinanay ang team sa hinihingi ng makabuluhang review, na nagbalik sa tunay na pagsusuri habang
pinananatili ang karamihan ng pagbuti sa bilis mula sa mas mahusay na pagtatalaga at mas maliliit na pull request.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng mahusay na pamamahala sa mga sukatan ng review ay mas mabilis na paghahatid nang hindi
isinasakripisyo ang kalidad, na bihirang kombinasyon: karamihan ng pagbuti sa paghahatid ay may ipinagpapalit na
bilis sa panganib, pero ang mga pagbuti sa yugto ng review, mas maliliit na pull request, mas mahusay na
distribusyon ng karga, mas mabilis na unang tugon, ay talagang sabay na nagpapabuti sa dalawa kapag may
guardrail sa kalidad. Karaniwan ang halimbawa sa cybersecurity: pinabilis ng pag-ayos sa bara habang ang kalidad
ng review, kung tutuusin, ay bumuti habang lumalawak ang kadalubhasaan.

Mababa ang kabuuang gastos: karamihan ng sukatan ay direktang galing sa umiiral na datos ng platform ng version
control na halos walang dagdag na instrumentasyon, at ang mga pagbabago sa proseso, pag-ikot ng review,
paghikayat ng mas maliliit na pull request, ay disiplina ang karamihang gastos at hindi tool.

## Mga anti-pattern at patibong

- **Pag-optimize sa oras hanggang unang review nang walang kapares na guardrail:** nag-aanyaya ng tatak-lang na
  pag-apruba na sumisira sa layunin ng review.
- **Pagbalewala sa pagtitipon ng karga ng reviewer:** lumilikha ng bara at panganib ng burnout na di-nakikita
  hanggang sukatin.
- **Pagturing sa bilang ng ikot na scorecard ng indibidwal:** mas madalas senyales ng sistema o komunikasyon
  kaysa personal.
- **Pagtanggap na di-maiiwasan ang palaging malalaking pull request:** karamihan ng malaking pagbabago ay mas
  mahahati pa kaysa sa unang akala.
- **Pare-parehong lalim ng review anuman ang panganib:** nasasayang ang pagsusuri sa mababang panganib habang
  posibleng kulang ang mataas.
- **Pagsukat ng bilis pero hindi kailanman tinitingnan kung bumaba ang tunay na pagsusuri:** ang
  pinakakaraniwang paraan kung paano di-sinasadyang na-ga-game ang pamilyang ito.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Hindi sinusubaybayan ang mga sukatan ng review; di-nakikita ang distribusyon ng karga
  at laki ng pull request.
- **Antas 2, Pagpapaunlad:** May datos sa bilis mula sa default ng platform, pero walang guardrail sa kalidad at
  aktibong pamamahala ng karga.
- **Antas 3, Pag-iistandardisa:** Pare-parehong sinusubaybayan ang oras hanggang unang review, laki ng pull
  request, at karga, na may hayag na guardrail sa kalidad laban sa pagpapabilis.
- **Antas 4, Pamamahala:** Aktibong binabalanse ang karga sa pag-ikot at pagbabahagi ng kaalaman; sinisiyasat ang
  padron ng ikot sa antas ng proseso at hindi indibidwal.
- **Antas 5, Pag-oorkestra:** Direktang pinababatiran ng mga sukatan ng review ang pamumuhunan sa proseso, at
  maipakikita ng organisasyon ang sabay na pagbuti sa bilis ng review at sa kalidad na kaugnay ng review sa
  matagal na panahon.

## Mga ideyang pag-uusapan

1. Ano ang kasalukuyan naming median na oras hanggang unang review, at saan talaga napupunta ang oras na iyon?
2. Nakatipon ba sa iilang tao ang karga ng review, at ano ang panganib kung wala ang isa?
3. May napabilis na ba kaming review kapalit ng tunay na pagsusuri, kahit di-sinasadya?
4. Ano ang median na laki ng aming pull request, at gaano pa kaliit ang makatotohanang karamihan ng pagbabago?
5. Itinuturing ba naming senyales ng sistema o hatol sa indibidwal ang mataas na bilang ng ikot?

## Mahahalagang punto

- Ang **oras hanggang unang review** ang karaniwang pinakamalaking pingga sa yugto ng review, higit sa haba ng
  usapan sa review.
- Sabay na pinabubuti ng **maliliit na pull request** ang bilis at pagkamasinsin ng review.
- Karaniwan at madalas di-nakikita nang walang direktang pagsukat ang **di-pagkabalanse ng karga**; lumilikha
  kapwa ng bara at panganib ng burnout.
- Iparis ang bawat sukatan ng bilis sa hayag na **guardrail sa kalidad** para mahuli ang tatak-lang na pag-apruba
  na lalong madaling dumapo sa pamilyang ito.
- Gamitin ang **bilang ng ikot ng review** para i-diagnose ang gusot sa antas ng sistema, hindi para husgahan ang
  indibidwal na may-akda o reviewer.

## Mga sanggunian at karagdagang babasahin

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (mga gawi sa code review at ang ugnayan sa pagganap sa paghahatid).
- *Modern Code Review* research by Alberto Bacchelli and Christian Bird
  (empirikal na pag-aaral ng mga gawi sa code review sa malaking lawak).
- *Peer Reviews in Software: A Practical Guide*, by Karl E. Wiegers (disenyo ng proseso ng review at ang mga
  kapalit nito).
- *The Principles of Product Development Flow*, by Donald G. Reinertsen
  (pangangatwiran sa laki ng batch na inilapat sa laki ng pull request).
