# Halimbawa: metrics charter para sa isang payments platform team

Napunang halimbawa ng metrics charter, ang uri ng isang-pahinang dokumentong inilalarawan sa
[paksa 1.4, Pamamahala at pagmamay-ari ng sukatan](../mga-paksa/01-04-pamamahala-at-pagmamay-ari-ng-mga-sukatan.md). Ang mahalaga ay ang hugis: nakasaad na
layunin, hayag na di-layunin, pinangalanang may-ari, at ritmo ng pagsusuri. Ang charter na ganito kaikli ay para basahin, hindi itambak.

- **Team:** Payments platform
- **May-ari:** Tagapamahala ng platform engineering
- **Sinusuri:** Quarterly, sa pagsusuri ng platform

## Layunin

Pinamamahalaan ng charter na ito ang mga sukatang sinusubaybayan ng payments platform team tungkol sa sariling delivery at pagiging maaasahan.
Umiiral ito para makita ng lahat, sa loob at labas ng team, kung ano ang sinusukat, bakit, at para saan ito hindi.

## Ano ang sinusubaybayan

| Sukatan | Pinagkukunan ng katotohanan | May-ari |
| --- | --- | --- |
| Deployment frequency | CI/CD pipeline | Pinuno ng platform |
| Lead time for changes | Git kasama ang deployment pipeline | Pinuno ng platform |
| Change failure rate | Tagasubaybay ng insidente, naka-tag ayon sa deploy | Pinuno sa on-call |
| Failed deployment recovery time | Tagasubaybay ng insidente | Pinuno sa on-call |
| P99 latency ng API (SLI) | Platform ng observability | Pinuno sa SRE |
| Burn ng error budget | Platform ng observability | Pinuno sa SRE |

## Mga di-layunin

Hindi kailanman ginagamit ang mga sukatang ito, nang mag-isa o magkakasama, para iranggo ang mga inhinyero, suriin ang pagganap, o ihambing ang
team na ito sa roadmap ng ibang team nang hindi inihahambing din ang saklaw, pagtatauhan, at pagkahinog ng sistema. Ang anumang gamit na labas sa
nakasaad na layunin ay nangangailangan ng pag-apruba ng direktor ng engineering at ng mismong team.

## Mga guardrail

Ipinareha sa guardrail ang bawat sukatan sa itaas na may insentibo. Binabantayan ang lead time for changes kasabay ng change failure rate, para
hindi mapahusay ng team ang numero ng bilis sa pagpapadala ng mas mapanganib na pagbabago. Binabantayan ang deployment frequency kasabay ng burn
ng error budget, sa parehong dahilan.

## Ritmo ng pagsusuri

Sinusuri ng team ang charter na ito bawat quarter. Kandidato sa pagreretiro ang sukatang walang binagong desisyon sa dalawang magkasunod na
quarter.
