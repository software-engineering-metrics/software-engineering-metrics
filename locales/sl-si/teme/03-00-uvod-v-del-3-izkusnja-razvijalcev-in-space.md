# 3.0 Uvod v del 3: Izkušnja razvijalcev in okvir SPACE

Del 2 je dostavo meril od zunaj: kako hitro in kako varno koda potuje po
cevovodu. Ta del meri izkušnjo ljudi, ki to kodo ustvarjajo, in obstaja, ker je
lahko sam nabor metrik dostave videti odlično, medtem ko ljudje za njim
izgorevajo, se utapljajo v prekinitvah ali se tiho odklapljajo. Organizacija, ki
spremlja le metrike DORA, jih lahko leto ali dve izboljšuje s trdim stiskanjem
ekipe, vse dokler odhodi, zlom kakovosti ali izgorelost dobička ne izbrišejo v
hipu. Ta del je protiutež.

Osrednji del je [okvir SPACE](https://queue.acm.org/detail.cfm?id=3454124), ki so
ga razvili raziskovalci Microsofta, GitHuba in Univerze Victoria prav kot
popravek navade industrije, da produktivnost razvijalcev meri z enim, lahko
izigrljivim nadomestkom, kot so vrstice kode ali število commitov. SPACE obsega
pet razsežnosti: zadovoljstvo in dobro počutje, uspešnost, dejavnost,
komunikacijo in sodelovanje ter učinkovitost in tok. Osrednja disciplina okvira
in razlog, da ga ta del obravnava enako strogo, kot del 2 svoje metrike toka, je,
da nobeni razsežnosti sami ne gre zaupati; vrednost izhaja prav iz tega, da vseh
pet gledate skupaj, tako da ekipa ne more biti videti dobra na eni osi tako, da
tiho škodi drugi.

Velikim ekipam metrike izkušnje razvijalcev odgovorijo na vprašanje, na katero
DORA ne more: ali je ta uspešnost dostave vzdržna in ali organizacija obdrži
ljudi, ki jo ustvarjajo. Velika podjetja, ki ta del prezrejo, ceno navadno
odkrijejo iz podatkov o odhodih in izstopnih pogovorov, veliko po tem, ko je
škoda storjena; javne organizacije, ki pogosto delujejo ob omejitvah plač javnega
sektorja, ki jim ne dovoljujejo tekmovati zgolj z nagrajevanjem, imajo posebej
močne razloge, da izkušnjo razvijalcev obravnavajo kot prvovrstno, dejavno
upravljano skrb namesto kot naknadno misel.

## Teme v tem delu

- **3.1 Okvir SPACE:** Vseh pet razsežnosti skupaj, zakaj nobeni sami ne gre
  zaupati in kako iz njih zgraditi res uravnotežen nabor metrik.
- **3.2 Metrike zadovoljstva in dobrega počutja:** Merjenje izpolnjenosti,
  frustracije in tveganja izgorelosti, razsežnosti, ki je nobena sistemska
  telemetrija ne more opazovati neposredno.
- **3.3 Metrike uspešnosti in nadomestni kazalniki izidov:** Razsežnost, ki jo je
  najlažje zamenjati z dejavnostjo, in kako namesto tega meriti resničen
  prispevek k izidom.
- **3.4 Metrike dejavnosti in njihove meje:** Števila commitov, vrstice kode in
  zakaj je to najnevarnejša razsežnost za pretirano obtežitev.
- **3.5 Metrike komunikacije in sodelovanja:** Kako informacije dejansko tečejo
  med ljudmi in ekipami in kakšen je zdrav vzorec.
- **3.6 Učinkovitost in tok: poglobljeno delo in prekinitve:** Varovanje
  neprekinjenega časa, ki ga pravo inženirsko delo potrebuje, in merjenje
  trenja, ki ga razjeda.
- **3.7 Ankete o izkušnji razvijalcev in metrike DevEx:** Kako izvesti anketo, ki
  da zaupanja vreden signal namesto tekmovanja v priljubljenosti, in kako jo
  združiti z objektivnimi podatki.

## Kako se te teme povezujejo

Tema 3.1 vseh pet razsežnosti SPACE uvede skupaj, teme od 3.2 do 3.6 pa nato vsako
razsežnost obravnavajo poglobljeno, v vrstnem redu, v katerem jih predstavljajo
raziskovalci SPACE. Tema 3.7 del sklene s praktično mehaniko zasnove anket, saj
zadovoljstvo, uspešnost in sodelovanje delno slonijo na samoporočanih podatkih
(razlikovanje instrumentacije in samoporočanja iz teme 1.5 je neposredno
pomembno skozi ves ta del), slabo zasnovana anketa pa spodkoplje vse prejšnje
teme.

Osrednja disciplina tega dela, ravnotežje med razsežnostmi namesto moči v eni, je
najjasnejši delujoči primer knjige za načelo izidov pred izložki iz teme 1.3,
uporabljeno na ljudeh namesto na cevovodu dostave. Dejavnost (tema 3.4) je
razsežnost SPACE, najbolj podobna čisti izložkovni metriki, in ta del jo tako
tudi obravnava: koristna kot en vhod med petimi, nevarna kot samostojen signal.
Prebran ob delu 2 ta del dopolni sliko, ki je sama DORA ne da: ne le, ali se
programje dostavlja hitro in varno, temveč ali ljudje, ki ga dostavljajo, ta
tempo lahko vzdržijo.
