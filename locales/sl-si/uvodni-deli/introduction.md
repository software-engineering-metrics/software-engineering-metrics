# Uvod

Ta knjiga je praktični vodnik po dobrem merjenju [programskega
inženirstva](https://en.wikipedia.org/wiki/Software_engineering) za ekipe od petčlanskega startupa do velikega podjetja z
več tisoč inženirji ali vladne agencije, ki poroča po zakonsko določenem okviru
uspešnosti. Obstaja, ker je večina nasvetov o metrikah bodisi povzetek okvira
brez operativnih podrobnosti bodisi seznam funkcij ponudnika orodij. Ta knjiga
skuša biti ne eno ne drugo: ima jasno mnenje o tem, kaj meriti, je izrecna o
tem, kako se vsaka metrika izigra, in praktična glede vodenja programa metrik,
ki mu ekipa zaupa, namesto da se ga boji.

## Komu je namenjena

Primarno občinstvo so ljudje, ki izbirajo, kaj organizacija meri: inženirski
vodje, višji in glavni inženirji, ekipe platforme in DevOps ter vodje programov
in produktov. Sekundarno občinstvo je vsak inženir, ki želi razumeti
utemeljitev nadzorne plošče, ki jo mora premakniti, in kako ugovarjati metriki,
ki je prenehala služiti svojemu namenu. Knjige vam ni treba brati od začetka do
konca. Vsaka tema stoji samostojno, najprej navede načela in se konča s
praktičnimi ugotovitvami, modelom zrelosti in viri.

## Kako je knjiga zgrajena

Knjiga je razdeljena na **dele** (cela števila) in **teme** (decimalke). Tema
**N.0** uvede vsak del in pojasni, kako se njegove teme povezujejo; teme
**N.1, N.2, …** jih obravnavajo poglobljeno.

- **Del 1, Temelji merjenja:** zakaj sploh meriti, Goodhartov zakon in
  psihologija izigravanja, izbira izidov pred izložki, upravljanje in
  lastništvo, viri podatkov in statistična pismenost, ki jo potrebuje vsak
  program metrik.
- **Del 2, Metrike toka:** okvir Flow, njegovi elementi toka in pet metrik
  toka, cycle time, teorija čakalnih vrst, klasične metrike vitkega toka
  vrednosti, metrike pull requestov in pregledov kode ter okvir DORA kot
  referenčna tema.
- **Del 3, Izkušnja razvijalcev in okvir SPACE:** okvir SPACE in njegovih pet
  razsežnosti ter kako izvesti anketo o izkušnji razvijalcev, ne da bi postala
  tekmovanje v priljubljenosti.
- **Del 4, Metrike kode in kakovosti:** zapletenost, pokritost s testi in
  učinkovitost, spreminjanje in vroče točke, statična analiza, tehnični dolg in
  dokumentacija.
- **Del 5, Produktne in poslovne metrike:** ubežne napake, prevzem funkcij,
  izidi za stranke in podjetje, ekonomika na enoto in donos naložbe.
- **Del 6, Metrike zanesljivosti, delovanja in varnosti:** SLI, SLO in proračuni
  napak, metrike incidentov, dežurstvo in zmogljivost ter metrike varnosti in
  ranljivosti.
- **Del 7, Metrike v dobi UI:** premik paradigme generativne UI, kako meriti
  razvoj ob pomoči UI, tveganje napihovanja metrik in zakaj telemetrija izidov
  postane severnica, ko se izložek poceni.
- **Del 8, Gradnja programa metrik:** zasnova nadzorne plošče, graditi ali
  kupiti, uvajanje metrik brez vzbujanja strahu, model zrelosti in časovnica
  postopnega sprejemanja.
- **Del 9, Priloge:** slovar pojmov, referenca definicij in formul metrik,
  kontrolni seznami, predloge, samoocena zrelosti, viri in stvarno kazalo.

## Vodilna načela

Osem načel tvori hrbtenico knjige:

1. **Mera, ki postane cilj, preneha biti dobra mera.** Proti Goodhartovemu
   zakonu načrtujte od začetka, ne šele po pojavu popačenja.
2. **Izidi pred izložki, izložki pred dejavnostjo.** Vsak nabor metrik obtežite
   proti temu, kaj se je spremenilo za stranko ali podjetje, ne proti temu, kaj
   je ekipa izdelala ali kako zaposlena je bila.
3. **Vsaka spodbujena metrika potrebuje varovalo.** Parite hitrost s kakovostjo,
   pretočnost s stabilnostjo in nikoli ne lovite ene številke osamljeno.
4. **Merite sisteme, ne ljudi.** Metrika, ki krivdo individualizira, razbija
   zaupanje in vabi izigravanje; metrika, ki razkrije omejitev sistema, vabi
   izboljšavo.
5. **Kjer lahko, dajte prednost instrumentaciji pred samoporočanjem, kjer ne,
   pa samoporočanje.** Števila uvajanj pridejo iz cevovoda; zadovoljstvo pride z
   vprašanjem.
6. **Metrika se izplača ali se upokoji.** Vsaka ploščica na plošči stane
   pozornost. Obrezujte namerno.
7. **Definicije štejejo več kot nadzorne plošče.** Dve ekipi, ki »lead time«
   računata različno, bosta več časa porabili za prepir o številki kot za
   ukrepanje po njej.
8. **Generativna UI je razlog za ponovni premislek, ne le za novo osnovo.** Ko
   se izložek poceni, metrike, zgrajene okoli obsega izložka, potrebujejo nova
   varovala, ne le novih ciljev.

## Presečne teme

[Goodhartov zakon](https://en.wikipedia.org/wiki/Goodhart%27s_law) je edina
tema, ki teče skozi vsak del knjige, ne le temo 1.2. Vsaka tema o družini
metrik navaja, kako se obravnavana metrika izigra in katero varovalo to ujame.
Obveznosti poročanja javne uprave in velikih podjetij, kjer lahko metrika nosi
zakonsko ali pogodbeno težo, so ves čas obravnavane kot vhod v zasnovo, ne kot
naknadna misel, zaprta v eno temo.

## Kako jo uporabljati

Sprejemajte postopoma; ekipi, ki nadzorne plošče še nikoli ni imela, ne vsilite
je z velikim pokom. Začnite, kjer je bolečina največja, z modelom zrelosti vsake
teme se pošteno umestite in delo razporedite s časovnico sprejemanja (tema
8.5). Cilj ni stena grafov. Je organizacija, ki z dokazi zna povedati, ali to,
kar počne, deluje, in ki lastnim številkam dovolj zaupa, da po njih ukrepa.
