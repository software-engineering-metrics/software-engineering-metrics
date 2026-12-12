# Halimbawa: espesipikasyon ng dashboard para sa dashboard ng sukatan ng delivery

Napunang espesipikasyon ng dashboard, ayon sa
[paksa 8.1, Pagdidisenyo ng dashboard ng mga sukatan sa engineering](../mga-paksa/08-01-pagdidisenyo-ng-dashboard-ng-mga-sukatan-sa-engineering.md). Ang mahalaga
ay ang hugis: pinangalanang tagapakinig, kaunting tile, pamantayan ng tapat na biswalisasyon, at nakasaad na ritmo ng pag-refresh.

## Tagapakinig

Pamunuan sa engineering at ang platform team, sinusuri sa pulong ng delivery tuwing dalawang linggo. Hindi para sa ebalwasyon ng pagganap ng
indibidwal.

## Mga tile (ayon sa pagkakasunod ng pagpapakita)

1. **Deployment frequency**, huling 4 na linggo, bawat team. Line chart, lingguhang pangkat, nagsisimula sa zero ang axis.
2. **Lead time for changes**, median at ika-90 percentile, huling 4 na linggo. Bar chart na ipinakikita ang dalawang serye, hindi median lang.
3. **Change failure rate**, huling 4 na linggo, na naka-link mula sa tile ang napagkasunduang depinisyon ng team sa "pagpalya".
4. **Failed deployment recovery time**, median, huling 4 na linggo.
5. **Natitirang error budget**, kasalukuyang quarter, bawat serbisyo, sa porsiyento.

## Mga tuntunin sa biswalisasyon

- Ang bawat tsart ng takbo ay nagpapakita ng hindi bababa sa walong punto ng datos, hindi kailanman iisang larawan.
- Nagsisimula sa zero ang mga axis maliban kung may nakasaad na eksepsiyong nakadokumento sa tile.
- Naka-anota sa timeline ang deploy, insidente, at pista opisyal para maihiwalay ng mambabasa ang tunay na pagbabago sa ingay.
- Walang dalawang axis, walang 3-D na epekto, walang piniling saklaw ng petsa.

## Ritmo ng pag-refresh

Kada oras nagre-refresh ang mga tile na galing sa pipeline (deployment frequency, lead time). Nagre-refresh sa pagsara ng postmortem ang mga tile
na galing sa insidente (change failure rate, recovery time). Isinasaad ng dashboard ang sarili nitong oras ng huling pag-refresh.

## Sadyang hindi isinama ng dashboard na ito

Bilang ng commit ng indibidwal, bilang ng pull request ng indibidwal, at linya ng code. Mga sukatan ito ng aktibidad na may mahusay na
nakadokumentong kasaysayan ng pagka-game at ng pagsukat ng pagsisikap sa halip na kinalabasan (paksa 3.4).
