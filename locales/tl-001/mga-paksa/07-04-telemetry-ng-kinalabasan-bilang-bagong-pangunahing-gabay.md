# 7.4 Telemetry ng kinalabasan bilang bagong pangunahing gabay

## Pangkalahatang-ideya at motibasyon

Isinasara ng paksang ito ang Bahagi 7, at sa tunay na diwa ay isinasara ang argumentong binubuo ng buong aklat mula pa sa paksa
1.3, sa iisang tuwirang pahayag: habang ginagawang mura ng generative AI ang payak na output, ang **[telemetry](https://en.wikipedia.org/wiki/Telemetry)
ng kinalabasan**, tuluy-tuloy at naka-instrumentong pagsukat ng tunay na kinalabasan sa halip na aktibidad o output, ay
tumitigil na maging isang mabuting gawi sa marami at nagiging pangunahing prinsipyong dapat pagtayuan ng programa ng sukatan.
Hindi ito bagong ideyang ngayon lang ipinakilala. Ito ang ideyang ipinakilala ng paksa 1.3 sa pambungad na bahagi ng aklat,
ngayon ay inihaharap na kailangan, hindi lang mas gusto, na tugon sa pagbabago sa teknolohiya na nagpagawang mas mapanganib sa
dati ang bawat alternatibo.

Tuwiran ang lohika. Bago ang generative AI, di-perpekto pero hindi walang-kuwentang kinatawan ng pagsisikap at, maluwag, ng
halaga ang dami ng output; ang team na nagpadala ng mas maraming feature ay kahit papaano gumawa ng mas maraming gawa, kahit
hindi laging tama ang gawang iyon. Pinuputol ng generative AI kahit ang maluwag na koneksiyong iyon: hindi na maaasahang
nagpapahiwatig ng pagsisikap ang dami ng output, dahil makalilikha ang tool sa ilang segundo, at tiyak na hindi ng halaga,
dahil ipinakita ng paksa 7.3 na maaaring sumabay ang lumobong output sa humihinang kalidad. Ang mga sukatang nakaligtas nang
buo sa pagbabagong ito ay mismong ang idiniin ng aklat na itayo mula sa pambungad na paksa: antas ng nakalulusot na depekto
(paksa 5.1), pagtanggap ng feature (paksa 5.2), kinalabasan sa customer at negosyo (paksa 5.3), pagiging maaasahan (Bahagi 6),
at kagalingan ng developer (Bahagi 3). Walang alinman dito ang nakasalalay sa kung paano nalikha ang code; sinusukat ng lahat
ang talagang nangyari bilang resulta.

Sa malalaking team, may tuwirang praktikal na bunga ang argumento ng paksang ito sa kung paano dapat itayo at muling itayo ang
programa ng sukatan mula ngayon. Ang malalaking organisasyong muling nagdidisenyo ng dashboard sa engineering dahil sa pagtibay
ng AI ay dapat magbigay ng bigat sa pamumuhunan partikular sa imprastruktura ng telemetry ng kinalabasang inilalarawan ng paksa;
ang mga pamahalaang sumusuri kapwa ng AI tool at ng mas malawak na programang teknolohiyang kinapapalooban nito ay dapat sukatin
ang dalawa sa parehong pamantayan ng telemetry ng kinalabasan na inirerekomenda bilang batayan ng anumang kapani-paniwala at
matibay-sa-hinaharap na ebalwasyon.

## Mga pangunahing prinsipyo

- **Nagiging kailangan, hindi lang mas gusto, ang telemetry ng kinalabasan kapag mura na ang output.** Ito ang pambungad na
  prinsipyo ng paksa 1.3, ngayon ay apurado sa halip na hangarin.
- **Ang mga sukatang nakaligtas sa pagbabagong ito ay ang mga binuo ng aklat sa kabuuan:** nakalulusot na depekto, pagtanggap,
  kinalabasan sa negosyo, pagiging maaasahan, at kagalingan.
- **Pananagutan na, hindi lang di-pinakamainam na pagpili, ang programa ng sukatang pangunahing nakatayo sa sukatan ng output.**
  Mura at mabilis na mapalolobo ang sukatan ng output sa malawak na lawak.
- **Kailangan ng tunay na pamumuhunan ang telemetry ng kinalabasan**, instrumentasyon, pasensiya sa mas mabagal na senyales, at
  disiplina ng organisasyon para labanan ang hatak ng mas mabilis, mas mura, pero di-na-maaasahang sukatan ng output.
- **Higit na tumatagal ang prinsipyong ito kaysa anumang tiyak na AI tool o vendor.** Matibay na tugon ito sa matibay na
  pagbabago sa kahulugan ng output, hindi pansamantalang pag-aayos sa lumilipas na uso.

## Mga rekomendasyon

### I-audit ang ratio ng pamumuhunan sa sukatan: telemetry ng kinalabasan laban sa pagsubaybay ng output

Kalkulahin nang humigit-kumulang kung anong bahagi ng kasalukuyang imprastruktura ng sukatan, pagsisikap sa instrumentasyon,
puwang sa dashboard, at oras sa pulong ng pagsusuri, ang napupunta sa sukatan ng kinalabasan (Bahagi 5, Bahagi 6, kagalingan ng
developer mula sa Bahagi 3) laban sa sukatan ng output at aktibidad (bilang ng deployment, dami ng commit, throughput ng pull
request). Kung nangingibabaw ang output, pananagutan na mismo ang ratio dahil sa argumento ng paksang ito, at ang muling
pagbabalanse ang iisang pagbabagong may pinakamataas na bisa na inirerekomenda.

### Sadyang mamuhunan sa imprastruktura ng telemetry ng kinalabasan, bilang pangunahing pamumuhunan sa engineering

Ang pagsukat ng kinalabasan, pagsubaybay ng pagtanggap ng feature, pag-uugnay ng kinalabasan sa negosyo (paksa 5.3),
instrumentasyon ng pagiging maaasahan (Bahagi 6), ay nangangailangan ng tunay at tuluy-tuloy na pamumuhunan sa engineering na
kulang na nabigyan ng resource sa kasaysayan ng maraming organisasyon kumpara sa mura at madaling sukatan ng output na
nangingibabaw sa maraming dashboard ngayon. Ituring ang pamumuhunang ito nang may parehong kaseryosohan na inilalapat ng aklat
sa anumang ibang mahalagang kakayahan sa engineering, hindi pangalawang alalahanin sa likod ng mismong pamumuhunan sa AI tool.

### Tanggapin at ipaalam na mas mabagal ang telemetry ng kinalabasan, at itayo ang pasensiya sa inaasahan ng organisasyon

Halos likas na mas huli at mas maingay ang sukatan ng kinalabasan kaysa sa output (ang pagkakaiba ng nangunguna at nahuhuli ng
paksa 1.3, ang pag-iingat sa estadistika ng paksa 1.6). Ang organisasyong sanay sa mabilis at kasiya-siyang puna ng pagtingin sa
tumataas na numero ng output ay kailangang bumuo ng tunay na pasensiya sa mas mabagal at mas tapat na senyales, at kailangang
aktibong ipaalam at ipakita ng pamunuan ang pasensiyang iyon sa halip na kusang bumalik sa mas mabilis pero di-na-maaasahang
alternatibo sa presyong magpakita ng mabilis na resulta.

### Gamitin ang pagbabagong ito na okasyon para iretiro ang talagang lipas na sukatan ng output, hindi lang magdagdag

Ayon sa disiplina ng paksa 1.1 sa pagreretiro ng sukatang hindi na nagbibigay ng halaga, gamitin ang sandaling ito na sadyang
okasyon para alisin ang sukatan ng output at aktibidad na partikular na pinababa ng pagbabago, sa halip na basta ipatong ang
sukatan ng kinalabasan sa di-nabagong dashboard. Ang dashboard na nagpapanatili ng bawat lumang sukatan ng output habang
idinidikit ang bago ay lumolobo sa halip na tunay na bumubuti.

### Ituring ang pamumuhunan sa telemetry ng kinalabasan na matibay, hiwalay sa anumang tiyak na AI tool o vendor

Itayo ang imprastruktura bilang permanenteng kakayahan ng organisasyon, hindi reaksiyon sa kung aling AI tool ang ginagamit
ngayong taon. Higit na tatagal ang prinsipyo, at ang imprastrukturang hinihingi nito, kaysa anumang tiyak na ugnayan sa vendor o
henerasyon ng tool, at ang pagtayo nito bilang matibay na kakayahan ay nagpoprotekta sa programa laban sa susunod na pagbabago sa
teknolohiya gaya ng sa kasalukuyan.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Dashboard na pinangingibabawan ng output | Mabilis at murang puna; pamilyar sa karamihan | Aktibo nang di-maaasahan dahil sa epekto ng generative AI sa gastos ng output |
| Dashboard na pinangingibabawan ng telemetry ng kinalabasan | Matatag sa pagbabagong ito; sinusukat ang talagang mahalaga | Mas mabagal at mas maingay na senyales; kailangan ng tunay na pamumuhunan sa instrumentasyon |
| Pagdaragdag ng sukatan ng kinalabasan sa di-nabagong sukatan ng output | Paunti-unti, di-gaanong nakagagambala | Lumilikha ng paglobo ng dashboard sa halip na tunay na pagbuti |
| Buo at sadyang muling pagbabalanse tungo sa telemetry ng kinalabasan | Tuwiran at buong tinutugunan ang pagbabago | Kailangan ng pinakamalaking pagbabago sa organisasyon at pamumuhunan |

Ang pangunahing tensiyon, sa tunay na diwa, ay pareho sa pambungad ng aklat sa paksa 1.3, ngayon ay pinatalas sa pinakaapuradong
anyo: **mabilis at pamilyar na puna laban sa mas mabagal at tapat na senyales**. Laging mas madali at mas mabilis likhain ang
sukatan ng output; ang argumento ng paksang ito ay inilipat ng generative AI ang kapalit na iyon mula sa di-pinakamainam tungo sa
aktibong mapanganib. Lutasin ito ayon sa inirerekomenda ng aklat mula sa pambungad na paksa: magbigay nang tiyak na bigat sa
kinalabasan, tanggapin ang mas mabagal na punang kasama ng pagsukat ng tunay na halaga, at ituring ang di-komportableng dulot ng
mabagal na punang iyon na tapat na gastos ng pagsukat sa tunay sa halip na sa maginhawa lang.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Anong bahagi ng kasalukuyang imprastruktura ng sukatan at pansin sa dashboard ang napupunta sa kinalabasan laban sa output at
   aktibidad?** Kalkulahin nang tapat; natutuklasan ng karamihan, sa unang pagsusuri, na mas mabigat sa output kaysa hinulaan.

2. **Anong tiyak na pamumuhunan sa telemetry ng kinalabasan ang ipinagpapaliban namin pabor sa mas mabilis at mas murang
   pagsubaybay ng output?** Pangalanan ang kongkretong halimbawa, instrumentasyon ng pagtanggap ng feature, tool sa pag-uugnay
   ng kinalabasan sa negosyo, at talakayin ang kailangan para talagang maitayo.

3. **Nakabuo na ba ang organisasyon ng tunay na pasensiya sa mas mabagal na puna ng telemetry ng kinalabasan, o patuloy bang
   hinihila kami ng presyon ng mabilis na resulta pabalik sa mas mabilis pero di-na-maaasahang sukatan ng output?** Maging tapat
   tungkol sa padrong ito sa kamakailang pag-uulat at pulong.

4. **Anong sukatan ng output o aktibidad sa kasalukuyang dashboard ang tunay na kandidato sa pagreretiro ngayong partikular na
   nalalapat dito ang argumento?** Tumukoy ng kahit isa, at talakayin ang ipapalit sa halip na mag-iwan ng puwang.

5. **Kung lubhang magbago sa susunod na taon ang vendor ng AI tool o ang kasalukuyang henerasyon ng AI coding assistant,
   tatayo pa ba ang programa ng sukatan?** Sinusubok nito kung talagang matibay ang pamumuhunan, itinayong permanenteng
   kakayahan, o reaksiyon lang sa kasalukuyang sitwasyon ng tool.

6. **Ano ang magiging hitsura kung lubos na mangako ang organisasyon sa argumento ng paksang ito, na tiyak na binabalanse ang
   pamumuhunan sa sukatan tungo sa kinalabasan sa halip na paunti-unti?** Iguhit ito nang kongkreto sa halip na abstrakto; ang
   agwat ng kasalukuyang kalagayan at ng pananaw na ito ang aktuwal na roadmap ng organisasyon sa pagtugon sa pagbabago.

## Pananaw ayon sa sektor

**Startup.** Ang maagang pagtayo ng telemetry ng kinalabasan, bago malalim na maugat na kaugalian ang sukatan ng output, ay tunay na
mas madali kaysa pagpapalit pagkatapos. Ang batang kompanyang nagtitibay ng AI coding assistance mula sa simula ay may tunay na
pagkakataong itayo ang programa na inuuna ang kinalabasan sa halip na kailangang kalasin ang umiiral na kulturang pinangingibabawan
ng output.

**Maliit na negosyo.** Ituon ang pamumuhunan sa iisang sukatan ng kinalabasan na pinakadirektang sumasalamin sa kaligtasan at paglago
(paksa 5.3), sa halip na subukin ang komprehensibong instrumentasyon sa bawat kategorya ng aklat. Tinatalo ng katamtaman at
nakatuong pamumuhunan sa telemetry ng kinalabasan ang komprehensibong dashboard ng output na partikular nang pinababa ng argumento
ng paksang ito.

**Malaking organisasyon.** Tunay at malaking pagbabago sa organisasyon sa ganitong lawak ang muling pagbabalanse, malamang
nangangailangan ng pagtangkilik ng ehekutibo at plano ng pamumuhunan sa ilang quarter. Ituring nang may parehong kaseryosohan ng
anumang ibang malaking pamumuhunan sa imprastruktura na saklaw ng aklat, at gamitin ang tiyak at kongkretong halimbawa ng paksa
7.1 at 7.3, paglobo ng sukatan at paglabnaw ng kalidad na mas maagang nahuli sana ng binalanseng dashboard, para buuin ang
panloob na kaso sa pamumuhunan.

**Pamahalaan.** Lalong bulnerable ang mga programang teknolohiya ng pamahalaang pangunahing sinusuri sa delivery at sukatan ng output
(feature na naipadala, ayon sa iskedyul) sa mismong pagdududang inilarawan ng paksa 5.3, at lalong pinatatalas ng argumento ng
paksang ito habang kumakalat ang pagtibay ng AI tool sa mas malawak na industriyang pinagkukunan at pinaghahambingan ng mga
ahensiya. Itayo ang telemetry ng kinalabasan na pangunahing batayan ng pag-uulat sa publiko at pagbibigay-katwiran sa badyet, na
inilalagay ang organisasyon sa unahan, hindi sa hulihan, ng pagbabago.

## Mga halimbawa

**Malaking organisasyon.** Nagsagawa ang pamunuan ng engineering ng isang kompanya ng software, na direktang udyok ng muntik nang
paglobo ng sukatan sa halimbawa sa financial technology ng paksa 7.1, ng buong audit ng ratio ng pamumuhunan sa sukatan at
natuklasang halos 70% ng puwang sa dashboard at pagsisikap sa instrumentasyon ay nakalaan sa sukatan ng output at aktibidad, na
katamtaman at di-pare-pareho lang ang pamumuhunan sa telemetry ng kinalabasan. Sa sumunod na taon, sadyang binalanse ng kompanya
ang ratio, na iniretiro ang ilang sukatan ng output na itinuring ng audit ng paksa 7.1 na pinakanalalantad at ipinuhunan ang
napalayang kapasidad sa instrumentasyon ng pagtanggap ng feature at kinalabasan sa negosyo (mga paksa 5.2, 5.3). Ang nagresultang
dashboard, na iniharap sa pulong ng lupon sa sumunod na taon, ay hayag na kinilala ng parehong dating mapagdudang kasapi ng lupon
na makabuluhang mas mapagkakatiwalaang batayan sa pagsusuri ng pamumuhunan sa engineering kaysa sa pinalitang bersiyong mabigat sa
output.

**Pamahalaan.** Pinagtibay ng isang pambansang ahensiya sa serbisyong digital, na bumubuo ng bagong programa ng sukatan mula sa wala
partikular dahil umani ng patuloy na pagdududa ng lehislatibo ang dating dashboard na pinangingibabawan ng output, ang prinsipyo
ng paksang ito bilang pambungad na desisyon sa disenyo: telemetry ng kinalabasan, oras ng paghihintay ng mamamayan, antas ng
pagkumpleto ng serbisyo, antas ng nakalulusot na depekto, ang magiging pangunahing batayan ng lahat ng pag-uulat sa publiko, na
ang sukatan ng output at delivery ay pinanatili lang na panloob na tool sa pagsusuri, hindi kailanman pangunahing ebidensiyang
inihaharap sa labas. Ang disenyong inuuna ang kinalabasan, sadyang itinayo dahil sa pagbabago ng generative AI na inilalarawan ng
bahaging ito, ay nagbigay sa pag-uulat ng ahensiya ng tibay at kredibilidad sa komite ng tagapangasiwa na hindi kailanman nakamit
ng naunang programang itinayo sa palagay ng sukatan ng output ng mas naunang henerasyon.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng tiyak na pangako sa telemetry ng kinalabasan ay programa ng sukatang nananatiling mapagkakatiwalaan at kapani-paniwala
sa kasalukuyang pagbabago sa teknolohiya at sa susunod pa, sa halip na kailangan ng isa pang malaking pag-overhaul sa susunod na
magiging mura ang output dahil sa hinaharap na teknolohiya. Ipinakikita ito nang kongkreto ng halimbawa ng kompanya ng software:
direktang inayos ng binalanseng dashboard ang kredibilidad na talagang isinapanganib ng naunang bersiyong mabigat sa output.

Ang kabuuang gastos ay ang pamumuhunan sa imprastruktura ng telemetry ng kinalabasan na inirerekomenda ng paksa, talagang malaki,
ilang quarter na gawa para sa malaking organisasyon, na itinitimbang laban sa matibay at pangmatagalang panganib ng programang
unti-unting nawawalan ng tiwala habang patuloy na nagiging mura ang output. Hindi ito gastos na hinihiling ng aklat na tanggapin
nang magaan; ito ang tuwiran at kailangang bunga ng pagseryoso sa pambungad na argumento ng paksa 1.3 gaya ng hinihiling ng huling
bahaging ito.

## Mga anti-pattern at patibong

- **Pagturing na paunti-unting pag-aayos lang ang kailangan ng pagbabagong ito sa halip na tunay na muling pagbabalanse:**
  minamaliit ang lawak ng pagbabagong ipinasok ng generative AI sa kahulugan ng sukatan ng output.
- **Pagdaragdag ng sukatan ng kinalabasan sa di-nabago at nangingibabaw pa ring hanay ng sukatan ng output:** lumilikha ng paglobo ng
  dashboard sa halip na tunay na muling pagbabalanse na iginigiit ng paksa.
- **Pagtayo ng pamumuhunan sa telemetry bilang reaksiyon sa tiyak na kasalukuyang AI tool sa halip na matibay na kakayahan:**
  iniiwang lantad ang organisasyon sa susunod na pagbabago sa parehong paraan.
- **Pagkabigong bumuo ng pasensiya sa mas mabagal na puna ng telemetry ng kinalabasan:** nanganganib na bumalik sa mas mabilis pero
  di-na-maaasahang sukatan ng output sa presyong magpakita ng mabilis na resulta.
- **Pagreretiro ng sukatan ng output nang walang tunay na pamalit na telemetry:** nag-iiwan ng puwang sa pagsukat sa halip na tunay na
  pagbuti.
- **Pagharap ng pagbabagong ito sa stakeholder na tugon lang sa AI tool sa halip na katuparan ng pambungad na prinsipyo ng aklat:**
  minamaliit ang tibay at pagiging pangkalahatan ng argumento.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Pinangingibabawan pa rin ng output ang dashboard, walang sadyang tugon sa pagbabagong inilalarawan ng
  bahaging ito.
- **Antas 2, Pagpapaunlad:** May naidagdag na sukatan ng kinalabasan, pero mabigat pa rin sa output ang kabuuang ratio at walang
  sadyang iniretiro.
- **Antas 3, Pag-iistandardisa:** Naisagawa ang sadyang audit at muling pagbabalanse tungo sa telemetry ng kinalabasan, iniretiro ang
  talagang lipas na sukatan ng output sa buong organisasyon.
- **Antas 4, Pamamahala:** Itinuturing na pangunahin at tuluy-tuloy na pamumuhunan sa engineering ang imprastruktura ng telemetry, at
  aktibong nililinang at pinoprotektahan ang pasensiya ng organisasyon sa mas mabagal na puna.
- **Antas 5, Pag-oorkestra:** Pinangungunahan ng telemetry ng kinalabasan ang programa ng sukatan bilang matibay at permanenteng
  prinsipyo sa disenyo, napatunayang matatag sa kasalukuyang pagbabago sa teknolohiya at hayag na itinayo para manatiling matatag
  sa anumang susunod.

## Mga ideyang pag-uusapan

1. Ano ang aktuwal na ratio ng pamumuhunan sa sukatan ng kinalabasan laban sa output?
2. Anong iisang sukatan ng output ang dapat iretiro ngayong quarter, at anong sukatan ng kinalabasan ang dapat pumalit?
3. Saan kami hinila kamakailan ng kawalang-pasensiya ng organisasyon pabalik sa mas mabilis pero di-gaanong mapagkakatiwalaang
   sukatan ng output?
4. Matibay ba ang pamumuhunan sa telemetry ng kinalabasan, o nakatali sa kasalukuyang sitwasyon ng AI tool?
5. Ano ang kailangan para lubos na mangako sa argumento ng paksang ito sa halip na paunti-unting mag-ayos?

## Mahahalagang punto

- Nagiging **kailangan, hindi lang mas gusto**, ang telemetry ng kinalabasan kapag ginawang mura ng generative AI ang output; ito
  ang pambungad na prinsipyo ng paksa 1.3, ngayon ay apurado.
- Ang mga sukatang **nakaligtas sa pagbabagong ito** ay ang binubuo ng aklat sa kabuuan: nakalulusot na depekto, pagtanggap,
  kinalabasan sa negosyo, pagiging maaasahan, at kagalingan.
- Sadyang **i-audit at balansehin ang ratio ng pamumuhunan sa sukatan**, na iniretiro ang talagang lipas na sukatan ng output sa
  halip na magdagdag lang sa tabi.
- Bumuo ng **pasensiya sa mas mabagal na puna ng telemetry ng kinalabasan**, at labanan ang hatak pabalik sa mas mabilis pero
  di-na-maaasahang sukatan ng output sa ilalim ng presyon.
- Itayo ang pamumuhunang ito bilang **matibay na kakayahan**, hiwalay sa anumang tiyak na AI tool o vendor, para maprotektahan ang
  programa laban sa hinaharap na pagbabago sa teknolohiya at sa kasalukuyan.

## Mga sanggunian at karagdagang babasahin

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (ang pundasyon ng pagsukat batay sa kinalabasan na pinagtatayuan ng buong aklat na ito, at ng
  pantapos na paksang ito ng Bahagi 7).
- *Lean Analytics*, by Alistair Croll and Benjamin Yoskovitz (ang pagkakaiba ng sukatang maaaring kilusan at sukatang pangporma na
  pinalalawak ng argumento ng paksang ito sa panahon ng AI).
- *The Innovator's Dilemma*, by Clayton M. Christensen (ang pangkalahatang padron ng mga naitatag na sukatan at gawi na nagiging
  pananagutan sa ilalim ng mapangwasak na pagbabago sa teknolohiya).
- *Measure What Matters*, by John Doerr (pagtatakda ng layuning nakatuon sa kinalabasan bilang pangunahing prinsipyo ng programa ng
  sukatan, ang modelong iginigiit ng paksa na dapat nang default, hindi eksepsiyon).
