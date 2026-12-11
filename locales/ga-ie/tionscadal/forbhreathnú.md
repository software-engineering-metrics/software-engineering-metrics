# Faoin tionscadal seo

Doiciméadacht tionscadail an leabhair: conas a chuirtear le chéile é, conas é a
thógáil agus a sheiceáil, agus cá bhfuil foinse na fírinne. Don leabhar féin,
féach [clár na n-ábhar](../index.md).

## Léarscáil an tionscadail

- **An leabhar:** foilsithe i gceithre lógchaighdeán faoi `locales/`; féach
  [spec/locales.md](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md).
  Is iad `en-gb-oxendict/topics/` (63 comhad), `en-gb-oxendict/front-matter/`,
  agus na haguisíní i gCuid 9 an fhoinse a scríobhtar de láimh; díorthaítear
  `en-001`, `en-gb`, agus `en-us` uaithi.
- **Foinse na fírinne:** `spec/` ag fréamh an stórais (ní fhoilsítear ar an suíomh
  é). Dearbhaítear an struchtúr in `spec/structure.md`, na rialacha scríbhneoireachta
  in `spec/conventions.md`, agus an litriú in `spec/oxford-spelling.md`. Tógtar gach
  rud eile chun é a chomhlíonadh.
- **Uirlisiú:** díorthaíonn `tools/localize.py` na trí lógchaighdeán eile;
  gineann `tools/gen_nav.py` an nascleanúint; cuireann `tests/validate.py` an
  tsonraíocht i bhfeidhm; ceanglaíonn an `justfile` le chéile iad.
- **Treoir do rannpháirtithe:**
  [`AGENTS.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/AGENTS.md)
  ag fréamh an stórais, agus na treoracha sa
  [rannán rannpháirtíochta](../rannpháirtíocht/forbhreathnú.md).

## Tógáil agus seiceáil

Ritheann an tsraith bhailíochtaithe ar Python 3 gan aon spleáchais eile agus gan
rochtain líonra. Ritheann tascanna trí [just](https://github.com/casey/just).

```sh
just test    # bailíochtaigh struchtúr, stíl, naisc, agus sonraíocht in aghaidh diosca
just nav     # athghin na comhaid nascleanúna ginte
just check   # nav, ansin test
just stats   # comhairimh ábhar agus focal
```

Coinníonn an stóras seo ábhar agus sonraíocht an leabhair. Déanann an stóras ar
leith
[`software-engineering-metrics.github.io`](https://github.com/software-engineering-metrics/software-engineering-metrics.github.io)
suíomh gréasáin de.

## Conas a oibríonn forbairt tiomáinte ag sonraíocht anseo

Tagann an tsonraíocht ar dtús. Deir `spec/structure.md` cé na hábhair atá ann agus
conas a uimhrítear iad. Deir `spec/conventions.md` conas nach mór iad a scríobh.
Údaraítear na hábhair chun an dá cheann a shásamh. Díorthaíonn `tools/gen_nav.py`
an nascleanúint ó na hábhair, agus seiceálann `tests/validate.py` an toradh ar ais
in aghaidh na sonraíochta. Má easaontaíonn na hábhair agus an tsonraíocht riamh,
teipeann ar na tástálacha, agus is é sin an comhartha chun iad a thabhairt ar ais i
líne.

Coinníonn sé seo sleamhnú amach: ní bhíonn athrú "déanta" ach nuair a
aontaíonn an tsonraíocht, na hábhair, an nascleanúint ghinte, agus na tástálacha go
léir.

## Cinntí dearaidh ar fiú eolas a bheith orthu

- **Ábhair chothroma, uimhrithe go deachúlach.** Is iad
  `locales/<locale>/topics/PP-CC-slug.md` na comhaid, leis an mbunainm céanna i
  ngach lógchaighdeán. Is slánuimhir í an chuid; is deachúil é an t-ábhar; is é N.0
  réamhrá na coda. Coinníonn sé seo aitheantóirí cobhsaí agus ligeann sé d'uirlisí
  sórtáil agus grúpáil gan chrann eolairí.
- **Lógchaighdeán amháin a scríobhtar de láimh, trí cinn díorthaithe.** Is litriú
  Oxford é `en-gb-oxendict`, stíl tí fhormhór na gcomhlachtaí idirnáisiúnta
  caighdeán (féach `spec/oxford-spelling.md`); díorthaítear `en-001`, `en-gb`,
  agus `en-us` go meicniúil uaidh, mar sin ní shleamhnaíonn aistriúchán ón bhfoinse
  choíche.
- **Nascleanúint ghinte.** Gintear clár na n-ábhar, leathanach an chláir, agus an
  t-innéacs ábhar, mar sin ní shleamhnaíonn siad ó na hábhair choíche.
- **Tástálacha as líne, saor ó spleáchais.** Ní úsáideann an tsraith ach an
  leabharlann chaighdeánach ionas go rithfidh sí áit ar bith, CI agus crúcaí
  réamhghealltanais san áireamh.
- **Fanann crostagairtí ina ngnáth-théacs.** Tagraíonn an prós d'ábhair de réir
  uimhir dheachúlach ("féach ábhar 2.1"), mar a éilíonn an tsonraíocht; is é an
  suíomh rindreála atá freagrach as na tagairtí sin a iompú ina naisc.
- **Gan daiseanna fada, de réir rialach agus tástála.** Rogha stíle d'aon ghnó,
  curtha i bhfeidhm ionas go bhfanfaidh sí fíor de réir mar a fhásann an leabhar.
- **Ainmníonn gach teaghlach méadrachtaí a veicteoir cluicheála féin.** Is í seo an
  t-aon riail sa teimpléad nach bhfuil a coibhéis sa tionscadal deirfiúrach
  `software-engineering-guide`: tá sí ann mar is é an tomhas ábhar iomlán an
  leabhair seo, mar sin ní mór riosca an tomhais féin a bheith den chéad ghrád, ní
  intuigthe.

## Tuilleadh léitheoireachta

- [Údarú](../rannpháirtíocht/údarú.md) : ábhair a scríobh agus a chur in eagar.
- [Nascleanúint](../rannpháirtíocht/nascleanúint.md) : conas a oibríonn na comhaid ghinte.
- [Tástáil](../rannpháirtíocht/tástáil.md) : cad a sheiceálann na tástálacha agus conas teipeanna a réiteach.
- [Samplaí](../samplaí/forbhreathnú.md) : samplaí beaga, nithiúla.
- [Loga athruithe](loga-athruithe.md) : stair na n-athruithe suntasacha.
