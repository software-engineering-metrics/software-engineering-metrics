# 2.10 Creat méadrachtaí DORA

## Forbhreathnú agus spreagadh

Tagann **[méadrachtaí DORA](https://dora.dev/guides/dora-metrics/)** ón gclár [DevOps](https://en.wikipedia.org/wiki/DevOps) Research and Assessment, iarracht taighde ilbhliantúil, a foilsíodh ina dhiaidh sin mar an leabhar *Accelerate* le Nicole Forsgren, Jez Humble, agus Gene Kim, a rinne suirbhé ar na deich míle gairmí innealtóireachta chun a fháil amach cé na cleachtais seachadta a chomhghaolaíonn le feidhmíocht eagraíochtúil. Ba é an toradh ceithre mhéadrach, péireáilte ina dhá agus ina dhá: tomhaiseann minicíocht imlonnaithe agus am ceannais le haghaidh athruithe luas; tomhaiseann ráta teipe athraithe agus am téarnaimh imlonnaithe teipthe, a ghiorraítear go minic go meán-am téarnaimh (MTTR), cobhsaíocht. Ba é an toradh taighde a rinne an creat suntasach go raibh na feidhmitheoirí ab fhearr tapa agus cobhsaí ag an am céanna, ag bréagnú na toimhde go ndéantar luas agus sábháilteacht a mhalartú ar a chéile, agus is é an toradh sin fós an sampla oibrithe is soiléire sa leabhar seo de phrionsabal péireála ráillí cosanta ábhar 1.2: méadrach luais dreasaithe, péireáilte le ráille cosanta cobhsaíochta, is é sin a dhéanann na heagraíochtaí is fearr feidhmíochta i ndáiríre.

Clúdaíonn an leabhar seo DORA ar deireadh sa chuid seo, d'aon ghnó, seachas mar chreat eagraithe na coda. Ní diúltú don taighde é an suíomh sin, taighde a fhanann fíor-dhian agus is fiú a úsáid. Léiríonn sé teorainn shonrach, fhíor: tomhaiseann DORA cé chomh tapa agus chomh sábháilte a bhogann píblíne, ach tá sé ina thost faoin méid atá ag bogadh tríd an bpíblíne. Is féidir le foireann uimhreacha DORA den scoth a phostáil fad a shleamhnaigh a haschur iarbhír go ciúin i dtreo athoibre ar lochtanna nó a chuir sí obair fhiachais theicniúil agus slándála chun ocrais maidir le hacmhainn, patrún a bhfuil Flow Framework ábhair 2.1 go 2.4 tógtha go sonrach chun é a thabhairt chun solais agus nach féidir le DORA a fheiceáil. Úsáid DORA mar a chuireann an t-ábhar seo i láthair é: beart tagartha dea-bhailíochtaithe, níos cúinge ar mheicníochtaí píblíne, ní an pictiúr iomlán de shláinte an tseachadta.

D'fhoirne móra, is í an inchomparáideacht an luach fíor atá fágtha ag DORA. Méadrach a ríomhtar go comhsheasmhach ó shonraí píblíne agus teagmhais, ligeann sí d'eagraíocht cumas seachadta a chur i gcomparáid thar go leor foirne ag obair i réimsí difriúla gan an fhadhb úlla-agus-oráistí a ghoilleann ar fhormhór na gcomparáidí tras-fhoirne. Úsáideann eagraíochtaí fiontair fós é chun infheistíocht ardáin a chur in ord tosaíochta; úsáideann eagraíochtaí rialtais fós é chun a léiriú, le fianaise, gur fheabhsaigh clár nuachóirithe meicníochtaí seachadta go hintomhaiste. Caith leis sin mar phost ceart, teorannaithe DORA, agus úsáid na hábhair Flow Framework níos luaithe sa chuid seo don cheist níos leithne faoi cé acu an bhfuil na rudaí cearta á seachadadh ar chor ar bith.

## Príomhphrionsabail

- **Tomhaiseann DORA an phíblíne, ní an luach atá ag sreabhadh tríthi.** Ainmníonn ábhar 2.1 an bhearna seo go díreach; úsáid dáileadh sreafa (ábhar 2.3) chun a fheiceáil cad nach féidir le DORA.
- **Tomhaistear luas agus cobhsaíocht le chéile, riamh ar leithligh.** Deais atá bunaithe ar DORA gan an dá leath, níl an creat á úsáid i ndáiríre.
- **Is mó an tábhacht atá le comhsheasmhacht an tsainmhínithe ná leis an uimhir amh.** Is fíorchomhartha é foireann ag bogadh ó fheidhmíocht "mheánach" go feidhmíocht "ard" ar mhéadrach atá sainmhínithe go comhsheasmhach; ní hea comparáid idir dhá fhoireann a ríomhtar go difriúil.
- **Tomhaiseann DORA an córas, ní daoine aonair.** Má chuirtear na méadrachtaí seo i bhfeidhm ar innealtóirí aonair, briseann sé sin bunús staidrimh an chreata agus tugann sé cuireadh don chineál díreach cluicheála a dtugann ábhar 1.2 rabhadh faoi.
- **Is seachfhreagróirí na ceithre mhéadrach go léir, ní spriocanna.** Comhghaolaíonn siad le feidhmíocht eagraíochtúil; má théitear sa tóir ar an uimhir féin, dícheangailte ó fhíorfheabhsú seachadta, sáraítear cuspóir an chreata.

## Moltaí

### Ionstraimigh minicíocht imlonnaithe ón bpíblíne, ag comhaireamh scaoileadh táirgeachta amháin

Tomhaiseann **minicíocht imlonnaithe** cé chomh minic a scaoileann foireann go rathúil go táirgeadh. Ná comhairigh ach imlonnuithe táirgeachta rathúla, ionstraimithe go huathoibríoch ó shonraí píblíne CI/CD, riamh féintuairiscithe. Bí ar airdeall go sonrach faoi chluicheáil ionaid, athrú bríoch amháin a roinnt ina roinnt imlonnuithe suaracha chun an comhaireamh a bholgadh, trí mhéid an imlonnaithe a rianú in éineacht leis an minicíocht: is é meánmhéid atá ag crapadh in aice le comhaireamh atá ag ardú an comhartha is soiléire go bhfuil sé seo ag tarlú.

### Ionstraimigh am ceannais le haghaidh athruithe ón gcéad ghealltanas go táirgeadh

Tomhaiseann **am ceannais le haghaidh athruithe** an t-am ó chéad ghealltanas athraithe cóid go dtí a imlonnú rathúil i dtáirgeadh. Tuairiscigh an t-airmheán agus peircintíl ard araon, ní meán amháin, ag leanúint treorach ábhar 1.6 maidir le sonraí sceabhacha bunaithe ar am, agus bí ar airdeall faoi shleamhnú sainmhínithe ag ceachtar den dá phointe deiridh, rud a mhaisíonn an uimhir gan aon fhíorfheabhsú.

### Sainmhínigh ráta teipe athraithe i scríbhinn sula gcuireann tú foirne i gcomparáid

Tomhaiseann **ráta teipe athraithe** céatadán na n-imlonnuithe is cúis le teip a dteastaíonn leigheas uaithi, rolladh siar, hotfix, nó teagmhas. Is é seo an ceann is deacra de na ceithre cinn a shainmhíniú go comhsheasmhach, mar nach bhfuil "teip" féinfhollasach oibiachtúil. Aontaígí ar shainmhíniú scríofa sula gcuireann sibh foirne i gcomparáid; gan é, is féidir le comparáid a bhfuil cuma chóir uirthi míthreorú go dona. Bí ar airdeall faoi fheabhas amhrasach tapa gan aon athrú próisis bunúsach taobh thiar de, an comhartha is soiléire ar chluicheáil sainmhínithe seachas ar fhíordhul chun cinn.

### Tomhais am téarnaimh ón mbraistint, ní ón teagmhas imlonnaithe

Tomhaiseann **am téarnaimh imlonnaithe teipthe** cé chomh fada a thógann sé an tseirbhís a athbhunú nuair is cúis le teip imlonnú. Tosaigh an clog ag an mbraistint, ní ag an teagmhas imlonnaithe féin, ionas go léireoidh an uimhir fíormhoill téarnaimh seachas bearna monatóireachta. Infheistigh i gcumas rollta siar uathoibrithe go sonrach, an luamhán aonair is coitianta chun an mhéadrach seo a fheabhsú go fírinneach seachas trí theagmhas a dhearbhú réitithe roimh am.

### Úsáid méadrachtaí sreafa, ní DORA, chun a dhiagnóisiú cén fáth ar bhog uimhir

Nuair a bhogann méadrach DORA, is annamh a mhíníonn na ceithre uimhir amháin cén fáth. Úsáid dí-chumadh am timthrialla (ábhar 2.6), ualach sreafa (ábhar 2.4), agus dáileadh sreafa (ábhar 2.3) mar an tsraith dhiagnóiseach faoi uimhreacha achoimre DORA, agus ná húsáid méadrach DORA riamh in athbhreithniú feidhmíochta aonair, an mhí-úsáid aonair is dochraí a bhfuil an creat seo nochta di.

## Comhbhabhtáil: buntáistí agus míbhuntáistí

| Cur chuige | Buntáistí | Míbhuntáistí |
| --- | --- | --- |
| Creat iomlán DORA, na ceithre mhéadrach péireáilte | Bailíochtaithe ag taighde, cuireann i gcoinne na cluicheála trí phéireáil, cumasaíonn comparáid chóir tras-fhoirne | Ina thost faoin gcineál luacha atá á sheachadadh; teastaíonn an Flow Framework in éineacht leis don phictiúr sin |
| DORA mar an t-aon tacar eagraithe méadrachtaí sa chuid seo | Simplí, aithnidiúil d'fhormhór na gceannairí innealtóireachta | Cailleann sé ceist an mheascáin luacha go hiomlán, cúis an leabhair seo lena chur síos sa tosaíocht anseo |
| DORA móide an Flow Framework le chéile | Meicníochtaí píblíne agus meascán luacha infheicthe araon | Teastaíonn dhá fhoclóir mhéadrachtaí a chothabháil in ionad ceann amháin |
| DORA curtha i bhfeidhm ar leibhéal an duine aonair | Mothaítear inghníomhaithe go díreach do roinnt bainisteoirí | Briseann sé bailíocht staidrimh an chreata; an-nochtadh do dhlí Goodhart |

Is í an phríomhtheannas **déine mheicniúil in aghaidh inléiteacht ghnó**. Tá ceithre mhéadrach DORA sainmhínithe go beacht agus bailíochtaithe ag taighde, rud a fhágann go bhfuil siad ar fheabhas chun feidhmíocht píblíne a chur i gcomparáid thar fhoirne, ach tá an bheachtas céanna sin teoranta go cúng don phíblíne féin agus ní deir sí aon rud faoi cé acu an bhfuil an obair cheart ag sreabhadh tríthi. Réitigh an teannas trí DORA a choinneáil mar shraith thagartha do shláinte na píblíne, áit cheart ábhar 2.10 i struchtúr an leabhair seo, fad a úsáideann tú na hábhair Flow Framework níos luaithe sa chuid seo don cheist faoin meascán luacha atá os comhair an ghnó, seachas iarracht a dhéanamh a chur ar DORA ceist a fhreagairt nár deartha é riamh chuici.

## Ceisteanna le plé le d'fhoireann

1. **An bhfuil na ceithre mhéadrach DORA go léir á n-ionstraimiú againn ón bpíblíne, nó an meastacháin fhéintuairiscithe cuid acu?** Cailleann creat atá tógtha ar thomhas oibiachtúil, bailíochtaithe ag taighde, cuid mhór dá luach an nóiméad a éiríonn uimhir ina buille faoi thuairim is fearr. Déan iniúchadh ar fhoinse iarbhír sonraí gach méadracha (ábhar 1.5).

2. **An roinneann na foirne go léir a chuirimid i gcomparáid ag úsáid méadrachtaí DORA na sainmhínithe céanna ar imlonnú, athrú, agus teip?** Ní comparáid i ndáiríre comparáid idir foirne a úsáideann sainmhínithe difriúla, agus is féidir léi breithiúnais éagóracha a tháirgeadh faoi fheidhmíocht choibhneasta.

3. **Ar úsáid aon duine inár n-eagraíocht méadrach DORA in athbhreithniú feidhmíochta aonair, go foirmiúil nó go neamhfhoirmiúil?** Is í seo an mhí-úsáid aonair is dochraí den chreat agus is minic a tharlaíonn sí go ciúin. Fiafraigh go díreach agus bí ullamh d'fhreagra míchompordach ach riachtanach.

4. **An bhféadfadh ár n-uimhreacha DORA a bheith den scoth fad a shleamhnaigh ár ndáileadh sreafa (ábhar 2.3) go ciúin i dtreo athoibre nó ar shiúl ó ghnéithe?** Is í seo go díreach an bhearna nach féidir le DORA amháin a fheiceáil. Tarraingígí an dá thacar uimhreacha le chéile agus seiceálaigí an n-insíonn siad scéal comhsheasmhach.

5. **Nuair a bhogann ceann dár méadrachtaí DORA, an bhfuil na diagnóisí méadrachta sreafa againn chun a mhíniú cén fáth?** Insíonn uimhir DORA amháin duit gur athraigh rud éigin, ní cad é. Seiceálaigí an féidir le bhur bhfoirne "cén fáth ar ardaigh an t-am ceannais an mhí seo" a fhreagairt le sonraí, nó le tuairimíocht amháin.

6. **Conas a d'athródh ár gceithre uimhir DORA dá ndéanfaimis iarracht d'aon ghnó gach ceann a chluicheáil, agus an dtabharfaimis faoi deara?** Siúlaigí trí mhinicíocht imlonnaithe, am ceannais, ráta teipe athraithe, agus am téarnaimh ceann ar cheann, cur i bhfeidhm praiticiúil chroídhisciplín ábhar 1.2 ar an gcreat sonrach seo.

## Lionsa na hearnála

**Gnólacht nuathionscanta.** Is gnách go dtagann méadrachtaí luais DORA go nádúrtha d'fhoireann bheag atá ag imlonnú go minic cheana; is é an disciplín is deacra ráta teipe athraithe agus am téarnaimh a ionstraimiú go macánta seachas glacadh le cobhsaíocht toisc nár bhris aon rud go dona go fóill. Má phéireálann tú DORA le roinnt míreanna sreafa neamhfhoirmiúil fiú (ábhar 2.2) go luath, seachnaítear tuiscint bhréagach ar shláinte an tseachadta timpeall ar luas na píblíne amháin.

**Gnó beag.** Easpórtálann formhór na n-ardán nua-aimseartha CI/CD agus rialaithe leaganacha sonraí minicíochta imlonnaithe agus ama ceannais le híosmhéid cumraíochta; is gnách go dteastaíonn níos mó iarrachta láimhe chun imlonnuithe a nascadh le teagmhais don ráta teipe athraithe. Tosaígí leis an dá mhéadrach luais agus cuirigí rianú cobhsaíochta leis a luaithe atá loga neamhfhoirmiúil teagmhas ann le nascadh leis.

**Fiontar.** Is é an luach is mó atá fágtha ag DORA ag an scála seo comparáid chóir, chomhsheasmhach tras-fhoirne le haghaidh cinntí infheistíochta ardáin. Caighdeánaígí sainmhínithe ar fud na heagraíochta (ábhar 1.4), uathoibrígí an t-ionstraimiú go lárnach, agus péireálaigí gach tuarascáil DORA le radharc ar an dáileadh sreafa ionas go bhfeicfidh an cheannaireacht luas na píblíne agus an meascán luacha le chéile, ní ceann gan an ceann eile.

**Rialtas.** Tugann méadrachtaí DORA fós bealach inchosanta, tacaithe ag taighde, do chlár nuachóirithe chun feabhas meicníochtaí seachadta a léiriú do chomhlachtaí maoirseachta. Tuairiscígí na ceithre mhéadrach le chéile, gan an leath mhaisiúil a phiocadh riamh, agus péireálaigí iad leis an dáileadh sreafa ionas go bhfreagróidh an tuarascáil freisin an cheist níos deacra, níos tábhachtaí faoin méid atá á sheachadadh ag an bpíblíne níos tapúla i ndáiríre.

## Samplaí

**Fiontar.** D'ionstraimigh clár nuachóirithe ardáin cuideachta mhór teileachumarsáide na ceithre mhéadrach DORA go comhsheasmhach thar dhaichead foireann táirge agus léirigh fíorghluaiseacht ó bhandaí íseal-fheidhmitheora go bandaí ard-fheidhmitheora thar ocht mí dhéag, minicíocht imlonnaithe suas thart ar dheich n-uaire, am ceannais síos ó sheachtainí go laethanta, ráta teipe athraithe cothrom. Chuir ball boird, ag athbhreithniú an chur i láthair, ceist nach bhféadfadh uimhreacha DORA amháin a fhreagairt: cé mhéad den seachadadh níos tapúla sin a bhí ina luach nua do chustaiméirí i gcomparáid le hathobair. Ní raibh freagra ag an eagraíocht innealtóireachta go dtí gur ghlac sí le rangú míreanna sreafa an ráithe ina dhiaidh sin, a léirigh gur thit obair ghnéithe mar sciar den aschur iomlán i ndáiríre fiú agus uimhreacha luais DORA ag feabhsú, toradh a mhúnlaigh as an nua tosaíochtaí an chláir don chéad bhliain eile.

**Rialtas.** Ghlac oifig nuachóirithe TF rialtais stáit le méadrachtaí DORA mar choinníoll conartha chun cumas seachadta roinnt foirne díoltóirí iomaíocha a chur i gcomparáid, úsáid éifeachtach d'inchomparáideacht an chreata. Nochtadh, a luaithe a éilíodh ráta teipe athraithe in éineacht leis, gur chomhghaolaigh minicíocht ard imlonnaithe díoltóra amháin le ráta teipe beagnach trí huaire níos airde ná a chomhghleacaithe, eolas a chuir cinneadh na hoifige faoi athnuachan chonartha ar an eolas go díreach. Chuir an oifig riachtanas dáilte sreafa leis na conarthaí céanna ina dhiaidh sin tar éis a fháil amach gurbh é an díoltóir leis na huimhreacha DORA ab fhearr freisin an ceann a bhí ag caitheamh an sciar ba lú den acmhainn ar an obair feabhsaithe slándála a d'éiligh an conradh go sonrach.

## Cás gnó: spreagadh, ROI, agus TCO

Is é an toradh ar DORA a ghlacadh go maith, laistigh dá raon feidhme ceart, freagra inchosanta, bunaithe ar fhianaise, ar "an bhfuil ár bpíblíne seachadta ag éirí níos tapúla agus níos sábháilte", a fhanann ar cheann de na ceisteanna is sochoinneálaí san innealtóireacht le freagairt go muiníneach. Tugann an freagra sin údar le hinfheistíocht ardáin agus uirlisithe le fíoruimhreacha, agus ligeann sé don cheannaireacht infheistíochtaí iomaíocha a chur i gcomparáid ar bhonn cóir, comhsheasmhach, díreach mar a rinne sé riamh.

Is é costas iomlán úinéireachta an obair chomhtháthaithe a nascann teagmhais imlonnaithe le taifid teagmhas don ráta teipe athraithe agus am téarnaimh, obair nach beag í thar thírdhreach mór, ilchineálach uirlisithe. Is beag i gcomparáid an costas breise a bhaineann le DORA a phéireáil leis na hábhair Flow Framework níos luaithe sa chuid seo, mar gur coinbhinsiún tuairiscithe é rangú míreanna sreafa atá leagtha ar obair reatha, ní córas tomhais comhthreomhar, agus is fiú go mór an infheistíocht mheasartha bhreise sin an toradh, ag gabháil go díreach an chaochphointe meascáin luacha a léiríonn an sampla teileachumarsáide thuas.

## Frithphatrúin agus gaistí

- **Caitheamh le DORA mar an pictiúr iomlán de shláinte an tseachadta:** an veicteoir cluicheála a bhfuil suíomh an ábhair seo deartha chun a chur ina choinne. Is féidir le heagraíocht uimhreacha DORA atá fíor-den scoth a chur i láthair, imlonnuithe tapa, minice, cobhsaí, fad a d'aistrigh a luach iarbhír seachadta go ciúin i dtreo athoibre nó ar shiúl ó ghnéithe, agus ní nochtfaidh ceithre mhéadrach DORA amháin an t-aistriú sin choíche mar nár deartha iad riamh chun é a thomhas. Is é an ráille cosanta gach tuarascáil DORA a phéireáil le dáileadh sreafa (ábhar 2.3), ionas go mbeidh píblíne thapa, chobhsaí a sheachadann an meascán mícheart oibre infheicthe seachas í a bheith á tuiscint go mícheart mar fhíorshláinte seachadta.
- **Leath luais DORA amháin a thuairisciú:** sáraíonn sé toradh lárnach an chreata go mbogann luas agus cobhsaíocht le chéile in ard-fheidhmitheoirí.
- **Méadrachtaí DORA a úsáid in athbhreithnithe feidhmíochta aonair:** briseann sé bailíocht staidrimh an chreata agus tugann sé cuireadh do chluicheáil láidir.
- **Foirne le sainmhínithe neamhchomhsheasmhacha a chur i gcomparáid:** táirgeann sé comparáidí a bhfuil cuma chóir orthu ach nach bhfuil.
- **Uimhreacha DORA féintuairiscithe in ionad cinn atá ionstraimithe ón bpíblíne:** tugann sé isteach go díreach an chlaontacht a ceapadh an creat chun deireadh a chur léi.
- **Caitheamh le DORA mar rud diagnóiseach seachas achoimre:** fágann sé foireann gan a bheith in ann a mhíniú cén fáth ar bhog uimhir gan an tsraith mhéadrachtaí sreafa faoina bun.

## Samhail aibíochta

- **Leibhéal 1, Tosú:** Má rianaítear méadrachtaí DORA ar chor ar bith, is féintuairiscithe, neamhchomhsheasmhach ó thaobh sainmhínithe iad, agus ní phéireáiltear le sonraí sreafa riamh iad.
- **Leibhéal 2, Forbairt:** Ionstraimíonn roinnt foirne DORA ón bpíblíne, ach athraíonn sainmhínithe agus níl aon mhacasamhail dáilte sreafa ann le seiceáil ina coinne.
- **Leibhéal 3, Caighdeánú:** Tá na ceithre mhéadrach DORA go léir ionstraimithe go comhsheasmhach ó shonraí píblíne agus teagmhas, le sainmhínithe comhroinnte, agus taispeántar go rialta iad in éineacht le dáileadh sreafa.
- **Leibhéal 4, Bainistiú:** Athbhreithnítear méadrachtaí DORA agus sreafa le chéile mar phéireáil chaighdeánach ag gach leibhéal den eagraíocht, agus ní úsáidtear DORA riamh le haghaidh meastóireacht aonair.
- **Leibhéal 5, Comheagrú:** Is féidir leis an eagraíocht cásanna sonracha a léiriú inar ghabh an dáileadh sreafa fadhb meascáin luacha a bhí ceilte ag uimhreacha DORA den scoth amháin, agus úsáideann sí an dá chreat d'aon ghnó do na ceisteanna ar leith a fhreagraíonn gach ceann.

## Smaointe le plé

1. Cá gcuireann ár gceithre mhéadrach DORA sinn faoi láthair ar speictream na mbandaí feidhmíochta, go macánta?
2. An bhféadfadh cuma den scoth a bheith ar ár n-uimhreacha DORA fad a shleamhnaigh ár ndáileadh sreafa go ciúin? Ar sheiceálamar riamh?
3. Ar úsáid aon duine uimhir DORA riamh chun breithiúnas a thabhairt ar dhuine aonair, fiú go neamhfhoirmiúil?
4. Dá bhfoilseodh iomaitheoir a uimhreacha DORA, an mbeadh cuma fhabhrach ar ár gcinnne i gcomparáid leo, agus an inseodh an chomparáid sin dúinn i ndáiríre cé atá ag seachadadh níos mó fíorluacha?

## Príomhphointí

- Péireálann ceithre mhéadrach DORA, **minicíocht imlonnaithe, am ceannais, ráta teipe athraithe, agus am téarnaimh**, luas le cobhsaíocht de réir dearaidh agus fanann siad fíor-bhailíochtaithe ag taighde.
- Cuireann an leabhar seo DORA **ar deireadh sa chuid seo** mar go dtomhaiseann sé an phíblíne, ní an luach atá ag sreabhadh tríthi; péireáil é le dáileadh sreafa (ábhar 2.3) don phictiúr níos iomláine.
- Is é veicteoir cluicheála lárnach an ábhair **uimhreacha DORA den scoth a mheas mar shláinte iomlán seachadta**; is é an ráille cosanta DORA a thuairisciú i gcónaí in éineacht le dáileadh sreafa.
- **Ná húsáid méadrachtaí DORA riamh in athbhreithnithe feidhmíochta aonair**; braitheann bailíocht an chreata ar thomhas ar leibhéal an chórais, ní ar leibhéal an duine aonair.
- Úsáid **méadrachtaí sreafa mar an tsraith dhiagnóiseach** faoi uimhreacha achoimre DORA nuair a bhogann ceann acu.

## Tagairtí agus tuilleadh léitheoireachta

- Forsgren, Nicole, Jez Humble, agus Gene Kim. *Accelerate: The Science of Lean Software and DevOps*. IT Revolution Press, 2018.
- Google Cloud. Clár DevOps Research and Assessment. [dora.dev](https://dora.dev/).
- Kim, Gene, Kevin Behr, agus George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois, agus John Willis. *The DevOps Handbook*. IT Revolution Press, 2016.
- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
