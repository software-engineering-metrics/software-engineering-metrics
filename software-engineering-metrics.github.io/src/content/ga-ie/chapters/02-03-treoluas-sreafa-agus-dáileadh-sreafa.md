# 2.3 Treoluas sreafa agus dáileadh sreafa

## Forbhreathnú agus spreagadh

Is é **treoluas sreafa** líon na míreanna sreafa (ábhar 2.2) a chríochnaítear thar thréimhse ar leith, beart an Flow Framework ar [thréchur](https://en.wikipedia.org/wiki/Throughput). Is é **dáileadh sreafa** comhréir gach cineáil míre sreafa, gnéithe, lochtanna, riosca, agus fiachas, i measc na míreanna a críochnaíodh sa tréimhse chéanna sin. Tá an dá mhéadrach deartha le léamh le chéile: ní fhreagraíonn treoluas amháin ach "cé mhéad a sheolamar", agus ní fhreagraíonn dáileadh amháin ach "cén cineál oibre a bhí ann", ach níl mórán brí le ceachtar den dá cheist gan an ceann eile. Is féidir le foireann a treoluas a ardú fad a shleamhnaíonn a dáileadh go ciúin ar shiúl ó ghnéithe agus i dtreo athoibre ar lochtanna, a bhfuil cuma luasghéaraithe air ar chairt treoluais agus ar comhartha cáilíochta atá ag meath é i ndáiríre.

Is é an péireáil seo an disciplín céanna a iarrann ábhar 1.2 ó gach teaghlach méadrachtaí sa leabhar seo: ná tuairiscigh uimhir luais riamh gan an ráille cosanta a thaispeánann cad a chosain an luas sin. Is é treoluas sreafa an ginearálú is dírí atá ag an gcuid seo ar mhéadrach tréchuir, níos gaire ina spiorad do mhinicíocht imlonnaithe (ábhar 2.10) ná d'aon uimhir aonair eile sa leabhar seo, ach feasach ar chineál na míre ar bhealach nach raibh minicíocht imlonnaithe riamh. Insíonn minicíocht imlonnaithe duit cé chomh minic a shroicheann cód táirgeadh; insíonn treoluas sreafa, péireáilte le dáileadh, duit cé chomh minic a shroicheann luach táirgeadh agus cén cineál luacha é.

D'fhoirne móra a reáchtálann go leor sruth luacha comhuaineach, nochtann an péireáil seo patrún a cheileann uimhir tréchuir aonair go hiomlán: sruth luacha a bhfuil cuma shláintiúil ar a threoluas fad a shleamhnaigh a dháileadh go ciúin i dtreo obair ghnéithe ghlan beagnach, ag cur chun ocrais go ciúin an acmhainn fiachais agus riosca ar thug ábhar 2.2 rabhadh go dteastaíonn cosaint d'aon ghnó uaithi. Teastaíonn an péireáil seo ó eagraíochtaí fiontair a chuireann tréchur i gcomparáid ar fud línte táirge, agus ó ghníomhaireachtaí rialtais a thuairiscíonn aschur seachadta do chomhlachtaí maoirseachta, chun nach gceapfaí gur fíordhul chun cinn inbhuanaithe é aschur amh.

## Príomhphrionsabail

- **Ceileann treoluas gan dáileadh cad a seoladh i ndáiríre.** Ní deir comhaireamh míreanna atá ag ardú aon rud faoi cé acu an bhfuil an comhaireamh sin sláintiúil, cluicheáilte, nó claonta go ciúin i dtreo na hoibre is éasca atá ar fáil.
- **Ceileann dáileadh gan treoluas scála.** Is beag brí atá le roinnt céatadáin a bhfuil cuma shláintiúil uirthi mura bhfuil a fhios agat freisin cé mhéad oibre iomláine a léiríonn sí.
- **Caithfear an dá mhéadrach a thuairisciú le chéile, i gcónaí.** Is cur i bhfeidhm díreach é seo ar phrionsabal péireála ráillí cosanta ábhar 1.2 ar shonraí sreafa go sonrach.
- **Tá treoluas nochta don chluicheáil ionaid chéanna le haon mhéadrach comhairimh míreanna.** Má roinntear obair chrua ina go leor míreanna beaga, éasca, boltar an comhaireamh gan luach comhréireach breise a sheachadadh.
- **Braitheann dáileadh sláintiúil ar an gcomhthéacs, ní sprioc sheasta é.** Clúdaíonn ábhar 2.2 é seo go domhain; ba cheart treoluas agus dáileadh a léirmhíniú i gcónaí in aghaidh na sprice a thugann an comhthéacs sin le tuiscint.

## Moltaí

### Tuairiscigh treoluas sreafa mar líne treochta, ní mar uimhir aon tréimhse riamh

Is callánach agus furasta a mhíléamh comhaireamh míreanna tréimhse amháin. Breac treoluas sreafa thar roinnt tréimhsí as a chéile agus breathnaigh ar an treocht, ní ar aon phointe sonraí amháin, an disciplín céanna a mholann ábhar 1.6 d'aon mhéadrach sraithe ama atá tugtha d'athraitheas nádúrtha.

### Ná cuir treoluas sreafa i láthair riamh gan a dháileadh in éineacht leis

Caith leis seo mar riail dhocht d'aon deais nó tuarascáil, ní mar rud ar bhreá é a bheith agat. Tugann cairt treoluais a thaispeántar ina haonar cuireadh díreach don mhíléamh lena n-osclaíonn an t-ábhar seo: tréchur atá ag ardú agus ar sciar ardaithe athoibre nó obair ghnéithe éasca é i ndáiríre atá ag brú amach acmhainn fiachais agus riosca. Cuir an dá cheann ar an radharc céanna, i gcónaí.

### Tabhair meáchan don treoluas de réir méide nó casta nuair a athraíonn méideanna míreanna go forleathan

Caitheann comhaireamh amh míreanna le hathrú cumraíochta líne amháin agus le himirce ailtireachta ilseachtaine mar rudaí coibhéiseacha, rud a thugann cuireadh don chluicheáil ionaid chéanna a d'ainmnigh an leabhar seo cheana do mhinicíocht imlonnaithe (ábhar 2.10): má roinntear obair chrua ina go leor míreanna beaga, boltar an comhaireamh gan seachadadh comhréireach níos mó. San áit a n-athraíonn méideanna míreanna go forleathan, tabhair meáchan don treoluas le meastachán garbh méide nó casta, nó rianaigh meánmhéid na míre in éineacht leis an gcomhaireamh amh, ionas go mbeidh meánmhéid atá ag crapadh in aice le comhaireamh atá ag ardú infheicthe seachas ceilte.

### Fair an dáileadh sreafa le haghaidh sleamhnaithe, ní a léargas reatha amháin

Is annamh gurb iad céatadáin bheachta na tréimhse seo an comhartha is úsáidí sa dáileadh sreafa; is é treo an athraithe thar roinnt tréimhsí é. Is fiú sleamhnú seasta, gnéithe ag dreapadh fad a chrapann fiachas agus riosca go ciúin, a ardú le páirtithe leasmhara i bhfad sula n-éiríonn sé ina chineál faidhbe cáilíochta nó slándála a dtugann ábhar 2.2 rabhadh go gcarnann sé go dofheicthe faoi phatrún monarchan gnéithe.

### Cuir treoluas sreafa i gcomparáid thar sruth luacha ach amháin le fíorchúram

Níl dhá shruth luacha le gráinneacht dhifriúil míreanna, méideanna difriúla foirne, nó céimeanna difriúla táirge inchomparáide go díreach ar threoluas amh amháin, an fhadhb chéanna chothroime a ainmníonn ábhar 2.10 do mhinicíocht imlonnaithe thar fhoirne. Úsáid treoluas le haghaidh treocht an tsrutha luacha féin ar dtús, agus déan iarracht ar chomparáid tras-sruth luacha ach amháin tar éis sainmhínithe míreanna agus gráinneacht atá fíor-inchomparáide a dheimhniú.

## Comhbhabhtáil: buntáistí agus míbhuntáistí

| Cur chuige | Buntáistí | Míbhuntáistí |
| --- | --- | --- |
| Treoluas comhairimh amh míreanna amháin | Simplí a ríomh agus a mhíniú | Nochta do chluicheáil ionaid; ceileann sé an cineál luacha a seoladh |
| Treoluas péireáilte le dáileadh | Taispeánann scála agus meascán luacha le chéile | Teastaíonn rangú disciplínithe míreanna sreafa (ábhar 2.2) chun brí a bheith leis |
| Treoluas ualaithe de réir méide | Cuireann i gcoinne cluicheáil ionaid ó roinnt mhéideanna míreanna | Teastaíonn modh méadaithe comhsheasmhach, aontaithe ar fud na foirne |
| Comparáid treoluais tras-sruth luacha | Úsáideach do chinntí infheistíochta ar leibhéal na punainne | Éagórach go héasca gan sainmhínithe míreanna fíor-inchomparáide a dheimhniú |

Is í an phríomhtheannas **simplíocht in aghaidh frithsheasmhachta don chluicheáil**. Is é an comhaireamh amh míreanna an uimhir is éasca a ríomh agus a mhíniú, ach is é an ceann is éasca a bholgadh freisin trí obair chrua a roinnt ina go leor píosaí beaga. Réitigh an teannas tríd an bpríomh-mhéadrach a choinneáil simplí, treoluas amh péireáilte le dáileadh, agus trí ualú méide a choinneáil do shruth luacha ar eol go n-athraíonn méideanna míreanna iontu go leor go bhfuil an comhaireamh simplí éirithe míthreorach go gníomhach.

## Ceisteanna le plé le d'fhoireann

1. **Nuair a thuairiscímid treoluas sreafa, an dtaispeántar dáileadh sreafa in éineacht leis i gcónaí, nó an seasann treoluas leis féin uaireanta?** Is pictiúr neamhiomlán í uimhir treoluais gan a dáileadh de réir phríomhphrionsabal an ábhair seo féin. Seiceáil bhur ndeaiseanna agus tuairiscí iarbhír don bhearna seo.

2. **Ar athraigh ár meánmhéid míre in éineacht le treoluas atá ag ardú, agus an mbeadh a fhios againn dá n-athródh?** Is é meánmhéid atá ag crapadh in aice le comhaireamh atá ag dreapadh an síniú sonrach atá ag cluicheáil ionaid a chuirtear i bhfeidhm ar mhíreanna sreafa. Tarraing na fíorshonraí seachas glacadh leis nach bhfuil an patrún ann.

3. **Ar chuireamar ár dtreoluas i gcomparáid le treoluas foirne eile riamh gan a dheimhniú go dtagann ár sainmhínithe míreanna agus gráinneacht le chéile i ndáiríre?** Is féidir le comparáid éagórach anseo brú a chur ar fhoireann a cuid uimhreacha féin a chluicheáil díreach le go mbeidh cuma inchomparáide uirthi, ag macalla an riosca chéanna a ainmníonn an leabhar seo cheana do mhinicíocht imlonnaithe.

4. **Ar shleamhnaigh ár ndáileadh sreafa i dtreo amháin thar na tréimhsí deireanacha, agus ar chinn aon duine é sin d'aon ghnó?** Is furasta sleamhnú mall a chailleadh tréimhse ar thréimhse. Breac roinnt tréimhsí le chéile agus lorg treocht go macánta sula nglacann tú leis go bhfuil an roinnt reatha cobhsaí.

5. **Dá mba mhian le duine ár dtreoluas sreafa a bholgadh gan níos mó fíoroibre a dhéanamh, cad é an bealach is éasca a d'fhéadfadh sé é a dhéanamh, agus an ngabhfadh ár dtuairisciú reatha é?** Siúil trí mheicníochtaí sonracha roinnt míreanna crua ina gcinn éasca, agus pléigí an nochtfadh bhur ndeais an patrún sin i ndáiríre.

6. **An sroicheann ár n-uimhreacha treoluais agus dáilte páirtithe leasmhara gnó le chéile riamh, nó an dtaistealaíonn an cheannlíne treoluais amháin aníos?** Ní chosnaíonn an prionsabal péireála in aghaidh míléimh ach amháin má fheiceann na daoine atá ag déanamh cinntí ó na sonraí an dá leath i ndáiríre.

## Lionsa na hearnála

**Gnólacht nuathionscanta.** Is gnách go bhfuil sé éasca treoluas sreafa a rianú go neamhfhoirmiúil ag an scála seo, mar go bhfuil tuiscint gharbh ag an bhfoireann ar fad cheana ar an tréchur. Is é an disciplín úsáideach é a phéireáil le dáileadh fiú go neamhfhoirmiúil, ionas nach gceapfaidh bunaitheoir gur fíordhul chun cinn gnéithe é comhaireamh dúnta ticéad atá ag ardú nuair is ceartú fabhtanna luathchéime atá i réim sa chomhaireamh i ndáiríre.

**Gnó beag.** Rianaígí treoluas agus dáileadh le chéile ó cibé uirlis éadrom a úsáideann sibh cheana do rangú míreanna sreafa (ábhar 2.2); níl aon ardán anailísíochta tiomnaithe ag teastáil ag an scála seo. Is mó an tábhacht atá leis an nós iad a fheiceáil taobh le taobh i gcónaí ná le haon sofaisticiúlacht uirlisithe.

**Fiontar.** Tá cathú ar chomparáid treoluais tras-sruth luacha ag an scála seo le haghaidh tosaíochta ar leibhéal na punainne, agus is anseo freisin is mó atá an riosca cothroime, mar tá gráinneacht an-difriúil míreanna ag línte táirge difriúla go dlisteanach. Infheistígí i sainmhínithe inchomparáide a dheimhniú sula n-úsáideann sibh comparáidí treoluais chun cinntí infheistíochta idir foirne a chosaint.

**Rialtas.** Tugann treoluas sreafa péireáilte le dáileadh bonn fianaise i bhfad níos láidre do cheannaire teicneolaíochta san earnáil phoiblí chun aschur seachadta a thuairisciú do chomhlachtaí maoirseachta ná tréchur amh amháin, mar is féidir leis a thaispeáint ní amháin cé mhéad a seoladh ach go léiríonn an meascán leithdháileadh d'aon ghnó, inchosanta ar fud feidhmiúlachta nua, leigheas lochtanna, agus bainistíochta riosca.

## Samplaí

**Fiontar.** Thuairiscigh foireann ardáin díoltóra bogearraí treoluas sreafa ag ardú go seasta ar feadh trí ráithe as a chéile, treocht a cheiliúir an cheannaireacht mar sheachadadh ag luasghéarú. Nocht breathnú níos géire ar an dáileadh sreafa, a iarradh ach amháin tar éis gearán ó chustaiméir faoi fhabhtanna athfhillteacha, gur thit an sciar "gnéithe" den treoluas ardaithe sin ó 70% go 45% thar an tréimhse chéanna i ndáiríre, le míreanna deisithe lochtanna ag líonadh na bearna. Bhí an fhoireann ag seoladh níos mó míreanna, ach bhí comhréir a bhí ag crapadh díobh ina luach nua; ba athobair an chuid eile a chuir an chairt treoluais amháin i bhfolach go hiomlán.

**Rialtas.** Rianaigh foireann ardáin sonraí gníomhaireachta náisiúnta staidrimh treoluas sreafa mar a príomh-mhéadrach seachadta do thuarascáil bhliantúil chuig a bord maoirseachta. Nuair a d'fhiafraigh ball boird cén comhréir den treoluas sin a léirigh cumas nua os comhair an phobail, fuair an fhoireann amach nár bhris sí síos an uimhir de réir chineál míre sreafa riamh agus nach bhféadfadh sí freagra díreach a thabhairt. Ghlac an ghníomhaireacht le tuairisciú péireáilte treoluais agus dáilte ina dhiaidh sin, rud a léirigh gur ídigh obair riosca agus chomhlíontachta, tiomáinte ag rialachán nua cosanta sonraí, sciar a bhí ag fás den acmhainn go dlisteanach, leithdháileadh inchosanta a ghlac an bord go réidh leis a luaithe a taispeánadh go sainráite é seachas é a fhágáil intuigthe i dtitim threoluais gan mhíniú.

## Cás gnó: spreagadh, ROI, agus TCO

Is é an toradh ar threoluas a phéireáil le dáileadh cuntas níos macánta, níos inchosanta ar aschur seachadta ná mar a thugann ceachtar uimhir léi féin. Is é an sampla díoltóra bogearraí thuas, a fháil amach gur léirigh treoluas ardaithe aschur gnéithe a bhí ag titim i ndáiríre, an cineál díreach míléimh a choscann an péireáil seo, agus is saoire i bhfad an patrún sin a ghabháil go luath ná é a fháil amach ach amháin tar éis do fhadhb cháilíochta os comhair an chustaiméara an cheist a bhrú.

Is íosta an costas iomlán úinéireachta a luaithe atá rangú míreanna sreafa (ábhar 2.2) i bhfeidhm cheana: is comhiomlánú simplí é an dáileadh ar mhíreanna atá rangaithe cheana, agus is coinbhinsiún tuairiscithe é an disciplín chun an dá mhéadrach a thaispeáint le chéile, ní infheistíocht theicniúil. Íocadh formhór chostas mholtaí an ábhair seo cheana nuair a ghlac an eagraíocht le rangú macánta míreanna sreafa ar an gcéad dul síos.

## Frithphatrúin agus gaistí

- **Treoluas sreafa a thuairisciú gan dáileadh:** an veicteoir cluicheála i gcroílár an ábhair seo. Is féidir le foireann faoi bhrú seachadta comhaireamh míreanna a ardú trí thús áite a thabhairt d'obair ghnéithe bheag, éasca agus míreanna níos deacra fiachais, riosca, nó lochta a sheachaint, nó trí mhíreanna móra a roinnt ina go leor cinn bheaga, agus léifear cairt treoluais a thaispeántar léi féin mar luasghéarú seachas mar an athrú iarbhír sa mhéid atá á sheachadadh. Is é an ráille cosanta an disciplín péireála céanna a iarrann ábhar 1.2 ar fud an leabhair seo: ná taispeáin treoluas riamh gan dáileadh, agus seiceáil go tréimhsiúil meánmhéid na míre in éineacht leis an gcomhaireamh chun roinnt a ghabháil go sonrach.
- **Treoluas a chur i gcomparáid thar sruth luacha le gráinneacht dhifriúil míreanna:** táirgeann sé comparáid éagórach, mhíthreorach.
- **Caitheamh le dáileadh tréimhse amháin mar rud cobhsaí:** cailltear sleamhnú mall, bríoch nach nochtann ach radharc treochta.
- **Ligean don cheannlíne treoluais amháin páirtithe leasmhara gnó a shroicheadh:** cailltear luach cosanta iomlán an phrionsabail péireála.
- **Neamhaird a dhéanamh ar mheánmhéid míre fad a cheiliúrtar treoluas atá ag ardú:** cailltear síniú sonrach na cluicheála ionaid.
- **Sprioc treoluais a shocrú gan aon tagairt do dháileadh:** tugann sé cuireadh díreach don chluicheáil a dtugann an t-ábhar seo rabhadh fúithi de réir ainm.

## Samhail aibíochta

- **Leibhéal 1, Tosú:** Má rianaítear treoluas sreafa, tuairiscítear ina aonar é gan aon sonraí dáilte, agus níor sheiceáil aon duine le haghaidh cluicheáil ionaid.
- **Leibhéal 2, Forbairt:** Rianaíonn roinnt foirne dáileadh, ach ní phéireáiltear go comhsheasmhach le treoluas é sa tuairisciú ná ní athbhreithnítear mar threocht é.
- **Leibhéal 3, Caighdeánú:** Tuairiscítear treoluas agus dáileadh le chéile i gcónaí, breathnaítear orthu mar threochtaí, agus déantar monatóireacht ar mheánmhéid na míre chun cluicheáil ionaid a ghabháil.
- **Leibhéal 4, Bainistiú:** Fiosraítear sleamhnú dáilte go réamhghníomhach sula n-éiríonn sé ina fhadhb cháilíochta nó slándála, agus ní dhéantar comparáidí treoluais tras-sruth luacha ach amháin tar éis sainmhínithe míreanna fíor-inchomparáide a dheimhniú.
- **Leibhéal 5, Comheagrú:** Cuireann treoluas agus dáileadh cinntí infheistíochta ar leibhéal na punainne ar an eolas go díreach, agus is féidir leis an eagraíocht cásanna sonracha a léiriú inar gabhadh agus inar ceartaíodh sleamhnú dáilte sula ndearna sé teip infheicthe.

## Smaointe le plé

1. An áiríonn ár dtuairisciú treoluais sreafa an dáileadh i gcónaí, nó ar thaispeánamar ceann gan an ceann eile riamh?
2. Ar athraigh ár meánmhéid míre sreafa le déanaí in éineacht le hathrú treoluais?
3. An mbeadh a fhios againn dá sleamhnódh ár ndáileadh sreafa go seasta thar na ráithí deireanacha?
4. Cad a theastódh ó dhuine chun ár dtreoluas a bholgadh gan níos mó fíorluacha a sheachadadh, agus an dtabharfaimis faoi deara é?

## Príomhphointí

- Tomhaiseann **treoluas sreafa** tréchur; tomhaiseann **dáileadh sreafa** cén cineál oibre a léiríonn an tréchur sin. Tuairiscigh le chéile iad, i gcónaí.
- Is cur i bhfeidhm díreach ar **phrionsabal ráillí cosanta** ábhar 1.2 é an péireáil seo: ná taispeáin uimhir luais riamh gan comhthéacs a cad a chosain sí.
- Is é veicteoir cluicheála lárnach an ábhair **treoluas a thuairisciú ina aonar**, rud a d'fhéadfadh athrú i dtreo obair ghnéithe éasca nó roinnt míreanna a cheilt a bholgann an comhaireamh gan luach comhréireach a sheachadadh.
- Is é **sleamhnú dáilte** is infheicthe mar threocht thar roinnt tréimhsí, ní i léargas aon tréimhse.
- Teastaíonn sainmhínithe míreanna fíor-inchomparáide ó **chomparáidí treoluais tras-sruth luacha** chun a bheith cóir; gan é sin, míthreoraíonn siad níos mó ná mar a chuireann siad ar an eolas.

## Tagairtí agus tuilleadh léitheoireachta

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Forsgren, Nicole, Jez Humble, agus Gene Kim. *Accelerate: The Science of Lean Software and DevOps*. IT Revolution Press, 2018.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*. Actionable Agile Press, 2015.
