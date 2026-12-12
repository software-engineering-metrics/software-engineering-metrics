# 2.0 Uvod v del 2: Metrike toka

Če je del 1 filozofija merjenja, je del 2 kraj, kjer se ta filozofija sreča z
dostavo samo: z metrikami, ki opisujejo ne le, kako hitro in kako varno ekipa
premakne kodo od ideje do delujočega sistema, temveč kakšna vrednost sploh
potuje po tem cevovodu. Ta del je urejen okoli **okvira Flow**, modela, ki ga je
ustvaril Mik Kersten v knjigi *Project to Product* iz leta 2018; dostavo
programske opreme obravnava kot tok vrednosti in temu toku daje skupen besednjak:
štiri vrste elementov toka in pet metrik toka, ki inženirsko dejavnost
povezujejo s poslovno strategijo v izrazih, ki jih netehnični deležnik lahko
dejansko uporabi.

Ta izbira organizacijskega okvira je namerna. Metrike DORA, pogostost uvajanja,
lead time, stopnja neuspešnih sprememb in čas okrevanja, so res raziskovalno
potrjene in ostajajo med najbolje dokazanimi okviri dostave, a merijo mehaniko
cevovoda, ne tega, kar po njem teče. Ekipa lahko kaže odlične številke DORA,
medtem ko se je dejansko dostavljena vrednost tiho premaknila k predelavi ali
stran od dela z dolgom in tveganji, ki ščiti prihodnost sistema. Ta del obravnava
DORA v celoti, a kot eno zaokroženo referenčno temo na koncu (tema 2.10), ker za
večino organizacij nujnejše in pogosteje manjkajoče vprašanje ni »kako hiter je
naš cevovod«, temveč »kaj naš cevovod v resnici dostavlja«. Vsaka tema v tem
delu še vedno sledi disciplini iz dela 1: navede metriko, imenuje, kako se
izigrava, in jo pari z varovalom, ki to izigravanje ujame.

Velikim ekipam metrike toka omogočajo primerjavo med ekipami, ne da bi izgubile
vrednost izpred oči. Platformna, mobilna in podatkovna ekipa imajo lahko v
vsakdanjem delu skoraj nič skupnega, a dosledno izračunani hitrost toka in
porazdelitev toka vodstvu omogočata pošteno vprašanje vsem trem: ali ta ekipa
dostavlja vrsto vrednosti, ki jo njena trenutna faza v resnici zahteva. Velika
podjetja in javne organizacije se na metrike tega dela opirajo, da utemeljijo
naložbe v platforme, primerjajo donos tekmujočih prizadevanj za posodobitev in z
dokazi namesto anekdotami pokažejo, da je inženirska zmogljivost razporejena
tako, kot vodstvo verjame, da je.

## Teme v tem delu

- **2.1 Okvir Flow:** Izvor okvira, njegov model toka vrednosti in zakaj ga
  knjiga namesto same DORA uporablja za ureditev metrik dostave in toka.
- **2.2 Elementi toka: funkcije, napake, tveganja in dolg:** Štirivrstna
  taksonomija okvira, njena razporeditev zmogljivosti z ničelno vsoto in kako se
  razvrščanje izigrava, če se uporabi za nazaj.
- **2.3 Hitrost toka in porazdelitev toka:** Koliko je bilo dostavljeno in
  kakšna vrednost je to bila, vedno brano skupaj.
- **2.4 Čas toka in obremenitev toka:** Kako Littlov zakon dokaže, da se
  preobremenjen tok vrednosti matematično upočasni, ne le verjetno.
- **2.5 Učinkovitost toka in delo v teku:** Zakaj zaposlen ni isto kot hiter in
  kako omejevanje dela v teku protiintuitivno izboljša pretočnost.
- **2.6 Cycle time in njegove sestavine:** Razčlenitev inženirskega časa
  spremembe na sestavne stopnje, da ekipa natančno ve, kam čas v resnici gre.
- **2.7 Teorija čakalnih vrst:** Matematika pod obremenitvijo toka, časom toka,
  cycle time in delom v teku ter zakaj čakalni čas na skupnem viru eksplodira, ko
  se izkoriščenost bliža meji.
- **2.8 Metrike vitkega toka vrednosti:** Klasični vitki nabor orodij, lead time,
  čas obdelave, cycle time, odstotek popolnega in točnega ter takt, iz katerega
  izhajajo programsko specifične metrike tega dela, in kako premostiti oba
  besednjaka.
- **2.9 Metrike pull requestov in pregledov kode:** Metrike, ki živijo znotraj
  ene same stopnje cevovoda dostave, in kako ob neprevidni rabi popačijo kakovost
  pregleda.
- **2.10 Okvir metrik DORA:** Štiri metrike DORA v celoti, namenoma na koncu,
  ker merijo cevovod, ne vrednosti, ki teče po njem.

## Kako se te teme povezujejo

Tema 2.1 uvede okvir Flow kot celoto; tema 2.2 poda njegovo taksonomijo
elementov toka, temi 2.3 in 2.4 pa med seboj pokrijeta pet metrik toka, hitrost
in porazdelitev skupaj, nato čas in obremenitev skupaj, pri čemer sta
obremenitev in čas neposredno vezana na Littlov zakon. Teme od 2.5 do 2.7
približajo mehaniko pod časom toka in cycle time: učinkovitost toka in delo v
teku pojasnita, zakaj so inženirske stopnje pogosto počasnejše, kot se zdi,
cycle time inženirski delež razčleni na stopnje, teorija čakalnih vrst pa v
dokazljivih matematičnih izrazih formalizira, zakaj držijo vse trditve prejšnjih
tem o obremenitvi, čakalnem času in izkoriščenosti. Tema 2.8 stopi korak nazaj
in vse to izsledi do izvora v klasičnem vitkem mapiranju toka vrednosti,
skupnem besednjaku, ki ga programsko specifične metrike tega dela posplošujejo.
Tema 2.9 pokriva eno samo stopnjo cevovoda, ki jo večina ekip lahko najhitreje
izboljša. Tema 2.10 del sklene z metrikami DORA v celoti, predstavljenimi kot
dobro dokazana, a ožja referenčna plast, ko je širša, v posel usmerjena slika iz
prejšnjih tem že na očeh.

Disciplina varoval v tem delu se neposredno navezuje na temo 1.2: hitrost toka se
nikoli ne poroča brez porazdelitve toka ob njej, hitrostne metrike DORA pa
ostajajo v paru s stabilnostnimi, da ekipa ne more izboljšati številke hitrosti
tako, da tiho dostavlja bolj tvegano kodo ali ožjo mešanico vrednosti. Ta par ni
naključje nobenega okvira; je osrednji uvid vsakega, metrike zanesljivosti iz
dela 6 pa isto stabilnostno polovico para podaljšajo v produkcijsko delovanje,
ko je koda že dostavljena.
