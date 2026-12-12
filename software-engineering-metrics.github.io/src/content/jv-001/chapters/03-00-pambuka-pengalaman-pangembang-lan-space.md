# 3.0 Pambuka Bagian 3: Pengalaman Pangembang lan Kerangka SPACE

Bagian 2 ngukur pangiriman saka njaba: sepira cepet lan sepira aman kode obah liwat saluran. Bagian iki ngukur pengalaman wong-wong sing ngasilake kode kuwi, lan ana amarga set metrik pangiriman piyambak bisa katon apik banget dene manungsa ing mburine lagi kobong kesel, kelelep ing gangguan, utawa meneng-meneng ilang semangat. Organisasi sing mung nonton metrik DORA bisa nambah metrik kuwi sajrone setaun utawa rong taun kanthi mencet tim luwih atos, nganti attrition, kualitas ambruk, utawa burnout ngilangi kabeh kauntungan sekaligus. Bagian iki imbangane.

Pusate yaiku [kerangka SPACE](https://queue.acm.org/detail.cfm?id=3454124), dikembangake peneliti saka Microsoft, GitHub, lan Universitas Victoria khusus minangka koreksi marang kebiasaan industri ngukur produktivitas pangembang liwat siji proksi sing gampang diakali kaya baris kode utawa cacah commit. SPACE ngliputi limang dimensi: kepuasan lan kesejahteraan, kinerja, aktivitas, komunikasi lan kolaborasi, lan efisiensi lan alur. Disiplin inti kerangka, lan alesan bagian iki nganggep kanthi ketatan padha sing ditrapake Bagian 2 marang metrik alure dhewe, yaiku ora ana siji dimensi sing bisa dipercaya piyambak; nilai teka khusus saka nyekel kabeh lima ing pandelengan bebarengan, supaya tim ora bisa katon apik ing siji sumbu kanthi meneng-meneng ngrusak sumbu liyane.

Kanggo tim gedhe, metrik pengalaman pangembang njawab pitakon sing ora bisa dijawab DORA: apa kinerja pangiriman iki lestari, lan apa organisasi njaga wong-wong sing ngasilake. Organisasi enterprise sing ora nggatekake bagian iki cenderung nemokake regane liwat data attrition lan wawancara metu, suwe sawise karusakan kedadeyan; organisasi pamarentah, sing asring makarya ing sangisore watesan gaji sektor publik sing mbatesi kemampuan saingan mung nganggo kompensasi, duwe alesan sing luwih kuwat kanggo nganggep pengalaman pangembang minangka perkara kelas siji sing diatur kanthi aktif, dudu pikiran susulan.

## Topik ing bagian iki

- **3.1 Kerangka SPACE:** Limang dimensi bebarengan, kenapa ora ana siji sing bisa dipercaya piyambak, lan carane mbangun set metrik sing tenan imbang saka kuwi.
- **3.2 Metrik kepuasan lan kesejahteraan:** Ngukur kepenuhan, frustrasi, lan risiko burnout, dimensi sing ora bisa diamati langsung telemetri sistem apa wae.
- **3.3 Metrik kinerja lan proksi asil:** Dimensi sing paling gampang kecampur karo aktivitas, lan carane ngukur kontribusi asil sejati.
- **3.4 Metrik aktivitas lan watesane:** Cacah commit, baris kode, lan kenapa iki dimensi paling mbebayani yen diwenehi bobot kakehan.
- **3.5 Metrik komunikasi lan kolaborasi:** Kepriye informasi sejatine mili antarane wong lan tim, lan kaya apa pola sing sehat.
- **3.6 Efisiensi lan alur: deep work lan gangguan:** Nglindhungi wektu tanpa gangguan sing dibutuhake karya rekayasa sejati, lan ngukur gesekan sing ngrusak.
- **3.7 Survei pengalaman pangembang lan metrik DevEx:** Carane nglakokake survei sing ngasilake sinyal dipercaya tinimbang kontes popularitas, lan carane nggabungake karo data obyektif.

## Carane topik-topik iki gegandhengan

Topik 3.1 ngenalake kabeh limang dimensi SPACE bebarengan, lan topik 3.2 nganti 3.6 banjur nggawa saben dimensi giliran kanthi jero nyata, miturut urutan sing disajikake peneliti SPACE. Topik 3.7 nutup bagian karo mekanika praktis desain survei, amarga kepuasan, kinerja, lan kolaborasi kabeh gumantung sebagian marang data laporan dhewe (pembedaan instrumentasi-versus-laporan-dhewe topik 1.5 relevan langsung ing saindhenge bagian iki) lan survei sing dirancang ala ngrusak saben topik sadurunge.

Disiplin inti bagian iki, imbang ing antarane dimensi tinimbang kekuwatan ing siji, iku conto kerja paling cetha buku iki babagan prinsip asil-ngungkuli-output topik 1.3 sing ditrapake marang manungsa tinimbang saluran pangiriman. Aktivitas (topik 3.4) iku dimensi SPACE sing paling padha karo metrik output murni, lan bagian iki nganggep kanthi cara kuwi: migunani minangka siji input saka limang, mbebayani minangka sinyal mandhiri. Dibaca bareng Bagian 2, bagian iki ngrampungake gambaran sing ora bisa diwenehake DORA piyambak: ora mung apa piranti lunak dikirim kanthi cepet lan aman, nanging apa wong-wong sing ngirim bisa njaga kacepetan kuwi.
