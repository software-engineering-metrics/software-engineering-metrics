# 1.0 Panimula sa Bahagi 1: Mga Pundasyon ng Pagsukat

Bago pangalanan ng aklat na ito ang kahit isang sukatan, kailangan muna nitong sagutin ang
mas mahirap na tanong: *para saan* ba ang pagsukat? Bawat team na nakagawa na ng dashboard
ay nakakita rin, kalaunan, ng isang numerong gumaganda habang lumalala ang bagay na dapat
nitong kinakatawan. Hindi iyon pagkukulang ng kagamitan. Iyon ang inaasahang bunga ng
paglaktaw sa mga pundasyong sinasaklaw ng bahaging ito: kung bakit kayo sumusukat, ano
ang nangyayari sa isang sukatan kapag alam ng mga tao na binabantayan ito, paano bigyang
bigat ang kinalabasan kaysa sa aktibidad, sino ang may-ari ng numero at ng kahulugan nito,
saan talaga nanggagaling ang datos, at paano basahin ang maingay na senyales nang hindi
nalilinlang ang sarili.

Sa malalaking team, hindi na opsyonal ang mga pundasyong ito. Kaya ng isang team na
mabuhay sa isang pansamantalang numero na sinisilip ng manager isang beses sa isang
linggo. Hindi kaya iyon ng organisasyong may daan-daang inhinyero, dose-dosenang
dashboard, at pamunuang nag-uulat pataas. Sa ganoong lawak, ang sukatang walang may-ari o
malabo ang kahulugan ay hindi lang nanlilinlang sa isang team; nililinlang nito ang lahat
ng nasa ibaba na nagtitiwala sa numero nang hindi sinusuri kung paano ito binuo, at
magastos itong baguhin kapag nasanay na ang asal na i-game ito.

Pinakamatindi itong nararamdaman ng malalaking organisasyon at ng pamahalaan, dahil madalas
may bunga ang kanilang mga sukatan lampas sa team na gumagawa nito: mga desisyon sa badyet,
pampublikong ulat ng pagganap, mga natuklasan sa audit, at mga kontrata sa vendor. Ang
sukatang mukhang panloob na kaginhawahan ng engineering ay maaaring tahimik na maging
kritikal at hindi kinukuwestiyong batayan ng mga desisyon ng mga taong hindi kailanman
nakakita sa pipeline na lumikha nito. Ang pag-ayos sa mga pundasyon ang nagpapakaya sa
bigat na iyon.

## Mga paksa sa bahaging ito

- **1.1 Bakit susukatin ang software engineering:** Ang dahilan para sumukat, ano ang dapat
  nitong maisakatuparan, at ang pagkakaiba ng pagsukat para matuto at pagsukat para
  humusga.
- **1.2 Ang batas ni Goodhart at ang sikolohiya ng mga sukatan:** Ang iisang ideyang
  namamahala sa bawat ibang paksa sa aklat: ang sukatang nagiging target ay tumitigil na
  maging mabuting sukatan, at ang mga sikolohikal na mekanismong ginagawang halos di
  maiiwasan ang paggi-game kapag alam ng mga tao na binabantayan sila.
- **1.3 Kinalabasan kaysa output: pagpili ng susukatin:** Paano bigyang bigat ang mga
  sukatan patungo sa kinalabasan at hindi sa aktibidad, gamit ang klasikong pagkakaiba ng
  input, output, at outcome at ang padrong north-star.
- **1.4 Pamamahala at pagmamay-ari ng mga sukatan:** Sino ang nagpapasya kung ano ang
  susukatin, sino ang may-ari ng kahulugan, at paano pinipigilan ng metrics charter na
  maging walang pananagutang kalat ang lumalaking dashboard.
- **1.5 Mga pinagkukunan ng datos at instrumentasyon:** Saan talaga nanggagaling ang mga
  sukatan ng engineering, instrumentasyon laban sa sariling ulat, at ang mga problema sa
  kalidad ng datos na tahimik na nagpapawalang-bisa sa dashboard bago pa may makapansin.
- **1.6 Kaalamang estadistika para sa mga sukatan ng engineering:** Ang pinakamababang
  paghatol sa estadistika na kailangan ng team para tapat na mabasa ang sukatan:
  percentile laban sa average, laki ng sample, pagbalik sa gitna, at mga nakalilitong
  salik.

## Paano nagkakaugnay ang mga paksang ito

Mahigpit ang pagkakasunod-sunod ng anim na paksang ito. Tinatanong ng paksa 1.1 kung bakit
susukat, na mahalaga dahil ang team na hindi pa nakasagot nito ay mag-iipon ng mga
numerong walang kumikilos. Ang paksa 1.2 ang pihitang pinag-iikutan ng buong aklat: kapag
tinanggap ninyong anumang sukatan ay maaaring maging target at ma-game, ang rekomendasyon
ng bawat susunod na paksa ay sumusunod sa pagdisenyo laban sa panganib na iyon. Ginagawang
positibong patakaran ng paksa 1.3 ang pag-iingat na iyon: bigyang bigat ang kinalabasan,
dahil ito ang pinakamahirap i-game nang mura. Ginagawang kongkreto ng paksa 1.4 ang
pamamahala, ng paksa 1.5 ang datos, at binibigyan kayo ng paksa 1.6 ng paghatol sa
estadistika para hindi malinlang ng ingay kahit maayos na ang pamamahala at
instrumentasyon.

Nakasalalay sa bahaging ito ang lahat ng susunod. Ang mga sukatang flow at DORA sa Bahagi
2, at ang SPACE framework sa Bahagi 3, ay pawang mga halimbawa ng pagbibigay-bigat sa
kinalabasan at pagpapares ng guardrail na inilatag sa mga paksa 1.2 at 1.3. Ipinapalagay
ng gabay sa pagdisenyo ng dashboard sa paksa 8.1 ang modelo ng pamamahala mula sa paksa
1.4. At ang modelo ng pagkahinog na nagsasara sa bawat paksa ng aklat ay, sa ilalim ng
limang antas nito, modelo ng pagkahinog para sa mismong disiplinang ipinapakilala ng
bahaging ito: pagsukat nang seryoso, at pagsuri sa sariling gawa.
