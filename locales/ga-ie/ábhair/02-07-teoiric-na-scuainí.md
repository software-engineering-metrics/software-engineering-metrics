# 2.7 Teoiric na scuainí

## Forbhreathnú agus spreagadh

Is é **[teoiric na scuainí](https://en.wikipedia.org/wiki/Queueing_theory)** an staidéar matamaiticiúil ar línte feithimh. Is aisteach an rud é i leabhar faoi mhéadrachtaí innealtóireachta bogearraí go dtí go dtugann tú faoi deara cé mhéad de phíblíne seachadta ar scuaine é i ndáiríre: iarratas tarraingthe ag feitheamh ar athbhreithneoir, gealltanas ag feitheamh ar reathaí CI, ticéad ag feitheamh le go dtógfaí é, teachtaireacht tacaíochta ó chustaiméir ag feitheamh ar fhreagra. Chuir ábhar 2.4 ualach sreafa agus am sreafa i láthair cheana agus léirigh sé go gcuireann ró-ualú sruth luacha moill ghéar ar an seachadadh, agus léirigh ábhair 2.5 agus 2.6 gur am feithimh formhór an ama seachadta, ní am oibre. Is í teoiric na scuainí an mhatamaitic bhunúsach a mhíníonn cén fáth a bhfuil sé sin go léir fíor, ní patrún breathnaithe amháin.

Is é an toradh is úsáidí amháin **[dlí Little](https://en.wikipedia.org/wiki/Little%27s_law)**, teoirim a chruthaigh an taighdeoir oibríochtaí John Little in 1961: is ionann meánlíon na míreanna i gcóras cobhsaí agus an meánráta a thagann míreanna, méadaithe faoin meán-am a chaitheann gach mír sa chóras. D'úsáid ábhar 2.4 an toradh seo cheana faoi ainmneacha an Flow Framework féin, is ionann ualach sreafa agus ráta teachta méadaithe faoin am sreafa. I bhfoclóir níos leithne an leabhair seo léitear freisin é mar: is ionann obair idir lámha (ábhar 2.5) agus ráta teachta na hoibre nua méadaithe faoin am timthrialla (ábhar 2.6). Ní riail ordóige é seo ná comhghaol a breathnaíodh i staidéir éigin. Is cruthúnas é a sheasann d'aon scuaine chobhsaí, beag beann ar a bhfuil á phróiseáil sa scuaine nó ar conas a chinneann sí cad ar a n-oibreoidh sí ina dhiaidh sin.

D'fhoireann mhór, is é an ghinearáltacht sin an pointe. Tugann dlí Little seiceáil chéille duit a oibríonn go comhionann cibé an clár kanban í an scuaine, bróicéir teachtaireachtaí, nó píblíne chomhroinnte CI. Mura sásaíonn do chuid oibre idir lámha, ráta teachta, agus am timthrialla tomhaiste an chothromóid go garbh, tá ceann de do thrí uimhir mícheart, de ghnáth mar gheall ar shainmhíniú neamhchomhsheasmhach ar cad a chomhaireann mar "ar siúl" nó "tagtha". Reáchtálann eagraíochtaí fiontair agus rialtais na scórtha scuainí den sórt sin ag an am céanna, linnte comhroinnte athbhreithnithe cóid, timpeallachtaí comhroinnte tástála, boird chomhroinnte cheadaithe, agus is é dlí Little an uirlis is saoire atá ar fáil chun drochshainmhíniú méadracha a ghabháil sula dtiomáineann sé drochchinneadh foirne nó próisis.

## Príomhphrionsabail

- **Is cruthúnas é dlí Little, ní heorastaic.** Is ionann obair idir lámha agus ráta teachta méadaithe faoin am timthrialla, d'aon scuaine chobhsaí, agus is seiceáil thapa é ar cé acu an bhfuil do mhéadrachtaí seachadta comhsheasmhach go hinmheánach.
- **Ní fhásann an t-am feithimh go líneach leis an úsáid.** De réir mar a dhruideann acmhainn chomhroinnte le húsáid iomlán, fásann moill na scuainíochta go géar, ní de réir a chéile. Is minic a fhanann acmhainn atá 95% gnóthach i bhfad níos faide ná ceann atá 80% gnóthach, ní "beagán níos measa" amháin.
- **Ceileann meán scuaine a cás is measa.** Má thuairiscítear an meán-am feithimh amháin, ceiltear an t-eireaball fada, pianmhar gar don acmhainn iomlán, an rud díreach a dtugann ábhar 1.6 rabhadh faoi maidir le peircintílí a úsáid in ionad meáin.
- **Is féidir sainmhíniú scuaine a chluicheáil chomh héasca le haon mhéadrach eile.** Is rogha é cé acu an gcomhaireann rud mar "tagtha", "ar siúl", nó "freastalta", agus is féidir í a choigeartú chun deais a mhaisiú gan an rud a tharlaíonn don obair i ndáiríre a athrú.
- **Is gnách gur scuaine de scuainí í píblíne.** Slabhraíonn píblíne seachadta roinnt céimeanna le chéile, agus socraíonn an chéim is moille luas an tslabhra iomláin beag beann ar cé chomh tapa a ritheann na cinn eile.

## Moltaí

### Úsáid dlí Little chun d'uimhreacha féin a sheiceáil sula gcuireann tú muinín iontu

Tóg meánobair idir lámha tomhaiste d'fhoirne, a meánráta teachta míreanna nua in aghaidh na seachtaine, agus a meán-am timthrialla, agus seiceáil an ionann go garbh an obair idir lámha agus an ráta teachta méadaithe faoin am timthrialla. Nuair nach ionann, ná glac leis go bhfuil an teoiric mícheart. Lorg an chúis iarbhír: teorainn céime a chomhairtear go neamhchomhsheasmhach, obair a shuíonn "blocáilte" ach a chomhairtear fós mar rud atá ar siúl, nó ráta teachta a tomhaiseadh thar fhuinneog dhifriúil ón am timthrialla. Gabhann an tseiceáil aonair seo níos mó drochionstraimithe ná mar a aimsíonn formhór na bhfoirne ar aon bhealach eile.

### Rianaigh úsáid go díreach do gach acmhainn chomhroinnte atá srianta ó thaobh acmhainne

Aithin na hacmhainní a roinneann do phíblíne seachadta thar go leor foirne, linn athbhreithnithe cóid, braisle CI, timpeallacht stáitsithe, agus tomhais cé chomh gnóthach is atá gach ceann mar chomhréir dá acmhainn atá ar fáil, sula bpleanálann tú í a reáchtáil gar dá teorainn. Táirgeann grúpa comhroinnte athbhreithneoirí atá ag rith gar don acmhainn iomlán amanna feithimh sa scuaine athbhreithnithe a fhásann i bhfad níos tapúla ná an méadú measartha ar an éileamh a chuir faoi deara iad, an dinimic díreach taobh thiar de chomhairle ábhar 2.9 chun am go dtí an chéad athbhreithniú a fhaire mar tháscaire tosaigh.

### Scar ráta teachta, ráta ratha, ráta teipe, agus ráta scipthe

Cuir i gcoinne gach rud a fhágann scuaine a chomhdhlúthú ina uimhir aonair "tréchuir" nó "ráta seirbhíse". Rianaigh ceithre rud ar leithligh: cé chomh tapa a thagann obair, cé mhéad di a chríochnaíonn go rathúil, cé mhéad a theipeann agus a dteastaíonn athobair uaidh, agus cé mhéad a thréigtear nó a scaoiltear go ciúin sula gcríochnaíonn aon duine é. Píblíne a bhfuil cuma thapa uirthi mar gur ardaigh a ráta scipthe go ciúin, níl sí ag seachadadh níos mó i ndáiríre, agus ní thaispeánfaidh ach rianú na gceithre ráta seo ar leithligh é sin duit.

### Samhaltaigh píblínte ilchéime mar scuaine de scuainí

Caith le píblíne seachadta, nó aon phróiseas ilchéime, saolré teagmhais, píblíne earcaíochta, mar shlabhra scuainí seachas mar chnap amháin "ama" gan idirdhealú. Socraíonn an chéad chéim an ráta teachta foriomlán, an chéim dheireanach an ráta críochnaithe foriomlán, agus is é suim chomhaireamh earráidí agus scipthe gach céime iad comhaireamh iomlán na píblíne. Insíonn an frámú seo duit láithreach cén chéim is fiú infheistíocht a dhéanamh inti: an ceann leis an teaglaim is measa d'úsáid ard agus ráta ard teipe nó scipthe, ní an ceann is fusa a ionstraimiú de thaisme.

### Socraigh teorainneacha foirne agus WIP leis an úsáid san áireamh, ní leis an tréchur amháin

Nuair a chinneann tú cé mhéad athbhreithneoir nó reathaí CI a theastaíonn ó fhoireann, ná méadaigh an acmhainn chun an meánráta teachta a mheaitseáil go beacht. Scuaine a ritheann ag 100% úsáide ar an meán, tá am feithimh éigríochta i bhfeidhm aici go praiticiúil, mar go bhfuil na fíortheachtaí míchothrom, ní mín go foirfe. Pleanáil d'aon ghnó le haghaidh spáis bhreise, agus caith le "tá ár n-athbhreithneoirí beagnach i gcónaí gnóthach" mar chomhartha rabhaidh faoi amanna feithimh atá le teacht, ní mar fhianaise ar acmhainniú éifeachtúil.

## Comhbhabhtáil: buntáistí agus míbhuntáistí

| Cur chuige | Buntáistí | Míbhuntáistí |
| --- | --- | --- |
| Gan samhail fhoirmiúil scuainíochta, foireann a shocrú ar mhothú | Tapa le tosú; gan foclóir nua don fhoireann | Meastar faoina bun go comhsheasmhach cé chomh mór agus a phléascann am feithimh gar don acmhainn iomlán |
| Dlí Little mar sheiceáil chéille ar mhéadrachtaí reatha | Saor, ní theastaíonn uirlisiú nua, gabhann drochshainmhínithe go tapa | Ní sheiceálann ach comhsheasmhacht, ní dhiagnóisíonn an chúis leis féin |
| Ionsamhlú iomlán scuainíochta (dáiltí teachta, iliomad freastalaithe) | An réamhaisnéis is cruinne ar iompar ama feithimh faoi ualach | Teastaíonn fíorscil staidrimh agus cothabháil nach gcothóidh formhór na bhfoirne |
| Rianú úsáide ar acmhainní comhroinnte gan samhaltú níos doimhne | Simplí, inghníomhaithe, gabhann an chúis is mó amháin le hamanna feithimh as smacht | Ní deir aon rud faoi cén fáth a bhfuil an úsáid ard ná cad ba cheart a dhéanamh faoin mbunchúis |

Is í an phríomhtheannas **déine in aghaidh glactha**. Tugann ionsamhlú iomlán scuainíochta an freagra is cruinne, ach is ar éigean a thógfaidh agus a chothóidh foireann innealtóireachta ar bith ceann, agus is measa samhail nach bhfuil muinín ag aon duine aisti ná a nuashonraíonn í ná gan samhail ar bith. Géilleann dlí Little agus rianú bunúsach úsáide roinnt beachtais ach ní theastaíonn aon scil speisialtóireachta staidrimh uathu agus luíonn siad go díreach isteach sna méadrachtaí a bhailíonn foireann cheana d'ábhair 2.4 go 2.6. Réamhshocraigh na seiceálacha saora, inghlactha sin, agus coinnigh an t-ionsamhlú iomlán don chás annamh ina bhfuil acmhainn chomhroinnte amháin, flít mhór CI, linn speisialaithe athbhreithnithe, costasach go leor chun údar a thabhairt leis an infheistíocht.

## Ceisteanna le plé le d'fhoireann

1. **An sásaíonn ár n-obair idir lámha, ráta teachta, agus am timthrialla tomhaiste dlí Little i ndáiríre, agus mura sásaíonn, cén fáth?** Is é seo an diagnóis is tapúla atá ar fáil do dhrochshainmhíniú méadracha. Siúlaigí trí na huimhreacha iarbhír le chéile, agus mura seasann an chothromóid go garbh, rianaígí an neamhréir go dtí neamhréireacht shainmhínithe shonrach seachas an tseiceáil a dhíbhe.

2. **Cé na hacmhainní comhroinnte inár bpíblíne seachadta atá ag rith gar don úsáid iomlán, agus an bhfuil a n-uimhir úsáide ar eolas againn i ndáiríre?** Is féidir le formhór na bhfoirne acmhainn a ainmniú a "mhothaíonn gnóthach i gcónaí" ach nár thomhais siad a húsáid go díreach riamh. Aithin an dá cheann nó trí acmhainn chomhroinnte is srianta agus faigh fíoruimhir do gach ceann.

3. **An bhfuilimid ag cumasc ratha, teipe, agus scipthe in aon uimhir tréchuir amháin, agus cad a fheicfimis dá scarfaimis óna chéile iad?** Is féidir le comhaireamh aonair "míreanna críochnaithe" ardú fiú agus an cháilíocht ag titim nó obair á tréigean go ciúin. Athríomhaigí tréchur tréimhse le déanaí mar thrí uimhir ar leith agus pléigí cad a nochtann an roinnt a cheil an uimhir chumaisc.

4. **Cá háit inár bpíblíne a bhfuil an fíorscrogall, an chéim is moille a shocraíonn an luas do gach rud anuas uaithi?** Is minic a infheistíonn foirne i luasghéarú na céime is fusa a fheabhsú seachas an ceann a chuireann srian i ndáiríre ar an tréchur iomlán. Aithin an chéim leis an teaglaim is measa d'úsáid ard agus ráta ard teipe nó scipthe.

5. **Dá gcuirfimis acmhainn leis an acmhainn chomhroinnte is srianta againn, an bhfeabhsódh an t-am feithimh i ndáiríre, nó an leathnódh an t-éileamh chun í a líonadh?** Scarann an cheist seo fíorghanntanas acmhainne ó fhadhb éilimh, agus athraíonn an freagra cé acu is é an réiteach ceart níos mó daoine, teorainn WIP, nó athrú ar an gcaoi a gcuirtear obair in ord tosaíochta sula dtéann sí isteach sa scuaine.

6. **Ar athshainigh muid riamh cad a chomhaireann mar "ar siúl" nó "tagtha" ar bhealach a chuir cuma níos fearr ar dheais gan an rud a tharla don obair i ndáiríre a athrú?** Is fiú é seo a fhiafraí go macánta agus go sonrach, le fíorshamplaí ón mbliain seo caite, seachas caitheamh leis mar imní hipitéiseach.

## Lionsa na hearnála

**Gnólacht nuathionscanta.** Le dornán innealtóirí, tá formhór na scuainí gearr go leor nach bhfuil ann ach iomarca anailís fhoirmiúil scuainíochta. Is lú an nós úsáideach: tabhair faoi deara nuair a éiríonn duine amháin, go minic an t-innealtóir is sinsearaí, ina acmhainn chomhroinnte de facto a bhfanann gach rud eile uirthi, agus caith leis sin mar fhadhb úsáide is fiú a ainmniú fiú gan aon samhail fhoirmiúil taobh thiar de.

**Gnó beag.** Is annamh a theastaíonn aon rud níos sofaisticiúla ó fhoireann ghnó bhig ná rianú úsáide ar a haon nó dhá acmhainn atá fíor-chomhroinnte, go minic athbhreithneoir aonair nó píblíne imlonnaithe aonair, agus faire ar an bpointe ag a n-iompaíonn "ar fáil de ghnáth" go ciúin ina "scrogall de ghnáth". Is leor scarbhileog; níl uirlisiú tiomnaithe riachtanach ag an scála seo.

**Fiontar.** Iolraíonn acmhainní comhroinnte go tapa ag scála fiontair: foireann lárnach ardáin, bord comhroinnte athbhreithnithe slándála, flít chomhroinnte CI ag freastal ar na scórtha foirne táirge. Is iad seo go díreach na hacmhainní ina dtuilleann rianú úsáide a chuid, mar is féidir le hacmhainn chomhroinnte ró-ualaithe amháin am seachadta a mheathlú go ciúin do gach foireann a bhraitheann uirthi, agus ní nochtfaidh méadrachtaí aon fhoirne aonair cúis a chónaíonn lasmuigh dá píblíne féin.

**Rialtas.** Is minic a threoraíonn cláir seachadta ilghníomhaireachta agus ildíoltóra obair trí bhoird chomhroinnte cheadaithe, próisis chomhroinnte chreidiúnaithe slándála, agus timpeallachtaí comhroinnte tástála nach rialaíonn aon fhoireann aonair ná nach féidir léi a méid a athrú léi féin. Is minic gurb í anailís scuainíochta ar na geataí comhroinnte seo, ráta teachta, acmhainn, úsáid, an fhianaise is soiléire atá ar fáil do chás gnó chun acmhainn a chur leis nó chun an chaoi a gcuirtear obair i mbaisceanna sula sroicheann sí an geata a athrú.

## Samplaí

**Fiontar.** Thug foireann inmheánach ardáin soláthraí bonneagair néil faoi deara go raibh an t-am ceannais le haghaidh athruithe (ábhar 2.10) tar éis téaltú aníos thar gach foireann táirge a bhraith ar a flít chomhroinnte CI, cé nár athraigh aon fhoireann aonair an chaoi ar oibrigh sí. Fuair anailís úsáide amach go raibh an fhlít ag rith os cionn 90% gnóthach le linn croí-uaireanta, i bhfad thar an bpointe a dtuarann teoiric na scuainí go bhfásann an t-am feithimh go géar seachas de réir a chéile. Chuir an fhoireann ardáin acmhainn CI leis agus thug sí isteach beartas sceidealaithe cothromsciaire ionas nach bhféadfadh pléasc ghníomhaíochta foirne amháin an scuaine a mhonaplú. Thit an t-airmheán ama feithimh CI breis is a leath laistigh de mhí, fianaise gur scuaine chomhroinnte, dhofheicthe a bhí sa scrogall ar feadh an ama.

**Rialtas.** Rianaigh foireann seirbhíse digití gníomhaireachta náisiúnta ceadúnaithe próiseáil iarratas mar uimhir aonair tréchuir "cásanna dúnta in aghaidh na seachtaine" ar feadh dhá bhliain, agus bhí cuma chobhsaí ar an uimhir. Fuair anailís níos géire, ag roinnt na huimhreach sin ina cásanna ceadaithe, diúltaithe, agus tréigthe ag iarratasóirí tar éis moilleanna fada, amach go raibh an ráta tréigin beagnach faoi thrí sa tréimhse chéanna fad a d'fhan na ceaduithe cothrom. Léirigh dlí Little, curtha i bhfeidhm ar scuaine na n-oibrithe cáis, go raibh an obair idir lámha tar éis fás i bhfad thar a dtug meán-am próiseála ráite na foirne le tuiscint, rud a chiallaigh go raibh cásanna ag carnadh go ciúin i stádas nár comhaireadh mar "ag feitheamh". Rinne an ghníomhaireacht athstruchtúrú ar a sainmhínithe rianaithe cáis chun gach cás oscailte a chomhaireamh go macánta agus chuir sí acmhainn oibrithe cáis leis arna méadú chun an úsáid a choinneáil faoi bhun 85%, rianaithe anois mar sprioc bhuan oibríochtúil in éineacht leis an uimhir tréchuir.

## Cás gnó: spreagadh, ROI, agus TCO

Is é an toradh ar anailís bhunúsach scuainíochta a chur i bhfeidhm go n-iompaíonn sí "mothaítear an phíblíne mall" ina cinneadh sonrach, inchosanta, spás breise a chur leis an acmhainn chomhroinnte seo, an mhéadrach chumaisc seo a roinnt ina fíorchomhpháirteanna, seachas brú doiléir chun "oibriú níos tapúla" a chailleann an fíorchúis. Is é an patrún a tháirgeann an anailís seo go hiontaofa ná an sampla bonneagair néil thuas, am feithimh leathaithe ó réiteach acmhainne agus sceidealaithe seachas aon athrú ar iompar foirne aonair: is beagnach i gcónaí saoire an réiteach ná a iarraidh ar gach foireann anuas an líne bogadh níos tapúla timpeall ar scrogall nach féidir leo a fheiceáil.

Is íseal go fírinneach an costas iomlán glactha. Ní theastaíonn uirlisiú nua ó dhlí Little agus rianú úsáide seachas a n-iarrann ábhair 2.4 go 2.6 ort a bhailiú cheana: ráta teachta, obair idir lámha, agus am timthrialla. Is disciplín anailíseach den chuid is mó í an infheistíocht, na huimhreacha a sheiceáil in aghaidh a chéile agus athbhreithniú tréimhsiúil a dhéanamh ar úsáid acmhainní comhroinnte sula n-éiríonn siad ina gcéad aischéimniú eile gan mhíniú san am ceannais.

## Frithphatrúin agus gaistí

- **Acmhainn acmhainne comhroinnte a mhéadú chun a meánráta teachta a mheaitseáil go beacht:** ráthaíonn sé úsáid ard agus amanna feithimh as smacht aon uair atá an t-éileamh fiú beagán míchothrom.
- **An meán-am feithimh amháin a thuairisciú, riamh peircintíl:** ceileann sé an t-eireaball fada is mó a bhfuil tábhacht leis do na daoine atá ag fanacht ann.
- **Rath, teip, agus scipeadh a chumasc in aon uimhir tréchuir amháin:** an veicteoir cluicheála i gcroílár an ábhair seo. Is féidir le foireann faoi bhrú cuma shláintiúil a chur ar an tréchur trí ligean go ciúin don ráta scipthe ardú, ticéid thréigthe, iarratais a scaoileadh go ciúin, obair nach gcomhairtear mar theip riamh. Is é an ráille cosanta ráta teachta, ratha, teipe, agus scipthe a rianú mar cheithre uimhir ar leith, infheicthe, an disciplín céanna a iarrann ábhar 1.2 le gach méadrach sa leabhar seo, ionas nach féidir le ráta scipthe atá ag ardú dul i bhfolach taobh thiar de chairt chothrom tréchuir.
- **Caitheamh le "bíonn ár ndaoine gnóthach i gcónaí" mar mholadh:** is siomptóm é ar úsáid ard, an chúis is mó le hamanna feithimh fada, neamh-intuartha.
- **"Ar siúl" a athshainiú chun an obair idir lámha a chrapadh go ciúin:** bogann sé obair isteach i staid nach gcomhairtear, "blocáilte", "ar fionraí", gan athrú a dhéanamh ar cé chomh fada a thógann sé í a chríochnú, agus briseann sé seiceáil dhlí Little a ghabhfadh é murach sin.
- **Glacadh leis nach dteastaíonn cothabháil ó shamhail scuainíochta a luaithe atá sí tógtha:** athraíonn patrúin teachta agus acmhainn i gcónaí, agus táirgeann samhail as dáta réamhaisnéisí muiníneacha, míchearta.

## Samhail aibíochta

- **Leibhéal 1, Tosú:** Ní thomhaistear aon scuaine go sainráite; pléitear am feithimh go scéalaíoch mar "mothaítear rudaí mall".
- **Leibhéal 2, Forbairt:** Rianaítear ráta teachta, obair idir lámha, agus am timthrialla do phíblíne amháin ar a laghad, ach ní sheiceáiltear in aghaidh dhlí Little ná in aghaidh úsáide ar acmhainní comhroinnte iad riamh.
- **Leibhéal 3, Caighdeánú:** Is seiceáil rialta chomhsheasmhachta é dlí Little ar fud píblínte seachadta, agus rianaítear úsáid go sainráite do na hacmhainní comhroinnte is suntasaí.
- **Leibhéal 4, Bainistiú:** Rianaítear ráta ratha, teipe, agus scipthe ar leithligh do gach scuaine shuntasach, agus úsáideann cinntí acmhainne spriocanna úsáide, ní meánéileamh amháin.
- **Leibhéal 5, Comheagrú:** Samhaltaíonn an eagraíocht a príomhphíblínte mar scuainí de scuainí, aithníonn sí fíorscrogaill go córasach, agus is féidir léi athruithe sonracha acmhainne nó próisis a léiriú a rinneadh de bharr anailíse scuainíochta, le feabhsú tomhaiste ama feithimh mar chruthú.

## Smaointe le plé

1. Roghnaigh ceann dár bpíblínte seachadta agus seiceáil an sásaíonn a huimhreacha dlí Little inniu.
2. Ainmnigh an acmhainn chomhroinnte amháin inár n-eagraíocht a n-aontódh formhór na ndaoine go bhfuil sí "gnóthach i gcónaí", agus faigh a huimhir úsáide iarbhír.
3. Cad é cuma ár gcairte tréchuir dá roinnfimis ina rátaí ratha, teipe, agus scipthe í don ráithe seo caite?
4. Dá mbeadh orainn acmhainn a chur le hacmhainn chomhroinnte amháin go beacht i mbliana, cé acu ceann, agus cén fhianaise a thabharfadh údar leis?

## Príomhphointí

- Is cruthúnas, ní heorastaic, é **dlí Little**, is ionann obair idir lámha agus ráta teachta méadaithe faoin am timthrialla, agus is é an tseiceáil is saoire atá ar fáil ar cé acu an bhfuil do mhéadrachtaí seachadta comhsheasmhach go hinmheánach.
- **Fásann an t-am feithimh go géar, ní de réir a chéile, de réir mar a dhruideann an úsáid leis an acmhainn iomlán.** Caith le "gnóthach i gcónaí" mar chomhartha rabhaidh, ní mar mholadh.
- Rianaigh **ráta teachta, ráta ratha, ráta teipe, agus ráta scipthe** ar leithligh; is é a gcumasc in aon uimhir tréchuir amháin veicteoir cluicheála lárnach an ábhair seo.
- Samhaltaigh píblíne ilchéime mar **scuaine de scuainí**, agus infheistigh sa chéim leis an teaglaim is measa d'úsáid ard agus ráta ard teipe nó scipthe, ní sa chéim is fusa a fheabhsú.
- Tabhair tús áite do sheiceálacha saora, inghlactha, **dlí Little agus rianú úsáide**, thar ionsamhlú iomlán scuainíochta nach gcothóidh ach beagán foirne.

## Tagairtí agus tuilleadh léitheoireachta

- Little, John D. C. "A Proof for the Queuing Formula: L = λW." *Operations Research*, 1961.
- Kleinrock, Leonard. *Queueing Systems, Volume 1: Theory*. Wiley-Interscience, 1975.
- Wescott, Bob. *The Every Computer Performance Book: How to Avoid and Solve Performance Problems on the Computer Systems You Work With*. CreateSpace Independent Publishing Platform, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow: Second Generation Lean Product Development*. Celeritas Publishing, 2009.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*. Actionable Agile Press, 2015.
