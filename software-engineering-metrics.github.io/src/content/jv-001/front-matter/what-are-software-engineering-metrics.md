# Apa iku metrik rekayasa piranti lunak?

[Metrik rekayasa piranti lunak](https://en.wikipedia.org/wiki/Software_metric) yaiku ukuran kuantitatif sing digunakake kanggo ngevaluasi, nglacak, lan ngapikake kualitas, efisiensi, lan dampak proses, produk, lan tim pangembangan piranti lunak. Yen ditindakake kanthi apik, dadi piranti diagnostik sistemik: nemokake bottleneck operasional, mbenerake remediasi utang teknis, lan nyelarasake aktivitas rekayasa karo asil bisnis sing konkret. Yen ditindakake kanthi ala, ngowahi prilaku, ngrusak kapercayan, lan menehi ganjaran marang perkara sing salah.

Buku iki ana amarga umume tim njupuk metrik sadurunge mutusake metrik iku *kanggo* apa. Dashboard kebak kabeh sing gampang diitung, tim pimpinan wiwit takon "apa angka iki munggah utawa mudhun," lan sajrone sakuartal tim ngoptimalake angka tinimbang asil sing dimaksudake diwakili. Kegagalan kuwi duwe jeneng, [hukum Goodhart](https://en.wikipedia.org/wiki/Goodhart%27s_law): nalika ukuran dadi target, mandheg dadi ukuran sing apik. Saben topik ing buku iki ditulis kanthi hukum kuwi ngadeg ing mburine.

## Rong kerangka dhasar

Industri umume wis konvergen ing rong kerangka adhedhasar riset kanggo ngukur pangiriman rekayasa lan kesehatan tim.

**[Metrik DORA](https://dora.dev/guides/dora-metrics/)** (saka program DevOps Research and Assessment) ngukur throughput lan stabilitas sistem: frekuensi deployment, lead time for changes, change failure rate, lan failed deployment recovery time. Bagian 2 buku iki nutupi kabeh papat ing topik rujukan khusus, bareng Flow Framework sing digunakake kanggo ngatur metrik pangiriman lan alur luwih amba, amarga DORA apik ngukur mekanika pipeline nanging ora ngomong apa-apa babagan jinis nilai sing obah liwat pipeline.

**[Kerangka SPACE](https://queue.acm.org/detail.cfm?id=3454124)**, digawe dening peneliti ing Microsoft, GitHub, lan University of Victoria, ngimbangi throughput mentah karo pengalaman pangembang ing limang dimensi: kepuasan lan kesejahteraan, kinerja, aktivitas, komunikasi lan kolaborasi, lan efisiensi lan alur. Bagian 3 nutupi kanthi jero.

Ngluwihi rong kerangka iki, tim nglacak metrik lokal sing dikelompokake miturut domain: metrik kode lan kualitas (Bagian 4), metrik produk lan bisnis (Bagian 5), lan metrik keandalan, operasi, lan keamanan (Bagian 6). Bagian 7 mbahas pergeseran sing wis lagi mlaku: piranti AI generatif wis ndadekake output kode mentah meh gratis, tegese sawetara metrik sing diandelake industri iki sepuluh taun ora maneh nduweni makna kaya biyen.

## Kanggo sapa buku iki

Pamirsa utama yaiku wong sing milih apa sing diukur tim lan kenapa: pimpinan rekayasa, insinyur staff lan principal, tim platform lan DevOps, lan manajer program lan produk sing lagi mbangun dashboard utawa scorecard metrik kanggo pisanan, utawa ndandani sing wis wiwit ngowahi prilaku. Pamirsa kapindho yaiku insinyur apa wae sing kepengin ngerti kenapa organisasine nglacak apa sing dilacak, lan kepriye nolak yen metrik disalahgunakake.

## Carane maca

Miwiti ing kene, banjur waca [pambuka](introduction.md) kanggo ngerti kepriye buku diatur, utawa langsung menyang [dhaptar isi](table-of-contents.md). Saben topik ngadeg dhewe: nyatakake prinsip dhisik, menehi rekomendasi konkret, nyebutake kepriye metrik sing diliputi diakali, lan rampung karo model kematangan, pitakon kanggo dirembug, lan referensi. Sampeyan ora perlu maca buku saka awal nganti pungkasan kanggo nggunakake.
