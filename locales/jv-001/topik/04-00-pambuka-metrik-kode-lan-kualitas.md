# 4.0 Pambuka Bagian 4: Metrik Kode lan Kualitas

Bagian 2 lan 3 ngukur kepriye karya obah lan kepriye kaanan wong-wong sing ngasilake. Bagian iki ngalih menyang artefak dhewe: kode, lan apa sing bisa lan ora bisa diandharake metrik babagan kualitase. Metrik kualitas kode duwe sejarah paling dawa ing antarane kulawarga metrik ing buku iki, cyclomatic complexity wiwit taun 1976, lan sejarah penyalahgunaan paling dawa sing nyesuaike. Bagian iki nganggep sejarah kuwi kanthi serius: saben topik nyebutake sinyal sing tenan migunani bebarengan karo cara spesifik lan didokumentasi apik sinyal kuwi diakali sanalika dadi target.

Benang merah sing nyambungake enem topik iki yaiku ora ana siji metrik kode sing nyekel kualitas piyambak, lan sawetara sing paling populer aktif nyasarake yen dikejar kanthi kapisah. Persentase cakupan tes sing dhuwur bisa urip bareng karo tes sing ora verifikasi apa-apa sing bermakna. Skor kompleksitas sing kurang bisa urip bareng karo kode sing sacara teknis prasaja nanging sacara konseptual ora koheren. Saben topik bagian iki masangake metrik judhule karo pamriksa pelengkap sing nyekel titik butane sing spesifik: kompleksitas karo konteks pangreksan, cakupan karo mutation testing, churn karo analisis hotspot, analisis statis karo pertimbangan manungsa, lan utang teknis karo remediasi sing diprioritasake tinimbang backlog sing tuwuh terus lan ora dipeduli.

Kanggo tim gedhe, metrik kode lan kualitas iku sing ndadekake bisa ngatur basis kode sing kegedhen kanggo disekel siji wong ing sirahe. Tim limang wong bisa ngandelake pengetahuan tacit bareng babagan bagean sistem endi sing rapuh; organisasi limang atus insinyur sing ngliputi puluhan layanan butuh sinyal sing diinstrumentasi kanggo nemokake kerapuhan kuwi kanthi sistematis. Organisasi enterprise lan pamarentah, sing asring nggawa basis kode sing diukur nganggo dasawarsa tinimbang taun, gumantung marang metrik bagian iki kanggo prioritas ing ngendi investasi pangreksan winates bakal nindakake paling akeh apik.

## Topik ing bagian iki

- **4.1 Metrik kompleksitas kode:** Cyclomatic complexity lan sedulure, apa sing sejatine diprediksi, lan risiko pangakalan sing didokumentasi apik.
- **4.2 Cakupan tes lan efektivitas tes:** Kenapa persentase cakupan piyambak ngandhani luwih sithik tinimbang sing katon, lan kepriye mutation testing nutup celah.
- **4.3 Churn kode lan analisis hotspot:** Nemokake bagean cilik lan spesifik saka basis kode sing tanggung jawab marang bagean ora proporsional saka cacat lan biaya pangreksan.
- **4.4 Analisis statis lan metrik code smell:** Sinyal kualitas kode otomatis, nilai sejatine, lan watesane marang pertimbangan manungsa.
- **4.5 Pangukuran utang teknis:** Ngowahi tanggungan sing ora katon lan dirembug sacara ora resmi dadi portofolio sing katon, diprioritasake, lan bisa diatur.
- **4.6 Metrik dokumentasi lan pengetahuan:** Ngukur apa dokumentasi sejatine mbantu, ora mung apa ana.

## Carane topik-topik iki gegandhengan

Enem topik iki dibangun saka unit kode paling cilik menyang njaba. Topik 4.1 miwiti ing tingkat fungsi utawa metode tunggal; topik 4.2 takon apa tes sejatine verifikasi prilaku unit kuwi; topik 4.3 zoom metu kanggo nemokake file lan modul endi ing sak basis kode sing pantes diwenehi perhatian dhisik; topik 4.4 nambah lapisan piranti otomatis sing mindai kabeh kuwi terus-terusan; topik 4.5 ngowahi temuan sing diklumpukake saka kabeh papat dadi backlog sing diatur lan diprioritasake tinimbang kuwatir sing nyebar lan ora ditangani; lan topik 4.6 nutup bagian kanthi ngukur apa pengetahuan sing dibutuhake kanggo njaga kabeh iki kanthi aman sejatine didokumentasi lan bisa ditemokake.

Bagian iki nyambung langsung bali menyang metrik stabilitas Bagian 2: change failure rate (topik 2.10) iku, sacara umum, akibat hilir saka kualitas kode sing diukur bagian iki ing hulu. Uga nyambung maju menyang metrik produk Bagian 5, amarga cacat sing lolos (topik 5.1) asring bisa dilacak menyang persis hotspot kompleksitas lan celah cakupan sing dibangun bagian iki kanggo mbukak sadurunge tekan produksi babar pisan.
