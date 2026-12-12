# 6.2 Metrik insiden: deteksi, tanggapan, lan pemulihan

## Ringkesan lan motivasi

Topik iki ngukur apa sing kedadeyan nalika error budget saka topik 6.1 kebelanjakake liwat kegagalan nyata: **insiden**, kedadeyan sing ora direncanakake sing nurunake utawa ngganggu layanan. Papat metrik mbentuk kosakata standar kanggo ngukur sepira apik organisasi nangani iki: **mean time to detect (MTTD)**, sepira suwe sadurunge organisasi sadar ana sing salah; **mean time to acknowledge (MTTA)**, sepira suwe sadurunge ana wong sing njupuk tanggung jawab kanggo nanggapi; **mean time to resolve** utawa **recover (MTTR)**, sepira suwe nganti layanan dipulihake, konsep padha sing dibahas topik 2.10 khusus kanggo kegagalan sing disebabake deployment, saiki digeneralisasi marang insiden apa wae ora preduli sebabe; lan **frekuensi insiden**, prasaja sepira kerep insiden kedadeyan babar pisan.

Kuwatir utama topik iki, nggemakake perlakuan topik 2.10 babagan change failure rate, yaiku angka-angka iki mung sepira dipercaya budaya organisasi ing sakubenge pelaporan lan klasifikasi insiden kanthi jujur. Tim sing wedi disalahake kanggo insiden duwe saben insentif kanggo nglaporake kurang, nundha pengakuan supaya ora "ing jam," utawa ngklasifikasi kedadeyan serius minangka minor kanggo nglindhungi metrik dhewe. Praktik postmortem **[tanpa nyalahake](https://en.wikipedia.org/wiki/Just_culture)**, dipelopori ing organisasi kaya Etsy lan diresmikake ing literatur SRE Google, ana khusus kanggo nyingkirake insentif kuwi, lan topik iki nganggepe minangka prasyarat kanggo data insiden sing dipercaya, dudu kebecikan budaya opsional sing ditumpangake ing ndhuwur metrik.

Kanggo tim gedhe, metrik insiden mbukak apa kapabilitas deteksi lan tanggapan organisasi, piranti rollback topik 2.10 ing antarane investasi liyane, sejatine kerja ing kondisi nyata lan macem-macem, ora mung skenario kegagalan sing disebabake deployment spesifik sing dibahas topik kuwi. Organisasi enterprise lan pamarentah sing ngoperasikake infrastruktur kritis gumantung marang metrik iki loro-lorone sacara internal, kanggo ndorong perbaikan operasional sejati, lan njaba, kanggo nuduhake marang pelanggan, regulator, utawa publik yen insiden ditangani kanthi kompeten lan saya apik ing wektu.

## Prinsip utama

- **Budaya tanpa nyalahake iku prasyarat kanggo data insiden sing dipercaya**, dudu tambahan opsional; wedi disalahake ngrusak pelaporan, kacepetan pengakuan, lan klasifikasi keparahan padha.
- **Deteksi, pengakuan, lan resolusi iku fase sing beda kanthi perbaikan sing beda.** Wektu pemulihan sakabehe sing alon bisa ndhelikake masalah ing ngisor sing beda banget gumantung fase endi sing sejatine alon.
- **Frekuensi insiden lan MTTR iku sinyal sing dipasangake**, padha karo change failure rate lan wektu pemulihan DORA (topik 2.10): ora ana siji sing menehi crita lengkap piyambak.
- **Klasifikasi keparahan butuh ketatan sing padha karo klasifikasi cacat sing lolos** (topik 5.1): kriteria konsisten lan didokumentasi, dudu pertimbangan ad hoc.
- **Nilai postmortem ana ing pembelajaran sistemik, ora ing ngasilake angka.** Metrik iku produk sampingan saka praktik apik, dudu tujuane.

## Rekomendasi

### Pecahna wektu tanggapan insiden dadi fase-fase sing beda

Ukur lan laporna wektu deteksi (saka wiwitan kegagalan sejati nganti ana wong sing weruh), wektu pengakuan (saka kabar nganti ana wong sing njupuk tanggung jawab), lan wektu resolusi (saka tanggung jawab nganti pemulihan sejati) kanthi kapisah, tinimbang mung siji total campuran. Saben fase nuduhake perbaikan sing beda: deteksi alon nuduhake celah monitoring lan alerting, pengakuan alon nuduhake masalah proses on-call utawa eskalasi, lan resolusi alon nuduhake celah piranti, runbook, utawa kapabilitas diagnostik (topik 2.10 nutupi iki khusus kanggo kegagalan sing disebabake deployment).

### Bangun lan lindhungi proses postmortem sing tenan tanpa nyalahake

**Postmortem tanpa nyalahake** nyelidiki apa sing kedadeyan lan kenapa sistem ngidini kedadeyan, kanthi eksplisit ngindhari nglampirake kesalahan marang individu kanggo kekeliruan sing wong wajar apa wae ing kahanan padha, nganggo informasi padha, bisa masuk akal nindakake. Lindhungi disiplin iki kanthi aktif: pimpinan nuduhake tanggapan non-hukuman marang insiden, kebijakan tinulis sing eksplisit, lan kebiasaan takon "apa saka sistem kita sing ngidini iki" tinimbang "sapa sing nindakake iki" kabeh iku investasi terus-terusan lan perlu, dudu pernyataan kebijakan sepisan.

### Klasifikasi keparahan nganggo kriteria konsisten, didokumentasi, lan diaudit

Trapna disiplin padha sing disaranake topik 5.1 kanggo cacat sing lolos marang klasifikasi keparahan insiden: skala tetep lan didokumentasi adhedhasar dampak pelanggan utawa bisnis sejati, ditrapake kanthi konsisten ing antarane tim, diaudit périodik kanggo drift. Klasifikasi sing ora konsisten, sawetara tim murah-murah, sawetara ketat, ndadekake data insiden saindhenging organisasi ora bisa diandelake kanggo perbandingan kaya data cacat sing diklasifikasi ora konsisten.

### Lacaken frekuensi insiden lan MTTR bebarengan, ora tau piyambak

MTTR sing saya apik bareng frekuensi insiden sing mundhak bisa nuduhake tim sing saya pinter mateni geni nalika keandalan sistem ing ngisor sejatine saya ala; frekuensi insiden sing mudhun bareng MTTR sing saya ala bisa nuduhake kegagalan sing luwih arang nanging luwih abot lan luwih angel didiagnosis ngganti sing minor lan kerep. Tinjaunen loro-lorone bareng, persis niru disiplin pasangan-kacepetan-lan-stabilitas saka metrik DORA Bagian 2, kanggo entuk gambar gabungan sing jujur.

### Jupuk lan lacaken item tindakan sistemik saka postmortem, ora mung metrik

Nilai sejati proses postmortem yaiku item tindakan spesifik lan sistemik sing diasilake: alert sing ilang ditambahake, runbook sing apik, titik kegagalan tunggal sing disingkirake. Lacaken item tindakan iki nganti rampung kanthi disiplin padha karo backlog utang teknis saka topik 4.5, amarga postmortem sing ngasilake wawasan nanging ora ana tindak lanjut mbuwang pembelajaran organisasi sing dimaksudake proses kanggo dicekel.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Metrik wektu-tanggapan-insiden tunggal lan campuran | Prasaja dilaporake | Ndhelikake fase spesifik endi, deteksi, pengakuan, resolusi, sing sejatine masalah |
| Metrik insiden sing dipecah miturut fase | Diagnostik, nuduhake langsung perbaikan sing bener | Mbutuhake instrumentasi saben transisi fase sing luwih ati-ati |
| Tinjauan insiden sing nyalahake | Rumangsa akuntabel, nyukupi kepengin nglampirake tanggung jawab | Ngrusak kajujuran pelaporan ing mbesuk lan arang ndandani sebab sistemik sejati |
| Praktik postmortem tanpa nyalahake | Ngasilake data jujur lan perbaikan sistemik sejati | Mbutuhake investasi budaya lestari lan disiplin pimpinan kanggo njaga |

Ketegangan utama yaiku **daya tarik akuntabilitas individu versus kabutuhan praktis kanggo pelaporan jujur**. Nyalahake individu sawise insiden bisa rumangsa nyenengake lan bisa katon kaya kepemimpinan tegas, nanging kanthi andal ngrusak data saben insiden ing mbesuk, amarga wong nglaporake kurang, nundha pengakuan, utawa salah ngklasifikasi keparahan sawise wedi akibat pribadi. Selesekna ketegangan kuwi milih praktik tanpa nyalahake kanthi sengaja lan konsisten, ngerti yen akuntabilitas sejati teka saka ndandani sistem sing ngidini kegagalan, dudu saka ngukum individu sing kebeneran ana nalika kedadeyan.

## Pitakon kanggo dirembug karo tim

1. **Apa kita mecah wektu tanggapan insiden dadi fase deteksi, pengakuan, lan resolusi, utawa mung nglacak siji angka campuran?** Yen mung angka campuran sing ana, pilih insiden signifikan anyar lan coba rekonstruksi rincian fase kanthi retroaktif kanggo ndeleng apa sing bakal dibukak.

2. **Apa tim kita tenan percaya yen proses postmortem kita tanpa nyalahake, utawa wedi akibat isih mbentuk kepriye insiden dilaporake lan dirembug?** Takonana iki langsung lan jujur; kebijakan tanpa nyalahake sing dinyatakake nanging ora sejatine dilakoni ora ngasilake data sing dipercaya.

3. **Apa rong tim beda bakal ngklasifikasi keparahan insiden sing padha kanthi cara sing padha?** Pilih insiden nyata lan ambigu saka jaman kepungkur lan jaluken wakil saka tim beda ngklasifikasi kanthi mandhiri, banjur bandhingna asile.

4. **Apa kita nijnjau frekuensi insiden lan MTTR bebarengan, utawa siji luwih diwenehi perhatian tinimbang liyane?** Priksa praktik pelaporan lan tinjauan sejatimu kanggo pasangan iki, niru disiplin padha sing disaranake topik 2.10 kanggo metrik stabilitas DORA.

5. **Pira persentase item tindakan postmortem kita saka nem sasi pungkasan sing wis sejatine rampung?** Yen sampeyan saiki ora nglacak iki, celah kuwi pantes dijenengake; proses postmortem kanthi laju penyelesaian item tindakan kurang ngasilake wawasan tanpa tindak lanjut.

6. **Apa wedi disalahake tau nyebabake wong nundha nglaporake utawa ngakoni insiden?** Iki pitakon sing ora kepenak nanging penting; wangsulan "iya, lan iki sing kedadeyan" sing jujur luwih berharga banget kanggo kesehatan proses insidenmu tinimbang "ora" refleks.

## Pandhangan miturut sektor

**Startup.** Tanggapan insiden asring ora resmi amarga kabutuhan karo tim cilik, lan pemecahan fase resmi bisa ora perlu ing wiwitan. Kebiasaan sing pantes diadopsi awal yaiku norma rembugan tanpa nyalahake saka insiden pisanan, amarga kebiasaan budaya sing ditetepake awal luwih gampang dilestarekake tinimbang dipasang maneh sawise pola gampang nyalahake wis kuwat.

**Usaha cilik.** Log insiden prasaja lan bareng, sanajan ora resmi, kanthi klasifikasi keparahan dhasar lan retrospektif tanpa nyalahake singkat kanggo apa wae sing signifikan, nangkep umume nilai topik iki tanpa butuh piranti canggih utawa platform manajemen insiden khusus.

**Perusahaan gedhe.** Klasifikasi keparahan sing konsisten lan budaya tanpa nyalahake sing sejati lan lestari loro-lorone luwih angel dijaga ing skala, lan loro-lorone penting kanggo data insiden sing dipercaya lan bisa dibandhingake ing puluhan tim. Investasia ing kriteria klasifikasi sing didokumentasi, audit périodik, lan pimpinan sing aktif nuduhake tanggapan tanpa nyalahake, amarga drift budaya menyang nyalahake cenderung muncul kanthi alon tanpa tekanan lawan sing sengaja lan terus-terusan.

**Pamarentah.** Insiden sing mengaruhi layanan publik utawa infrastruktur kritis asring ngadhepi pengawasan njaba, perhatian media, utawa pamriksan resmi, sing nggawe tekanan kuwat menyang nggoleki salah sing bisa langsung ngrusak praktik tanpa nyalahake internal yen ora diatur kanthi aktif. Jaga disiplin tanpa nyalahake internal sing cetha kanggo pembelajaran sistemik sejati, kapisah saka proses akuntabilitas njaba apa wae sing bisa ngetutake insiden serius, lan komunikasekna pembedaan kuwi kanthi cetha marang staf.

## Conto

**Perusahaan gedhe.** Budaya rekayasa perusahaan pambayaran, pirang-pirang taun, sacara ora resmi nganggep insiden minangka perkara sing diminimalake pengakuan cepet supaya ora katon tanggung jawab, nuntun wektu deteksi lan pengakuan sing konsisten ala sing kawitan dianggep pimpinan minangka piranti monitoring sing ora nyukupi. Pergeseran budaya menyang postmortem sing tenan tanpa nyalahake, kalebu pimpinan kanthi umum lan spesifik muji pengakuan insiden sing cepet lan jujur tinimbang mung muji resolusi cepet, ngasilake perbaikan sing kaukur ing wektu deteksi lan pengakuan sajrone rong kuartal, mbukak yen bottleneck asli iku budaya, wedi disalahake, dudu teknis, piranti sing ora nyukupi, kaya sing kawitan dianggep.

**Pamarentah.** Pusat operasi lembaga transit umum sacara historis ngklasifikasi meh saben gangguan layanan minangka "minor" ing log insiden internal, pola sing direktur keselamatan anyar nemokake curiga amarga keluhan ora resmi lan terus-terusan saka staf lapangan babagan masalah bola-bali sing serius. Investigasi mbukak yen klasifikasi "minor" ngindhari proses pelaporan resmi sing abot sing dibutuhake kanggo keparahan luwih dhuwur, nggawe insentif ora dikarepake kanggo ngklasifikasi kurang. Lembaga nyederhanakake syarat pelaporan resmi kanggo kabeh keparahan lan kanthi eksplisit nglindhungi staf saka salah kanggo pelaporan keparahan sing jujur, lan data insiden sabanjure nuduhake laju gangguan sing sejatine signifikan sing luwih akurat, lan luwih dhuwur banget, pungkasane menehi pimpinan gambar sing jujur kanggo prioritasake investasi infrastruktur.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka metrik insiden sing tenan tanpa nyalahake, diklasifikasi kanthi apik, lan dipecah miturut fase yaiku data jujur sing sejatine ndorong perbaikan sistemik, tinimbang gambar nyenengake nanging palsu sing diasilake dening pelaporan kurang utawa klasifikasi salah sing didorong rasa wedi. Conto perusahaan pambayaran ing ndhuwur nuduhake iki kanthi konkret: perbaikan budaya, dudu investasi piranti, ngrampungake apa sing salah didiagnosis pimpinan minangka masalah deteksi teknis.

Total biaya kepemilikan umume investasi budaya lan proses: komitmen pimpinan lestari marang praktik tanpa nyalahake, kriteria klasifikasi keparahan sing didokumentasi lan diaudit, lan disiplin kanggo nglacak item tindakan postmortem nganti rampung. Investasi kuwi regane luwih murah tinimbang alternatife, program metrik insiden sing ngasilake data sing salah kanthi yakin amarga rasa wedi wis ngrusak saben input menyang.

## Anti-pola lan jebakan

- **Tinjauan insiden sing nyalahake:** ngrusak kajujuran pelaporan, kacepetan pengakuan, lan klasifikasi keparahan kanggo saben insiden ing mbesuk.
- **Nglacak mung angka wektu-tanggapan campuran:** ndhelikake fase spesifik endi, deteksi, pengakuan, resolusi, sing sejatine masalah.
- **Klasifikasi keparahan sing ora konsisten ing antarane tim:** ndadekake data insiden saindhenging organisasi ora bisa diandelake kanggo perbandingan.
- **Nijnjau frekuensi insiden lan MTTR piyambak-piyambak:** kelewatan gambar gabungan lan jujur sing diwenehake sinyal sing dipasangake.
- **Proses postmortem sing ngasilake wawasan nanging ora ana item tindakan sing rampung:** mbuwang pembelajaran organisasi sing dimaksudake proses kanggo dicekel.
- **Kebijakan tanpa nyalahake sing dinyatakake nanging ora sejatine dilakoni pimpinan:** ngasilake karusakan data sing didorong rasa wedi padha karo budaya sing terang-terangan nyalahake.

## Model kematangan

- **Tingkat 1, Miwiti:** Tanggapan insiden ora resmi, pelaporan ora konsisten, lan budaya gampang nyalahake kanthi aktif nyegah pelaporan jujur.
- **Tingkat 2, Ngembangake:** Sawetara pelacakan insiden ana, nanging klasifikasi keparahan ora konsisten lan praktik tanpa nyalahake dinyatakake nanging ora dilakoni kanthi konsisten.
- **Tingkat 3, Standarisasi:** Metrik insiden sing dipecah miturut fase kanthi klasifikasi keparahan sing konsisten lan didokumentasi dilacak saindhenging organisasi, kanthi praktik postmortem sing tenan tanpa nyalahake.
- **Tingkat 4, Ngatur:** Frekuensi insiden lan MTTR ditinjau bareng, item tindakan postmortem dilacak nganti rampung, lan klasifikasi diaudit périodik kanggo konsistensi.
- **Tingkat 5, Orkestrasi:** Organisasi duwe rekam jejak sing dituduhake lan lestari saka praktik tanpa nyalahake sing ngasilake data jujur lan perbaikan sistemik sejati, lan metrik insiden langsung lan andal menehi informasi marang keputusan investasi keandalan.

## Gagasan kanggo dirembug

1. Apa proses postmortem kita bakal lulus tes jujur babagan apa tenan tanpa nyalahake?
2. Kepriye rincian fase, deteksi, pengakuan, resolusi, saka insiden paling alon kita bubar iki?
3. Apa rong tim bakal ngklasifikasi keparahan insiden signifikan pungkasan kita kanthi cara sing padha?
4. Pira persentase item tindakan postmortem anyar kita sing wis sejatine rampung?
5. Apa wedi disalahake tau mbentuk kepriye insiden dilaporake utawa dirembug ing tim kita?

## Poin utama

- **Budaya postmortem tanpa nyalahake iku prasyarat** kanggo data insiden sing dipercaya; wedi disalahake ngrusak pelaporan, kacepetan pengakuan, lan klasifikasi padha.
- Pecahna wektu tanggapan dadi fase **deteksi, pengakuan, lan resolusi**, saben nuduhake perbaikan sing beda.
- Klasifikasi keparahan nganggo **kriteria konsisten, didokumentasi, lan diaudit**, niru disiplin cacat lolos topik 5.1.
- Tinjaunen **frekuensi insiden lan MTTR bareng**, ora tau piyambak, disiplin pasangan padha karo metrik stabilitas DORA.
- Lacaken **item tindakan postmortem nganti rampung**; metrik iku produk sampingan saka praktik apik, dudu tujuane.

## Referensi lan bacaan luwih lengkap

- *Site Reliability Engineering: How Google Runs Production Systems*, dening Betsy Beyer, Chris Jones, Jennifer Petoff, lan Niall Richard Murphy, eds. (praktik postmortem tanpa nyalahake lan metrik insiden).
- *The Site Reliability Workbook*, dening Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara, lan Stephen Thorne, eds. (pituduh praktis tanggapan insiden lan postmortem).
- *The Field Guide to Understanding Human Error*, dening Sidney Dekker (kasus dhasar kanggo investigasi kegagalan sing sistemik lan tanpa nyalahake).
- Allspaw, John, "Blameless PostMortems and a Just Culture," Etsy Engineering Blog (2012): artikulasi awal lan berpengaruh babagan praktik tanpa nyalahake ing operasi piranti lunak.
