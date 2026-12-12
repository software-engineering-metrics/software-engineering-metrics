# 1.0 Pambuka Bagian 1: Dhasar Pangukuran

Sadurunge buku iki nyebutake siji metrik, buku kudu mangsuli pitakon sing luwih angel: pangukuran iku *kanggo* apa? Saben tim sing tau nggawe dashboard uga, sawijining wektu, tau nonton angka dadi apik nalika perkara sing kudune diwakili malah saya elek. Iku dudu kegagalan piranti. Iku asil sing bisa ditebak saka nglewati dhasar-dhasar sing dibahas ing bagian iki: kenapa sampeyan ngukur, apa sing kedadeyan marang metrik nalika wong ngerti yen metrik kuwi diawasi, carane nimbang asil ngungkuli aktivitas, sapa sing duwe angka lan definisine, saka ngendi data sing sejatine teka, lan carane maca sinyal sing akeh gangguan tanpa ngapusi awake dhewe.

Kanggo tim gedhe, dhasar-dhasar iki ora bisa dipilih maneh. Siji tim isih bisa slamet kanthi angka ad hoc sing dilirik manajer sepisan saben minggu. Organisasi kanthi atusan insinyur, puluhan dashboard, lan pimpinan sing nglaporake menyang ndhuwur ora bisa. Ing skala kuwi, metrik tanpa pemilik utawa definisi sing elek ora mung nyasarake siji tim, nanging nyasarake kabeh wong ing hilir sing percaya angka tanpa mriksa carane digawe, lan larang kanggo dibalekake yen prilaku wis adaptasi kanggo ngakali.

Organisasi perusahaan lan pamarentah ngrasakake iki paling kuat, amarga metrik ing kana asring nggawa akibat ngluwihi tim sing ngasilake: keputusan anggaran, laporan kinerja umum, temuan audit, lan kontrak vendor. Metrik sing katon kaya kamudhahan internal rekayasa bisa meneng-meneng dadi input kritis sing ora dipitakoni kanggo keputusan sing digawe wong sing ora tau weruh pipeline sing ngasilake. Nggawe dhasar sing bener yaiku sing nggawe bobot kuwi bisa ditanggung.

## Topik ing bagian iki

- **1.1 Kenapa ngukur rekayasa piranti lunak:** Alasan kanggo pangukuran, apa sing kudune ditindakake, lan bedane antarane ngukur kanggo sinau lan ngukur kanggo ngadili.
- **1.2 Hukum Goodhart lan psikologi metrik:** Gagasan tunggal sing nuntun saben topik liyane ing buku iki: ukuran sing dadi target ora dadi ukuran sing apik maneh, lan mekanisme psikologis sing nggawe ngakali meh ora bisa dihindari yen wong ngerti lagi diawasi.
- **1.3 Asil ngungkuli output: milih apa sing diukur:** Carane nimbang set metrik menyang asil tinimbang aktivitas, nganggo bedane klasik input/output/asil lan pola north-star.
- **1.4 Tata kelola lan kepemilikan metrik:** Sapa sing mutusake apa sing diukur, sapa sing duwe definisi, lan carane piagam metrik njaga dashboard sing saya gedhe ora dadi kekacauan tanpa tanggung jawab.
- **1.5 Sumber data lan instrumentasi:** Saka ngendi metrik rekayasa sejatine teka, instrumentasi tinimbang laporan dhewe, lan masalah kualitas data sing meneng-meneng ngrusak dashboard sadurunge ana sing ngerti.
- **1.6 Literasi statistik kanggo metrik rekayasa:** Pertimbangan statistik minimum sing dibutuhake tim kanggo maca metrik kanthi jujur: persentil tinimbang rata-rata, ukuran sampel, regresi menyang rata-rata, lan variabel pengganggu.

## Carane topik-topik iki gegandhengan

Enem topik iki dibangun kanthi urutan sing ketat. Topik 1.1 takon kenapa ngukur, sing penting amarga tim sing durung mangsuli bakal ngumpulake angka sing ora ditindakake. Topik 1.2 yaiku poros sing didadekake dhasar buku iki: yen sampeyan nampa yen ukuran apa wae bisa dadi target lan dijupuk kanthi ngakali, saben rekomendasi topik sabanjure mapan saka ngrancang nglawan risiko kuwi. Topik 1.3 ngowahi ati-ati kuwi dadi aturan positif: nimbang menyang asil, amarga iku kategori sing paling angel diakali kanthi murah. Topik 1.4 nggawe tata kelola konkret, topik 1.5 nggawe data konkret, lan topik 1.6 menehi pertimbangan statistik supaya ora kapusan gangguan sanajan tata kelola lan instrumentasi wis apik.

Kabeh ing hilir gumantung marang bagian iki. Metrik alur Bagian 2 lan metrik DORA, lan kerangka SPACE ing Bagian 3, kabeh, ing dasare, minangka conto kerja saka prinsip nimbang asil lan nyandhingake pager pengaman sing diaturake ing topik 1.2 lan 1.3. Pandhuan desain dashboard ing topik 8.1 nganggep model tata kelola saka topik 1.4. Lan model kematangan sing nutup saben topik ing buku iki, ing sangisoring limang tingkate, yaiku model kematangan kanggo disiplin sing dienalake bagian iki: ngukur kanthi temen-temen, lan mriksa gaweyan dhewe.
