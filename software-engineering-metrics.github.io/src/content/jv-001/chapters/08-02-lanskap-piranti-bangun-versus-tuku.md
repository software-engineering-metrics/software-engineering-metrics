# 8.2 Lanskap piranti: bangun versus tuku

## Ringkesan lan motivasi

Saben organisasi sing ngimplementasekake pituduh buku iki pungkasane ngadhepi keputusan infrastruktur praktis: mbangun piranti metrik kanthi internal, tuku platform analitik rekayasa komersial, utawa, sing paling umum ing praktik, sawetara kombinasi loro-lorone. Topik iki nangani keputusan kuwi kanthi ketatan sing padha sing ditrapake topik 5.5 marang investasi rekayasa liyane: analisis biaya-manfaat sing jujur lan spesifik kanggo skala organisasimu, sumber data sing wis ana, lan metrik spesifik saka buku iki sing sejatine arep dilacak, tinimbang jawaban standar sing ditrapake seragam ora preduli konteks.

Pasar piranti analitik rekayasa komersial wis dewasa banget, lan akeh platform saiki nawakake instrumentasi sing kuwat lan umume otomatis kanggo metrik DORA (Bagian 2), data pull request lan review (topik 2.9), lan saya akeh, infrastruktur survei pengalaman pangembang (topik 3.7). Kedewasaan iki wis ngowahi itungan kanggo akeh organisasi menyang tuku paling ora lapisan dhasar, nanging durung nyingkirake kaluwihan sejati opsi bangun kanggo kabutuhan khusus lan disesuaikan, utamane babagan telemetri asil sing dipratelakake topik 7.4 saiki dadi pusat perlu program metrik, sing asring kategori pangukuran paling ora distandarisasi lan paling khusus-organisasi sing dibahas buku iki.

Kanggo tim gedhe, keputusan iki duwe akibat anggaran lan kapasitas rekayasa sing nyata lan terus-terusan. Organisasi enterprise asring kudu ngintegrasekake piranti metrik ing lanskap sistem warisan lan modern sing tenan heterogen, sing mbentuk itungan bangun-versus-tuku kanthi signifikan; organisasi pamarentah kerep ngadhepi kendala pengadaan lan syarat kedaulatan data utawa keamanan sing kanthi material mengaruhi opsi komersial endi sing malah bisa dipilih, kadhang nyondhongake keputusan menyang mbangun utawa menyang vendor tartamtu sing wis diperiksa ora preduli apa sing disaranake analisis biaya-manfaat murni piyambak.

## Prinsip utama

- **Iki arang dadi keputusan kabeh-utawa-ora-ana.** Umume program metrik sing dewasa nggabungake piranti sing dituku kanggo metrik sing distandarisasi kanthi apik karo piranti sing dibangun kanggo telemetri asil khusus-organisasi.
- **Tuku kanggo metrik sing distandarisasi lan dibutuhake akeh; bangun kanggo sing tenan khusus-organisasi.** Metrik DORA lan analitik pull request iku wilayah komoditas; korelasi asil-bisnis spesifikmu (topik 5.3) biasane dudu.
- **Kepemilikan lan portabilitas data penting padha karo perbandingan fitur.** Piranti sing ngunci data metrikmu iku risiko awet, dudu mung ora kepenak.
- **Biaya integrasi asring disepelekake** ing analisis bangun-versus-tuku, kanggo loro-lorone opsi.
- **Kendala pengadaan, keamanan, lan kedaulatan data bisa ngalahake itungan biaya-manfaat murni**, utamane kanggo organisasi pamarentah.

## Rekomendasi

### Tuku kanggo lapisan komoditas: DORA, review, lan infrastruktur survei

Kanggo kulawarga metrik kanthi piranti komersial sing dewasa lan kasedhiya akeh, instrumentasi metrik DORA (Bagian 2), analitik pull request lan code review (topik 2.9), lan platform survei pengalaman pangembang (topik 3.7), tuku biasane pilihan ekonomi sing luwih apik kanggo umume organisasi ing ngisor skala tartamtu, amarga mbangun infrastruktur padha niru upaya rekayasa sing akeh vendor wis nandur modal abot, kanthi diferensiasi sejati winates sing kasedhiya saka mbangun versi dhewe.

### Bangun kanggo telemetri asil sing tenan khusus-organisasi

Kanggo metrik asil sing dipratelakake topik 7.4 kudu dadi pusat gravitasi program metrikmu, korelasi asil bisnis (topik 5.3), adopsi fitur sing ditalekake karo produk spesifikmu (topik 5.2), ekonomi unit sing ditalekake karo struktur biaya spesifikmu (topik 5.4), piranti komersial luwih ora distandarisasi lan asring ora bisa nangkep logika bisnis lan model data khusus organisasimu tanpa kustomisasi sing amba lan larang sing bisa pungkasane regane luwih akeh tinimbang mbangun kapabilitas padha kanthi internal kanthi kontrol lengkap marang asil.

### Evaluasi kepemilikan lan portabilitas data sadurunge komitmen marang vendor

Sadurunge nandatangani kontrak komersial, konfirmasi yen sampeyan bisa ngekspor data metrik historis lengkap ing format standar sing bisa digunakake, lan ngerti apa sing kedadeyan marang data kuwi lan sejarahe yen sampeyan ganti vendor utawa mandhegake layanan. Hubungan vendor sing dadi angel ditinggal amarga data [lock-in](https://en.wikipedia.org/wiki/Vendor_lock-in) iku risiko organisasi awet, dudu mung ora kepenak, lan evaluasi iki pantes keseriusan padha karo komitmen infrastruktur pirang-pirang taun signifikan liyane.

### Anggarna biaya integrasi kanthi realistis ing loro-lorone sisih keputusan

Apa mbangun utawa tuku, biaya integrasi, nyambungake piranti karo version control, CI/CD, pelacakan insiden, lan sistem bisnis sejatimu, asring disepelekake ing perencanaan awal kanggo salah siji dalan. Anggarna upaya integrasi iki kanthi eksplisit minangka item baris sing beda lan signifikan ing analisis bangun-versus-tukumu, tinimbang nganggep piranti komersial bakal kerja langsung kanthi persiapan minimal, utawa yen biaya integrasi solusi buatan dhewe iku tambahan cilik saka biaya pangembangane.

### Itungen kendala pengadaan, keamanan, lan kedaulatan kanthi eksplisit lan awal

Kanggo organisasi pamarentah lan enterprise sing diatur, syarat kedaulatan data, kabutuhan sertifikasi keamanan, lan proses pengadaan bisa kanthi material nyempitake utawa nyingkirake opsi komersial tartamtu ora preduli kualitas fitur, kadhang nyondhongake keputusan menyang mbangun utawa menyang set vendor sing wis diperiksa sing luwih cilik. Identifikasi kendala iki kanthi eksplisit lan awal ing proses evaluasi, tinimbang nemokake mung sawise upaya evaluasi signifikan wis diwenehake menyang opsi sing pungkasane ora bisa digunakake kanggo alasan sing ora gegandhengan karo kapabilitase sejati.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Tuku piranti komersial | Cepet disebar, fitur dewasa, dijaga vendor | Kurang bisa disesuaikan kanggo metrik asil khusus-organisasi; potensi lock-in |
| Bangun piranti internal | Disesuaikan lengkap, kepemilikan lan kontrol data lengkap | Investasi rekayasa signifikan lan terus-terusan; niru upaya kanggo metrik komoditas |
| Hibrida: tuku lapisan komoditas, bangun lapisan asil | Nyeimbangake efisiensi biaya karo kustomisasi sejati ing ngendi paling penting | Mbutuhake karya integrasi kanggo nyambungake komponen sing dituku lan dibangun kanthi koheren |
| Tuku kabeh, kalebu telemetri asil, liwat kustomisasi vendor sing amba | Hubungan vendor tunggal, pengadaan potensial luwih prasaja | Bisa dadi larang padha karo mbangun, kanthi kontrol pungkasan luwih sithik marang asil |

Ketegangan utama yaiku **kabutuhan kustomisasi versus biaya pangembangan**. Metrik sing paling entuk manfaat saka kustomisasi, telemetri asil sing ditalekake khusus karo bisnismu, uga paling larang kanggo dibangun kanthi apik; metrik sing paling murah dituku, DORA lan analitik review, uga sing ing ngendi kustomisasi sejati paling kurang penting. Selesekna ketegangan kuwi kanthi nyocogake keputusan karo pola iki langsung: tuku ing ngendi standarisasi nglayani sampeyan kanthi apik, bangun ing ngendi konteks spesifikmu tenan mbutuhake, lan anggarna biaya integrasi kanthi realistis ing loro-lorone sisih pamisahan kuwi.

## Pitakon kanggo dirembug karo tim

1. **Kanggo saben kulawarga metrik sing dibahas buku iki, apa kita tenan entuk manfaat saka kustomisasi, utawa piranti komersial sing distandarisasi bakal nglayani kita padha apik?** Telusuri Bagian 2 nganti 6 kanthi eksplisit lan urutna saben kulawarga metrik menyang kolom tuku utawa bangun adhedhasar tes spesifik iki.

2. **Apa kita wis ngevaluasi opsi ekspor lan portabilitas data vendor saiki utawa calon kita, utawa kita nganggep kita bisa lunga kanthi gampang yen perlu?** Priksa iki langsung tinimbang nganggep; data lock-in asring diketemokake mung nalika organisasi sejatine nyoba ngganti.

3. **Apa analisis bangun-versus-tuku asli kita ngetung biaya integrasi kanthi realistis, utawa fokus utamane marang biaya lisensi versus jam pangembangan?** Tinjaunen keputusan piranti anyar lan priksa apa biaya integrasi tenan diprakirakake utawa disepelekake kanthi signifikan.

4. **Apa kita ngadhepi kendala pengadaan, keamanan, utawa kedaulatan data sing bakal nyingkirake opsi komersial tartamtu ora preduli kualitas fitur?** Identifikasi kendala iki kanthi eksplisit sadurunge, dudu sawise, nandur modal upaya evaluasi signifikan ing opsi sing bisa dadi ora bisa digunakake.

5. **Apa lanskap piranti kita saiki iku hibrida sing sengaja, nyocogake bangun lan tuku menyang ngendi saben cocog, utawa nglumpuk liwat keputusan ad hoc sing individu-individu wajar ing wektu?** Jujura babagan pola endi sing sejatine nggambarake kahananmu saiki.

6. **Regane pira kanggo kita, ing upaya lan risiko, kanggo ngganti vendor piranti metrik saiki dina iki yen perlu?** Pitakon konkret iki nguji paparan sejatimu saiki marang risiko data lock-in, ngluwihi apa sing nominal dijanjekake syarat kontrak vendor.

## Pandhangan miturut sektor

**Startup.** Tuku piranti komoditas kanthi standar ing skala iki; mbangun infrastruktur metrik khusus arang dadi panggunaan kapasitas rekayasa awal sing langka sing apik nalika opsi komersial sing dewasa lan murah ana khusus kanggo metrik DORA lan review. Cadhangna upaya mbangun apa wae kanggo siji metrik asil (topik 5.3) sing paling langsung nggambarake nilai inti produkmu.

**Usaha cilik.** Umume opsi piranti komersial skala mudhun kanthi wajar lan regane bisa dijangkau kanggo organisasi sing luwih cilik; tuku lapisan komoditas meh tansah pilihan sing bener, lan mbangun apa wae sing disesuaikan arang dibenerake nganti organisasimu wis tuwuh kanthi substansial lan ngembangake kabutuhan sing tenan spesifik.

**Perusahaan gedhe.** Pendekatan hibrida sing disaranake topik iki mbayar kerumitane ing kene: tuku lapisan komoditas ing skala (asring kanthi daya tawar bermakna kanggo syarat sing apik), lan nandur modal kanthi sengaja ing mbangun lapisan telemetri asil khusus-organisasi, amarga logika bisnis lan kerumitan model data ing skala iki biasane ngluwihi apa sing bisa ditampung piranti komersial generik tanpa kustomisasi sing amba lan larang.

**Pamarentah.** Proses pengadaan, syarat sertifikasi keamanan, lan kendala kedaulatan data kerep ndominasi keputusan iki luwih akeh tinimbang perbandingan fitur utawa biaya murni sing disaranake. Libatna pemangku kepentingan pengadaan lan keamanan awal ing proses evaluasi, lan siyap supaya opsi bangun dadi luwih narik kanthi sejati ing kene tinimbang ing konteks sektor swasta sing bisa dibandhingake, khusus amarga kendala iki dudu amarga mbangun iku inheren luwih apik.

## Conto

**Perusahaan gedhe.** Perusahaan piranti lunak kawitan nyoba mbangun platform metrik khusus lengkap sing nutupi saben kulawarga metrik saka Bagian 2 nganti Bagian 6, upaya pirang-pirang taun sing ngonsumsi kapasitas rekayasa signifikan lan isih ketinggalan saka penawaran komersial sing dewasa khusus kanggo metrik DORA lan review sing distandarisasi. Strategi sing direvisi ngadopsi platform komersial kanggo metrik komoditas iki, mbebasake tim platform internal kanggo fokus eksklusif ing mbangun telemetri korelasi asil-bisnis lan ekonomi-unit (topik 5.3, 5.4) sing tenan spesifik kanggo model bisnis perusahaan, sing ora ana piranti komersial sing bisa nyedhiyakake langsung. Pendekatan hibrida iki ngirim program metrik sing luwih lengkap lan luwih tenan migunani sajrone setaun tinimbang sing wis dicapai strategi kabeh-bangun sawise rong taun.

**Pamarentah.** Evaluasi awal lembaga federal marang platform analitik rekayasa komersial nemokake yen ora ana vendor sing kasedhiya sing bisa nyukupi syarat kedaulatan data lembaga, sing mbutuhake kabeh data metrik rekayasa tetep ing pusat data pamarentah sing spesifik lan disertifikasi. Tinimbang ninggalake opsi tuku kanthi lengkap, lembaga ngidentifikasi subset vendor sing luwih cilik sing nawakake opsi panyebaran cloud berdaulat sing disertifikasi pamarentah, kanthi premi biaya moderat saka rega komersial standar, lan kasil nyebar program hibrida: piranti sing dituku kanggo lapisan metrik komoditas ing njero wates kedaulatan sing dibutuhake, lan piranti internal sing dibangun kanggo kabutuhan telemetri asil-warga spesifik lembaga, sing ora ana vendor komersial sing kasedhiya ngatasi ora preduli pertimbangan kedaulatan.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka strategi bangun-versus-tuku hibrida sing sengaja yaiku ngindhari loro-lorone mode gagal sing digambarake conto topik iki: investasi rekayasa pirang-pirang taun sing dibuwang kanggo mbangun kapabilitas komoditas sing wis ana kanthi murah ing pasar, lan frustrasi lan biaya kustomisasi pungkasan saka meksa kabutuhan khusus-organisasi sejati menyang piranti komersial sing ora cocog. Conto enterprise ing ndhuwur nuduhake iki kanthi konkret: pendekatan hibrida ngirim nilai sejati luwih akeh ing setaun tinimbang strategi kabeh-bangun ing rong taun.

Total biaya kepemilikan kanggo salah siji dalan kalebu biaya integrasi, asring disepelekake, lan, kanggo piranti sing dituku khusus, biaya risiko terus-terusan saka potensi vendor lock-in kajaba portabilitas data dikonfirmasi lan dilindhungi kanthi kontraktual ing wiwitan. Nganggarake loro-lorone iki kanthi realistis, tinimbang fokus sempit marang biaya lisensi utawa jam pangembangan piyambak, ngasilake gambar biaya total sing luwih akurat banget kanggo salah siji opsi.

## Anti-pola lan jebakan

- **Mbangun piranti khusus kanggo metrik komoditas sing distandarisasi kanthi apik:** niru upaya rekayasa sing akeh vendor wis nandur modal abot.
- **Tuku piranti komersial kanggo telemetri asil khusus-organisasi sejati tanpa mriksa kecocokan dhisik:** ngrisiko kustomisasi larang lan ora cocog utawa kabutuhan sing ora kapenuhan.
- **Ora ana evaluasi ekspor lan portabilitas data sadurunge komitmen marang vendor:** ngrisiko lock-in awet lan larang sing diketemokake mung nalika nyoba lunga.
- **Nyepelekake biaya integrasi ing salah siji sisih keputusan:** ngasilake perbandingan biaya total sing ora akurat lan garis wektu sing ora realistis.
- **Ora nggatekake kendala pengadaan, keamanan, utawa kedaulatan nganti pungkasan ing proses evaluasi:** mbuwang upaya evaluasi marang opsi sing pungkasane ora bisa digunakake kanggo alasan sing ora gegandhengan karo kapabilitas.
- **Nganggep iki minangka keputusan tunggal lan kabeh-utawa-ora-ana:** kelewatan pendekatan hibrida sing paling cocog karo kabutuhan nyata lan campuran umume organisasi.

## Model kematangan

- **Tingkat 1, Miwiti:** Keputusan piranti digawe kanthi ad hoc, tanpa analisis bangun-versus-tuku sing sengaja utawa pertimbangan portabilitas data.
- **Tingkat 2, Ngembangake:** Sawetara analisis kedadeyan, nanging biaya integrasi rutin disepelekake lan pendekatan hibrida ora dipikirake kanthi sengaja.
- **Tingkat 3, Standarisasi:** Strategi bangun-versus-tuku hibrida sing sengaja nyocogake metrik komoditas karo piranti sing dituku lan telemetri asil khusus-organisasi karo piranti sing dibangun, kanthi konsisten.
- **Tingkat 4, Ngatur:** Portabilitas data dikonfirmasi lan dilindhungi kanthi kontraktual kanggo kabeh piranti sing dituku, lan kendala pengadaan, keamanan, lan kedaulatan diitung kanthi eksplisit lan awal.
- **Tingkat 5, Orkestrasi:** Lanskap piranti organisasi nggambarake strategi hibrida sing dewasa lan sengaja, ditinjau kanthi reguler nalika penawaran komersial lan kabutuhan organisasi berkembang, kanthi nilai sing dituduhake saka komponen sing dituku lan dibangun.

## Gagasan kanggo dirembug

1. Metrik endi saka kita saiki sing bakal paling entuk manfaat saka kustomisasi sing saiki ora kita entuk?
2. Apa kita wis ngonfirmasi yen kita bisa ngekspor data metrik historis lengkap yen kudu ganti vendor?
3. Apa keputusan piranti pungkasan kita ngetung biaya integrasi kanthi realistis?
4. Kendala pengadaan, keamanan, utawa kedaulatan apa sing bisa kita sepelekake?
5. Kaya apa strategi hibrida sing sengaja kanggo set metrik spesifik kita?

## Poin utama

- Iki arang kabeh-utawa-ora-ana; umume program dewasa **nggabungake piranti sing dituku kanggo metrik komoditas karo piranti sing dibangun kanggo telemetri asil khusus-organisasi**.
- **Tuku kanggo metrik sing distandarisasi** (DORA, analitik review, infrastruktur survei); **bangun kanggo pangukuran asil sing tenan khusus-organisasi**.
- Evaluasi **kepemilikan lan portabilitas data** sadurunge komitmen marang vendor; lock-in iku risiko awet, dudu mung ora kepenak.
- **Anggarna biaya integrasi kanthi realistis** ing loro-lorone sisih keputusan; asring disepelekake.
- **Kendala pengadaan, keamanan, lan kedaulatan** bisa ngalahake itungan biaya-manfaat murni, utamane kanggo organisasi pamarentah.

## Referensi lan bacaan luwih lengkap

- *Accelerate: The Science of Lean Software and DevOps*, dening Nicole Forsgren, Jez Humble, lan Gene Kim (kulawarga metrik sing ditrapake analisis bangun-versus-tuku topik iki).
- *Cloud FinOps*, dening J.R. Storment lan Mike Fuller (prinsip analisis biaya sing ditrapake kanggo keputusan investasi piranti).
- FinOps Framework saka FinOps Foundation, [finops.org](https://www.finops.org/) (pituduh praktisi babagan ngevaluasi lan ngatur biaya piranti cloud lan SaaS).
- Dokumentasi U.S. Federal Risk and Authorization Management Program (FedRAMP): pituduh otoritatif babagan syarat keamanan lan kedaulatan piranti cloud pamarentah.
