# Údarú: ábhair a scríobh agus a chur in eagar

## Sula scríobhann tú

- Léigh na [rialacha stíle](rialacha-stíle.md) agus `spec/conventions.md` ag fréamh
  an stórais.
- Seiceáil `spec/structure.md` ag fréamh an stórais chun a fheiceáil cá
  luíonn an t-ábhar agus cén uimhir ba cheart a bheith air.

## Ábhar nua a scríobh

1. Roghnaigh an chuid agus an chéad uimhir dheachúlach eile atá saor sa chuid
   sin. Tá an uimhriú leanúnach, mar sin glacann ábhar nua de ghnáth an chéad
   uimhir eile i ndiaidh an chinn deiridh ina chuid.
2. Cruthaigh `locales/en-gb-oxendict/topics/PP-CC-slug.md` (réimír
   líonta le náideanna, scartha le daiseanna, mar shampla `02-01-...`) ó
   [theimpléad an ábhair](teimpléad-ábhair.md). Scríobh i litriú Oxford é (féach
   `spec/oxford-spelling.md`); ná cuir na trí lógchaighdeán eile in eagar go
   díreach choíche.
3. Scríobh de réir an teimpléid. Teastaíonn a chuid rannán go léir ó gach ábhar
   ábhair: forbhreathnú, príomhphrionsabail, moltaí, comhbhabhtáil (le tábla),
   ceisteanna plé, lionsa na hearnála (gnólacht nuathionscanta, gnó beag,
   fiontar, rialtas), samplaí (fiontar amháin agus rialtas amháin), cás gnó,
   frithphatrúin, samhail aibíochta cúig leibhéal, smaointe le plé,
   príomhphointí, agus tagairtí.
4. Ainmnigh an veicteoir cluicheála. Teastaíonn freagra sainráite ó gach
   teaghlach méadrachtaí ar "conas a chuireann foireann cuma mhaith ar an uimhir
   seo gan an rud a thomhaiseann sí a fheabhsú, agus cén ráille cosanta a
   ghabhann é sin" (féach ábhar 1.2).
5. Sainmhínigh téarmaí ar an gcéad úsáid. Cuir naisc Wikipedia le
   príomhchoincheapa ar an gcéad lua, i bprós amháin.
6. Déan crostagairt d'ábhair ghaolmhara de réir uimhir dheachúlach, mar shampla
   "(ábhar 2.1)."
7. Cuir an t-ábhar le `spec/structure.md`.
8. Má liostaíonn réamhrá na coda (N.0) a cuid ábhar, cuir urchar leis ansin.
9. Rith `python3 tools/localize.py` chun an t-ábhar a dhíorthú isteach in
   `en-001`, `en-gb`, agus `en-us`.
10. Rith `just nav`, ansin `just test`.

## Ábhar atá ann cheana a chur in eagar

- Coinnigh ord na rannán agus na ceannteidil slán. Seiceálann na tástálacha go
  bhfuil gach rannán riachtanach fós ag na hábhair ábhair.
- Caomhnaigh sainmhínithe inlíne, naisc Wikipedia, táblaí, agus liosta na
  dtagairtí mura mbaineann an t-eagarthóireacht leo go sonrach.
- Ná tabhair isteach daiseanna fada ná na frásaí coiscthe. Má tá tú ag
  athfhriotal, athraigh an fhoclaíocht seachas dais a chur isteach.
- Rith `python3 tools/localize.py` ina dhiaidh sin chun `en-001`, `en-gb`,
  agus `en-us` a athdhíorthú ón bhfoinse `en-gb-oxendict` a cuireadh in eagar.

## Athainmniú agus athuimhriú

- Athainmnigh an comhad in `locales/en-gb-oxendict/`, nuashonraigh a cheannteideal
  `# N.M Title`, nuashonraigh `spec/structure.md`, agus nuashonraigh gach
  crostagairt a dhíríonn ar an sean-uimhir.
- Rith `python3 tools/localize.py` chun an comhad a athainmniú sna trí
  lógchaighdeán eile freisin (díorthaíonn sé na ceithre cinn ó na cosáin
  choibhneasta chéanna).
- Rith `just nav` agus `just test`. Marcálfaidh na tástálacha neamhréir idir
  an H1 agus ainm an chomhaid, bearna uimhrithe, lógchaighdeán a shleamhnaigh ón
  bhfoinse, nó nasc briste.

## Meabhrúchán faoin ton

Scríobh mar chomhghleacaí a bhfuil taithí acu agus ar mian leo go n-éireoidh leis an
léitheoir. Te, simplí, díreach, agus úsáideach. Abairtí gearra. Gan líonadh.
