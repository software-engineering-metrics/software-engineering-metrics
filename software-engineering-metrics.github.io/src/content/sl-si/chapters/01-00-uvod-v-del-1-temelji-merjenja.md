# 1.0 Uvod v del 1: Temelji merjenja

Preden ta knjiga poimenuje eno samo metriko, mora odgovoriti na težje
vprašanje: *čemu* merjenje služi? Vsaka ekipa, ki je kdaj zgradila nadzorno
ploščo, je prej ali slej opazovala, kako se številka izboljšuje, medtem ko se
tisto, kar naj bi predstavljala, slabša. To ni okvara orodja. To je predvidljiva
posledica preskakovanja temeljev, ki jih obravnava ta del: zakaj sploh merite,
kaj se zgodi z metriko, ko ljudje izvejo, da jo opazujejo, kako izidom dati
večjo težo kot aktivnosti, kdo je lastnik številke in njene definicije, od kod
podatki v resnici prihajajo in kako brati šumen signal, ne da bi se prevarali.

Pri velikih ekipah ti temelji prenehajo biti izbirni. Ena ekipa lahko shaja s
priložnostno številko, ki jo vodja enkrat na teden bežno pogleda. Organizacija s
stotinami inženirjev, desetinami nadzornih plošč in vodstvom, ki poroča navzgor,
tega ne more. V takem obsegu metrika brez lastnika ali s slabo definicijo ne
zavaja le ene ekipe, temveč vse naprej po verigi, ki številki zaupajo, ne da bi
preverili, kako je nastala, in ko se vedenje prilagodi njenemu izigravanju, je
to drago razplesti.

Velika podjetja in javne organizacije to čutijo najbolj, ker imajo njihove
metrike pogosto posledice zunaj ekipe, ki jih proizvaja: proračunske
odločitve, javna poročila o uspešnosti, revizijske ugotovitve in pogodbe z
dobavitelji. Metrika, ki je videti kot notranji inženirski pripomoček, lahko
tiho postane kritičen in neizpraševan vhod v odločitve ljudi, ki nikoli ne
vidijo cevovoda, iz katerega je nastala. Prav postavljeni temelji naredijo to
težo znosno.

## Teme v tem delu

- **1.1 Zakaj meriti programsko inženirstvo:** Utemeljitev merjenja sploh, kaj
  naj bi doseglo, in razlika med merjenjem za učenje in merjenjem za sojenje.
- **1.2 Goodhartov zakon in psihologija metrik:** Edina ideja, ki vodi vse
  druge teme v knjigi: mera, ki postane cilj, preneha biti dobra mera, in
  psihološki mehanizmi, zaradi katerih je izigravanje skoraj neizogibno, ko
  ljudje vedo, da jih opazujejo.
- **1.3 Izidi pred izložki: izbira, kaj meriti:** Kako nabor metrik obtežiti v
  prid izidom namesto aktivnosti s klasičnim razlikovanjem med vhodom,
  izložkom in izidom ter z vzorcem severnice.
- **1.4 Upravljanje in lastništvo metrik:** Kdo odloča, kaj se meri, kdo je
  lastnik definicije in kako listina metrik prepreči, da bi rastoča nadzorna
  plošča postala neodgovorna gmota.
- **1.5 Viri podatkov in instrumentacija:** Od kod inženirske metrike v resnici
  prihajajo, instrumentacija v primerjavi s samoporočanjem in težave s
  kakovostjo podatkov, ki tiho razveljavijo nadzorno ploščo, preden kdo opazi.
- **1.6 Statistična pismenost za inženirske metrike:** Najmanjša statistična
  presoja, ki jo ekipa potrebuje za pošteno branje metrike: percentili v
  primerjavi s povprečji, velikost vzorca, regresija k povprečju in moteče
  spremenljivke.

## Kako se te teme povezujejo

Teh šest tem gradi v strogem vrstnem redu. Tema 1.1 vpraša, zakaj sploh meriti,
kar je pomembno, ker bo ekipa brez odgovora zbirala številke, na podlagi katerih
nihče ne ukrepa. Tema 1.2 je tečaj, na katerem se vrti preostanek knjige: ko
sprejmete, da lahko vsaka mera postane cilj in se jo začne izigravati, vsa
priporočila poznejših tem izhajajo iz načrtovanja proti temu tveganju. Tema 1.3
to previdnost spremeni v pozitivno pravilo: težo dajte izidom, ker je to
kategorija, ki jo je najteže poceni izigrati. Tema 1.4 konkretizira upravljanje,
tema 1.5 konkretizira podatke, tema 1.6 pa vam da statistično presojo, da vas
šum ne prevara niti takrat, ko sta upravljanje in instrumentacija trdna.

Od tega dela je odvisno vse, kar sledi. Metrike toka in metrike DORA iz dela 2
ter okvir SPACE iz dela 3 so v bistvu vsi razdelani primeri načel obtežitve po
izidih in parjenja z varovali iz tem 1.2 in 1.3. Napotki za načrtovanje
nadzornih plošč iz teme 8.1 predpostavljajo model upravljanja iz teme 1.4. In
model zrelosti, ki zaključuje vsako temo te knjige, je pod svojimi petimi
ravnmi model zrelosti prav za disciplino, ki jo uvaja ta del: merite tako, da
mislite resno, in preverjajte svoje delo.
