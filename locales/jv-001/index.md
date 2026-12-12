# Metrik Rekayasa Piranti Lunak

Buku kerja babagan ngukur **rekayasa piranti lunak** kanthi apik: kepriye milih metrik sing nggambarake asil nyata tinimbang aktivitas, kerangka sing dadi dhasar buku iki (Flow Framework, kerangka SPACE, teori antrean, lan metrik DORA), kulawarga metrik sing penting, lan kepriye mbukak program metrik sing mbantu tim tuwuh tinimbang ngawasi.

Buku iki nutupi pangiriman lan alur, pengalaman pangembang, kode lan kualitas, asil produk lan bisnis, keandalan lan keamanan, lan kepriye AI generatif ngowahi makna angka-angka iki.

- **[Apa iku metrik rekayasa piranti lunak?](pambuka/apa-iku-metrik-rekayasa-piranti-lunak.md):** miwiti saka kene
- **[Pambuka](pambuka/pambuka.md):** buku iki apa lan kepriye maca
- **[Dhaptar isi](pambuka/dhaptar-isi.md):** dhaptar topik lengkap

## Carane maca buku iki

Bagian iku angka bulat; topik iku desimal. Topik **N.0** nggenalake saben bagian; **N.1, N.2, …** iku topik-topike. Bagian 9 nglumpukake lampiran (glosarium, rujukan rumus, daftar cek, cithakan, penilaian dhiri kematangan, referensi, lan indeks). Saben topik kulawarga metrik nyatakake prinsip, rekomendasi, kompromi, pandhangan miturut sektor, conto (perusahaan gedhe lan pamarentah), dasar bisnis (ROI/TCO), anti-pola, model kematangan, pitakon kanggo dirembug, lan referensi, lan nyebutake kepriye metrik diakali lan pager pengaman apa sing nangkep. Adopsi kanthi incremental; aja big-bang.

## Dhaptar isi

### Bagian 1: Dhasar Pangukuran
- [1.0 Pambuka](topik/01-00-dhasar-pangukuran.md)
- [1.1 Kenapa ngukur rekayasa piranti lunak](topik/01-01-kenapa-ngukur-rekayasa-piranti-lunak.md)
- [1.2 Hukum Goodhart lan psikologi metrik](topik/01-02-hukum-goodhart-lan-psikologi-metrik.md)
- [1.3 Asil ngungkuli output: milih apa sing diukur](topik/01-03-asil-ngungkuli-output.md)
- [1.4 Tata kelola lan kepemilikan metrik](topik/01-04-tata-kelola-lan-kepemilikan-metrik.md)
- [1.5 Sumber data lan instrumentasi](topik/01-05-sumber-data-lan-instrumentasi.md)
- [1.6 Literasi statistik kanggo metrik rekayasa](topik/01-06-literasi-statistik-kanggo-metrik-rekayasa.md)

### Bagian 2: Metrik Alur
- [2.0 Pambuka](topik/02-00-pambuka-metrik-alur.md)
- [2.1 Flow Framework](topik/02-01-flow-framework.md)
- [2.2 Flow item: fitur, cacat, risiko, lan utang](topik/02-02-flow-item-fitur-cacat-risiko-lan-utang.md)
- [2.3 Flow velocity lan flow distribution](topik/02-03-flow-velocity-lan-flow-distribution.md)
- [2.4 Flow time lan flow load](topik/02-04-flow-time-lan-flow-load.md)
- [2.5 Flow efficiency lan work in process](topik/02-05-flow-efficiency-lan-work-in-process.md)
- [2.6 Cycle time lan komponene](topik/02-06-cycle-time-lan-komponene.md)
- [2.7 Teori antrean](topik/02-07-teori-antrean.md)
- [2.8 Metrik aliran nilai Lean](topik/02-08-metrik-aliran-nilai-lean.md)
- [2.9 Metrik pull request lan code review](topik/02-09-metrik-pull-request-lan-code-review.md)
- [2.10 Kerangka metrik DORA](topik/02-10-kerangka-metrik-dora.md)

### Bagian 3: Pengalaman Pangembang lan Kerangka SPACE
- [3.0 Pambuka](topik/03-00-pambuka-pengalaman-pangembang-lan-space.md)
- [3.1 Kerangka SPACE](topik/03-01-kerangka-space.md)
- [3.2 Metrik kepuasan lan kesejahteraan](topik/03-02-metrik-kepuasan-lan-kesejahteraan.md)
- [3.3 Metrik kinerja lan proksi asil](topik/03-03-metrik-kinerja-lan-proksi-asil.md)
- [3.4 Metrik aktivitas lan watesane](topik/03-04-metrik-aktivitas-lan-watesane.md)
- [3.5 Metrik komunikasi lan kolaborasi](topik/03-05-metrik-komunikasi-lan-kolaborasi.md)
- [3.6 Efisiensi lan alur: deep work lan gangguan](topik/03-06-efisiensi-lan-alur-deep-work-lan-gangguan.md)
- [3.7 Survei pengalaman pangembang lan metrik DevEx](topik/03-07-survei-pengalaman-pangembang-lan-metrik-devex.md)

### Bagian 4: Metrik Kode lan Kualitas
- [4.0 Pambuka](topik/04-00-pambuka-metrik-kode-lan-kualitas.md)
- [4.1 Metrik kompleksitas kode](topik/04-01-metrik-kompleksitas-kode.md)
- [4.2 Cakupan tes lan efektivitas tes](topik/04-02-cakupan-tes-lan-efektivitas-tes.md)
- [4.3 Churn kode lan analisis hotspot](topik/04-03-churn-kode-lan-analisis-hotspot.md)
- [4.4 Analisis statis lan metrik code smell](topik/04-04-analisis-statis-lan-metrik-code-smell.md)
- [4.5 Pangukuran utang teknis](topik/04-05-pangukuran-utang-teknis.md)
- [4.6 Metrik dokumentasi lan pengetahuan](topik/04-06-metrik-dokumentasi-lan-pengetahuan.md)

### Bagian 5: Metrik Produk lan Bisnis
- [5.0 Pambuka](topik/05-00-pambuka-metrik-produk-lan-bisnis.md)
- [5.1 Laju cacat sing lolos lan kualitas sing lolos](topik/05-01-laju-cacat-sing-lolos-lan-kualitas-sing-lolos.md)
- [5.2 Metrik adopsi lan panggunaan fitur](topik/05-02-metrik-adopsi-lan-panggunaan-fitur.md)
- [5.3 Metrik asil pelanggan lan bisnis](topik/05-03-metrik-asil-pelanggan-lan-bisnis.md)
- [5.4 Biaya lan ekonomi unit rekayasa](topik/05-04-biaya-lan-ekonomi-unit-rekayasa.md)
- [5.5 Bali investasi kanggo inisiatif rekayasa](topik/05-05-bali-investasi-kanggo-inisiatif-rekayasa.md)

### Bagian 6: Metrik Keandalan, Operasi, lan Keamanan
- [6.0 Pambuka](topik/06-00-pambuka-metrik-keandalan-operasi-lan-keamanan.md)
- [6.1 Service level indicator, objective, lan error budget](topik/06-01-service-level-indicator-objective-lan-error-budget.md)
- [6.2 Metrik insiden: deteksi, tanggapan, lan pemulihan](topik/06-02-metrik-insiden-deteksi-tanggapan-lan-pemulihan.md)
- [6.3 Metrik on-call, kapasitas, lan beban operasional](topik/06-03-metrik-on-call-kapasitas-lan-beban-operasional.md)
- [6.4 Metrik manajemen keamanan lan kerentanan](topik/06-04-metrik-manajemen-keamanan-lan-kerentanan.md)

### Bagian 7: Metrik ing Jaman AI
- [7.0 Pambuka](topik/07-00-pambuka-metrik-ing-jaman-ai.md)
- [7.1 Pergeseran paradigma AI generatif](topik/07-01-pergeseran-paradigma-ai-generatif.md)
- [7.2 Ngukur pangembangan piranti lunak sing dibantu AI](topik/07-02-ngukur-pangembangan-piranti-lunak-sing-dibantu-ai.md)
- [7.3 Risiko inflasi metrik lan pengenceran kualitas](topik/07-03-risiko-inflasi-metrik-lan-pengenceran-kualitas.md)
- [7.4 Telemetri asil minangka lintang lor anyar](topik/07-04-telemetri-asil-minangka-lintang-lor-anyar.md)

### Bagian 8: Mbangun Program Metrik
- [8.0 Pambuka](topik/08-00-pambuka-mbangun-program-metrik.md)
- [8.1 Ngrancang dashboard metrik rekayasa](topik/08-01-ngrancang-dashboard-metrik-rekayasa.md)
- [8.2 Lanskap piranti: bangun versus tuku](topik/08-02-lanskap-piranti-bangun-versus-tuku.md)
- [8.3 Ngluncurake metrik tanpa nuwuhake rasa wedi](topik/08-03-ngluncurake-metrik-tanpa-nuwuhake-rasa-wedi.md)
- [8.4 Model kematangan kanggo program metrik rekayasa](topik/08-04-model-kematangan-kanggo-program-metrik-rekayasa.md)
- [8.5 Peta dalan adopsi incremental](topik/08-05-peta-dalan-adopsi-incremental.md)

### Bagian 9: Lampiran
- [9.0 Lampiran](topik/09-00-lampiran.md)
- [9.1 Glosarium](topik/09-01-glosarium.md)
- [9.2 Rujukan definisi lan rumus metrik](topik/09-02-rujukan-definisi-lan-rumus-metrik.md)
- [9.3 Daftar cek](topik/09-03-daftar-cek.md)
- [9.4 Cithakan](topik/09-04-cithakan.md)
- [9.5 Penilaian dhiri kematangan](topik/09-05-penilaian-dhiri-kematangan.md)
- [9.6 Referensi lan bacaan luwih lengkap](topik/09-06-referensi-lan-bacaan-luwih-lengkap.md)
- [9.7 Indeks](topik/09-07-indeks.md)

## Tema nyilang topik

[Hukum Goodhart](https://en.wikipedia.org/wiki/Goodhart%27s_law) ngatur saben topik: ukuran sing dadi target mandheg dadi ukuran sing apik, mula saben kulawarga metrik ing kene teka karo vektor gaming lan pager pengamane. Asil dibobot ngungkuli output lan aktivitas ing saindhenging buku. Kewajiban pelaporan pamarentah lan perusahaan dianggep minangka input desain, dudu pikiran sing mburi, lan pergeseran menyang AI generatif dianggep minangka alesan kanggo mriksa maneh makna metrik iki, dudu mung kolom anyar ing dashboard.

## Ngluwihi topik-topik

- **[Conto](conto/ringkesan.md):** conto cilik lan konkret saka gagasan buku iki sing digunakake.
- **[Babagan proyek iki](proyek/ringkesan.md):** kepriye buku iki dibangun, dipriksa, lan diterbitake.
- **[Nyumbang](sumbangan/ringkesan.md):** kepriye mbantu, lan aturan gaya omah.
