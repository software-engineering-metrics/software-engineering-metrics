# 1.6 Literasi statistik kanggo metrik rekayasa

## Ringkesan lan motivasi

Sampeyan ora butuh gelar statistik kanggo mbukak program metrik kanthi apik, nanging sampeyan kudu ngindhari sawetara kesalahan khusus lan umum sing nggawe metrik sing diatur apik lan diinstrumentasi apik dadi nyasarake kanthi aktif. Tim bisa nindakake kabeh kanthi bener, njenengi keputusan sing jelas, ngindhari hukum Goodhart, nimbang menyang asil, ngatur kepemilikan, nginstrumentasi kanthi dipercaya, lan isih narik kesimpulan salah amarga maca rata-rata ing ngendi butuh persentil, nganggep gangguan minangka tren, utawa kena kebetulan sing dikemas dadi panyebab. Topik iki minimal pertimbangan statistik sing dianggep buku iki wis diduweni pamaca saben topik sabanjure.

Masalah inti yaiku metrik rekayasa biasane rame, miring, lan sampel cilik miturut standar statistik formal. Etungan deploy mingguan siji tim dudu kurva lonceng sing mulus; iku sawetara titik data kanthi outlier gedhe sing kadhang-kadhang (rilis gedhe, serangkaian rollback amarga insiden). Nrapake intuisi naif sing dibangun kanggo dataset gedhe lan prilaku apik marang data jinis iki ngasilake kesimpulan yakin nanging salah kanthi rutin. Sinau nemokake kapan angka kakehan rame kanggo dipercaya, kapan rata-rata ngapusi sampeyan, lan kapan rong perkara obah bareng ora ngandhani apa-apa babagan kausalitas dudu ketat opsional, iku sing misahake program metrik sing mulang organisasi perkara sing bener saka sing mulang perkara sing muni masuk akal nanging salah.

Ing skala perusahaan lan pamarentah, kesalahan statistik nambah amarga kesimpulan nyasarake, yen wis ditampa pimpinan, ditindakake ing pirang-pirang tim sadurunge ana sing mikir mriksa maneh analisis ndasari. Perbandhingan statistik naif antarane rong divisi, utawa antarane sadurunge lan sawise reorganisasi gedhe, bisa mbentuk keputusan sumber daya pirang-pirang taun adhedhasar mung gangguan utawa confound sing ora ana sing kontrol. Topik iki ana kanggo nggawe kegagalan kuwi kurang kemungkinan.

## Prinsip utama

- **Median utawa persentil biasane ngandhani luwih akeh tinimbang rata-rata.** Data rekayasa rutin dimiringake dening outlier sing diserap rata-rata nanging ora persentil.
- **Sampel cilik ngasilake angka rame.** Persentase sing diitung saka sawetara kedadeyan ayun banget amarga alasan sing ora ana hubungane karo owah-owahan nyata.
- **Regresi menyang rata-rata terus-terusan ngapusi wong.** Pambacan sing luar biasa apik utawa elek cenderung disusul sing luwih normal, kanthi utawa tanpa intervensi.
- **Korelasi dudu kausalitas, lan variabel pengganggu ana ing endi-endi.** Rong metrik sing obah bareng bisa nuduhake panyebab katelu sing didhelikake tinimbang siji nyopir liyane.
- **[Grafik kontrol](https://en.wikipedia.org/wiki/Control_chart) ngalahake perbandhingan sadurunge-lan-sawise tunggal.** Ndeleng rentang normal variasi iku sing ngidini sampeyan mbedakake pergeseran nyata saka gangguan.

## Rekomendasi

### Standar menyang median lan persentil kanggo data sing miring

Metrik rekayasa adhedhasar wektu, lead time, wektu pemulihan insiden, latensi respon, meh tansah miring tengen: paling akeh nilai klompok ing ngisor, kanthi buntut dawa saka outlier gedhe sing kadhang-kadhang. Rata-rata sing ditarik dening buntut kuwi bisa nglukis gambar sing ora ana kasus khas sing katon kaya ngono. Laporake **median** (nilai tengah, ing ngendi setengah pengamatan ing ndhuwur lan setengah ing ngisor) bareng **persentil kaping 90** utawa **95** (nilai ing ngisor sing 90% utawa 95% pengamatan tiba), sing bareng nuduhake kasus khas lan buntut kasus paling elek sing bener-bener dialami tim. Topik KPI saka buku sadulur `software-engineering-guide`, lan saben topik metrik pangiriman ing Bagian 2 buku iki, nganggep kebiasaan iki ing sepanjang.

### Ngerti kapan sampel kakehan cilik kanggo dipercaya

Tingkat kegagalan owah-owahan sing diitung saka telung deploy ing minggu alon dudu sinyal sing migunani; siji kegagalan nggeser persentase saka 0% dadi 33% sewengi amarga alasan sing bisa ora ana hubungane karo risiko ndasari. Sadurunge nanggapi metrik adhedhasar persentase, priksa etungan ndasari. Minangka aturan praktis, anggep tingkat sing diitung saka kurang saka kira-kira rong puluh nganti telung puluh kedadeyan ndasari minangka rame lan mbutuhake jendela pengamatan sing luwih dawa sadurunge narik kesimpulan, lan ujaren kanthi eksplisit ing dashboard tinimbang nampilake persentase sampel cilik sing molak-malik kanthi kapercayan sing padha karo sing stabil lan sampel gedhe.

### Waspadai regresi menyang rata-rata sadurunge ngakoni intervensi

Yen minggu insiden paling elek tim disusul perhatian pimpinan lan paningkatan sabanjure, nggoda kanggo ngakoni intervensi. Asring, sawetara paningkatan kuwi bakal kedadeyan kanthi cara apa wae, amarga pambacan sing luar biasa ekstrem cenderung disusul sing luwih khas mung minangka artefak statistik, fenomena sing diarani **regresi menyang rata-rata**. Jaga saka iki kanthi mbandhingake karo garis dasar historis sing luwih dawa tinimbang titik data ekstrem tunggal sing micu perhatian, lan kanthi andhap asor sing cocog babagan pira paningkatan sing diamati kudu diatributake menyang tumindak tartamtu.

### Goleki variabel pengganggu sadurunge ngaku metrik nyebabake asil

Nalika rong metrik obah bareng, frekuensi deployment munggah bareng kepuasan pelanggan, tahan refleks ngaku siji nyebabake liyane sadurunge nimbang **variabel pengganggu**: faktor katelu sing didhelikake nyopir loro-lorone. Peluncuran fitur anyar bisa kanthi mandiri ngundhakake frekuensi deployment (luwih akeh perbaikan susulan) lan kepuasan (fitur dhewe), tanpa hubungan kausal antarane rong metrik babar pisan. Sadurunge nampilake korelasi minangka bukti kausalitas, takon kanthi aktif apa liyane sing owah ing wektu sing padha sing bisa nerangake loro obahan.

### Gunakake grafik kontrol, dudu snapshot sadurunge-lan-sawise tunggal

**Grafik kontrol** nyebar metrik saka wektu kanthi rentang normal variasi sing ditampilake kanthi eksplisit, biasane minangka pita ing sekitar rata-rata tengah. Iki ngidini sampeyan mbedakake pergeseran asli, titik data utawa serangkaian sing terus ing njaba rentang normal, saka gangguan biasa sing perbandhingan sadurunge-lan-sawise tunggal ora bisa mbedakake. Sadurunge ngumumake "angka apik sawise owah-owahan," plot data historis sing cukup kanggo ndeleng kaya apa variasi normal, lan priksa apa pambacan sawise owah-owahan bener-bener tiba ing njaba.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Rata-rata | Prasaja, akrab, gampang diitung | Dirusak outlier ing data rekayasa sing miring |
| Median lan persentil | Tahan outlier, nuduhake kasus khas lan buntut bareng | Rada kurang akrab kanggo pamirsa non-teknis |
| Perbandhingan sadurunge-lan-sawise tunggal | Cepet, intuitif, gampang ditampilake | Rentan marang regresi menyang rata-rata lan gangguan |
| Grafik kontrol lan garis dasar luwih dawa | Mbedakake pergeseran nyata saka gangguan kanthi dipercaya | Mbutuhake data historis luwih akeh lan panjelasan luwih akeh kanggo pamirsa non-teknis |

Ketegangan utama yaiku **kasederhanan versus ketat**. Rata-rata lan perbandhingan sadurunge-lan-sawise tunggal luwih gampang diitung lan diterangake, sing persis kenapa dominasi pelaporan kasual, nanging iku uga rong teknik sing paling kemungkinan ngasilake kesimpulan yakin nanging salah ing data rame lan miring sing diasilake metrik buku iki. Atasi ketegangan kanthi standar menyang teknik sing luwih ketat, median, persentil, lan grafik kontrol, kanggo keputusan apa wae sing nggawa akibat nyata, lan nyisihake teknik sing luwih prasaja kanggo tampilan eksploratif taruhan murah ing ngendi pambacan salah regane sithik.

## Pitakon kanggo dirembug karo tim

1. **Ubin dashboard kita endi sing nglaporake rata-rata ing ngendi median utawa persentil bakal nyritakake crita sing luwih bener?** Metrik rekayasa adhedhasar wektu meh tansah miring, lan rata-rata ing data miring bisa katon apik nalika kasus khas, utawa buntut kasus paling elek, nyritakake crita sing babar pisan beda. Audit ubin adhedhasar wektu sampeyan khusus kanggo pengganti iki.

2. **Pira cilik sampel ndasari ing mburi metrik adhedhasar persentase kita, lan apa kita nganggep metrik saka sepuluh kedadeyan kanthi kapercayan sing padha karo siji saka sewu?** Tingkat sampel cilik sing molak-malik sing ditampilake tanpa etungan ndasari ngundang reaksi berlebihan marang gangguan. Priksa tingkat kegagalan owah-owahan lan ubin persentase sing padha kanggo jurang iki.

3. **Apa kita tau ngakoni intervensi kanggo paningkatan sing bakal diasilake regresi menyang rata-rata kanthi cara apa wae?** Iki salah siji kesalahan statistik paling gampang digawe lan salah siji sing paling angel diweruhi sawise kedadeyan, amarga intervensi lan paningkatan bener-bener kedadeyan kanthi urutan kuwi. Delengen maneh crita "kita ndandani" anyar lan takon kanthi jujur apa perbandhingan garis dasar cukup dawa kanggo ngilangi iki.

4. **Ing ngendi kita nganggep siji metrik nyebabake liyane tanpa mriksa variabel pengganggu?** Rong perkara obah bareng iku umum; siji nyebabake liyane iku klaim sing luwih kuwat sing butuh bukti luwih akeh. Pilih korelasi sing saiki dipercaya tim sampeyan lan coba njenengi confound sing masuk akal sing bakal nerangake tanpa hubungan kausal babar pisan.

5. **Apa kita duwe data historis sing cukup kanggo ngerti kaya apa variasi normal kanggo metrik paling penting kita, utawa apa kita mbandhingake titik tunggal?** Tanpa pangertèn rentang normal, pambacan tunggal apa wae katon ngujiwat utawa nenangake gumantung swasana ati tinimbang bukti. Rembugen apa metrik sing paling diawasi sampeyan tau diplot minangka grafik kontrol tinimbang angka tunggal.

6. **Kepiye saiki kita ngomunikasikake ketidakpastian marang pemangku kepentingan non-teknis, lan apa dashboard kita nyiratake presisi luwih akeh tinimbang sing bener-bener didhukung data?** Grafik tanpa pratandha variasi normal utawa ukuran sampel bisa nggawe tim pimpinan reaksi berlebihan marang gangguan utawa, kaya asring, nolak sinyal nyata minangka gangguan. Rembugen carane pelaporan sampeyan bisa komunikasi iki kanthi jujur tanpa dadi ora bisa diwaca.

## Pandhangan miturut sektor

**Startup.** Tim cilik ngasilake sampel cilik meh ing endi wae, sing tegese ati-ati sampel cilik ing topik iki penting terus-terusan. Tahan narik kesimpulan kuwat saka siji minggu elek utawa siji minggu apik banget; kanthi mung sawetara titik data, jawaban jujur kanggo "apa iki tren" asring "kita durung ngerti."

**Usaha cilik.** Dashboard bawaan saka piranti siap pakai asring standar menyang rata-rata lan perbandhingan siji periode amarga iku sing paling gampang diitung lan ditampilake. Ing ngendi piranti ngidini, ganti menyang median kanggo metrik adhedhasar wektu, lan waspada marang judhul "munggah 40% sasi iki" sing diitung saka etungan ndasari cilik.

**Perusahaan gedhe.** Kesalahan statistik ing skala iki dipanggang menyang keputusan sumber daya lan reorganisasi sing mengaruhi atusan wong. Investasi ing analis utawa praktisi data sing ditempelake sing bisa mbangun grafik kontrol sing bener lan mriksa confound sadurunge perbandhingan antarane unit bisnis utawa sadurunge-lan-sawise owah-owahan gedhe ditampilake marang pimpinan minangka kasunyatan pasti.

**Pamarentah.** Perbandhingan statistik naif sing nyuplai laporan umum utawa pembenaran anggaran bisa nggawa akibat nyata sing ora proporsional lan ngundang persis pengawasan sing mbukak analisis sembrono kanthi umum. Trapake teknik sing luwih ketat, grafik kontrol, ukuran sampel sing didokumentasikake, pemeriksaan confound, minangka praktik permanen kanggo apa wae sing diterbitake njaba, dudu mung minangka upaya paling apik kadhang-kadhang.

## Conto

**Perusahaan gedhe.** Tim pimpinan perusahaan piranti lunak ngrayakake paningkatan 25% ing tingkat kegagalan owah-owahan sasi sawise ngluncurake kebijakan code review anyar, ngakoni kebijakan kuwi langsung. Delengen luwih cedhak nemokake sasi "sadurunge" wis dadi sasi sing elek banget, didorong migrasi siji tim sing salah, lan ukuran sampel ndasari ing loro sasi kurang saka telung puluh deploy ing saindhenging perusahaan. Grafik kontrol nggunakake rolas sasi riwayat nuduhake pambacan anyar ana ing njero variasi normal, dudu owah-owahan langkah asli, lan efek nyata kebijakan, sanajan nyata, luwih cilik banget tinimbang sing disaranake angka judhul.

**Pamarentah.** Agensi transit umum nglaporake paningkatan gedhe taun-ing-taun ing ketepatan wektu kanggo sistem penjadwalan sing anyar didigitalkan, mbandhingake siji kuartal "sadurunge" karo siji kuartal "sawise." Review independen nemokake kuartal "sadurunge" bertepatan karo penutupan konstruksi sing ora gandheng sing wis nurunake kinerja ing saindhenging jaringan, lan garis dasar sing luwih dawa nuduhake ketepatan wektu wis pulih sadurunge sistem anyar diluncurake. Laporan sing direvisi agensi nggunakake grafik kontrol pirang-pirang taun lengkap lan ngatributake paningkatan sing luwih sederhana, nanging luwih bisa dibela, marang sistem anyar khusus.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali saka literasi statistik yaiku ngindhari salah arah: organisasi sing bener ngatributake paningkatan, utawa bener ngenali gangguan minangka gangguan, ngentekake investasi sabanjure ing ngendi bener-bener mbantu tinimbang ngoyak efek hantu. Conto ritel ing ndhuwur iku khas: perusahaan sing percaya kebijakan review piyambak nyopir paningkatan 25% bisa kurang investasi ing kontributor nyata liyane, utawa ngluwihi nilai kebijakan kanthi cara sing nyasarake keputusan mbesuk.

Total biaya ketat statistik umume owah kebiasaan tinimbang piranti anyar: milih median tinimbang rata-rata, mriksa ukuran sampel sadurunge nanggapi, ngplot garis dasar sing luwih dawa sadurunge ngumumake kemenangan. Kebiasaan iki regane sithik kanggo diadopsi lan nyegah biaya sing luwih gedhe lan luwih angel dideteksi saka keputusan sing digawe ing kesimpulan yakin nanging salah.

## Anti-pola lan jebakan

- **Nglaporake rata-rata ing data adhedhasar wektu sing miring:** ndhelikake kasus khas lan buntut ing mburi angka nyasarake tunggal.
- **Nanggapi persentase tanpa ukuran sampel sing katon:** nganggep gangguan saka sawetara kedadeyan kaya tren stabil lan migunani.
- **Ngakoni intervensi tanpa ngilangi regresi menyang rata-rata:** kesalahan umum, gampang digawe, angel diweruhi.
- **Ngaku kausalitas saka korelasi tanpa nimbang confound:** ngluwihi apa sing bener-bener didhukung data.
- **Mbandhingake snapshot sadurunge-lan-sawise tunggal tinimbang ngplot garis dasar sing luwih dawa:** ora bisa mbedakake pergeseran nyata saka variasi biasa.
- **Nyiratake presisi luwih akeh tinimbang sing didhukung data ing pelaporan sing madhep pimpinan:** ngundang reaksi berlebihan marang gangguan utawa nolak sinyal nyata.

## Model kematangan

- **Tingkat 1, Miwiti:** Metrik dilaporake minangka rata-rata mentah lan snapshot sadurunge-lan-sawise tunggal tanpa perhatian marang ukuran sampel, kemiringan, utawa variasi garis dasar.
- **Tingkat 2, Ngembangake:** Sawetara analis nrapake median utawa persentil kanthi informal, nanging ora ana praktik organisasi sing konsisten lan confound arang dipriksa.
- **Tingkat 3, Standarisasi:** Median lan persentil dadi standar kanggo metrik adhedhasar wektu sing miring; ukuran sampel ditampilake bareng metrik adhedhasar persentase ing saindhenging organisasi.
- **Tingkat 4, Ngatur:** Grafik kontrol kanthi garis dasar historis dadi praktik standar kanggo klaim pergeseran asli apa wae; variabel pengganggu dipertimbangake kanthi aktif sadurunge klaim kausal digawe ing pelaporan.
- **Tingkat 5, Orkestrasi:** Ketat statistik dibangun menyang piranti dhewe, dashboard nampilake persentil lan pita kontrol kanthi standar, lan organisasi bisa nuduhake yen keputusan kepungkur tartamtu dikoreksi amarga pambacan naif statistik ditangkep sadurunge mbentuk strategi.

## Gagasan kanggo dirembug

1. Judhul dashboard kita saiki endi sing bakal katon beda yen kita ngganti rata-rata karo median?
2. Apa kita tau ngganti keputusan amarga persentase ternyata adhedhasar sampel sing luwih cilik banget tinimbang sing dikira?
3. Crita "kita nambah metrik iki" anyar endi sing kudu dipriksa maneh kanggo regresi menyang rata-rata?
4. Ing ngendi rong metrik kita bisa berkorelasi liwat panyebab katelu sing didhelikake tinimbang siji nyopir liyane?
5. Apa grafik paling penting kita nuduhake rentang normal variasi, utawa mung garis tren tunggal?

## Poin utama

- Pilih **median lan persentil** tinimbang rata-rata kanggo metrik rekayasa adhedhasar wektu sing miring.
- Anggep **persentase saka sampel cilik** minangka rame, lan ujaren kanthi eksplisit tinimbang nanggapi minangka tren stabil.
- Waspadai **regresi menyang rata-rata** sadurunge ngakoni intervensi kanggo paningkatan sing disusul pambacan sing luar biasa elek.
- **Korelasi dudu kausalitas**; goleki variabel pengganggu kanthi aktif sadurunge nggawe klaim kausal.
- Gunakake **grafik kontrol kanthi garis dasar historis nyata**, dudu snapshot sadurunge-lan-sawise tunggal, kanggo mbedakake pergeseran asli saka gangguan biasa.

## Referensi lan bacaan luwih lengkap

- *The Signal and the Noise*, dening Nate Silver (mbedakake sinyal nyata saka gangguan ing data sing ora sampurna).
- *How to Measure Anything*, dening Douglas W. Hubbard (nalar statistik kanggo pangukuran organisasi).
- *Understanding Variation: The Key to Managing Chaos*, dening Donald J. Wheeler (grafik kontrol lan pembedaan antarane variasi common-cause lan special-cause).
- *Thinking, Fast and Slow*, dening Daniel Kahneman (bias kognitif kalebu regresi menyang rata-rata lan ilusi narasi kausal).
- *The Visual Display of Quantitative Information*, dening Edward R. Tufte (presentasi data kuantitatif sing jujur lan integritas dhuwur).
