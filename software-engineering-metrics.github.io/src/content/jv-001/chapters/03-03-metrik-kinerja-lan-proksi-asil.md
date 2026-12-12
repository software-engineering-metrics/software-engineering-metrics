# 3.3 Metrik kinerja lan proksi asil

## Ringkesan lan motivasi

**Kinerja**, huruf P ing SPACE (topik 3.1), iku dimensi sing paling kerep kecampur karo aktivitas, lan kekeliruan kuwi persis sing dicegah topik iki. Kinerja takon apa karya insinyur utawa tim sejatine ngasilake [asil](https://en.wikipedia.org/wiki/Outcome_(probability)) sing apik: fitur sing dikirim lan mlaku, sistem sing tetep andal, owah-owahan sing ngobahake metrik bisnis utawa pangguna ing arah sing bener. Aktivitas (topik 3.4) mung takon pira obahan sing kedadeyan. Tim bisa banget aktif lan kinerja kurang, ngirim owah-owahan cilik terus-terusan sing ora tau ngobahake asil, lan kosok balene uga bisa: tim sing arang ngirim nanging owah-owahane tansah tiba persis ing panggonan sing bener.

Kesulitan dimensi iki yaiku asil asring ora bisa diatribusikake marang siji wong utawa sanajan siji tim; asil piranti lunak muncul saka kolaborasi, saka keputusan sing digawe pirang-pirang sasi sadurunge dening wong sing wis pindhah menyang proyek liya, saka kahanan pasar sing ora dikontrol insinyur. Peneliti SPACE eksplisit babagan iki: kinerja kudu diukur ing tingkat sistem utawa tim nganggo pirang-pirang sinyal sing konvergen, ora dikurangi dadi siji angka lan mesthi ora diatribusikake marang insinyur individu kanthi kapisah. Topik iki nganggep pituduh kuwi kanthi serius lan nganggep atribusi kinerja individu minangka jebakan sing kudu dihindari kanthi aktif, dudu dalan cendhak sing dijupuk nalika kepenak.

Kanggo tim gedhe, nindakake pangukuran kinerja kanthi bener iku sing misahake program metrik sing sejatine nambah asil saka sing mung ngganjar kesibukan sing katon. Organisasi enterprise sing mbandhingake kinerja ing akeh tim butuh sinyal sing tahan pangakalan liwat volume output mentah; organisasi pamarentah sing mbenerake investasi teknologi marang badan pengawas butuh nuduhake yen upaya rekayasa ngasilake asil nyata, dudu mung artefak sing dikirim, persis prinsip asil-ngungkuli-output topik 1.3 sing ditrapake ing dimensi spesifik iki.

## Prinsip utama

- **Kinerja ngukur apa karya ngasilake asil sing apik, dudu pira karya sing kedadeyan.** Iki pembedaan inti saka dimensi aktivitas.
- **Gunakna pirang-pirang sinyal sing konvergen, ora tau siji angka kinerja.** Ora ana siji proksi sing cukup andal kanggo ngadeg piyambak.
- **Ukuren ing tingkat tim utawa sistem.** Atribusi asil individu biasane ora andal lan ngundang persis pangakalan sing diperingatake buku iki ing saindhenge.
- **Kualitas iku bagean saka kinerja, dudu perkara sing kapisah.** Karya sing dikirim nanging ngrusak liyane ora sejatine kinerja apik.
- **Sinyal kinerja tanpa keputusan sing dilampirake iku hiasan**, persis miturut prinsip umum topik 1.1 sing ditrapake ing dimensi iki.

## Rekomendasi

### Gabungna sawetara sinyal konvergen tinimbang siji skor kinerja

Tarik bukti kinerja saka pirang-pirang sumber: change failure rate (topik 2.10) lan laju defect-escape (topik 5.1) kanggo kualitas, asil deployment sing diikat karo adopsi fitur sejati (topik 5.2) kanggo apa karya penting, lan penilaian kualitatif rekan utawa manajer babagan kontribusi tim marang tujuan strategis kanggo konteks sing ora bisa dicekel metrik murni. Ora ana siji saka iki sing andal piyambak; bareng, yen konvergen marang kesimpulan sing padha, luwih dipercaya banget tinimbang angka tunggal apa wae.

### Ukuren ing tingkat tim, tolaken atribusi individu

Asil piranti lunak arang dadi produk karya siji wong piyambak; muncul saka keputusan desain, umpan balik review, karya sadurunge dening wong sing mbokmenawa wis ninggalake tim, lan kolaborasi ngliwati wates. Ngatribusi asil marang siji insinyur biasane presisi palsu sing ora nggatekake kasunyatan iki lan nggawe insentif kuwat kanggo individu nglindhungi kredit tinimbang kolaborasi bebas, persis jinis distorsi insentif sing diperingatake topik 1.2.

### Lebokna kualitas langsung menyang definisi kinerja

Fitur sing dikirim tepat wektu nanging nyebabake gelombang insiden produksi ora kinerja apik, sanajan tampilan output-wae sing naif bakal ngitung minangka dikirim. Lebokna change failure rate, laju defect-escape, lan data insiden sawise rilis langsung menyang cara sampeyan nilai kinerja, tinimbang nganggep kualitas minangka perkara kapisah lan ora nyambung sing mung diukur ing Bagian 4 lan Bagian 6 buku iki.

### Gunakna data kinerja kanggo menehi informasi investasi lan keputusan proses, dudu peringkat individu

Panggunaan produktif data kinerja yaiku mutusake ing ngendi kudu nandur modal luwih akeh (tim sing konsisten ngirim asil kuwat pantes entuk sumber daya lan otonomi luwih akeh) lan ing ngendi kudu nyelidiki (tim sing karyane konsisten ora tiba pantes dibantu, dudu disalahake, miturut pambingkaian diagnostik topik 1.1). Meringkat individu utawa tim kanthi kompetitif siji karo liyane ing data kinerja ngundang persis pangakalan lan karusakan semangat sing diperingatake buku iki lan arang ngasilake asil sing luwih apik tinimbang panggunaan diagnostik.

### Jujura babagan watesan atribusi, utamane kanggo tim platform lan pendukung

Tim sing mbangun infrastruktur bareng, piranti internal, utawa kapabilitas platform (topik rekayasa platform ing buku sedulur `software-engineering-guide` mbahas iki langsung) asring duwe kontribusi marang asil sing adoh pirang-pirang langkah saka metrik madhep pelanggan tunggal apa wae. Ukuren kinerja tim kuwi liwat efeke marang tim sing didhukung, adopsi platforme, pangurangan gesekan sing dilaporake tim konsumen, tinimbang meksa metrik asil-langsung sing ora cocog marang karya sing sejatine ora langsung.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Siji skor kinerja saben tim | Prasaja dipresentasekake lan dibandhingake | Presisi palsu; ndhelikake sinyal ing ngisor endi sing sejatine nyebabake skor |
| Pirang-pirang sinyal konvergen | Luwih dipercaya, tahan pangakalan siji-metrik | Luwih angel diringkes dadi siji angka; butuh konteks luwih akeh kanggo ditafsirake |
| Pangukuran kinerja tingkat tim | Cocog karo cara asil piranti lunak sejatine muncul | Ora bisa langsung njawab pitakon babagan kontribusi individu |
| Atribusi kinerja tingkat individu | Krasa luwih bisa ditindakake langsung kanggo review | Biasane presisi palsu; risiko pangakalan lan perlindungan-kredit sing kuwat |

Ketegangan utama yaiku **presisi versus kejujuran**. Siji angka kinerja saben tim, utawa sing luwih ala, saben individu, gampang dibandhingake lan diringkat, nanging presisi kuwi biasane palsu, ndhelikake ketidakpastian nyata babagan atribusi lan kualitas ing mburine angka sing katon resik. Selesekna ketegangan kuwi kanthi nampa gambaran multi-sinyal sing kurang rapi minangka sing jujur, lan nolak tekanan saka pimpinan utawa proses review kinerja kanggo ngruntuhake maneh dadi siji skor sing presisi palsu.

## Pitakon kanggo dirembug karo tim

1. **Apa pangukuran kinerja kita saiki nggabung pirang-pirang sinyal konvergen, utawa ngandelake siji angka sing krasa luwih tepat tinimbang sejatine?** Auditen apa wae sing saiki sampeyan arani "metrik kinerja" lan priksa pira sinyal independen lan konvergen sing sejatine mlebu.

2. **Apa kita tau ngatribusi kinerja tim utawa individu tanpa ngetung sifat kolaboratif lan lintas tim saka kepriye asil sejatine kedadeyan?** Pilihen crita sukses anyar lan telusuri pira saka kuwi gumantung marang wong, keputusan, utawa karya sadurunge ing njaba tim utawa individu sing dikreditake.

3. **Apa pangukuran kinerja kita kalebu kualitas, utawa mung kacepetan pangiriman lan volume output?** Fitur sing dikirim sing banjur nyebabake insiden produksi signifikan ora kena entuk skor kinerja dhuwur; priksa apa pangukuranmu saiki bakal sejatine nyekel kasus iki.

4. **Kepriye kita ngukur kinerja tim platform utawa pendukung sing kontribusi marang asil ora langsung?** Yen jawaban jujure yaiku "kita ora, kanthi apik," celah kuwi pantes dijenengake lan ditangani langsung tinimbang ninggalake tim kuwi sejatine ora diukur utawa diukur ora adil marang metrik asil madhep pelanggan sing ora cocog karo karyane.

5. **Apa data kinerja tau dienggo kanggo meringkat individu kanthi kompetitif siji karo liyane, resmi utawa ora resmi?** Drift iki, padha karo risiko data kepuasan ing topik 3.2, ngrusak kejujuran data lan kersane tim kanggo kolaborasi kanthi mbukak.

6. **Nalika sinyal konvergen kita ora setuju, kacepetan pangiriman dhuwur nanging laju cacat mundhak, umpamane, apa sing kita simpulake, lan apa proses kita nangani ora setuju kuwi kanthi apik?** Ora setuju antarane sinyal iku dhewe informasi sing migunani; rembugen apa tim saiki nganggep minangka gangguan sing disepelekake utawa temuan sejati sing pantes diselidiki.

## Pandhangan miturut sektor

**Startup.** Kinerja biasane katon langsung: apa fitur mlaku, apa pelanggan ngadopsi, apa metrik obah. Pangukuran multi-sinyal resmi asring ora perlu ing skala iki; risikone kosok balene yaiku ngatribusi sukses utawa gagal kecepetan marang siji wong ing tim cilik sing obah cepet lan banget kolaboratif ing ngendi kredit lan salah arang kalebu mung siji individu.

**Usaha cilik.** Gabungna data pangiriman lan kualitas apa wae sing wis sampeyan duwe (topik 2.10, topik 5.1) karo obrolan langsung lan jujur babagan apa karya anyar sejatine mbantu bisnis, tinimbang mbangun instrumentasi multi-sinyal resmi sing kurang kapasitas kanggo njaga.

**Perusahaan gedhe.** Iki panggonan disiplin pangukuran tingkat-tim lan multi-sinyal mbuktekake investasi, amarga tekanan kanggo nyuda kinerja dadi siji angka sing bisa dibandhingake ing puluhan tim paling kuwat ing kene, lan karusakan saka presisi palsu nambah ing kabeh keputusan alokasi organisasi. Tolak tekanan kuwi kanthi eksplisit lan bangun kasus multi-sinyal kenapa penting.

**Pamarentah.** Nuduhake yen investasi rekayasa ngasilake asil nyata, dudu mung artefak sing dikirim, asring pitakon utama sing ditakoni badan pengawas. Pangukuran kinerja multi-sinyal, diikat kanthi eksplisit karo metrik asil (topik 5.3) tinimbang proksi pangiriman-wae, menehi jawaban sing luwih kuwat lan luwih bisa dipertahanake tinimbang cacah aktivitas utawa pangiriman wae.

## Conto

**Perusahaan gedhe.** Pimpinan sawijining perusahaan teknologi ritel wis sacara ora resmi meringkat tim rekayasa miturut story point sing rampung saben sprint, nganggep iki minangka proksi kinerja. Sawise ngadopsi pendekatan multi-sinyal, nggabung data pangiriman, change failure rate, lan adopsi fitur sawise rilis, pimpinan nemokake yen tim kanthi laju rampung story-point paling dhuwur duwe laju adopsi fitur paling kurang ing perusahaan: ngirim cepet nanging mbangun barang sing ora dienggo pelanggan. Ngalokasekake maneh prioritas roadmap tim kuwi adhedhasar gambaran kinerja sing luwih lengkap, tinimbang peringkat angka-tunggal sing nyasarake, ngalihake kapasitas rekayasa sing signifikan menyang karya impact luwih dhuwur sajrone siji kuartal.

**Pamarentah.** Program rekayasa sawijining otoritas pajak nasional kudu nuduhake marang komite pengawas yen investasi sistem utama wis nambah kinerja, ora mung ngirim ruang lingkup sing dikontrak. Tinimbang nglaporake story point utawa rampung milestone wae, program nyajikake set sinyal konvergen: laju kesalahan pamrosesan sing suda, median wektu pamrosesan sing suda, lan laju rampung layanan-mandhiri sing sukses mundhak, kabeh diikat karo komponen sistem spesifik sing dikirim. Presentasi multi-sinyal sing diikat karo asil kuwi nyukupi pengawasan komite kanthi cara sing gagal ditindakake laporan prasaja "dikirim tepat jadwal" saka program sadurunge taun sadurunge.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka ngukur kinerja liwat sinyal konvergen sing diikat karo asil tinimbang angka tunggal presisi palsu yaiku keputusan alokasi sumber daya sing luwih apik: organisasi sing bisa ndeleng karya tim endi sing tenan ngobahake asil bisa nandur modal luwih akeh ing ngendi penting lan nyelidiki ing ngendi ora, tinimbang ngganjar tim sing kebeneran katon paling sibuk. Conto ritel ing ndhuwur iku khas: peringkat angka-tunggal sing nyasarake wis ngarahake perhatian investasi adoh saka panggonan ing ngendi bakal sejatine mbantu.

Total biaya kepemilikan luwih dhuwur tinimbang pendekatan siji-metrik, amarga mbutuhake nggabung data saka pirang-pirang sumber (pangiriman, kualitas, asil) lan nolak tekanan organisasi kanggo ngruntuhake gambaran bali dadi siji angka sing bisa dibandhingake. Biaya kuwi sepadan dibayar amarga alternatife, skor tunggal presisi palsu, aktif nyasarake keputusan alokasi sing dikarepake menehi informasi marang data kinerja.

## Anti-pola lan jebakan

- **Mbingungake aktivitas karo kinerja:** kesalahan paling umum sing dirancang khusus dicegah dimensi iki.
- **Atribusi kinerja individu kanggo asil kolaboratif lan lintas tim:** biasane presisi palsu sing ngalang-alangi kolaborasi.
- **Ngecualekake kualitas saka definisi kinerja:** ngganjar karya sing dikirim nanging ngrusak liyane.
- **Meksa metrik asil-langsung marang tim platform utawa pendukung:** ngukur perkara sing salah kanggo karya sing sejatine ora langsung.
- **Ngruntuhake pirang-pirang sinyal konvergen bali dadi siji angka presisi palsu ing sangisore tekanan organisasi:** ilang kejujuran sing dibangun pendekatan multi-sinyal kanggo diwenehake.
- **Nggunakake data kinerja kanggo meringkat individu kanthi kompetitif:** ngrusak kejujuran data lan kolaborasi tim.

## Model kematangan

- **Tingkat 1, Miwiti:** Kinerja dicampur karo aktivitas utawa volume output, diukur nganggo siji angka sing ora ditliti.
- **Tingkat 2, Ngembangake:** Sawetara sinyal kualitas dipikirake bareng output, nanging ora ana pendekatan multi-sinyal sing konsisten lan atribusi individu isih kedadeyan sacara ora resmi.
- **Tingkat 3, Standarisasi:** Kinerja diukur ing tingkat tim nganggo pirang-pirang sinyal konvergen kalebu kualitas, kanthi konsisten saindhenging organisasi.
- **Tingkat 4, Ngatur:** Ora setuju antarane sinyal konvergen diselidiki kanthi aktif; tim platform lan pendukung duwe ukuran kinerja ora langsung sing cocog karo karya sejatine.
- **Tingkat 5, Orkestrasi:** Data kinerja langsung menehi informasi marang keputusan alokasi lan investasi, lan organisasi bisa nuduhake keputusan alokasi maneh tartamtu sing diaktifake tampilan multi-sinyal lan bakal kelewatan tampilan angka-tunggal.

## Gagasan kanggo dirembug

1. Angka tunggal apa sing saiki kita enggo minangka proksi kinerja sing kudu dipensiunake kanggo ganti set konvergen?
2. Apa kita tau ngredit asil marang tim utawa wong sing salah amarga atribusi ora cetha?
3. Kepriye kita saiki ngukur kinerja tim platform utawa pendukung?
4. Kaya apa yen sinyal konvergen kita ora setuju siji karo liyane kuartal ngarep?
5. Ing ngendi peringkat story-point utawa cacah-pangiriman wis ngarahake perhatian investasi kita ora bener?

## Poin utama

- Kinerja ngukur apa karya ngasilake **asil sing apik**, dudu pira obahan sing kedadeyan; aja dicampur karo aktivitas (topik 3.4).
- Gunakna **pirang-pirang sinyal konvergen**, ora tau siji angka kinerja, lan curiga marang presisi palsu.
- Ukuren ing **tingkat tim utawa sistem**; atribusi asil individu biasane ora andal lan ngrusak kolaborasi.
- **Kualitas iku bagean saka kinerja**, dudu perkara sing kapisah lan ora nyambung.
- Wenehana tim platform lan pendukung **ukuran kinerja sing cocog lan ora langsung** tinimbang meksa metrik asil-langsung sing ora cocog marang karyane.

## Referensi lan bacaan luwih lengkap

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck, lan Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021).
- *Accelerate: The Science of Lean Software and DevOps*, dening Nicole Forsgren, Jez Humble, lan Gene Kim (pangukuran kinerja adhedhasar asil).
- *Team Topologies*, dening Matthew Skelton lan Manuel Pais (struktur tim platform lan pendukung lan carane ngukur kontribusine).
- *Measuring and Managing Performance in Organizations*, dening Robert D. Austin (risiko metrik kinerja presisi-palsu).
