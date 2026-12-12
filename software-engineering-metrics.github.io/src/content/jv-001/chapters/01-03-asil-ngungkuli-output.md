# 1.3 Asil ngungkuli output: milih apa sing diukur

## Ringkesan lan motivasi

Saben metrik rekayasa tiba ing salah siji saka telung kategori, lan mbingungake kuwi minangka mode kegagalan nomer loro sing paling umum ing buku iki, sawise ora nggatekake [hukum Goodhart](https://en.wikipedia.org/wiki/Goodhart%27s_law) babar pisan. **Metrik input** ngukur upaya sing dientekake: jam insinyur, dolar sing dipasang, story point sing dijanjekake. **Metrik output** ngukur apa sing diasilake sistem: fitur sing dikirim, pull request sing digabung, tiket sing ditutup. **Metrik asil** ngukur owah-owahan sing bener-bener penting: revenue sing dipertahanake, insiden sing dihindari, wektu sing disimpen kanggo pangguna. Tim cenderung menyang input lan output amarga gampang diitung lan sakabehe ing kontrol tim. Nilai, meh tansah, manggon ing asil, sing luwih alon muncul, luwih rame diukur, lan luwih angel diatributake menyang karya tim siji.

Topik iki bab nolak tarikan kuwi kanthi sengaja. Dashboard sing dibangun kabeh saka input lan output bisa katon sibuk banget nalika ora ngasilake nilai nyata babar pisan: tim bisa ngirim puluhan fitur sing ora digunakake wong, nutup atusan tiket sing dibukak maneh seminggu mengko, utawa nggayuh saben estimasi story point nalika asil nyata produk, retensi, kepuasan, revenue, tetep rata utawa mudhun. Ora ana saka kesibukan kuwi katon minangka masalah ing dashboard output-wae, amarga dashboard output-wae ora dibangun kanggo ndeleng.

Ing skala perusahaan lan pamarentah, pembedaan iki nemtokake apa pimpinan bisa mbedakake tim sing produktif lan tim sing mung aktif. Divisi bisa nampilake angka output sing apik pirang-pirang taun, fitur sing dikirim, sprint sing ditutup, nalika asil sing bener-bener dipedulekake pendana utawa legislatif, revenue sing dipertahanake, wektu tunggu warga sing suda, meneng-meneng terkikis ing sangisore. "Kita ngirim roadmap" dudu pratelan sing padha karo "roadmap nggawe kahanan luwih apik," lan mung set metrik sing dibobot asil sing bisa mbedakake loro kuwi.

## Prinsip utama

- **Input lan output iku proksi; asil iku perkara dhewe.** Bobot set metrik sampeyan menyang asil ing ngendi wae sampeyan bisa nggayuh.
- **Gampang diukur dudu alasan kanggo ngukur sawijining perkara.** Perkara paling gampang diitung biasane input lan output, ora amarga paling penting nanging amarga gampang ditangkep sacara mekanis.
- **Atribusi dadi saya angel nalika sampeyan nuju asil.** Tampa trade-off kuwi kanthi sengaja tinimbang mundur menyang output amarga asil luwih angel diatributake.
- **Tim bisa ngontrol input lan output nanging mung bisa mengaruhi asil.** Rancang akuntabilitas kanthi cocok: tanggung jawabake tim kanggo apa sing bener-bener bisa dikontrol, lan lacak asil minangka sinyal bareng lintas tim.
- **Siji asil north-star, kanthi set cilik pendorong, ngalahake tembok ubin output.** Jangkauan kudu teka saka struktur, dudu saka volume dashboard.

## Rekomendasi

### Klasifikasikake saben metrik sadurunge diadopsi

Kanggo metrik calon apa wae, takon endi saka telung kategori sing dadi bagiane. "Pull request sing digabung saben minggu" iku output. "Persentase pull request sing digabung sing nyebabake insiden produksi sajrone seminggu" luwih cedhak karo asil, amarga ngukur akibat tinimbang volume. Klasifikasi iki mung butuh telung puluh detik lan kudu wajib sadurunge metrik ditambahake menyang dashboard tim utawa organisasi apa wae, amarga iku cara paling cepet kanggo nangkep dashboard sing meneng-meneng kebak output sing gampang diitung nalika percaya ngukur nilai.

### Bangun wit metrik ing sangisor siji asil

Aja nglacak dhaptar flat. Atur metrik minangka **wit metrik** (kadhang diarani wit KPI): metrik asil ndhuwur dipecah dadi pendorong sing nyumbang sacara kausal utawa matematis, nganti ukuran output lan input operasional sing bener-bener diduweni tim individu. Nalika asil ndhuwur obah, wit ngandhani pendorong tingkat ngisor endi sing kudu diselidiki, ngowahi "angka mudhun" dadi "langkah tartamtu iki ing pipeline yaiku panyebabe." Jenengi siji **metrik north-star** ing pucuk ing ngendi wae domain sampeyan ndhukung: ukuran sing paling apik nangkep nilai sing dikirim, frekuensi deployment dipasangake karo tingkat kegagalan owah-owahan kanggo tim platform, utawa panggunaan aktif mingguan fitur inti kanggo tim produk.

### Bobot asil ing review, ora mung ing dashboard

Wit metrik mung apik kaya carane digunakake ing praktik. Ing review sprint, review bisnis kuartalan, lan update pimpinan, wiwiti karo angka tingkat asil lan gunakake metrik output lan input ing ngisor mung kanggo nerangake obahan, dudu kanggo ngganti. Tim sing nglaporake "kita nutup 40 tiket sprint iki" tanpa konteks asil apa wae ora ngandhani apa karya kuwi penting; tim sing nglaporake "cacat sing bocor suda 30% lan iki investasi testing sing nyebabake" wis ngandhani perkara nyata.

### Tampa umpan balik sing luwih alon kanggo metrik asil, lan pasangake karo indikator utama sing luwih cepet

Metrik asil asring lagging: konfirmasi asil sawise wektu cukup kanggo yakin. Lag kuwi biaya nyata, amarga nundha sinau. Pasangake saben metrik asil karo paling sithik siji indikator utama, metrik sing obah luwih awal lan prédiksi asil, supaya tim bisa nyetir sadurunge angka alon lan otoritatif pungkasane tekan. Frekuensi deployment iku indikator utama kanggo asil pangiriman; tren cacat-bocor sing mundhak iku indikator utama kanggo asil keandalan sing bakal teka. Gunakake indikator utama kanggo tumindak awal lan metrik asil lagging kanggo konfirmasi yen sampeyan bener.

## Kompromi: kaluwihan lan kekurangan

| Kategori | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Metrik input | Sakabehe ing kontrol tim, gampang diitung | Sambungan paling lemah menyang nilai nyata; gampang diakali kanthi volume |
| Metrik output | Gampang diitung, kepemilikan jelas, umpan balik cepet | Ganjar aktivitas tinimbang dampak; bisa munggah nalika nilai mudhun |
| Metrik asil | Langsung nggambarake apa sing penting; angel diakali kanthi murah | Alon, rame, lan angel diatributake menyang siji tim |
| Struktur wit metrik | Nyambungake karya saben dina menyang nilai strategis; mbantu diagnosis | Mbutuhake karya analitis nyata kanggo dibangun lan dijaga kanthi bener |

Ketegangan utama yaiku **bisa dikontrol versus nilai**. Input lan output sakabehe ing kontrol tim, sing nggawe nggoda kanggo nanggung jawabake tim; asil nggawa nilai nanging mung sebagian ing pengaruh tim tunggal apa wae, amarga fitur apik isih bisa gagal amarga alasan ing njaba rekayasa babar pisan. Atasi iki kanthi nanggung jawabake tim kanggo input lan output sing dikontrol sepenuhe, nalika nglacak asil minangka sinyal bareng sing diduweni kabeh organisasi, disambungake liwat wit metrik eksplisit tinimbang ditinggal minangka jurang sing ora diterangake antarane "kita nindakake karya" lan "apa mbantu."

## Pitakon kanggo dirembug karo tim

1. **Kanggo saben metrik ing dashboard kita saiki, apa iku input, output, utawa asil, lan apa keseimbangan ing telung kuwi nyritakake crita jujur?** Paling akeh dashboard, yen diaudit kanthi jujur, ternyata meh kabeh input lan output, amarga iku sing dilaporake piranti kanthi standar. Klasifikasikake saben ubin lan etung pamisahe; dashboard tanpa ubin asil babar pisan ngukur aktivitas lan nampilake minangka kinerja.

2. **Apa metrik asil north-star tunggal kita, lan apa kita bisa nglacak mudhun liwat wit metrik menyang perkara sing bener-bener diduweni saben tim?** Tanpa struktur panyambung iki, angka ndhuwur sing obah ora menehi pitunjuk ing ngendi kudu ndeleng, lan tim ora bisa weruh carane metrik output saben dina nyambung menyang apa wae sing penting. Gawa metrik ndhuwur sampeyan saiki, yen duwe, lan coba mbangun wite langsung.

3. **Ing ngendi kita nanggung jawabake tim kanggo asil sing mung bisa dipengaruhi, dudu dikontrol?** Iki sumber umum frustrasi lan ngakali meneng-meneng, amarga tim sing diukum kanggo asil sing dibentuk faktor ing njaba kontrole duwe saben insentif kanggo nglindhungi awake dhewe tinimbang nambah sistem nyata. Identifikasi ketidakcocokan iki lan salah siji nyetel akuntabilitas utawa nambah tuas sing ilang.

4. **Indikator utama apa sing kita duwe kanggo saben metrik asil lagging kita, lan pira sadurunge nggoleki prédiksi?** Set metrik murni lagging tegese sampeyan mung ngerti sampeyan salah nalika wis telat kanggo ngowahi arah kanthi murah. Gawa metrik asil sampeyan lan priksa apa indikator utama asli ana kanggo saben, utawa apa sampeyan mabur wuta ing antarane periode laporan.

5. **Pira sing kita ngrayakake ing review lan retrospektif iku output ("kita ngirim X") versus asil ("X ngowahi Y dadi luwih apik")?** Basa sing digunakake tim kanggo ngrayakake karya mbentuk apa sing dioptimalake saka wektu, asring luwih saka dashboard. Rungokake rapat review dhewe sajrone sprint lan etung pamisahe kanthi jujur.

6. **Yen metrik output paling dhuwur kita ping pindho sewengi, apa metrik asil kita mesthi apik, utawa bisa dadi luwih elek?** Eksperimen pikiran iki ngungkapake metrik output sing wis dadi pegat saka, utawa malah aktif nglawan, asil sing dikarepake ngladeni, kayata volume fitur sing ngundhakake beban pangopènan luwih cepet tinimbang ngundhakake adopsi.

## Pandhangan miturut sektor

**Startup.** Pilih siji asil, biasane proksi kanggo apa pelanggan terus entuk nilai, kayata retensi mingguan utawa aktivasi, lan anggep minangka north-star saka dina siji. Tahan tarikan menyang metrik vanity output kaya etungan fitur kumulatif, sing nggoda kanggo dilaporake marang investor nanging ora ngandhani apa-apa apa produk bener-bener bisa digunakake kanggo sapa wae.

**Usaha cilik.** Piranti sampeyan sing ana, point-of-sale, meja dhukungan, analitik, biasane wis nglaporake angka cedhak-asil, tingkat tuku baleni, tingkat tiket dibukak maneh. Gunakake kuwi tinimbang mbangun instrumentasi asil khusus sing sampeyan ora duwe kapasitas kanggo njaga, lan tahan godaan bali menyang etungan aktivitas mentah mung amarga iku tampilan standar.

**Perusahaan gedhe.** Mode kegagalan dominan yaiku portofolio tim sing saben ngoptimalake metrik output lokal sing ora nambah menyang asil organisasi sing koheren. Bangun wit metrik kanthi sengaja, standarisasi definisi asil ing unit bisnis, lan mbutuhake saben inisiatif utama kanggo nyatakake hipotesis asile sadurunge pendanaan, dudu mung rencana outpute.

**Pamarentah.** Badan pengawas lan umum saya ngerti bedane antarane "ngirim pernyataan kerja" lan "nambah asil," lan laporan output-wae ngundang persis pengawasan kuwi. Tetepake sukses minangka asil sing madhep warga (wektu tunggu, tingkat kesalahan, kepuasan) ing ngendi wae sah lan praktis bisa, lan eksplisit nalika mung metrik output sing kasedhiya lan kenapa.

## Conto

**Perusahaan gedhe.** Divisi rekayasa perusahaan logistik nglaporake etungan "fitur sing dikirim saben kuartal" sing tansah munggah sajrone rong taun, nalika skor kepuasan pelanggan inti perusahaan meneng-meneng mendhatar. VP rekayasa anyar mbangun wit metrik sing berakar ing tingkat pangiriman tepat wektu, asil bisnis sing nyata, dipecah liwat wektu dwell hub lan sukses mil pungkasan nganti output rekayasa tingkat tim. Ing siji siklus laporan dadi jelas yen sawetara tim output dhuwur ngirim fitur ing area tanpa efek sing bisa diukur ing metrik north-star, lan investasi geser menyang pendorong sing ditampilake wit bener-bener penting.

**Pamarentah.** Tim digital layanan kesehatan nasional wis nglaporake "modul sing dikirim marang pernyataan kerja" kanggo program modernisasi rekaman pasien pirang-pirang taun. Komite pengawas takon pitakon beda: apa klinisi ngentekake wektu luwih sithik ing entri data administratif. Tim nambahake metrik asil, menit median wektu administratif saben pertemuan pasien, lan nemokake yen modul awal bener-bener nambah wektu iki amarga gesekan alur kerja, sanajan nggayuh saben tonggak pangiriman. Modul mengko dirancang maneh ngubengi metrik asil langsung, lan pelaporan umum program geser saka daftar cek pangiriman menyang perbandingan asil sadurunge-lan-sawise.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali saka bobot asil yaiku ngindhari pemborosan: organisasi sing bisa weruh, meh wektu nyata, yen aliran output ora ngobahake asil apa wae bisa ngalihake investasi kuwi sadurunge siklus anggaran kebak dientekake kanggo ngerti kanthi cara angel. Biaya didhelikake dominan ing organisasi rekayasa gedhe dudu investasi kurang, nanging karya sing dieksekusi kanthi apik sing ora tau kudune didanai amarga pegat saka asil nyata apa wae, lan dashboard output-wae ora bisa weruh pegat kuwi babar pisan.

Total biaya kepemilikan pangukuran asil luwih dhuwur tinimbang pangukuran output, amarga asil bener-bener luwih angel ditetepake, diatributake, lan diinstrumentasi, lan mbangun wit metrik nyata butuh upaya analitis sing disengaja tinimbang nampa apa wae sing diekspor piranti kanthi standar. Biaya kuwi pantes dibayar kanggo inisiatif apa wae ing ndhuwur ukuran sing sedhengan, amarga alternatife, nemokake sawise kedadeyan yen setaun output sing dilaporake kanthi yakin ora ngasilake nilai nyata, larang luwih akeh tinimbang analisis ing wiwitan.

## Anti-pola lan jebakan

- **Dashboard sing kabeh ubin output:** ngukur aktivitas lan nampilake minangka kinerja.
- **Nanggung jawabake tim sepenuhe kanggo asil sing ora bisa dikontrol:** nyebabake frustrasi lan ngundang ngakali kanggo nglindhungi saka kasalahan sing ora adil.
- **Ora ana indikator utama kanggo asil lagging:** tim mung ngerti salah sawise larang banget kanggo didandani.
- **Ngrayakake basa output ing review nalika ngaku ngutamakake asil:** prioritas sing dinyatakake lan insentif sing dilakoni beda, lan insentif sing dilakoni menang.
- **Dhaptar metrik flat tanpa struktur wit:** angka ndhuwur sing obah ora menehi pitunjuk ing ngendi kudu ndeleng.
- **Nganggep pangukuran asil minangka angel banget kanggo dicoba:** ngalihake organisasi kanthi permanen bali menyang input lan output sing gampang diitung.

## Model kematangan

- **Tingkat 1, Miwiti:** Metrik meh kabeh input lan output; ora ana wong sing bisa nyebutake metrik asil organisasi utawa nglacak garis menyang kuwi.
- **Tingkat 2, Ngembangake:** Sawetara tim wis ngenali metrik asil kanthi informal, nanging ora ana wit metrik bareng lan ora ana indikator utama sing konsisten.
- **Tingkat 3, Standarisasi:** Wit metrik sing didokumentasikake nyambungake asil north-star bareng mudhun menyang output sing diduweni tim, ditrapake kanthi konsisten ing organisasi.
- **Tingkat 4, Ngatur:** Indikator utama lan lagging loro-lorone dilacak lan ditinjau bareng; tim mung dipertanggungjawabake kanggo apa sing dikontrol, lan pangukuran asil dibiayai kanthi aktif.
- **Tingkat 5, Orkestrasi:** Pangukuran asil diintegrasikake langsung menyang keputusan pendanaan lan prioritas; organisasi rutin ngalihake investasi saka karya output-dhuwur, asil-murah sadurunge siklus anggaran kebak lumaku.

## Gagasan kanggo dirembug

1. Jenengi metrik asil paling penting ing organisasi kita. Apa kabeh wong bisa sarujuk?
2. Apa investasi paling gedhe kita saiki ing output sing durung bisa dilacak menyang asil apa wae?
3. Ing ngendi struktur akuntabilitas kita ngukum tim kanggo asil sing ora bisa dikontrol?
4. Kepiye dashboard kita yen kita mbusak saben ubin output murni?
5. Pira suwene saiki kita sinau apa fitur sing dikirim bener-bener mbantu?

## Poin utama

- Klasifikasikake saben metrik minangka **input, output, utawa asil**, lan bobot set sampeyan kanthi sengaja menyang asil.
- Bangun **wit metrik** ing sangisor siji **metrik north-star** supaya angka ndhuwur sing obah nuding menyang panyebab.
- Tanggung jawabake tim kanggo apa sing **dikontrol** (input, output); lacak asil minangka sinyal bareng sing dipengaruhi kabeh organisasi bareng.
- Pasangake saben **metrik asil** lagging karo **indikator utama** sing luwih cepet supaya sampeyan bisa nyetir sadurunge angka alon ngonfirmasi sampeyan salah.
- Dashboard output-wae ngukur aktivitas lan nyebut kinerja; anggep kuwi minangka tandha bebaya, dudu panglipur.

## Referensi lan bacaan luwih lengkap

- *Accelerate: The Science of Lean Software and DevOps*, dening Nicole Forsgren, Jez Humble, lan Gene Kim (pangukuran pangiriman adhedhasar asil).
- *Lean Analytics*, dening Alistair Croll lan Benjamin Yoskovitz (One Metric That Matters lan pembedaan input/output/asil ing konteks startup).
- *Measure What Matters*, dening John Doerr (panyetelan tujuan sing berorientasi asil lan penekanan kerangka OKR marang asil tinimbang aktivitas).
- *The Lean Startup*, dening Eric Ries (metrik actionable versus vanity lan validasi asil).
- *Key Performance Indicators*, dening David Parmenter (mbangun struktur KPI utawa wit metrik ing sangisor ukuran north-star).
