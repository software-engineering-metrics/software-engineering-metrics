# 9.1 Glosarium

Definisi istilah lan akronim sing digunakake ing saindhenging buku. Saben entri nyebut topik ing ngendi istilah kuwi dienalake kanthi jero.

**Metrik aktivitas (activity metric).** Cacah gerakan rekayasa (commit, pull request, baris kode) sing ngukur volume, dudu nilai. Deleng topik 3.4.

**Bus factor.** Cacah wong sing kudu ora kasedhiya sadurunge sistem utawa potongan pengetahuan ora bisa dijaga. Bus factor siji iku risiko abot. Deleng topik 3.5.

**Change failure rate.** Persentase deployment sing nyebabake kegagalan produksi sing butuh remediasi. Salah siji saka papat metrik DORA. Deleng topik 2.10.

**Bagan kontrol (control chart).** Bagan sing nuduhake rentang variasi normal metrik ing wektu, digunakake kanggo mbedakake pergeseran sejati saka gangguan biasa. Deleng topik 1.6.

**Cycle time.** Pecahan internal lead time dadi tahap: coding, review, testing, lan deployment. Deleng topik 2.6.

**CVSS (Common Vulnerability Scoring System).** Skala standar kanggo ngukur keparahan kerentanan keamanan. Deleng topik 6.4.

**Kompleksitas siklomatik (cyclomatic complexity).** Cacah jalur mandhiri liwat aliran kontrol potongan kode, dienalake dening Thomas J. McCabe ing taun 1976. Deleng topik 4.1.

**DevEx (developer experience).** Pambingkaian sing luwih amba lan gegandhengan karo SPACE, diatur ing sakubenge loop umpan balik, beban kognitif, lan kahanan alur. Deleng topik 3.7.

**Frekuensi deployment (deployment frequency).** Sepira kerep tim kasil ngrilis menyang produksi. Salah siji saka papat metrik DORA. Deleng topik 2.10.

**Metrik DORA.** Papat metrik saka program DevOps Research and Assessment: frekuensi deployment, lead time for changes, change failure rate, lan failed deployment recovery time. Deleng topik 2.10.

**Error budget.** Kekurangan sing diidini antarane service level objective lan keandalan 100%, dianggep minangka sumber daya sing bisa dibelanjakake. Deleng topik 6.1.

**Cacat sing lolos (escaped defect).** Cacat sing tekan produksi lan mengaruhi pangguna nyata, beda karo sing kecekel ing review utawa tes. Deleng topik 5.1.

**FinOps.** Disiplin nggawa akuntabilitas finansial marang belanja infrastruktur cloud variabel. Deleng topik 5.4.

**Flow distribution.** Proporsi flow item sing rampung sing kalebu saben jinis flow item ing periode tartamtu. Deleng topik 2.3.

**Flow efficiency.** Rasio wektu karya aktif marang total wektu sing liwat kanggo potongan karya sing obah liwat pipeline pangiriman. Deleng topik 2.5.

**Flow Framework.** Model manajerial, digawe dening Mik Kersten, sing nganggep pangiriman piranti lunak minangka value stream lan ngukur nganggo papat jinis flow item lan limang metrik flow. Deleng topik 2.1.

**Flow item.** Unit karya Flow Framework: item fitur, cacat, risiko, utawa utang, diklasifikasi ing intake. Deleng topik 2.2.

**Flow load.** Total cacah flow item sing saiki aktif utawa nunggu ing value stream, jeneng Flow Framework kanggo work in process. Deleng topik 2.4.

**Flow time.** Total wektu sing liwat saka flow item mlebu value stream nganti dikirim, nyakup kabeh value stream tinimbang mung rekayasa. Deleng topik 2.4.

**Flow velocity.** Cacah flow item sing rampung ing periode tartamtu, ukuran throughput Flow Framework. Deleng topik 2.3.

**Hukum Goodhart (Goodhart's law).** Prinsip yen ukuran dadi target, mandheg dadi ukuran sing apik. Gagasan utama lan pangatur buku iki. Deleng topik 1.2.

**Metrik pager pengaman (guardrail metric).** Metrik lawan sing dipasangake sing ora kena mudhun nalika metrik sing diinsentifake saya apik, dirancang kanggo nangkep gaming. Deleng topik 1.2.

**Hotspot.** File utawa modul sing loro-lorone kerep diowahi (churn dhuwur) lan banget kompleks, diidentifikasi liwat analisis hotspot. Deleng topik 4.3.

**Lead time for changes.** Wektu saka commit pisanan owah-owahan kode nganti kasil deployment ing produksi. Salah siji saka papat metrik DORA. Deleng topik 2.10.

**Hukum Little (Little's law).** Bukti yen rata-rata cacah item ing antrean sing stabil padha karo rata-rata laju tekan dikali rata-rata wektu sing dienggo item ing sistem. Ditrapake kanggo pangiriman, work in process padha karo laju tekan dikali cycle time. Deleng topik 2.7.

**Wit metrik (metric tree).** Struktur sing nyambungake metrik asil tingkat paling dhuwur mudhun liwat pendorong menyang metrik operasional sing diduweni tim individu. Deleng topik 1.3.

**MTTA (mean time to acknowledge).** Wektu saka kabar insiden nganti ana wong sing njupuk tanggung jawab kanggo nanggapi. Deleng topik 6.2.

**MTTD (mean time to detect).** Wektu saka wiwitan insiden sejati nganti ana wong sing weruh kedadeyan. Deleng topik 6.2.

**MTTR (mean time to recovery / mean time to resolve).** Wektu kanggo mulihake layanan kanthi lengkap sawise kegagalan. Digunakake kanggo kegagalan sing disebabake deployment (topik 2.10) lan insiden umum (topik 6.2).

**Tes mutasi (mutation testing).** Teknik sing kanthi sengaja nglebokake cacat cilik lan buatan menyang kode kanggo mriksa apa test suite sejatine nangkep, minangka pelengkap cakupan. Deleng topik 4.2.

**Metrik lintang lor (north-star metric).** Siji ukuran sing paling apik nangkep nilai inti sing dikirim organisasi, ana ing pucuk wit metrik. Deleng topik 1.3.

**Telemetri asil (outcome telemetry).** Pangukuran asil nyata sing terus-terusan lan diinstrumentasi tinimbang aktivitas utawa output. Deleng topik 7.4.

**Percent complete and accurate (%C/A).** Persentase unit sing bisa diproses tim hilir tanpa butuh rework, saka value stream mapping Lean klasik. Deleng topik 2.8.

**Process time (PT).** Wektu karya langsung sing sejatine dienggo kanggo siji unit, beda karo wektu nunggu, saka value stream mapping Lean klasik. Deleng topik 2.8.

**Teori antrean (queueing theory).** Studi matematis babagan garis antrean, ditrapake kanggo pipeline pangiriman kanggo nerangake kepriye work in process, laju tekan, lan utilisasi ndorong wektu nunggu. Deleng topik 2.7.

**ROI (return on investment).** Bali finansial inisiatif relatif marang biayane, dibangun ing kene saka bukti biaya lan asil sing didokumentasi tinimbang asumsi. Deleng topik 5.5.

**Rolled throughput yield.** Angka percent complete and accurate saka saben tahap ing value stream sing dikali bareng, mbukak kepriye rework nambah ing pipeline pirang-pirang tahap. Deleng topik 2.8.

**SLI (service level indicator).** Sinyal kesehatan layanan sing diukur langsung, kayata latensi utawa laju kesalahan. Deleng topik 6.1.

**SLO (service level objective).** Rentang target kanggo service level indicator. Deleng topik 6.1.

**Kerangka SPACE (SPACE framework).** Kerangka lima dimensi kanggo produktivitas pangembang: Satisfaction and well-being, Performance, Activity, Communication and collaboration, lan Efficiency and flow. Deleng topik 3.1.

**SRE (site reliability engineering).** Disiplin, dipelopori ing Google, nrapake pendekatan rekayasa piranti lunak marang operasi lan keandalan. Deleng topik 6.1.

**Takt time.** Wektu maksimal sing bisa ditampa kanggo ngrampungake unit karya kanggo cocog kanthi resik karo panjaluk pelanggan, saka value stream mapping Lean klasik. Deleng topik 2.8.

**Utang teknis (technical debt).** Biaya sing nglumpuk saka dalan cendhak ing jaman biyen ing basis kode, metafora kanggo kompromi sing bisa diatur, dudu rahasia sing nggawe isin. Deleng topik 4.5.

**TCO (total cost of ownership).** Biaya lengkap inisiatif utawa sistem sajrone umure, kalebu pangreksan lan infrastruktur terus-terusan, dudu mung biaya ngarep. Deleng topik 5.5.

**Ekonomi unit (unit economics).** Biaya sing dinyatakake saben unit nilai bermakna sing dikirim (saben pelanggan, saben transaksi), tinimbang minangka total buram. Deleng topik 5.4.

**Utilisasi (utilization).** Proporsi kapasitas sumber daya sing kasedhiya sing lagi sibuk, diitung minangka laju tekan dibagi laju layanan. Wektu nunggu tuwuh kanthi landhep, dudu bertahap, nalika utilisasi nyedhaki kapasitas penuh. Deleng topik 2.7.

**Value stream.** Urutan aktivitas saka wiwitan nganti pungkasan sing ngowahi gagasan dadi nilai sing ditampa pelanggan, unit pangukuran Flow Framework. Deleng topik 2.1.

**Metrik vanity (vanity metric).** Metrik sing kanthi andal mundhak, katon nyengsemake, lan ora ngowahi keputusan apa wae. Deleng topik 1.1.

**Work in process (WIP).** Cacah item sing aktif digarap ing wektu apa wae ing tim utawa sistem. Deleng topik 2.5.
