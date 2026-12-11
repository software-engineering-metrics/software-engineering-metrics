# 9.1 Pojmovnik

Definicije pojmova i akronima korištenih kroz knjigu. Svaki unos navodi temu u kojoj se pojam uvodi u dubinu.

**Metrika aktivnosti (activity metric).** Broj pokreta u inženjerstvu (commiti, pull requestovi, linije koda) koji mjeri volumen, a ne vrijednost. Vidi temu 3.4.

**Faktor autobusa (bus factor).** Broj ljudi koji bi morali postati nedostupni prije nego sustav ili dio znanja postane neodrživ. Faktor autobusa jedan je ozbiljan rizik. Vidi temu 3.5.

**Stopa neuspjeha promjena (change failure rate).** Postotak postavljanja koja uzrokuju neuspjeh u produkciji koji traži otklanjanje. Jedna od četiri DORA metrike. Vidi temu 2.10.

**Kontrolni grafikon (control chart).** Grafikon koji pokazuje uobičajeni raspon varijacije metrike kroz vrijeme, korišten za razlikovanje istinskog pomaka od običnog šuma. Vidi temu 1.6.

**Cycle time.** Unutarnja raščlamba lead timea na faze: kodiranje, pregled, testiranje i postavljanje. Vidi temu 2.6.

**CVSS (Common Vulnerability Scoring System).** Standardizirana ljestvica za ocjenjivanje ozbiljnosti sigurnosne ranjivosti. Vidi temu 6.4.

**Ciklomatska složenost (cyclomatic complexity).** Broj neovisnih putova kroz tok upravljanja dijela koda, koji je 1976. uveo Thomas J. McCabe. Vidi temu 4.1.

**DevEx (iskustvo programera).** Šire okvirenje srodno okviru SPACE, organizirano oko petlji povratnih informacija, kognitivnog opterećenja i stanja toka. Vidi temu 3.7.

**Učestalost postavljanja (deployment frequency).** Koliko često tim uspješno isporučuje u produkciju. Jedna od četiri DORA metrike. Vidi temu 2.10.

**DORA metrike.** Četiri metrike iz programa DevOps Research and Assessment: učestalost postavljanja, lead time za promjene, stopa neuspjeha promjena i vrijeme oporavka od neuspjelog postavljanja. Vidi temu 2.10.

**Proračun pogrešaka (error budget).** Dopušteni manjak između cilja razine usluge i 100% pouzdanosti, tretiran kao potrošiv resurs. Vidi temu 6.1.

**Pobjegla greška (escaped defect).** Greška koja dosegne produkciju i utječe na stvarnog korisnika, za razliku od one uhvaćene u pregledu ili testiranju. Vidi temu 5.1.

**FinOps.** Disciplina unošenja financijske odgovornosti u promjenjivu potrošnju za infrastrukturu u oblaku. Vidi temu 5.4.

**Raspodjela toka (flow distribution).** Udio dovršenih stavki toka koje pripadaju svakoj vrsti stavke toka u danom razdoblju. Vidi temu 2.3.

**Učinkovitost toka (flow efficiency).** Omjer vremena aktivnog rada i ukupnog proteklog vremena za dio posla koji se kreće kroz cjevovod isporuke. Vidi temu 2.5.

**Flow Framework.** Upravljački model, koji je stvorio Mik Kersten, a koji tretira isporuku softvera kao tok vrijednosti i mjeri ga s četiri vrste stavki toka i pet metrika toka. Vidi temu 2.1.

**Stavka toka (flow item).** Jedinica rada Flow Frameworka: značajka, greška, rizik ili stavka duga, klasificirana pri prihvatu. Vidi temu 2.2.

**Opterećenje toka (flow load).** Ukupan broj stavki toka koje su trenutno aktivne ili čekaju u toku vrijednosti, naziv Flow Frameworka za posao u tijeku. Vidi temu 2.4.

**Vrijeme toka (flow time).** Ukupno proteklo vrijeme od ulaska stavke toka u tok vrijednosti do njezine isporuke, koje obuhvaća cijeli tok vrijednosti, a ne samo inženjerstvo. Vidi temu 2.4.

**Brzina toka (flow velocity).** Broj stavki toka dovršenih u danom razdoblju, mjera propusnosti u Flow Frameworku. Vidi temu 2.3.

**Goodhartov zakon (Goodhart's law).** Načelo da kad mjera postane cilj, prestaje biti dobra mjera. Središnja, vodeća ideja ove knjige. Vidi temu 1.2.

**Metrika zaštitne ograde (guardrail metric).** Uparena protumetrika koja se ne smije pogoršati dok se poticana metrika poboljšava, osmišljena da hvata igranje. Vidi temu 1.2.

**Žarište (hotspot).** Datoteka ili modul koji se i često mijenja (visok churn) i vrlo je složen, identificiran analizom žarišta. Vidi temu 4.3.

**Lead time za promjene (lead time for changes).** Vrijeme od prvog commita promjene koda do njezina uspješnog postavljanja u produkciju. Jedna od četiri DORA metrike. Vidi temu 2.10.

**Littleov zakon (Little's law).** Dokaz da je prosječan broj stavki u stabilnom redu jednak prosječnoj stopi dolaska pomnoženoj s prosječnim vremenom koje stavka provede u sustavu. Primijenjeno na isporuku, posao u tijeku jednak je stopi dolaska puta cycle time. Vidi temu 2.7.

**Stablo metrika (metric tree).** Struktura koja povezuje metriku ishoda na vrhu kroz njezine pokretače do operativnih metrika koje posjeduju pojedini timovi. Vidi temu 1.3.

**MTTA (prosječno vrijeme do potvrde).** Vrijeme od obavijesti o incidentu do trenutka kad netko preuzme odgovornost za odgovor. Vidi temu 6.2.

**MTTD (prosječno vrijeme do otkrivanja).** Vrijeme od stvarnog početka incidenta do trenutka kad netko primijeti da se dogodio. Vidi temu 6.2.

**MTTR (prosječno vrijeme oporavka / prosječno vrijeme rješavanja).** Vrijeme do potpunog vraćanja usluge nakon neuspjeha. Koristi se i za neuspjehe uzrokovane postavljanjem (tema 2.10) i za opće incidente (tema 6.2).

**Mutacijsko testiranje (mutation testing).** Tehnika koja namjerno uvodi male, umjetne greške u kod da provjeri hvata li ih zaista skup testova, kao dopuna pokrivenosti. Vidi temu 4.2.

**Metrika sjeverne zvijezde (north-star metric).** Jedina mjera koja najbolje hvata temeljnu vrijednost koju organizacija isporučuje, na vrhu stabla metrika. Vidi temu 1.3.

**Telemetrija ishoda (outcome telemetry).** Kontinuirano, instrumentirano mjerenje stvarnih ishoda umjesto aktivnosti ili izlaza. Vidi temu 7.4.

**Postotak potpunog i točnog (%C/A).** Postotak jedinica koje nizvodni tim može obraditi bez potrebe za prepravkom, iz klasičnog Lean mapiranja toka vrijednosti. Vidi temu 2.8.

**Vrijeme obrade (process time, PT).** Stvarno vrijeme praktičnog rada na jednoj jedinici, različito od vremena čekanja, iz klasičnog Lean mapiranja toka vrijednosti. Vidi temu 2.8.

**Teorija redova čekanja (queueing theory).** Matematičko proučavanje redova čekanja, primijenjeno na cjevovode isporuke da objasni kako posao u tijeku, stopa dolaska i iskorištenost pokreću vrijeme čekanja. Vidi temu 2.7.

**ROI (povrat ulaganja).** Financijski povrat inicijative u odnosu na njezin trošak, ovdje izgrađen iz dokumentiranih dokaza o trošku i ishodu, a ne iz pretpostavke. Vidi temu 5.5.

**Rolled throughput yield.** Postoci potpunog i točnog svake faze u toku vrijednosti pomnoženi zajedno, otkrivajući kako se prepravak nakuplja kroz višefazni cjevovod. Vidi temu 2.8.

**SLI (pokazatelj razine usluge).** Izravno izmjeren signal zdravlja usluge, poput latencije ili stope pogrešaka. Vidi temu 6.1.

**SLO (cilj razine usluge).** Ciljani raspon za pokazatelj razine usluge. Vidi temu 6.1.

**Okvir SPACE.** Petodimenzionalni okvir za produktivnost programera: Satisfaction and well-being (zadovoljstvo i dobrobit), Performance (učinak), Activity (aktivnost), Communication and collaboration (komunikacija i suradnja) i Efficiency and flow (učinkovitost i tok). Vidi temu 3.1.

**SRE (inženjerstvo pouzdanosti stranica).** Disciplina, koju je pokrenuo Google, primjene pristupa softverskog inženjerstva na operacije i pouzdanost. Vidi temu 6.1.

**Takt time.** Najdulje prihvatljivo vrijeme za dovršetak jedinice posla da bi se čisto uskladilo s potražnjom kupaca, iz klasičnog Lean mapiranja toka vrijednosti. Vidi temu 2.8.

**Tehnički dug (technical debt).** Nakupljeni trošak prošlih prečaca u bazi koda, metafora za upravljiv kompromis, a ne sramotnu tajnu. Vidi temu 4.5.

**TCO (ukupni trošak vlasništva).** Puni trošak inicijative ili sustava kroz njegov životni vijek, uključujući trajno održavanje i infrastrukturu, a ne samo početni trošak. Vidi temu 5.5.

**Jedinična ekonomija (unit economics).** Trošak izražen po smislenoj jedinici isporučene vrijednosti (po kupcu, po transakciji), a ne kao neprozirni ukupni iznos. Vidi temu 5.4.

**Iskorištenost (utilization).** Udio raspoloživog kapaciteta resursa koji je zauzet, izračunat kao stopa dolaska podijeljena sa stopom usluživanja. Vrijeme čekanja raste oštro, a ne postupno, kako se iskorištenost približava punom kapacitetu. Vidi temu 2.7.

**Tok vrijednosti (value stream).** Cjelovit slijed aktivnosti koji pretvara ideju u vrijednost koju kupac prima, jedinica mjerenja Flow Frameworka. Vidi temu 2.1.

**Isprazna metrika (vanity metric).** Metrika koja pouzdano raste, izgleda impresivno i ne mijenja nijednu odluku. Vidi temu 1.1.

**Posao u tijeku (work in process, WIP).** Broj stavki na kojima se aktivno radi u bilo kojem trenutku kroz tim ili sustav. Vidi temu 2.5.
