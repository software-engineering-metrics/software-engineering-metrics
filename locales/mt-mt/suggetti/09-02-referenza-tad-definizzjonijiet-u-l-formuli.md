# 9.2 Referenza tad-definizzjonijiet u l-formuli tal-metriki

Kull formula mill-ktieb, miġbura f'post wieħed. Kull daħla ssemmi s-suġġett bid-diskussjoni sħiħa, inkluż ir-riskju ta' manipulazzjoni u l-garanzija tiegħu. Uża dan bħala tfittxija rapida, mhux bħala sostitut għas-suġġett innifsu.

## Metriki tal-fluss (Parti 2)

| Metrika | Formula | Suġġett |
| --- | --- | --- |
| Veloċità tal-fluss | Għadd ta' oġġetti tal-fluss kompluti għal kull unità ta' żmien | 2.3 |
| Distribuzzjoni tal-fluss | (Oġġetti kompluti ta' tip wieħed ta' oġġett tal-fluss) / (Total ta' oġġetti kompluti) x 100% | 2.3 |
| Ħin tal-fluss | Ħin minn meta oġġett tal-fluss jidħol fil-value stream sal-konsenja tiegħu | 2.4 |
| Tagħbija tal-fluss | Għadd ta' oġġetti tal-fluss li bħalissa huma attivi jew qed jistennew fil-value stream | 2.4 |
| Il-liġi ta' Little | Tagħbija tal-fluss (xogħol fil-proċess) = Rata ta' wasla x Ħin tal-fluss (cycle time) | 2.4, 2.7 |
| Effiċjenza tal-fluss | Ħin ta' xogħol attiv / Ħin totali li għadda x 100% | 2.5 |
| Cycle time | Somma tat-tul tal-istadji: kitba tal-kodiċi + ġbir + reviżjoni + test + deploy | 2.6 |
| Utilizzazzjoni | Rata ta' wasla / Rata ta' servizz | 2.7 |
| Perċentwal komplut u preċiż (%C/A) | (Unitajiet użabbli downstream mingħajr xogħol mill-ġdid) / (Total ta' unitajiet) x 100% | 2.8 |
| Rolled throughput yield | %C/A tal-istadju 1 x %C/A tal-istadju 2 x ... x %C/A tal-istadju N | 2.8 |
| Takt time | Ħin ta' xogħol disponibbli / Domanda tal-klijent f'dak il-perjodu | 2.8 |
| Ħin sal-ewwel reviżjoni | Ħin minn meta nfetaħ pull request sal-ewwel rispons sostantiv tar-reviżur | 2.9 |
| Deployment frequency | Għadd ta' deployments fil-produzzjoni b'suċċess għal kull unità ta' żmien | 2.10 |
| Lead time for changes | Ħin mill-ewwel commit sad-deployment b'suċċess fil-produzzjoni (irrapporta l-medjan u d-90 perċentil) | 2.10 |
| Change failure rate | (Deployments li jikkawżaw ħsara) / (Total ta' deployments) x 100% | 2.10 |
| Ħin ta' rkupru minn deployment fallut | Ħin mid-detezzjoni tal-ħsara sar-restawr ġenwin tas-servizz | 2.10 |

## Esperjenza tal-iżviluppatur (Parti 3)

| Metrika | Formula | Suġġett |
| --- | --- | --- |
| Ħin ta' konċentrazzjoni | Għadd u tul ta' blokok mhux interrotti ta' sagħtejn jew aktar fil-ġimgħa, mid-data tal-kalendarju | 3.6 |
| Rata ta' rispons | (Tweġibiet tal-istħarriġ riċevuti) / (Stediniet tal-istħarriġ mibgħuta) x 100% | 3.7 |

## Kodiċi u kwalità (Parti 4)

| Metrika | Formula | Suġġett |
| --- | --- | --- |
| Kumplessità ċiklomatika | Mogħdijiet indipendenti fil-fluss ta' kontroll (xfar − nodi + 2, skont McCabe) | 4.1 |
| Kopertura tat-testijiet | (Linji/friegħi eżegwiti mit-testijiet) / (Total ta' linji/friegħi) x 100% | 4.2 |
| Rata ta' qtil tal-mutanti | (Mutanti maqtula mis-suite tat-testijiet) / (Total ta' mutanti introdotti) x 100% | 4.2 |
| Code churn | Linji miżjuda + modifikati + imħassra għal kull fajl fuq tieqa taż-żmien | 4.3 |
| Punteġġ tal-hotspot | Churn x Kumplessità, ikklassifikat għal kull fajl | 4.3 |
| Spiża tad-dejn li jinġarr | Spiża kontinwa stmata li ma tiswix oġġett (xogħol relatat aktar bil-mod, riskju ogħla ta' difetti) | 4.5 |

## Prodott u negozju (Parti 5)

| Metrika | Formula | Suġġett |
| --- | --- | --- |
| Rata tal-ħarba tad-difetti | (Difetti maħruba ppeżati bis-severità) / (Unità ta' konsenja jew żmien) | 5.1 |
| Adozzjoni inizjali | (Utenti li ppruvaw il-feature mill-inqas darba) / (Udjenza fil-mira) x 100% | 5.2 |
| Adozzjoni miżmuma | (Utenti li għadhom jużaw il-feature wara N ġimgħat) / (Utenti li inizjalment ippruvawha) x 100% | 5.2 |
| Spiża tal-unità | Spiża totali (nies + infrastruttura + għodda) / Unità sinifikanti (klijent, tranżazzjoni) | 5.4 |
| ROI | (Benefiċċju totali − Spiża totali tas-sjieda) / Spiża totali tas-sjieda, ippreżentat bħala firxa | 5.5 |

## Affidabbiltà, operazzjonijiet, u sigurtà (Parti 6)

| Metrika | Formula | Suġġett |
| --- | --- | --- |
| Baġit tal-iżbalji | (1 − mira SLO) x Tieqa taż-żmien (eż., 0.1% ta' 30 jum ≈ 43 minuta) | 6.1 |
| Rata ta' ħruq tal-baġit tal-iżbalji | Baġit tal-iżbalji kkonsmat / Baġit tal-iżbalji allokat, fuq tieqa partikolari | 6.1 |
| MTTD | Ħin mill-bidu tal-inċident sad-detezzjoni | 6.2 |
| MTTA | Ħin min-notifika tal-inċident sar-rikonoxximent | 6.2 |
| MTTR (inċident) | Ħin mir-rikonoxximent sar-restawr ġenwin tas-servizz | 6.2 |
| Distribuzzjoni tal-pages on-call | Pages riċevuti għal kull individwu, fuq tieqa rolling (mhux medja tat-tim) | 6.3 |
| Ħin ta' rimedju tal-vulnerabbiltà | Ħin mill-iskoperta sar-rimedju ġenwin, segwit skont is-severità | 6.4 |

## Noti dwar l-użu ta' dawn il-formuli

- **Dejjem qabbel formula ta' veloċità jew output mal-garanzija tagħha** (suġġett 1.2): change failure rate ma' deployment frequency u lead time; rata tal-ħarba tad-difetti mal-veloċità tal-konsenja; il-ħruq tal-baġit tal-iżbalji mal-attività tad-deployment.
- **Uża medjani u perċentili, mhux medji, għal formuli bbażati fuq iż-żmien** (suġġett 1.6) sakemm formula b'mod espliċitu ma titlobx medja.
- **Kull formula teħtieġ sistema sors u metodu ta' ġbir dokumentati** (suġġett 1.5) flimkien mad-definizzjoni matematika tagħha; żewġ timijiet li jikkalkulaw l-istess formula minn sorsi differenti mhux se jipproduċu numri li jistgħu jitqabblu.
- **L-ippeżar bis-severità ma jintweriex b'mod espliċitu f'kull formula hawn fuq** iżda japplika kull fejn tidher "ppeżati bis-severità"; ara s-suġġett relevanti għall-iskema sħiħa ta' klassifikazzjoni.
