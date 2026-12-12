# 2.3 Flow velocity lan flow distribution

## Ringkesan lan motivasi

**Flow velocity** iku jumlah flow item (topik 2.2) sing rampung sajrone wektu tartamtu, ukuran [throughput](https://en.wikipedia.org/wiki/Throughput) ing Flow Framework. **Flow distribution** iku proporsi saben jinis flow item, fitur, cacat, risiko, lan utang, ing antarane item sing rampung ing wektu sing padha. Loro metrik iki dirancang supaya diwaca bebarengan: velocity piyambak njawab "pira sing kita kirim," lan distribution piyambak njawab "karya jinis apa," nanging ora ana pitakon sing akeh tegese tanpa liyane. Tim bisa nambah velocity dene distribusine meneng-meneng geser saka fitur menyang rework cacat, sing katon kaya akselerasi ing grafik velocity nanging sejatine gejala kualitas sing mudhun.

Pasangan iki disiplin padha sing dijaluk topik 1.2 saka saben kulawarga metrik ing buku iki: aja nglaporake angka kacepetan tanpa pager pengaman sing nuduhake apa regane kacepetan kuwi. Flow velocity iku generalisasi paling langsung bagian iki saka metrik throughput, luwih cedhak ing semangat karo frekuensi deployment (topik 2.10) tinimbang angka tunggal liyane ing buku iki, nanging sadar jinis item kanthi cara sing ora tau dituduhake frekuensi deployment. Frekuensi deployment ngandhani sepira kerep kode tekan produksi; flow velocity, dipasangake karo distribution, ngandhani sepira kerep nilai tekan produksi lan nilai jinis apa.

Kanggo tim gedhe sing mbukak akeh aliran nilai bebarengan, pasangan iki mbukak pola sing ditutup rapet angka throughput tunggal: aliran nilai sing velocity-ne katon sehat dene distribusine meneng-meneng geser menyang karya fitur meh murni, kanthi meneng-meneng ngelaparake kapasitas utang lan risiko sing diperingatake topik 2.2 butuh pangreksan sing sengaja. Organisasi enterprise sing mbandhingake throughput ing lini produk lan lembaga pamarentah sing nglaporake output pangiriman marang badan pengawas padha-padha butuh pasangan iki supaya ora salah nganggep output mentah minangka kemajuan sing tenanan lan lestari.

## Prinsip utama

- **Velocity tanpa distribution nutupi apa sing sejatine dikirim.** Jumlah item sing mundhak ora ngandhani apa jumlah kuwi sehat, diakali, utawa meneng-meneng condong menyang karya paling gampang.
- **Distribution tanpa velocity nutupi skala.** Pamisah persentase sing katon sehat ora akeh tegese yen sampeyan uga ora ngerti pira total karya sing diwakili.
- **Loro metrik kudu dilaporake bebarengan, tansah.** Iki penerapan langsung prinsip pasangan pager pengaman topik 1.2 ing data alur khusus.
- **Velocity kena gaman pangakalan substitusi padha karo metrik jumlah item apa wae.** Mecah karya angel dadi akeh item cilik lan gampang nambah jumlah tanpa ngirim nilai sing sebanding.
- **Distribusi sehat gumantung konteks, dudu target tetep.** Topik 2.2 mbahas iki kanthi jero; velocity lan distribution kudu tansah ditafsirake marang target sing diwenehi konteks.

## Rekomendasi

### Laporna flow velocity minangka garis tren, ora tau minangka angka siji periode

Jumlah item ing siji periode iku nggoreng lan gampang disalahwaca. Gambaren flow velocity ing pirang-pirang periode berturut-turut lan deleng trene, dudu siji titik data, disiplin padha sing disaranake topik 1.6 kanggo metrik seri wektu apa wae sing cenderung variasi alami.

### Aja nyajikake flow velocity tanpa distribution ing sisihe

Anggepen iki aturan keras kanggo dashboard utawa laporan apa wae, dudu mung apik yen ana. Grafik velocity sing ditampilake piyambak ngundang salah waca sing dadi pambuka topik iki: throughput mundhak sing sejatine bagean rework utawa karya fitur gampang sing mundhak, nyingkirake kapasitas utang lan risiko. Selehna loro-lorone ing tampilan sing padha, tansah.

### Bobotana velocity miturut ukuran utawa kompleksitas yen ukuran item beda banget

Jumlah item mentah nganggep owah-owahan konfigurasi siji baris lan migrasi arsitektur pirang-pirang minggu padha, sing ngundang pangakalan substitusi padha sing wis dijenengake buku iki kanggo frekuensi deployment (topik 2.10): mecah karya angel dadi akeh item cilik nambah jumlah tanpa ngirim luwih akeh sing sebanding. Yen ukuran item beda banget, bobotana velocity nganggo perkiraan ukuran utawa kompleksitas kasar, utawa lacaken rata-rata ukuran item bareng jumlah mentah, supaya rata-rata ukuran sing nyusut ing sisih jumlah sing mundhak katon, ora kasingidan.

### Waspadai drift flow distribution, ora mung potret saiki

Sinyal paling migunani ing flow distribution arang persentase persis periode iki; yaiku arah owah-owahan ing pirang-pirang periode. Pergeseran terus-terusan, fitur munggah dene utang lan risiko meneng-meneng nyusut, pantes diangkat marang pemangku kepentingan sadurunge dadi masalah kualitas utawa keamanan sing diperingatake topik 2.2 akumulasi ora katon ing sangisore pola feature factory.

### Bandhingna flow velocity ing antarane aliran nilai kanthi ati-ati tenan

Rong aliran nilai kanthi granularitas item beda, ukuran tim beda, utawa fase produk beda ora bisa dibandhingake langsung mung saka velocity mentah, masalah keadilan padha sing dijenengake topik 2.10 kanggo frekuensi deployment ing antarane tim. Gunakna velocity kanggo tren aliran nilai dhewe dhisik, lan mung nyoba perbandingan antar aliran nilai sawise ngonfirmasi definisi item lan granularitas sing tenan sebanding.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Velocity jumlah item mentah wae | Prasaja diitung lan diterangake | Kena pangakalan substitusi; nutupi nilai jinis apa sing dikirim |
| Velocity dipasangake karo distribution | Nuduhake skala lan campuran nilai bebarengan | Mbutuhake klasifikasi flow item sing disiplin (topik 2.2) supaya bermakna |
| Velocity kabobot ukuran | Tahan pangakalan substitusi saka mecah ukuran item | Mbutuhake cara ngukur sing konsisten lan disepakati ing tim |
| Perbandingan velocity antar aliran nilai | Migunani kanggo keputusan investasi tingkat portofolio | Gampang ora adil tanpa ngonfirmasi definisi item sing tenan sebanding |

Ketegangan utama yaiku **kesederhanaan versus daya tahan marang pangakalan**. Jumlah item mentah iku angka paling gampang diitung lan diterangake, nanging uga paling gampang digelembungake kanthi mecah karya angel dadi potongan cilik akeh. Selesekna ketegangan kuwi kanthi njaga metrik utama prasaja, velocity mentah dipasangake karo distribution, lan nyisihake pembobotan ukuran kanggo aliran nilai sing ukuran itemé dingerteni beda banget nganti jumlah prasaja wis aktif nyasarake.

## Pitakon kanggo dirembug karo tim

1. **Nalika kita nglaporake flow velocity, apa flow distribution tansah ditampilake ing sisihe, utawa velocity kadang ngadeg piyambak?** Angka velocity tanpa distribution-e iku gambaran ora lengkap miturut prinsip utama topik iki dhewe. Priksanen dashboard lan laporan sampeyan sing nyata kanggo celah iki.

2. **Apa rata-rata ukuran item kita owah bareng velocity sing mundhak, lan apa kita bakal ngerti yen owah?** Rata-rata ukuran sing nyusut ing sisih jumlah sing mundhak iku tandha khusus pangakalan substitusi sing ditrapake ing flow item. Tarik data sing nyata, dudu nganggep pola kuwi ora ana.

3. **Apa kita tau mbandhingake velocity kita karo tim liya tanpa ngonfirmasi definisi lan granularitas item kita sejatine cocog?** Perbandingan sing ora adil ing kene bisa meksa tim ngakali angkane dhewe mung supaya katon sebanding, nggemakake risiko padha sing wis dijenengake buku iki kanggo frekuensi deployment.

4. **Apa flow distribution kita nggeser menyang siji arah sajrone pirang-pirang periode pungkasan, lan apa ana sing mutusake kuwi kanthi sengaja?** Pergeseran alon gampang kelewatan periode demi periode. Gambaren pirang-pirang periode bebarengan lan goleken tren kanthi jujur sadurunge nganggep pamisah saiki stabil.

5. **Yen ana wong sing arep nggelembungake flow velocity kita tanpa nglakoni karya nyata luwih akeh, apa cara paling gampang sing bisa dilakoni, lan apa laporan saiki bakal nyekel?** Telusuri mekanika tartamtu mecah item angel dadi item gampang, lan rembugen apa dashboard sampeyan sejatine bakal mbukak pola kuwi.

6. **Apa angka velocity lan distribution kita tau tekan pemangku kepentingan bisnis bebarengan, utawa mung judhul velocity sing munggah?** Prinsip pasangan mung nglindhungi saka salah waca yen loro bagean kuwi sejatine dideleng wong sing nggawe keputusan saka data.

## Pandhangan miturut sektor

**Startup.** Flow velocity biasane gampang dilacak sacara ora resmi ing skala iki, amarga kabeh tim wis duwe rasa kasar babagan throughput. Disiplin sing migunani yaiku masangake karo distribution sanajan ora resmi, supaya pendiri ora salah nganggep jumlah penutupan tiket sing mundhak minangka kemajuan fitur sejati nalika jumlah kuwi sejatine didominasi dening perbaikan bug tahap awal.

**Usaha cilik.** Lacaken velocity lan distribution bebarengan saka piranti ringan apa wae sing wis sampeyan enggo kanggo klasifikasi flow item (topik 2.2); ora butuh platform analitik khusus ing skala iki. Kebiasaan tansah ndeleng loro-lorone sisih-sisihan luwih penting tinimbang canggihe piranti.

**Perusahaan gedhe.** Perbandingan velocity antar aliran nilai nggodha ing skala iki kanggo prioritas tingkat portofolio, lan iku uga panggonan risiko keadilan paling gedhe, amarga lini produk beda pancen duwe granularitas item sing beda banget. Investasia ing ngonfirmasi definisi sing sebanding sadurunge nggunakake perbandingan velocity kanggo mbenerake keputusan investasi ing antarane tim.

**Pamarentah.** Flow velocity sing dipasangake karo distribution menehi pimpinan teknologi sektor publik dhasar bukti sing luwih kuwat kanggo nglaporake output pangiriman marang badan pengawas tinimbang throughput mentah wae, amarga bisa nuduhake ora mung pira sing dikirim nanging uga yen campurane nggambarake alokasi sing sengaja lan bisa dipertahanake ing antarane fungsi anyar, remediasi cacat, lan manajemen risiko.

## Conto

**Perusahaan gedhe.** Tim platform sawijining vendor piranti lunak nglaporake flow velocity sing mundhak terus telung kuartal berturut-turut, tren sing dirayakake pimpinan minangka pangiriman sing saya cepet. Delengan luwih cedhak ing flow distribution, sing dijaluk mung sawise eskalasi pelanggan babagan bug sing bola-bali, mbukak yen bagean "fitur" saka velocity sing mundhak kuwi sejatine wis mudhun saka 70% dadi 45% ing periode sing padha, karo item perbaikan cacat ngisi celah. Tim wis ngirim item luwih akeh, nanging proporsi sing cilik saya akeh sing dadi nilai anyar; sisane rework sing ditutup rapet grafik velocity piyambak.

**Pamarentah.** Tim platform data sawijining lembaga statistik nasional nglacak flow velocity minangka metrik pangiriman utamane kanggo laporan taunan marang dewan pengawase. Nalika anggota dewan takon proporsi pira velocity kuwi sing makili kemampuan anyar madhep umum, tim nemokake yen durung tau mecah angka kuwi miturut jinis flow item lan ora bisa njawab langsung. Lembaga banjur ngadopsi pelaporan velocity-lan-distribution sing dipasangake, sing mbukak yen karya risiko lan kepatuhan, didorong regulasi pangayoman data anyar, sah nggunakake bagean kapasitas sing saya gedhe, alokasi sing bisa dipertahanake sing gampang ditampa dewan sawise ditampilake kanthi eksplisit, ora dibiyarake implisit ing penurunan velocity sing ora diterangake.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka masangake velocity karo distribution yaiku katrangan output pangiriman sing luwih jujur lan luwih bisa dipertahanake tinimbang angka siji-sijine. Conto vendor piranti lunak ing ndhuwur, sing nemokake yen velocity sing mundhak sejatine nggambarake output fitur sing mudhun, persis salah waca sing dicegah pasangan iki, lan nyekel pola kuwi awal luwih murah tinimbang nemokake mung sawise masalah kualitas madhep pelanggan meksa pitakon kuwi.

Total biaya kepemilikan minimal yen klasifikasi flow item (topik 2.2) wis ana: distribution iku agregasi prasaja saka item sing wis diklasifikasikake, lan disiplin nuduhake loro metrik bebarengan iku konvensi pelaporan, dudu investasi teknis. Sebagian gedhe biaya rekomendasi topik iki wis dibayar nalika organisasi ngadopsi klasifikasi flow item sing jujur ing wiwitan.

## Anti-pola lan jebakan

- **Nglaporake flow velocity tanpa distribution:** vektor pangakalan ing jantung topik iki. Tim sing ditekan tenggat pangiriman bisa nambah jumlah item kanthi milih karya fitur cilik lan gampang lan nyingkiri item utang, risiko, utawa cacat sing luwih angel, utawa kanthi mecah item gedhe dadi akeh item cilik, lan grafik velocity sing ditampilake piyambak bakal diwaca minangka akselerasi tinimbang owah-owahan nyata ing apa sing dikirim. Pager pengamane yaiku disiplin pasangan padha sing dijaluk topik 1.2 ing saindhenging buku iki: aja nuduhake velocity tanpa distribution, lan périodik priksa rata-rata ukuran item bareng jumlah kanggo nyekel pamecahan kanthi khusus.
- **Mbandhingake velocity ing antarane aliran nilai kanthi granularitas item beda:** ngasilake perbandingan ora adil lan nyasarake.
- **Nganggep distribusi siji periode minangka stabil:** kelewatan pergeseran alon lan bermakna sing mung dibukak tampilan tren.
- **Mbiyarake mung judhul velocity sing tekan pemangku kepentingan bisnis:** ngilangake kabeh nilai pangayoman saka prinsip pasangan.
- **Ora nggatekake rata-rata ukuran item nalika ngrayakake velocity sing mundhak:** kelewatan tandha khusus pangakalan substitusi.
- **Netepake target velocity tanpa nuruti distribution:** ngundang persis pangakalan sing diperingatake topik iki kanthi jeneng.

## Model kematangan

- **Tingkat 1, Miwiti:** Flow velocity, yen dilacak, dilaporake piyambak tanpa data distribution, lan ora ana sing mriksa pangakalan substitusi.
- **Tingkat 2, Ngembangake:** Sawetara tim nglacak distribution, nanging ora konsisten dipasangake karo velocity ing laporan utawa ditinjau minangka tren.
- **Tingkat 3, Standarisasi:** Velocity lan distribution tansah dilaporake bebarengan, dideleng minangka tren, kanthi rata-rata ukuran item dipantau kanggo nyekel pangakalan substitusi.
- **Tingkat 4, Ngatur:** Drift distribution diselidiki kanthi proaktif sadurunge dadi masalah kualitas utawa keamanan, lan perbandingan velocity antar aliran nilai mung digawe sawise ngonfirmasi definisi item sing tenan sebanding.
- **Tingkat 5, Orkestrasi:** Velocity lan distribution langsung dadi dhasar keputusan investasi tingkat portofolio, lan organisasi bisa nuduhake kasus tartamtu nalika drift distribution dicekel lan dibenerake sadurunge nyebabake kegagalan sing katon.

## Gagasan kanggo dirembug

1. Apa pelaporan flow velocity kita tansah kalebu distribution, utawa kita tau nuduhake siji tanpa liyane?
2. Apa rata-rata ukuran flow item kita nggeser bareng owah-owahan velocity bubar iki?
3. Apa kita bakal ngerti yen flow distribution kita wis nggeser terus-terusan sajrone pirang-pirang kuartal pungkasan?
4. Apa sing dibutuhake supaya ana wong bisa nggelembungake velocity kita tanpa ngirim nilai nyata luwih akeh, lan apa kita bakal weruh?

## Poin utama

- **Flow velocity** ngukur throughput; **flow distribution** ngukur karya jinis apa sing diwakili throughput kuwi. Laporna bebarengan, tansah.
- Pasangan iki penerapan langsung **prinsip pager pengaman** topik 1.2: aja nuduhake angka kacepetan tanpa konteks apa regane.
- Vektor pangakalan utama topik iki yaiku **nglaporake velocity piyambak**, sing bisa nutupi pergeseran menyang karya fitur gampang utawa pamecahan item sing nggelembungake jumlah tanpa ngirim nilai sebanding.
- **Drift distribution** paling katon minangka tren ing pirang-pirang periode, dudu potret siji periode.
- **Perbandingan velocity antar aliran nilai** butuh definisi item sing tenan sebanding supaya adil; tanpa kuwi, luwih akeh nyasarake tinimbang menehi informasi.

## Referensi lan bacaan luwih lengkap

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Forsgren, Nicole, Jez Humble, lan Gene Kim. *Accelerate: The Science of Lean Software and DevOps*. IT Revolution Press, 2018.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*. Actionable Agile Press, 2015.
