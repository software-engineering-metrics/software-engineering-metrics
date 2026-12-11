# Uvod

Ova knjiga je radni vodič za dobro mjerenje [softverskog inženjerstva](https://en.wikipedia.org/wiki/Software_engineering), za timove od startupa s pet osoba do poduzeća s više tisuća inženjera ili vladine agencije koja izvještava prema zakonskom okviru učinka. Postoji jer je većina savjeta o metrikama ili sažetak okvira bez operativnih detalja ili popis značajki dobavljača alata. Ova knjiga pokušava biti ni jedno ni drugo: ima stav o tome što mjeriti, izričita je o tome kako se svaka metrika igra i praktična o tome kako voditi program metrika kojem tim vjeruje umjesto da ga se boji.

## Za koga je ovo

Primarna publika su ljudi koji biraju što organizacija mjeri: inženjerski voditelji, staff i principal inženjeri, timovi platforme i DevOpsa te voditelji programa i proizvoda. Sekundarna publika je svaki inženjer koji želi razumjeti razloge iza nadzorne ploče koju se od njega traži da pomakne i kako osporiti metriku koja je prestala služiti svrsi. Ne morate je čitati od korica do korica. Svaka tema stoji sama za sebe, najprije navodi svoja načela i završava praktičnim zaključcima, modelom zrelosti i referencama.

## Kako je knjiga organizirana

Knjiga je podijeljena na **dijelove** (cijeli brojevi) i **teme** (decimale). Tema **N.0** uvodi svaki dio i objašnjava kako su njegove teme povezane; teme **N.1, N.2, …** pokrivaju teme u dubinu.

- **1. dio, Temelji mjerenja:** zašto uopće mjeriti, Goodhartov zakon i psihologija igranja, odabir ishoda umjesto izlaza, upravljanje i vlasništvo, izvori podataka i statistička pismenost koju treba svaki program metrika.
- **2. dio, Metrike toka:** Flow Framework, njegove stavke toka i pet metrika toka, cycle time, teorija redova čekanja, klasične Lean metrike toka vrijednosti, metrike pull requestova i pregleda koda te DORA okvir kao referentna tema.
- **3. dio, Iskustvo programera i okvir SPACE:** okvir SPACE i njegovih pet dimenzija te kako provesti anketu o iskustvu programera a da ne postane natjecanje u popularnosti.
- **4. dio, Metrike koda i kvalitete:** složenost, pokrivenost testovima i učinkovitost, churn i žarišta, statička analiza, tehnički dug i dokumentacija.
- **5. dio, Metrike proizvoda i poslovanja:** pobjegle greške, usvajanje značajki, ishodi za kupce i poslovanje, jedinična ekonomija i povrat ulaganja.
- **6. dio, Metrike pouzdanosti, operacija i sigurnosti:** SLI-ovi, SLO-ovi i proračuni pogrešaka, metrike incidenata, dežurstvo i kapacitet te metrike sigurnosti i ranjivosti.
- **7. dio, Metrike u doba umjetne inteligencije:** pomak paradigme generativne umjetne inteligencije, kako mjeriti razvoj uz pomoć umjetne inteligencije, rizik napuhivanja metrika i zašto telemetrija ishoda postaje sjeverna zvijezda kako izlaz postaje jeftin.
- **8. dio, Izgradnja programa metrika:** oblikovanje nadzorne ploče, izgraditi ili kupiti, uvođenje metrika bez stvaranja straha, model zrelosti i plan puta postupnog usvajanja.
- **9. dio, Dodaci:** pojmovnik, referenca definicija i formula metrika, kontrolni popisi, predlošci, samoprocjena zrelosti, reference i kazalo.

## Vodeća načela

Osam načela čini okosnicu knjige:

1. **Mjera koja postane cilj prestaje biti dobra mjera.** Oblikujte protiv Goodhartova zakona od početka, a ne nakon što se pojavi izobličenje.
2. **Ishodi ispred izlaza ispred aktivnosti.** Ponderirajte svaki skup metrika prema onome što se promijenilo za kupca ili poslovanje, a ne prema onome što je tim proizveo ili koliko je bio zaposlen.
3. **Svaka poticana metrika treba zaštitnu ogradu.** Uparite brzinu s kvalitetom, propusnost sa stabilnošću i nikad ne jurite jedan broj izolirano.
4. **Mjerite sustave, a ne ljude.** Metrika koja individualizira krivnju razara povjerenje i poziva igranje; metrika koja otkriva ograničenje sustava poziva poboljšanje.
5. **Preferirajte instrumentaciju umjesto samoprijave gdje je možete dobiti, a samoprijavu gdje ne možete.** Brojevi postavljanja dolaze iz cjevovoda; zadovoljstvo dolazi pitanjem.
6. **Metrika zaslužuje svoje mjesto ili se povlači.** Svaka pločica na nadzornoj ploči troši pozornost. Obrezujte namjerno.
7. **Definicije su važnije od nadzornih ploča.** Dva tima koja računaju "lead time" različito potrošit će više vremena prepirući se oko broja nego djelujući prema njemu.
8. **Generativna umjetna inteligencija je razlog za preispitivanje, a ne samo za novo mjerenje osnovne razine.** Kad izlaz postane jeftin, metrikama izgrađenima oko volumena izlaza trebaju nove zaštitne ograde, a ne samo novi ciljevi.

## Presječne teme

[Goodhartov zakon](https://en.wikipedia.org/wiki/Goodhart%27s_law) je jedina tema koja prolazi kroz svaki dio ove knjige, a ne samo temu 1.2. Svaka tema obitelji metrika navodi kako se metrika koju pokriva igra i koja zaštitna ograda to hvata. Obveze izvještavanja vlade i poduzeća, gdje metrika može nositi zakonsku ili ugovornu težinu, tretiraju se kao ulazi dizajna u cijelosti, a ne naknadna misao ograničena na jednu temu.

## Kako je koristiti

Usvajajte postupno; nemojte velikim praskom nametati nadzornu ploču timu koji je nikad nije imao. Počnite tamo gdje je bol najveća, koristite model zrelosti svake teme da se iskreno smjestite i neka plan puta usvajanja (tema 8.5) odredi redoslijed rada. Cilj nije zid grafikona. To je organizacija koja može reći, dokazima, radi li ono što radi i koja vjeruje vlastitim brojevima dovoljno da djeluje prema njima.
