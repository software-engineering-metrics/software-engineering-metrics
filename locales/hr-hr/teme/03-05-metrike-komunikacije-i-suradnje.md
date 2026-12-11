# 3.5 Metrike komunikacije i suradnje

## Pregled i motivacija

**Komunikacija i suradnja** (communication and collaboration), slovo C u SPACE-u (tema 3.1), mjeri kako informacije zaista teku među ljudima i timovima: koliko je dokumentacija pronalazljiva, koliko ravnomjerno se znanje širi kroz tim, koliko se dobro koordiniraju međutimske ovisnosti i kako se novi članovi tima uključuju u tok zajedničkog razumijevanja. Ova dimenzija je često najmanje instrumentirana od pet, upravo jer ju je teže promatrati od podataka o isporuci i manje je osobna od podataka o zadovoljstvu, a taj je jaz pogreška, jer su prekidi ovdje često korijenski uzrok problema koji se, pogrešno pripisani, pojavljuju u svakoj drugoj dimenziji.

Rastuća stopa neuspjeha promjena (tema 2.10) koja izgleda kao problem testiranja ponekad je zapravo problem komunikacije: tim koji nije znao za promjenu ovisnosti dok se nije pokvarilo u produkciji. Padajući trend zadovoljstva (tema 3.2) koji izgleda kao problem opterećenja ponekad je zapravo problem izolacije: inženjer koji je tiho isključen iz razgovora u kojima se donose odluke. Središnji argument ove teme je da komunikacija i suradnja zaslužuju izravno mjerenje upravo zato što se njihovi neuspjesi maskiraju kao drugi problemi, a tim koji juri pogrešan korijenski uzrok troši stvaran trud popravljajući pogrešnu stvar.

Za velike timove ova dimenzija postaje strukturno teže održiva upravo kako postaje važnija. Koordinacija tima od pet ljudi događa se kroz svakodnevnu blizinu i traži gotovo nikakvo namjerno mjerenje; organizacija od petsto ljudi raširena kroz vremenske zone i poslovne jedinice ovisi o dokumentaciji, pronalazljivosti i mehanizmima međutimske koordinacije koji moraju biti namjerno dizajnirani i aktivno nadzirani, jer neformalni kanali koji su radili u malom mjerilu jednostavno ne sežu tako daleko.

## Ključna načela

- **Prekidi komunikacije često se maskiraju kao drugi problemi.** Problem kvalitete ili zadovoljstva može imati korijenski uzrok u suradnji.
- **Ovu je dimenziju najteže automatski instrumentirati**, a iskušenje je potpuno je preskočiti; namjerno se tome oduprite.
- **Koncentracija znanja je mjerljiv rizik, a ne samo nejasna briga.** Pratite koliko usko se drži kritično znanje.
- **Trenje međutimskih ovisnosti često je nevidljivo uključenim timovima** dok ga netko izravno ne izmjeri.
- **Brzina uključivanja je izravna, mjerljiva zamjena za to koliko dobro zajedničko razumijevanje zaista teče** u organizaciji.

## Preporuke

### Izravno mjerite koncentraciju znanja

Pratite koliko ljudi može kompetentno pregledati, mijenjati ili održavati svaku kritičnu komponentu sustava: komponenta s samo jednom kvalificiranom osobom ima **[faktor autobusa](https://en.wikipedia.org/wiki/Bus_factor)** (bus factor) jedan, ozbiljan i često nevidljiv rizik (tema o održavanju dugovječnih sustava u srodnoj knjizi `software-engineering-guide` to pokriva dublje). Podaci kontrole verzija (blame), u kombinaciji sa zapisima rotacije dežurstava, mogu automatski izvući tu koncentraciju: potražite komponente gdje jedan autor ili jedan dežurni odgovornik čini nesrazmjeran udio promjena ili odgovora na incidente kroz smisleno razdoblje.

### Mjerite trenje međutimskih ovisnosti izravnim signalom

Pratite koliko dugo međutimski zahtjev, potrebna promjena API-ja, ažuriranje zajedničke biblioteke, koordinirano izdanje, traje od podizanja do rješavanja, slično po duhu razlaganju cycle timea iz teme 2.6 ali primijenjeno specifično na međutimsku, a ne unutartimsku koordinaciju. Tim koji dosljedno čeka tjednima na ovisnost koju posjeduje drugi tim ima problem suradnje koji se neće jasno pokazati ni u internim metrikama isporuke ijednog tima.

### Koristite pronalazljivost dokumentacije, a ne samo postojanje dokumentacije, kao signal

Wiki pun zastarjelih ili nepronalazljivih stranica nije dokaz dobre komunikacije samo zato što sadržaj tehnički negdje postoji. Gdje je moguće, pratite koliko se često dokumentaciji zaista pristupa, koliko često novi član tima prijavljuje da ne može naći odgovor koji mu je trebao ili koliko se često isto pitanje iznova postavlja u kanalu za razgovor jer odgovor, iako dokumentiran, nije bio pronalazljiv. To izravno povezuje kvalitetu dokumentacije (tema 4.6) s brigama ove dimenzije o suradnji.

### Pratite vrijeme uključivanja do produktivnog doprinosa kao izravnu zamjenu

Vrijeme od pridruživanja novog člana tima do njegova prvog smislenog, neovisnog doprinosa snažna je, praktična zamjena za to koliko dobro zajedničko razumijevanje zaista teče u organizaciji: tim u kojem znanje živi u potpunosti u glavama ljudi uključuje sporo i nepredvidivo; tim s istinski dobrom dokumentacijom, jasnim vlasništvom i dostupnim mentorstvom uključuje brže i dosljednije. Pratite ovu metriku izričito i dugo ili vrlo promjenjivo vrijeme uključivanja tretirajte kao signal suradnje, a ne samo HR brigu.

### Povremeno mapirajte stvarne komunikacijske mreže, a ne samo organizacijske sheme

Organizacijska shema opisuje tko bi trebao izvještavati kome; rijetko opisuje tko zaista s kim razgovara da obavi posao. Povremena, lagana analiza obrazaca komunikacije, mreža pregleda koda (tko pregledava čiji rad) ili preklapanja prisutnosti na sastancima može otkriti stvarnu strukturu suradnje koja se znatno razlikuje od formalne organizacijske sheme, često izlažući neformalno usko grlo (jedna osoba kroz koju svi prolaze) ili izoliran džep (podtim koji je odlutao iz šireg toka informacija) koji bi inače ostao nevidljiv.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Bez izravnog mjerenja suradnje | Nizak trošak | Korijenski uzroci pogrešno se pripisuju drugim dimenzijama; rizici ostaju nevidljivi |
| Praćenje koncentracije znanja | Izravno izvlači stvaran, ozbiljan rizik (faktor autobusa) | Traži kombiniranje podataka iz više sustava (kontrola verzija, dežurstva) |
| Praćenje trenja međutimskih ovisnosti | Otkriva probleme koordinacije nevidljive unutar bilo kojeg tima | Traži namjernu instrumentaciju; nije automatski iz postojećih alata |
| Mapiranje komunikacijske mreže | Otkriva stvarnu, neformalnu strukturu iza organizacijske sheme | Može djelovati invazivno ako se ne obrađuje s jednakom pažnjom kao podaci o zadovoljstvu |

Središnja napetost je **teškoća instrumentacije naspram dijagnostičke vrijednosti**. Ovu je dimenziju istinski teže automatski mjeriti od podataka o isporuci ili aktivnosti, i upravo je zato mnoge organizacije preskaču, iako su njezini neuspjesi često skriveni korijenski uzrok problema pripisanih drugim dimenzijama. Riješite napetost započinjanjem s najvrjednijim, najlakše rješivim signalima, koncentracijom znanja i trenjem međutimskih ovisnosti, oba izvediva uglavnom iz postojećih podataka kontrole verzija i praćenja zadataka, prije pokušaja ambicioznije analize komunikacijske mreže.

## Pitanja za raspravu s timom

1. **Znamo li svoj faktor autobusa za svaku kritičnu komponentu sustava ili bismo to saznali tek na teži način kad jedina osoba koja je razumije bude nedostupna?** Izvucite podatke kontrole verzija i dežurstava za svoje najkritičnije sustave i iskreno provjerite koliko je znanje zaista koncentrirano.

2. **Koliko dugo obično traje rješavanje međutimskog zahtjeva za ovisnost i bi li ijedan uključeni tim primijetio to trenje bez namjernog mjerenja?** Odaberite nedavnu međutimsku ovisnost i pratite njezinu stvarnu vremensku liniju; odgovor je često duži, i manje vidljiv uključenima, nego što je ijedan tim pretpostavljao.

3. **Kad smo nedavno imali problem kvalitete ili zadovoljstva, je li prekid komunikacije ili suradnje mogao biti dio stvarnog korijenskog uzroka?** Pogledajte unatrag nedavni incident ili pad zadovoljstva i postavite to pitanje specifično, umjesto prihvaćanja prvog, očitijeg objašnjenja.

4. **Koliko dugo novom članu tima treba da napravi prvi smisleni, neovisni doprinos i koliko ta vremena variraju od osobe do osobe?** Dugo ili vrlo promjenjivo vrijeme uključivanja izravan je, mjerljiv simptom toga koliko dobro zajedničko razumijevanje zaista teče u vašem timu.

5. **Odgovara li naša neformalna komunikacijska mreža našoj formalnoj organizacijskoj shemi ili se razvilo skriveno usko grlo ili izoliran džep koji nitko nije imenovao?** Ako to nikad niste izravno pogledali, ta odsutnost je sama po sebi vrijedna rasprave.

6. **Je li naša dokumentacija zaista pronalazljiva ili samo postoji negdje gdje ju je teško naći?** Pitajte nedavnog novog člana tima ili namjerno pokušajte odgovoriti na stvarno pitanje koristeći samo svoje dokumentirane resurse i vidite kako iskustvo zaista prolazi.

## Pogled po sektorima

**Startup.** Komunikacija se u malom timu događa prirodno kroz blizinu i svakodnevni razgovor, a formalno mjerenje je obično nepotrebno. Rizik na koji treba paziti je faktor autobusa koji se opasno koncentrira kako tim raste preko veličine do koje neformalna osmoza još dopire do svih, često oko osam do dvanaest ljudi.

**Malo poduzeće.** Jednostavan, povremen, iskren razgovor, "tko je jedina osoba koja razumije ovaj sustav", često otkriva najkritičnije rizike koncentracije znanja bez potrebe za formalnom instrumentacijom. Prvo prioritizirajte dokumentiranje dva ili tri najkrhkija, najkoncentriranija područja znanja.

**Veliko poduzeće.** Trenje međutimskih ovisnosti i koncentracija znanja ovdje se loše skaliraju, jer više timova znači više površine koordinacije i više kritičnih sustava koji mogu završiti u vlasništvu sve manjeg kruga stalnih stručnjaka. Namjerno uložite u instrumentaciju koju ova tema preporučuje, jer neformalna svijest istinski ne može pokriti organizaciju na ovoj razini.

**Vlada.** Dugovječni sustavi i dugi radni staž uobičajeni u organizacijama javnog sektora mogu stvoriti ozbiljan rizik faktora autobusa skriven iza prividne stabilnosti, jer sustav koji desetljeće nije promijenio ruke može ovisiti u potpunosti o jednoj ili dvije osobe pred mirovinom. Mjerenje koncentracije znanja tretirajte kao brigu o kontinuitetu poslovanja, a ne samo inženjersku ljubaznost.

## Primjeri

**Veliko poduzeće.** Platformski tim jedne logističke tvrtke otkrio je, tek nakon kritičnog incidenta tijekom godišnjeg odmora ključnog inženjera, da osnovni algoritam usmjeravanja ima efektivni faktor autobusa jedan: povijest kontrole verzija pokazala je da je jedna osoba napisala preko 90% nedavnih promjena komponente, a zapis rotacije dežurstava pokazao je da je ista osoba osobno riješila svaki srodni incident u prethodne dvije godine. Tim je uveo namjeran program širenja znanja, sesije u paru i rotaciju vlasništva nad srodnim incidentima, a naknadna analiza osam mjeseci kasnije pokazala je da je faktor autobusa porastao na četiri, uz izvornog inženjera oslobođenog da preuzme novi rad većeg učinka umjesto da ostane trajna jedinstvena točka otkaza.

**Vlada.** Inženjerski tim državne agencije za naknade izmjerio je prvi put trenje međutimskih ovisnosti nakon ponovljenih, neformalno primijećenih kašnjenja u zajedničkoj usluzi provjere prava. Podaci su pokazali da je medijansko čekanje promjene ovisnosti od tima zajedničke usluge iznosilo jedanaest dana, daleko dulje nego što je ijedan tim pretpostavljao kad su neformalno pitani, a korijenski uzrok pokazao se nejasnim, nedokumentiranim postupkom zahtjeva, a ne nedostatkom kapaciteta. Objavljivanje jasnog, jednostavnog postupka zahtjeva i obvezujućeg cilja vremena odgovora za zajedničku uslugu spustilo je medijansko čekanje ispod dva dana unutar jednog kvartala, bez dodatnog osoblja.

## Poslovni argument: motivi, ROI i TCO

Povrat izravnog mjerenja komunikacije i suradnje je hvatanje korijenskih uzroka koje druge dimenzije pogrešno pripisuju: problem kvalitete koji izgleda kao jaz u testiranju a zapravo je prekid komunikacije troši trud kad ga tim pokušava popraviti dodavanjem više testova umjesto popravljanja temeljnog neuspjeha koordinacije. Gornji primjer faktora autobusa pokazuje najoštriju verziju tog povrata: organizacija koja proaktivno otkrije i popravi ozbiljan rizik koncentracije znanja izbjegava katastrofalan trošak otkrivanja tijekom stvarne krize, kad je jedina osoba koja je razumjela kritičan sustav istinski nedostupna.

Ukupni trošak vlasništva je uglavnom trud instrumentacije, kombiniranje podataka kontrole verzija, dežurstava i praćenja zadataka na načine koji nisu automatski odmah po instalaciji, plus povremena disciplina izričitog pregleda koncentracije znanja i trenja ovisnosti. Taj je trošak skroman u usporedbi s troškom istinske krize faktora autobusa ili kroničnog, nerješavanog neuspjeha međutimske koordinacije.

## Anti-obrasci i zamke

- **Preskakanje ove dimenzije jer je teško automatski instrumentirati:** ostavlja korijenske uzroke pogrešno pripisane drugim, lakše mjerljivim dimenzijama.
- **Tretiranje organizacijske sheme kao točne slike stvarnih obrazaca komunikacije:** često pogrešno, a jaz je upravo mjesto gdje žive skrivena uska grla.
- **Ignoriranje faktora autobusa dok kriza ne prisili na otkriće:** najštetniji način neuspjeha protiv kojeg ova tema upozorava.
- **Pretpostavka da postojanje dokumentacije znači korisnost dokumentacije:** zastarjeli ili nepronalazljivi sadržaj pruža malo stvarne komunikacijske vrijednosti.
- **Mjerenje međutimskog trenja bez djelovanja na jasan, popravljiv korijenski uzrok kad se nađe:** troši dijagnostičko ulaganje.
- **Tretiranje sporog, promjenjivog uključivanja kao isključivo HR pitanja umjesto inženjerskog signala suradnje:** propušta istinski koristan, mjerljiv signal.

## Model zrelosti

- **Razina 1, Pokretanje:** Komunikacija i suradnja uopće se ne mjere; faktor autobusa i međutimsko trenje otkrivaju se samo kroz krizu.
- **Razina 2, Razvoj:** Postoji neka neformalna svijest o koncentraciji znanja, ali nema dosljednog mjerenja ni proaktivnog istraživanja.
- **Razina 3, Standardizacija:** Faktor autobusa i trenje međutimskih ovisnosti mjere se dosljedno za kritične sustave i zajedničke usluge u cijeloj organizaciji.
- **Razina 4, Upravljanje:** Mapiranje komunikacijske mreže povremeno otkriva skrivena uska grla i izolirane džepove, a vrijeme uključivanja prati se kao izravna zamjena za zdravlje zajedničkog razumijevanja.
- **Razina 5, Orkestracija:** Organizacija proaktivno smanjuje rizik koncentracije znanja i međutimsko trenje prije nego uzrokuju incidente i može pokazati specifične intervencije, namjerno širenje znanja, razjašnjene procese ovisnosti, koje su mjerljivo poboljšale ovu dimenziju.

## Ideje za raspravu

1. Koliki je, iskreno, naš faktor autobusa za naš pojedinačno najkritičniji sustav?
2. Koja je međutimska ovisnost uzrokovala najviše trenja u zadnjem kvartalu i jesmo li je izmjerili?
3. Bi li novi član tima pronašao našu dokumentaciju ili samo otkrio da tehnički negdje postoji?
4. Odgovara li naša neformalna komunikacijska mreža našoj organizacijskoj shemi?
5. Koji problem kvalitete ili zadovoljstva možda ima korijenski uzrok u suradnji koji nismo istražili?

## Ključni zaključci

- Neuspjesi komunikacije i suradnje često se **maskiraju kao drugi problemi**; korijenski uzrok pogrešno pripisan pogrešnoj dimenziji troši trud.
- Izravno pratite **koncentraciju znanja (faktor autobusa)** koristeći podatke kontrole verzija i dežurstava, umjesto čekanja da je kriza otkrije.
- Izričito mjerite **trenje međutimskih ovisnosti**; obično je nevidljivo uključenim timovima dok se ne izmjeri.
- Koristite **vrijeme uključivanja do produktivnog doprinosa** kao izravnu, praktičnu zamjenu za to koliko dobro zajedničko razumijevanje teče.
- Povremeno mapirajte **stvarne komunikacijske mreže**, jer se često znatno razlikuju od formalne organizacijske sheme.

## Reference i dodatna literatura

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck i Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021).
- *Team Topologies*, autori Matthew Skelton i Manuel Pais (načini interakcije timova i dizajn međutimskih ovisnosti).
- *Peopleware: Productive Projects and Teams*, autori Tom DeMarco i Timothy Lister (neformalne komunikacijske strukture i njihov učinak na produktivnost).
- Conway, Melvin E., "How Do Committees Invent?" (1968): podrijetlo Conwayeva zakona o odnosu strukture komunikacije i strukture sustava.
