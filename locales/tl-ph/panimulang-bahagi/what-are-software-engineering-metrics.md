# Ano ang mga sukatan ng software engineering?

Ang [mga sukatan ng software engineering](https://en.wikipedia.org/wiki/Software_metric) ay kuwantitatibong sukat na ginagamit para suriin,
subaybayan, at pahusayin ang kalidad, kahusayan, at epekto ng mga proseso, produkto, at team sa pagbuo ng software. Kapag mahusay ang gawa,
kumikilos ang mga ito bilang sistemikong kasangkapan sa pagsusuri: inilalantad ang mga bara sa operasyon, binibigyang-katwiran ang pag-aayos ng
teknikal na utang, at iniaayon ang gawain sa engineering sa kongkretong kinalabasan sa negosyo. Kapag masama ang gawa, binabaluktot ang asal,
sinisira ang tiwala, at ginagantimpalaan ang mismong maling bagay.

Umiiral ang aklat na ito dahil inaabot ng karamihan ng team ang sukatan bago makapagpasya kung *para saan* ang sukatan. Napupuno ang dashboard
ng lahat ng madaling bilangin, nagsisimulang magtanong ang pamunuan ng "tumaas ba o bumaba ang numerong ito", at sa loob ng isang quarter
ino-optimize na ng team ang numero sa halip na ang kinalabasang dapat nitong katawanin. May pangalan ang pagkabigong iyon,
[batas ni Goodhart](https://en.wikipedia.org/wiki/Goodhart%27s_law): kapag naging target ang isang sukat, tumitigil itong maging mabuting sukat.
Isinulat ang bawat paksa ng aklat na may batas na iyon sa likuran.

## Ang dalawang pundasyong balangkas

Karamihan ng industriya ay nagkasundo na sa dalawang balangkas na may batayang pananaliksik para sa pagsukat ng delivery sa engineering at
kalusugan ng team.

Sinusukat ng **[mga sukatang DORA](https://dora.dev/guides/dora-metrics/)** (mula sa programang DevOps Research and Assessment) ang throughput at
katatagan ng sistema: deployment frequency, lead time for changes, change failure rate, at failed deployment recovery time. Saklaw ng Bahagi 2
ng aklat ang apat sa nakalaang paksang sanggunian, kasabay ng Flow Framework na ginagamit nito para isaayos ang mga sukatan ng delivery at daloy
nang mas malawak, dahil mahusay sumukat ang DORA ng mekanika ng pipeline pero walang sinasabi kung anong uri ng halaga ang dumadaan sa pipeline.

Binabalanse ng **[balangkas na SPACE](https://queue.acm.org/detail.cfm?id=3454124)**, likha ng mga mananaliksik sa Microsoft, GitHub, at
University of Victoria, ang payak na throughput sa karanasan ng developer sa limang dimensiyon: kasiyahan at kagalingan, pagganap, aktibidad,
komunikasyon at pakikipagtulungan, at kahusayan at daloy. Malalim itong tinatalakay ng Bahagi 3.

Lampas sa dalawang balangkas na ito, sinusubaybayan ng mga team ang mga lokal na sukatang pinagpangkat ayon sa domain: sukatan ng code at
kalidad (Bahagi 4), sukatan ng produkto at negosyo (Bahagi 5), at sukatan ng pagiging maaasahan, operasyon, at seguridad (Bahagi 6). Tinutugunan
ng Bahagi 7 ang pagbabagong nangyayari na: ginawang halos libre ng mga tool ng generative AI ang payak na output ng code, na nangangahulugang
ilang sukatang inaasahan ng industriya sa loob ng isang dekada ang hindi na nangangahulugan ng dati.

## Para kanino ito

Ang pangunahing tagapakinig ay ang mga pumipili ng sinusukat ng team at kung bakit: mga pinuno sa engineering, staff at principal na inhinyero,
mga platform at DevOps team, at mga program at product manager na bumubuo ng dashboard o scorecard ng sukatan sa unang pagkakataon, o nag-aayos
ng nagsimula nang bumaluktot ng asal. Ang pangalawa ay sinumang inhinyerong gustong maunawaan kung bakit sinusubaybayan ng organisasyon ang
sinusubaybayan, at kung paano tumutol kapag inaabuso ang sukatan.

## Paano ito basahin

Magsimula rito, saka basahin ang [panimula](introduction.md) para sa ayos ng aklat, o dumiretso sa [talaan ng nilalaman](table-of-contents.md).
Nakatayo nang mag-isa ang bawat paksa: inuuna ang mga prinsipyo, nagbibigay ng kongkretong rekomendasyon, pinangangalanan kung paano ginagi-game
ang saklaw nitong sukatan, at nagtatapos sa modelo ng pagkahinog, mga tanong na pag-uusapan, at mga sanggunian. Hindi kailangang basahin ang aklat
mula simula hanggang dulo para magamit.
