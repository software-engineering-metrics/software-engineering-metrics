# Eżempju: karta tal-metriki għal tim tal-pjattaforma tal-pagamenti

Eżempju maħdum ta' karta tal-metriki, it-tip ta' dokument ta' paġna waħda deskritt fis-[suġġett 1.4, Governanza u sjieda tal-metriki](../chapters/01-04-governanza-u-sjieda-tal-metriki.md). L-iskop huwa l-forma: skop iddikjarat, dak li mhux l-iskop b'mod espliċitu, sidien imsemmija, u kadenza ta' reviżjoni. Karta qasira daqshekk hija maħsuba biex tinqara, mhux tiġi arkivjata.

- **Tim:** Pjattaforma tal-pagamenti
- **Sid:** Maniġer tal-inġinerija tal-pjattaforma
- **Riveduta:** Kull tliet xhur, fir-reviżjoni tal-pjattaforma

## Skop

Din il-karta tiggverna l-metriki li t-tim tal-pjattaforma tal-pagamenti jsegwi dwar il-konsenja u l-affidabbiltà tiegħu stess. Teżisti sabiex kulħadd, ġewwa u barra t-tim, ikun jista' jara x'jiġi mkejjel, għaliex, u għalxiex mhuwiex.

## X'insegwu

| Metrika | Sors tal-verità | Sid |
| --- | --- | --- |
| Deployment frequency | CI/CD pipeline | Mexxej tal-pjattaforma |
| Lead time for changes | Git flimkien mal-pipeline tad-deployment | Mexxej tal-pjattaforma |
| Change failure rate | Traċċar tal-inċidenti, ittikkettat skont id-deploy | Mexxej on-call |
| Ħin ta' rkupru minn deployment fallut | Traċċar tal-inċidenti | Mexxej on-call |
| Latency P99 tal-API (SLI) | Pjattaforma tal-osservabbiltà | Mexxej SRE |
| Ħruq tal-baġit tal-iżbalji | Pjattaforma tal-osservabbiltà | Mexxej SRE |

## Dak li mhux l-iskop

Dawn il-metriki qatt ma jintużaw, individwalment jew flimkien, biex jikklassifikaw l-inġiniera, jevalwaw ir-reviżjonijiet tal-prestazzjoni, jew iqabblu dan it-tim mal-pjan direzzjonali ta' tim ieħor mingħajr ma jitqabblu wkoll l-ambitu, il-persunal, u l-maturità tas-sistema. Kwalunkwe użu barra l-iskop iddikjarat hawn fuq jeħtieġ approvazzjoni mid-direttur tal-inġinerija u mit-tim innifsu.

## Garanziji

Kull metrika hawn fuq li ġġorr inċentiv hija mqabbla ma' garanzija. Lead time for changes jiġi osservat flimkien ma' change failure rate, sabiex tim ma jkunx jista' jtejjeb in-numru tal-veloċità tiegħu billi jirrilaxxa bidliet aktar riskjużi. Deployment frequency tiġi osservata flimkien mal-ħruq tal-baġit tal-iżbalji, għall-istess raġuni.

## Kadenza ta' reviżjoni

It-tim jirrevedi din il-karta kull tliet xhur. Metrika li ma biddlitx deċiżjoni f'żewġ kwarti konsekuttivi hija kandidata għall-irtirar.
