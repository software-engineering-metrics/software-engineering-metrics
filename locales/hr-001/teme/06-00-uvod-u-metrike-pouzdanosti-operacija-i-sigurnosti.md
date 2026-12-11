# 6.0 Uvod u 6. dio: Metrike pouzdanosti, operacija i sigurnosti

Drugi dio pokrio je kako promjena stiže od commita do produkcije; ovaj dio pokriva što se događa nakon što ondje radi, neograničeno dugo, u stvarnim uvjetima koje tim ne može u potpunosti kontrolirati. Metrike pouzdanosti, operacija i sigurnosti su mjesto gdje se obećanja softverskog inženjerstva susreću s trajnom stvarnošću: ne "je li postavljanje uspjelo" nego "radi li ovaj sustav ispravno, noć za noći, pod opterećenjem, pod napadom i pod pritiskom rotacije dežurstva koja mora biti održiva godinama, a ne samo do sljedećeg incidenta".

Četiri teme ovog dijela slijede namjeran slijed. Pokazatelji i ciljevi razine usluge (tema 6.1) uspostavljaju rječnik i disciplinu postavljanja ciljeva o kojima ovisi sve ostalo u ovom dijelu. Metrike incidenata (tema 6.2) mjere što se događa kad se cilj promaši. Metrike dežurstva i kapaciteta (tema 6.3) mjere ljudski i infrastrukturni trošak održavanja ispunjenog cilja. Metrike sigurnosti i ranjivosti (tema 6.4) proširuju istu disciplinu pouzdanosti na različit ali blisko povezan rizik: ne "hoće li ovo propasti samo od sebe" nego "hoće li netko to namjerno uzrokovati". Sve četiri teme dijele središnju disciplinu ove knjige: imenujte metriku, imenujte kako se igra i uparite je sa zaštitnom ogradom koja to igranje hvata.

Za velike timove metrike ovog dijela su mjesto gdje obećanja inženjerstva postaju ugovorna, a u vladinim kontekstima ponekad i pravna. Poduzeća pišu ugovore o razini usluge (SLA) prema metrikama koje uvodi tema 6.1, sa stvarnim financijskim kaznama za njihovo promašivanje; vladine organizacije upravljaju kritičnom javnom infrastrukturom gdje neuspjeh pouzdanosti ili sigurnosti nosi posljedice daleko izvan bilance jedne tvrtke. Ovaj dio tretira tu težinu ozbiljno u cijelosti.

## Teme u ovom dijelu

- **6.1 Pokazatelji razine usluge, ciljevi i proračuni pogrešaka:** Rječnik i disciplina postavljanja ciljeva koji čine osnovu cjelokupnog inženjerstva pouzdanosti stranica (site reliability engineering) i kako proračun pogrešaka pretvara pouzdanost u potrošiv, upravljiv resurs umjesto nedostižnog apsolutnog.
- **6.2 Metrike incidenata: otkrivanje, odgovor i oporavak:** Mjerenje koliko brzo organizacija primijeti, odgovori na i riješi neuspjeh te disciplina bez okrivljavanja koja to mjerenje drži iskrenim.
- **6.3 Metrike dežurstva, kapaciteta i operativnog opterećenja:** Ljudski i infrastrukturni trošak održavanja pouzdanosti i zašto neodrživo opterećenje dežurstvom na kraju samo postaje problem pouzdanosti.
- **6.4 Metrike upravljanja sigurnošću i ranjivostima:** Proširenje istog discipliniranog pristupa uparenog sa zaštitnim ogradama na sigurnosni rizik, od otkrivanja ranjivosti do otklanjanja.

## Kako su ove teme povezane

Tema 6.1 postavlja temelj na kojem grade sve kasnije teme ovog dijela: bez jasnog cilja razine usluge, "koliko je loš bio ovaj incident" (tema 6.2) i "je li naše opterećenje dežurstvom održivo" (tema 6.3) nemaju zajedničku referentnu točku prema kojoj se mjere. Metrike incidenata iz teme 6.2 su, u stvarnom smislu, zapis potrošnje proračuna pogrešaka koji uvodi tema 6.1; tema 6.3 mjeri održivost ljudskog sustava odgovornog za držanje te potrošnje unutar proračuna; a tema 6.4 primjenjuje isto razmišljanje cilj-i-proračun na sigurnosni položaj koji, nemjeren, obično dobije pozornost samo reaktivno, nakon incidenta, a ne proaktivno.

Ovaj dio izravno se povezuje s drugim dijelom: DORA-ina stopa neuspjeha promjena i vrijeme oporavka od neuspjelog postavljanja (obje pokrivene u temi 2.10) su, redom, vodeći pokazatelj i instanca metrika incidenata ovog dijela. Povezuje se i unaprijed s osmim dijelom, gdje smjernice o nadzornim pločama i zrelosti programa crpe mnogo iz modela proračuna pogrešaka ovog dijela kao radnog primjera pretvaranja apstraktnog cilja (pouzdanost, sigurnost) u konkretan, pratljiv, neapsolutan cilj kojim tim može zaista upravljati iz dana u dan.
