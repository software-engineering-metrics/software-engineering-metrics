# 6.0 Panimula sa Bahagi 6: Mga sukatan ng pagiging maaasahan, operasyon, at seguridad

Sinaklaw ng Bahagi 2 kung paano nakararating ang pagbabago mula commit hanggang production; sinasaklaw ng bahaging ito ang
nangyayari kapag tumatakbo na roon, nang walang hanggan, sa tunay na kalagayang hindi lubos na makokontrol ng team. Dito
sa mga sukatan ng pagiging maaasahan, operasyon, at seguridad humaharap ang mga pangako ng software engineering sa
tuluy-tuloy na realidad: hindi "nagtagumpay ba ang deploy na ito" kundi "patuloy bang gumagana ang sistemang ito,
gabi-gabi, sa ilalim ng karga, sa ilalim ng atake, at sa bigat ng rota sa on-call na kailangang mapanatili sa mga taon,
hindi lang para sa susunod na insidente".

Sumusunod sa sadyang pagkakasunod ang apat na paksa ng bahaging ito. Itinatatag ng mga service level indicator at
objective (paksa 6.1) ang bokabularyo at disiplina sa pagtatakda ng target na pinagbabatayan ng lahat ng iba pa sa bahagi.
Sinusukat ng mga sukatan ng insidente (paksa 6.2) ang nangyayari kapag hindi naabot ang target. Sinusukat ng mga sukatan ng
on-call at kapasidad (paksa 6.3) ang gastos sa tao at imprastruktura ng pagpapanatiling naaabot ang target. Pinalalawak ng
mga sukatan ng seguridad at kahinaan (paksa 6.4) ang parehong disiplina ng pagiging maaasahan sa naiiba pero malapit na
kaugnay na panganib: hindi "papalya ba ito nang mag-isa" kundi "may sadyang magpapapalya ba rito". Iisa ang ubod na
disiplina ng apat: pangalanan ang sukatan, pangalanan kung paano ito ni-game, at ipareha sa guardrail na humuhuli sa
paggi-game.

Sa malalaking team, dito sa mga sukatan ng bahaging ito nagiging kontraktuwal, at sa kontekstong pamahalaan minsan legal,
ang mga pangako ng engineering. Sumusulat ang malalaking organisasyon ng service level agreement laban sa mga sukatang
ipinakikilala ng paksa 6.1, na may tunay na parusang pinansiyal kapag hindi naabot; nagpapatakbo ang mga pamahalaan ng
kritikal na imprastrukturang pampubliko kung saan may bunga ang pagpalya sa pagiging maaasahan o seguridad na lampas sa
balance sheet ng iisang kompanya. Sineseryoso ng bahaging ito ang bigat na iyon mula simula hanggang dulo.

## Mga paksa sa bahaging ito

- **6.1 Mga service level indicator, objective, at error budget:** Ang bokabularyo at disiplina sa pagtatakda ng target na
  nasa ilalim ng buong site reliability engineering, at kung paano ginagawa ng error budget ang pagiging maaasahan na
  nagagastos at napamamahalaang resource sa halip na di-maaabot na ganap.
- **6.2 Mga sukatan ng insidente: pagtuklas, pagtugon, at pagbawi:** Pagsukat kung gaano kabilis napapansin, tinutugunan, at
  nalulutas ng organisasyon ang pagpalya, at ang disiplinang walang paninisi na nagpapanatiling tapat sa pagsukat.
- **6.3 Mga sukatan ng on-call, kapasidad, at kargang operasyonal:** Ang gastos sa tao at imprastruktura ng pagpapanatili ng
  pagiging maaasahan, at kung bakit ang di-mapananatiling pasanin sa on-call ay kalaunan lumilitaw mismo bilang problema sa
  pagiging maaasahan.
- **6.4 Mga sukatan ng seguridad at pamamahala ng kahinaan:** Pagpapalawak ng parehong disiplinado at may-guardrail na
  paraan sa panganib sa seguridad, mula pagtuklas ng kahinaan hanggang pag-aayos.

## Paano nagkakaugnay ang mga paksang ito

Itinatakda ng paksa 6.1 ang pundasyong pinagtatayuan ng bawat susunod na paksa sa bahagi: kung walang malinaw na service
level objective, walang pinagsasaluhang sanggunian para masukat ang "gaano kasama ang insidenteng ito" (paksa 6.2) at
"napananatili ba ang karga namin sa on-call" (paksa 6.3). Sa tunay na diwa, ang mga sukatan ng insidente ng paksa 6.2 ang
talaan ng paggastos ng error budget na ipinakikilala ng paksa 6.1; sinusukat ng paksa 6.3 ang kakayahang mapanatili ng
sistema ng taong responsable sa pananatili ng paggastos sa loob ng badyet; at inilalapat ng paksa 6.4 ang parehong pag-iisip
na target-at-badyet sa kalagayan sa seguridad na, kapag di-nasukat, karaniwang pinapansin lang bilang reaksiyon, matapos ang
insidente, sa halip na maagap.

Direktang kumokonekta ang bahaging ito pabalik sa Bahagi 2: ang change failure rate at failed deployment recovery time ng
DORA (parehong saklaw sa paksa 2.10) ay, ayon sa pagkakabanggit, nangungunang indikador at isang pagkakataon ng mga sukatan ng
insidente ng bahaging ito. Kumokonekta rin ito pasulong sa Bahagi 8, kung saan mabigat na kumukuha ang gabay sa dashboard at
pagkahinog ng programa sa modelo ng error budget ng bahaging ito bilang halimbawa ng paggawa sa abstraktong layunin
(pagiging maaasahan, seguridad) na kongkreto, nasusubaybayan, at di-ganap na target na talagang mapamamahalaan ng team
araw-araw.
