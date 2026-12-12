# 9.2 Rujukan definisi lan rumus metrik

Saben rumus saka buku, dikumpulake ing siji panggonan. Saben entri nyebut topik sing duwe pembahasan lengkap, kalebu risiko gaming lan pager pengamane. Gunakna iki minangka rujukan cepet, dudu panggantos topik dhewe.

## Metrik alur (Bagian 2)

| Metrik | Rumus | Topik |
| --- | --- | --- |
| Flow velocity | Cacah flow item sing rampung saben unit wektu | 2.3 |
| Flow distribution | (Item rampung saka siji jinis flow item) / (Total item rampung) x 100% | 2.3 |
| Flow time | Wektu saka flow item mlebu value stream nganti dikirim | 2.4 |
| Flow load | Cacah flow item sing saiki aktif utawa nunggu ing value stream | 2.4 |
| Hukum Little | Flow load (work in process) = Laju tekan x Flow time (cycle time) | 2.4, 2.7 |
| Flow efficiency | Wektu karya aktif / Total wektu sing liwat x 100% | 2.5 |
| Cycle time | Jumlah durasi tahap: coding + pickup + review + test + deploy | 2.6 |
| Utilisasi | Laju tekan / Laju layanan | 2.7 |
| Percent complete and accurate (%C/A) | (Unit sing bisa digunakake hilir tanpa rework) / (Total unit) x 100% | 2.8 |
| Rolled throughput yield | %C/A tahap 1 x %C/A tahap 2 x ... x %C/A tahap N | 2.8 |
| Takt time | Wektu kerja sing kasedhiya / Panjaluk pelanggan ing periode kuwi | 2.8 |
| Time to first review | Wektu saka pull request dibukak nganti tanggapan reviewer substantif pisanan | 2.9 |
| Frekuensi deployment | Cacah deployment produksi sing kasil saben unit wektu | 2.10 |
| Lead time for changes | Wektu saka commit pisanan nganti deployment produksi sing kasil (laporna median lan persentil kaping 90) | 2.10 |
| Change failure rate | (Deployment sing nyebabake kegagalan) / (Total deployment) x 100% | 2.10 |
| Failed deployment recovery time | Wektu saka kegagalan dideteksi nganti layanan sejatine pulih | 2.10 |

## Pengalaman pangembang (Bagian 3)

| Metrik | Rumus | Topik |
| --- | --- | --- |
| Focus time | Cacah lan durasi blok rong jam-plus tanpa gangguan saben minggu, saka data kalender | 3.6 |
| Response rate | (Tanggapan survei sing ditampa) / (Undhangan survei sing dikirim) x 100% | 3.7 |

## Kode lan kualitas (Bagian 4)

| Metrik | Rumus | Topik |
| --- | --- | --- |
| Kompleksitas siklomatik | Jalur mandhiri liwat aliran kontrol (edges − nodes + 2, miturut McCabe) | 4.1 |
| Cakupan tes | (Baris/cabang sing dieksekusi tes) / (Total baris/cabang) x 100% | 4.2 |
| Mutation kill rate | (Mutan sing dipateni test suite) / (Total mutan sing dienalake) x 100% | 4.2 |
| Code churn | Baris ditambah + diowahi + dibusak saben file ing jendela wektu | 4.3 |
| Hotspot score | Churn x Kompleksitas, diperingkat saben file | 4.3 |
| Debt carrying cost | Perkiraan biaya terus-terusan saka ora ndandani item (karya gegandhengan luwih alon, risiko cacat mundhak) | 4.5 |

## Produk lan bisnis (Bagian 5)

| Metrik | Rumus | Topik |
| --- | --- | --- |
| Escaped defect rate | (Cacat sing lolos kanthi bobot keparahan) / (Unit pangiriman utawa wektu) | 5.1 |
| Initial adoption | (Pangguna sing nyoba fitur paling ora sepisan) / (Pamirsa target) x 100% | 5.2 |
| Retained adoption | (Pangguna sing isih nggunakake fitur sawise N minggu) / (Pangguna sing wiwitane nyoba) x 100% | 5.2 |
| Unit cost | Total biaya (wong + infrastruktur + piranti) / Unit bermakna (pelanggan, transaksi) | 5.4 |
| ROI | (Total keuntungan − Total biaya kepemilikan) / Total biaya kepemilikan, dipresentasekake minangka rentang | 5.5 |

## Keandalan, operasi, lan keamanan (Bagian 6)

| Metrik | Rumus | Topik |
| --- | --- | --- |
| Error budget | (1 − target SLO) x Jendela wektu (contone, 0,1% saka 30 dina ≈ 43 menit) | 6.1 |
| Error budget burn rate | Error budget sing dikonsumsi / Error budget sing dialokasekake, ing jendela tartamtu | 6.1 |
| MTTD | Wektu saka wiwitan insiden nganti deteksi | 6.2 |
| MTTA | Wektu saka kabar insiden nganti pangakuan | 6.2 |
| MTTR (insiden) | Wektu saka pangakuan nganti layanan sejatine pulih | 6.2 |
| Distribusi page on-call | Page sing ditampa saben individu, ing jendela obah (dudu rata-rata tim) | 6.3 |
| Vulnerability time-to-remediate | Wektu saka panemuan nganti remediasi sejati, dilacak miturut keparahan | 6.4 |

## Cathetan babagan nggunakake rumus iki

- **Tansah pasangna rumus kacepetan utawa output karo pager pengamane** (topik 1.2): change failure rate karo frekuensi deployment lan lead time; escaped defect rate karo kacepetan pangiriman; error budget burn karo aktivitas deployment.
- **Gunakna median lan persentil, dudu rata-rata, kanggo rumus adhedhasar wektu** (topik 1.6) kajaba rumus kanthi eksplisit njaluk mean.
- **Saben rumus butuh sistem sumber lan cara pengumpulan sing didokumentasi** (topik 1.5) bareng definisi matematis; rong tim sing ngitung rumus padha saka sumber beda ora bakal ngasilake angka sing bisa dibandhingake.
- **Pembobotan keparahan ora ditampilake kanthi eksplisit ing saben rumus ing ndhuwur** nanging ditrapake ing ngendi wae "kanthi bobot keparahan" muncul; deleng topik sing gegandhengan kanggo skema klasifikasi lengkap.
