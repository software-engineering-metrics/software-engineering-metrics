# 5.0 Uvod v del 5: Produktne in poslovne metrike

Prvi štirje deli te knjige merijo notranji svet inženiringa: dostavo, izkušnjo
razvijalcev in kakovost kode. Ta del stopi prek te meje in postavi vprašanje,
kateremu vsaka inženirska metrika na koncu služi, neposredno ali več korakov
stran: je to delo res pomagalo podjetju in ljudem, ki uporabljajo, kar zgradi.
Tema 1.3 je zgodaj v tej knjigi postavila izide pred izložke kot vodilno načelo;
ta del je kraj, kjer se to načelo sreča z najostrejšim preizkusom, ker so
produktni in poslovni izidi najbolj oddaljeni od neposrednega nadzora
posameznega inženirja in jih je najtežje čisto pripisati inženirskemu trudu.

Prav ta težavnost je razlog, da ta del šteje. Organizacija, ki metrik dostave in
kakovosti nikoli ne poveže s produktnimi in poslovnimi izidi, tvega čudovito
optimiziranje napačne stvari: hitro dostavo z odlično pokritostjo s testi za
funkcijo, ki je nihče ne uporablja, ali brezhibno kakovost kode v sistemu,
katerega osrednja vrednostna ponudba je strankam tiho prenehala pomeniti. Pet tem
tega dela, ubežne napake, prevzem funkcij, izidi za stranke in podjetje,
ekonomika na enoto in donos naložbe, da inženirskemu vodstvu besedišče za to
povezavo, poslovnemu pa način, da inženirske naložbe oceni v merilih, ki mu
dejansko kaj pomenijo.

Za velike ekipe je ta del pogosto kraj, kjer se verodostojnost celega programa
metrik pri izvršnih deležnikih pridobi ali izgubi. Vodstvo velikega podjetja, ki
odobrava večmilijonske naložbe v platforme, in vladni nadzorni organi, ki
odobravajo javne tehnološke proračune, potrebujejo odgovore v jeziku poslovnih
izidov ali izidov za državljane, ne pogostosti uvajanja ali pokritosti s testi,
naj bodo te notranje metrike še tako dobro upravljane. Ta del je kraj, kjer se
preostale skrbne, z varovali zaščitene metrike knjige končno povežejo s tem
zunanjim, v izide usmerjenim pogovorom.

## Teme v tem delu

- **5.1 Stopnja ubežnih napak in uhajanje kakovosti:** Metrika kakovosti, ki
  najbolj neposredno odraža, kar stranke dejansko doživijo, za razliko od
  notranjih metrik kakovosti dela 4.
- **5.2 Metrike prevzema in uporabe funkcij:** Ali se to, kar je inženiring
  zgradil, res uporablja, in konkretni načini napačne razlage podatkov o
  prevzemu.
- **5.3 Metrike izidov za stranke in podjetje:** Povezovanje inženirskega dela z
  izidi, ki podjetju ali javnemu poslanstvu dejansko kaj pomenijo.
- **5.4 Stroški in ekonomika inženiringa na enoto:** Izražanje inženirskih
  stroškov v merilih, ki jih finančni deležnik lahko neposredno uporabi.
- **5.5 Donos naložbe za inženirske pobude:** Gradnja obranljive, poštene
  utemeljitve ROI za večjo inženirsko naložbo in enaka poštenost, ko
  utemeljitev ne vzdrži.

## Kako se te teme povezujejo

Tema 5.1 začne najbližje doma, pri kakovosti, kot jo neposredno doživijo
stranke, in je naraven most od notranjih metrik kakovosti dela 4. Tema 5.2 zastavi
naslednje vprašanje, ko je kakovost upoštevana: ali kdo zgrajeno res uporablja.
Tema 5.3 pogled razširi na celoten razpon izidov za stranke in podjetje, ki
organizaciji kaj pomenijo, med katerimi je uporaba le eden od signalov. Temi 5.4
in 5.5 nato ves del obrneta v finance: izražanje inženirskih stroškov in donosa v
merilih, ki se neposredno vežejo na proračunske in naložbene odločitve, in sklene
krog, ki ga je del odprl z vprašanjem, ali je inženirski trud res pomagal.

Teme tega dela se posebej močno opirajo na statistično pismenost iz teme 1.6, ker
so poslovni in produktni izidi pogosto šumni, zmedeni s tržnimi razmerami in
počasi potrjeni, natanko razmere, v katerih napake, pred katerimi tema 1.6
svari, najverjetneje rodijo samozavesten napačen sklep. Ta del berite skupaj z
delom 7, kjer premik h generativni UI poveča vložek pri pravilnem merjenju izidov
prav zato, ker, kot teme tega dela ves čas trdijo, obseg izložka sploh nikoli ni
bil prava stvar za optimiziranje.
