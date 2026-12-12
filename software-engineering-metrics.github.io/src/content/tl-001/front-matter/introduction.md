# Panimula

Ang aklat na ito ay praktikal na gabay sa mahusay na pagsukat ng [software engineering](https://en.wikipedia.org/wiki/Software_engineering),
para sa mga team mula sa limang-taong startup hanggang sa libu-libong-inhinyerong malaking organisasyon o ahensiya ng pamahalaang nag-uulat
laban sa balangkas ng pagganap na itinakda ng batas. Umiiral ito dahil karamihan ng payo sa sukatan ay alinman sa buod ng balangkas na walang
detalyeng pang-operasyon, o listahan ng feature ng vendor ng tool. Sinusubok ng aklat na ito na huwag maging alinman: may paninindigan ito sa
dapat sukatin, hayag kung paano ginagi-game ang bawat sukatan, at praktikal kung paano patakbuhin ang programa ng sukatang pinagkakatiwalaan sa
halip na kinatatakutan ng team.

## Para kanino ito

Ang pangunahing tagapakinig ay ang mga pumipili ng sinusukat ng organisasyon: mga pinuno sa engineering, staff at principal na inhinyero, mga
platform at DevOps team, at mga program at product manager. Ang pangalawa ay sinumang inhinyerong gustong maunawaan ang pangangatwiran sa likod
ng dashboard na pinagagalaw sa kanila, at kung paano hamunin ang sukatang hindi na nagsisilbi sa layunin. Hindi kailangang basahin mula simula
hanggang dulo. Nakatayo nang mag-isa ang bawat paksa, inuuna ang mga prinsipyo, at nagtatapos sa praktikal na aral, modelo ng pagkahinog, at
mga sanggunian.

## Paano nakaayos ang aklat

Hinati ang aklat sa **mga bahagi** (buong numero) at **mga paksa** (desimal). Ipinakikilala ng paksang **N.0** ang bawat bahagi at
ipinaliliwanag kung paano nagkakaugnay ang mga paksa nito; malalim na tinatalakay ng mga paksang **N.1, N.2, …** ang bawat isa.

- **Bahagi 1, Mga pundasyon ng pagsukat:** bakit kailangang sumukat, batas ni Goodhart at ang sikolohiya ng paggi-game, pagpili ng kinalabasan
  kaysa output, pamamahala at pagmamay-ari, pinagkukunan ng datos, at kaalaman sa estadistikang kailangan ng bawat programa ng sukatan.
- **Bahagi 2, Mga sukatan ng daloy:** ang Flow Framework, mga flow item nito at limang sukatan ng daloy, cycle time, teorya ng pagpila,
  klasikong sukatan ng Lean value stream, sukatan ng pull request at code review, at ang balangkas na DORA bilang paksang sanggunian.
- **Bahagi 3, Karanasan ng developer at ang balangkas na SPACE:** ang balangkas na SPACE at limang dimensiyon nito, at paano magpatakbo ng survey
  sa karanasan ng developer nang hindi nagiging paligsahan sa kasikatan.
- **Bahagi 4, Mga sukatan ng code at kalidad:** kasalimuotan, test coverage at bisa, churn at hotspot, static analysis, teknikal na utang, at
  dokumentasyon.
- **Bahagi 5, Mga sukatan ng produkto at negosyo:** nakalulusot na depekto, pagtanggap ng feature, kinalabasan sa customer at negosyo, unit
  economics, at return on investment.
- **Bahagi 6, Mga sukatan ng pagiging maaasahan, operasyon, at seguridad:** SLI, SLO, at error budget, sukatan ng insidente, on-call at kapasidad,
  at sukatan ng seguridad at kahinaan.
- **Bahagi 7, Mga sukatan sa panahon ng AI:** ang pagbabago ng paradigma ng generative AI, paano sukatin ang pagbuong tinutulungan ng AI, ang
  panganib ng paglobo ng sukatan, at bakit nagiging pangunahing gabay ang telemetry ng kinalabasan habang nagiging mura ang output.
- **Bahagi 8, Pagbuo ng programa ng sukatan:** pagdidisenyo ng dashboard, bumuo laban sa bumili, paglulunsad nang hindi nagpapalaganap ng takot,
  modelo ng pagkahinog, at paunti-unting roadmap ng pagtibay.
- **Bahagi 9, Mga apendiks:** glosaryo, sanggunian ng depinisyon at pormula ng sukatan, checklist, template, sariling pagtatasa ng pagkahinog,
  mga sanggunian, at indeks.

## Mga gabay na prinsipyo

Walong prinsipyo ang gulugod ng aklat:

1. **Ang sukat na naging target ay tumitigil na maging mabuting sukat.** Magdisenyo laban sa batas ni Goodhart mula sa simula, hindi pagkatapos
   lumitaw ang pagbaluktot.
2. **Kinalabasan kaysa output kaysa aktibidad.** Timbangin ang bawat hanay ng sukatan tungo sa nagbago para sa customer o negosyo, hindi sa
   nilikha ng team o kung gaano ito kaabala.
3. **Kailangan ng guardrail ang bawat may-insentibong sukatan.** Ipareha ang bilis sa kalidad, ang throughput sa katatagan, at huwag kailanman
   habulin ang isang numero nang nag-iisa.
4. **Sukatin ang sistema, hindi tao.** Sinisira ng sukatang naninisi ng indibidwal ang tiwala at nag-aanyaya ng paggi-game; nag-aanyaya ng
   pagpapahusay ang sukatang naglalantad ng hadlang sa sistema.
5. **Mas piliin ang instrumentasyon kaysa sariling ulat kung makukuha, at sariling ulat kung hindi.** Galing sa pipeline ang bilang ng
   deployment; galing sa pagtatanong ang kasiyahan.
6. **Nagbibigay ng halaga ang sukatan o ireretiro ito.** Umuubos ng pansin ang bawat tile sa dashboard. Sadyang magtabas.
7. **Mas mahalaga ang depinisyon kaysa dashboard.** Gugugol ng mas maraming oras sa pagtatalo sa numero kaysa sa pagkilos dito ang dalawang
   team na magkaiba ang pagkalkula ng "lead time".
8. **Dahilan ang generative AI para muling magsuri, hindi lang magbagong-batayan.** Kapag mura na ang output, kailangan ng bagong guardrail, hindi
   lang bagong target, ang mga sukatang nakatayo sa dami ng output.

## Mga tumatawid na tema

Ang [batas ni Goodhart](https://en.wikipedia.org/wiki/Goodhart%27s_law) ang iisang temang dumadaloy sa bawat bahagi ng aklat, hindi lang sa paksa
1.2. Isinasaad ng bawat paksa ng pamilya ng sukatan kung paano ginagi-game ang saklaw nitong sukatan at anong guardrail ang nakahuhuli. Ang mga
obligasyon sa pag-uulat ng pamahalaan at malaking organisasyon, kung saan maaaring may bigat sa batas o kontrata ang sukatan, ay itinuturing na
input sa disenyo sa kabuuan, hindi pahabol na nakakulong sa isang paksa.

## Paano ito gamitin

Magtibay nang paunti-unti; huwag i-big-bang ang dashboard sa team na hindi pa nagkaroon nito. Magsimula kung saan pinakamasakit, gamitin ang
modelo ng pagkahinog ng bawat paksa para tapat na matukoy ang kinaroroonan, at hayaang iayos ng roadmap ng pagtibay (paksa 8.5) ang gawain.
Hindi pader ng tsart ang layunin. Organisasyon itong masasabi, gamit ang ebidensiya, kung gumagana ang ginagawa nito, at sapat na
nagtitiwala sa sariling numero para kilusan ang mga iyon.
