# 2.1 An Flow Framework

## Forbhreathnú agus spreagadh

Is samhail bhainistíochta agus struchtúrach é an **Flow Framework** a chruthaigh Mik Kersten agus a foilsíodh ina leabhar *Project to Product* in 2018. Tá sé ann chun ceist a fhreagairt nach féidir le méadrachtaí píblíne amháin a fhreagairt: ní amháin cé chomh tapa agus chomh sábháilte a bhogann cód ó ghealltanas go táirgeadh, ach cén cineál luacha atá ag bogadh tríd an bpíblíne ar chor ar bith, agus an léiríonn an meascán sin straitéis iarbhír an ghnó. Caitheann an creat le seachadadh bogearraí mar **[shruth luacha](https://en.wikipedia.org/wiki/Value_stream)**, an seicheamh gníomhaíochtaí ó cheann ceann a iompaíonn smaoineamh ina luach a fhaigheann custaiméir, ag tarraingt go díreach as traidisiún mapála sruth luacha na déantúsaíochta tanaí.

Úsáideann an leabhar seo an Flow Framework mar struchtúr eagraithe Chuid 2. Cuireann ábhar 2.2 a cheithre mhír sreafa i láthair, cuireann ábhair 2.3 agus 2.4 a chúig mhéadrach sreafa i láthair, rianaíonn ábhar 2.8 na méadrachtaí sin siar go dtí a mbunús i mapáil chlasaiceach sruth luacha Lean, agus clúdaíonn ábhar 2.10 méadrachtaí DORA mar chreat tagartha níos cúinge, dírithe ar an bpíblíne, nach dtreoraíonn an chuid seo leis a thuilleadh. Is rogha d'aon ghnó é sin, ní dhíbhe ar thaighde DORA. Tomhaiseann DORA tréchur agus cobhsaíocht an chórais le fíordhéine staidrimh, ach tá sé ina thost faoin gceist is mó a bhfuil cás ag ceannaire gnó inti: i bhfianaise gach rud a sheol an eagraíocht innealtóireachta an ráithe seo, cé mhéad de a bhí ina luach nua do chustaiméirí, agus cé mhéad a d'ídigh deisiú lochtanna, bainistiú riosca, nó íoc fiachais go ciúin. Tá an Flow Framework ann go sonrach chun an meascán sin a dhéanamh infheicthe.

D'fhoirne móra, ní acadúil an t-idirdhealú seo. Is féidir le heagraíocht ardáin a reáchtálann na scórtha sruth luacha uimhreacha DORA den scoth a bheith aici, imlonnuithe tapa, minice, cobhsaí, fad a shleamhnaíonn a haschur táirge iarbhír go ciúin i dtreo obair chothabhála ghlan beagnach, patrún atá dofheicthe do dheais nach dtomhaiseann ach meicníochtaí píblíne. Teastaíonn foclóir ó eagraíochtaí fiontair agus rialtais, nach mór dóibh infheistíocht innealtóireachta a chosaint ar pháirtithe leasmhara a smaoiníonn i dtéarmaí gnó, ní i dtéarmaí píblíne, a cheanglaíonn gníomhaíocht seachadta le hintinn straitéiseach. Is é sin a sholáthraíonn an creat seo.

## Príomhphrionsabail

- **Is é sruth luacha an t-aonad tomhais, ní foireann ná píblíne.** Síneann sé ó riachtanas custaiméara nó gnó go dtí an toradh seachadta, ag trasnú cibé teorainneacha foirne a thrasnaíonn an obair i ndáiríre.
- **Déanann míreanna sreafa an "cad" infheicthe, ní an "cé chomh tapa" amháin.** Iompaíonn ceithre chatagóir ábhar 2.2, gnéithe, lochtanna, rioscaí, agus fiachas, cinneadh tosaíochta intuigthe ina cheann sainráite, intomhaiste.
- **Is suim nialas an leithdháileadh acmhainne ar fud míreanna sreafa.** Is lú acmhainn atá ar fáil do na cineálacha eile má chaitear níos mó ar chineál amháin; déanann an creat an chomhbhabhtáil sin infheicthe seachas é a fhágáil intuigthe.
- **Freagraíonn na cúig mhéadrach sreafa ceisteanna gnó, ní ceisteanna innealtóireachta amháin.** Tá siad deartha le cur i láthair páirtí leasmhair neamhtheicniúil, ní le coinneáil laistigh d'fhoireann innealtóireachta.
- **Ba cheart don bhainistíocht sruth luacha a bheith leanúnach, ní cleachtadh mapála aon uaire.** Téann léarscáileanna statacha sruth luacha as dáta; tá an creat tógtha le hionstraimiú ó na huirlisí a úsáideann foirne cheana.

## Moltaí

### Mapáil do shruth luacha sula ndéanann tú ionstraimiú ar aon rud

Sula nglacann tú le haon mhéadrach sreafa, siúil an cosán iarbhír a ghlacann píosa oibre ó riachtanas gnó a bheith aitheanta go dtí go bhfaigheann custaiméir luach, ag ainmniú gach céime agus gach seachadta idir foirne. Is é seo an cleachtadh clasaiceach [mapála sruth luacha](https://en.wikipedia.org/wiki/Value_stream_mapping), curtha in oiriúint ón déantúsaíocht tanaí, agus is é a scipeáil an chúis is coitianta a dtáirgeann glacadh an Flow Framework uimhreacha nach bhfuil muinín ag aon duine astu: is annamh a mheaitseálann méadrachtaí a ríomhtar in aghaidh próisis neamhscrúdaithe, tuigthe go neamhfhoirmiúil, an rud atá ag tarlú i ndáiríre.

### Ceangail méadrachtaí sreafa leis na huirlisí a úsáideann bhur bhfoirne cheana

Tógadh an Flow Framework le haghaidh bainistíocht sruth luacha leanúnach, uathoibrithe, ní cleachtadh mapála láimhe tréimhsiúil. Comhtháthaigh rianú míreanna sreafa go díreach isteach sna huirlisí a sreabhann obair tríothu cheana, Jira, Azure DevOps, GitHub, seachas córas rianaithe comhthreomhar a thógáil a chaithfidh foirne a nuashonrú de láimh. Ba cheart do staid mhír sreafa nuashonrú uirthi féin de réir mar a bhogann an ticéad nó an t-iarratas tarraingthe bunúsach, an disciplín céanna ionstraimithe thar fhéintuairisciú a mholann ábhar 1.5 do gach méadrach sa leabhar seo.

### Cuir an dáileadh sreafa i láthair páirtithe leasmhara gnó go díreach, ní ceannaireacht innealtóireachta amháin

Is é an deis is mó a chailltear leis an gcreat seo ná caitheamh leis mar uirlis inmheánach innealtóireachta. Tá an dáileadh sreafa, an chomhréir oibre a théann chuig gnéithe in aghaidh lochtanna, riosca, agus fiachais (ábhar 2.3), deartha go sonrach mar chomhrá a bhíonn agat le ceannaireacht táirge agus gnó, mar go ndéanann sé cinneadh tosaíochta intuigthe, cé mhéad acmhainne a théann chuig luach nua in aghaidh na soilse a choinneáil lasta, sainráite agus inphléite seachas glactha leis.

### Caith leis na ceithre mhír sreafa mar fhíorthacsanomaíocht, ní mar fhoirmiúlacht

Éiligh go rangófaí gach aonad oibre i gceann go díreach de na ceithre chineál míre sreafa ag an iontógáil, ní go cúlghabhálach. Creimeann rangú a chuirtear i bhfeidhm tar éis na fírinne, nó a chuirtear i bhfeidhm go scaoilte toisc "gur gné í go bunúsach", luach iomlán na tacsanomaíochta, mar is é pointe iomlán na hoibre taifead macánta, comhsheasmhach ar cá ndeachaigh an acmhainn i ndáiríre.

### Athbhreithnigh do léarscáil sruth luacha nuair a athraíonn an eagraíocht, ní ar sceideal seasta

Téann léarscáil sruth luacha as dáta an nóiméad a athraíonn teorainneacha foirne, uirlisiú, nó an táirge féin go bríoch, ní ar rithim bhliantúil threallach éigin. Caith le hatheagrú, imirce mhór uirlisithe, nó mionathrú suntasach táirge mar spreagadh chun an sruth luacha a athshiúl, mar tomhaiseann méadrach sreafa a ríomhtar in aghaidh léarscáile as dáta an rud mícheart go ciúin.

## Comhbhabhtáil: buntáistí agus míbhuntáistí

| Cur chuige | Buntáistí | Míbhuntáistí |
| --- | --- | --- |
| Méadrachtaí píblíne amháin (DORA, ábhar 2.10) | Simplí, dea-bhailíochtaithe, saor a ionstraimiú ó shonraí CI/CD reatha | Ina dtost faoin gcineál luacha atá á sheachadadh |
| Glacadh iomlán an Flow Framework | Ceanglaíonn an seachadadh leis an straitéis ghnó; déanann an meascán luacha infheicthe agus inphléite | Teastaíonn léarscáil mhacánta sruth luacha agus disciplín comhsheasmhach rangaithe míreanna sreafa |
| Mapáil statach, aon uaire sruth luacha | Saor, tapa a reáchtáil mar cheardlann | Téann sé as dáta go tapa; táirgeann léargas, ní méadrach bheo |
| Bainistíocht sruth luacha leanúnach, comhtháite le huirlisí | Sonraí beo, reatha i gcónaí; scálaíonn ar fud go leor sruth luacha | Teastaíonn fíor-obair chomhtháthaithe uirlisí roimh ré |

Is í an phríomhtheannas **inléiteacht ghnó in aghaidh iarracht ionstraimithe**. Tá méadrachtaí píblíne saor mar go dtáirgeann an phíblíne na sonraí cheana; teastaíonn léarscáil mhacánta den phróiseas iomlán agus nós disciplínithe rangaithe ag am na hiontógála ó mhéadrachtaí sruth luacha nár éiligh méadrachtaí píblíne riamh. Réitigh an teannas trí thosú le sruth luacha amháin, ní an eagraíocht ar fad ag an am céanna, é a mhapáil i gceart, agus ansin amháin rianú míreanna sreafa a chomhtháthú sna huirlisí reatha, seachas iarracht a dhéanamh é a rolladh amach d'aon iarraidh ar fud gach foirne ag an am céanna.

## Ceisteanna le plé le d'fhoireann

1. **An bhféadfaimis léarscáil chruinn sruth luacha a tharraingt dár táirge is tábhachtaí anois díreach, nó an mbeimis ag buille faoi thuairim faoi roinnt de na seachadtaí?** Níor shiúil formhór na n-eagraíochtaí an cosán seo ó cheann ceann riamh. Déan iarracht ar an gcleachtadh go macánta agus tabhair faoi deara gach áit a n-easaontaíonn an grúpa faoin méid a tharlaíonn i ndáiríre, mar is diagnóis ann féin an easaontas sin.

2. **Dá rangóimis gach rud a sheol ár bhfoireann an ráithe seo caite ina ghnéithe, lochtanna, riosca, agus fiachas, an gcuirfeadh an toradh iontas ar cheannaireacht ár dtáirge?** Ní dhearna formhór na bhfoirne an roinnt seo sainráite riamh, agus is minic a nochtann an freagra ualach cothabhála nó fadhb fiachais a bhí dofheicthe roimhe i gcomhaireamh simplí "pointí scéil seachadta".

3. **An bhfuil fíorbhealach againn, comhtháite le huirlisí, chun míreanna sreafa a rianú, nó an dteastódh duine éigin chun obair a rangú agus a athrangú de láimh?** Meathann córas láimhe go tapa faoi fhíorualach oibre; ní mheathann ceann comhtháite le huirlisí. Measúnaigh go macánta cé acu ceann a bhfuil tú réidh i ndáiríre é a chothabháil.

4. **Cathain a d'athraigh ár léarscáil sruth luacha go deireanach, agus ar nuashonraíomar ár méadrachtaí chun é sin a léiriú?** Cuireann atheagrúcháin agus imircí uirlisithe léarscáil sruth luacha ó bhail go ciúin, agus is beag eagraíocht a chuimhníonn ar í a athbhreithniú nuair a tharlaíonn sé sin.

5. **An gcuirtear ár méadrachtaí sreafa i láthair páirtithe leasmhara gnó nó táirge go díreach riamh, nó an bhfanann siad laistigh den innealtóireacht?** Is é an comhrá seo go díreach an buntáiste is mó atá ag an gcreat thar mhéadrachtaí píblíne amháin, agus má scipeáiltear é cailltear formhór luach an chreata.

6. **Cad a theastódh ó dhuine éigin chun ár rangú míreanna sreafa a chluicheáil gan aon rud mímhacánta a dhéanamh ar pháipéar?** Siúil tríd conas a d'fhéadfadh foireann faoi bhrú seachadta lipéad gné a chur go ciúin ar obair fhiachais nó riosca chun cuma níos táirgiúla a bheith uirthi, agus pléigí an dtabharfadh sibh faoi deara é faoi láthair.

## Lionsa na hearnála

**Gnólacht nuathionscanta.** Is gnách gur iomarca é léarscáil iomlán sruth luacha d'fhoireann chúigir ina bhfuil an próiseas ar fad ar eolas ag gach duine de ghlanmheabhair cheana. Is é an nós úsáideach ag an scála seo na ceithre chineál míre sreafa a ainmniú os ard i gcomhráite pleanála, ionas nach imíonn obair fhiachais agus riosca as radharc go ciúin an nóiméad a thagann spriocdháta gné i ngar.

**Gnó beag.** Glac le rangú míreanna sreafa laistigh de cibé uirlis éadrom rianaithe a úsáideann tú cheana, colún lipéadaithe nó réimse saincheaptha, seachas aon táirge tiomnaithe bainistíochta sruth luacha. Is mó i bhfad an tábhacht atá le disciplín rangaithe chomhsheasmhaigh ná le sofaisticiúlacht an uirlisithe taobh thiar de.

**Fiontar.** Is anseo a thuilleann an creat a chuid, mar níl aon bhealach iontaofa eile ag eagraíocht mhór a reáchtálann na scórtha sruth luacha ar fud go leor línte táirge chun a fheiceáil, in aon áit amháin, conas a leithdháiltear acmhainn innealtóireachta i ndáiríre ar fud gnéithe, lochtanna, riosca, agus fiachais. Infheistígí sa chomhtháthú uirlisithe; ní mhaireann an rogha láimhe teagmháil le fíorscála.

**Rialtas.** Tugann dáileadh sreafa freagra inchosanta, inléite don ghnó, d'eagraíocht innealtóireachta san earnáil phoiblí ar "cén fáth nach bhfuil níos mó feidhmiúlachta nua á seoladh", nuair is é an freagra macánta sciar atá ag fás den acmhainn ag dul chuig feabhsú slándála nó fiachas oidhreachta. Is minic gurb é an chomhbhabhtáil sin a dhéanamh infheicthe agus sainráite, seachas an brú a shú isteach go ciúin, an rud is úsáidí a thairgeann an creat seo do cheannaire teicneolaíochta rialtais.

## Samplaí

**Fiontar.** Chreid eagraíocht ardáin éileamh cuideachta mhór árachais gur gnéithe nua den chuid is mó a bhí á seoladh aici, bunaithe ar a tuairiscí treoluais sprinte. Léirigh an chéad chleachtadh mapála sruth luacha agus rangaithe míreanna sreafa gur ídigh obair fhiachais agus riosca, cuid mhór de fiachas teicniúil gan doiciméadú ó chroíchóras deich mbliana d'aois, gar do leath na hacmhainne innealtóireachta iomláine i ndáiríre, fíric nach raibh aon tuairisciú roimhe sin tar éis a thabhairt chun solais mar go raibh an obair sin fillte isteach i "dtascanna innealtóireachta" ginearálta i gcónaí. Le cur i láthair na roinnte seo don choiste feidhmiúcháin, fuarthas buiséad tiomnaithe laghdaithe fiachais den chéad uair i stair an ardáin, seachas go leanfadh obair fhiachais de bheith ag iomaíocht go ciúin in aghaidh gach iarratais ar ghné.

**Rialtas.** D'úsáid rannán seirbhísí digiteacha údaráis náisiúnta cánach mapáil sruth luacha chun a dhiagnóisiú cén fáth a raibh gné cheannródaíoch os comhair an tsaoránaigh "idir lámha" le breis is bliain d'ainneoin críochnú seasta sprinteanna. Nocht an léarscáil gur shín an sruth luacha i ndáiríre thar chúig fhoireann ar leith le trí sheachadadh nár léirigh an chairt eagraíochta, agus thaispeáin rangú míreanna sreafa gur codán beag dá hiomlán ama sreafa ba ea am innealtóireachta iarbhír na gné, agus an chuid eile ídithe ag moilleanna seachadta idir foirne nach bhféadfadh méadrachtaí aon fhoirne féin a fheiceáil. Rinne an rannán athstruchtúrú timpeall ar an sruth luacha seachas an cairt eagraíochta don líne táirge shonrach sin, ag gearradh an ama sreafa go mór laistigh de dhá ráithe.

## Cás gnó: spreagadh, ROI, agus TCO

Is é an toradh ar ghlacadh an Flow Framework freagra inchosanta, inléite don ghnó, ar cheist nach féidir le méadrachtaí píblíne a fhreagairt: an leithdháiltear acmhainn innealtóireachta mar a chreideann an cheannaireacht go ndéantar. Is patrún coitianta é an sampla árachais thuas, ag nochtadh go raibh gar do leath na hacmhainne ag dul chuig obair fhiachais a bhí dofheicthe roimhe, a luaithe a rangaíonn eagraíocht a cuid oibre go macánta, agus osclaíonn an infheictheacht sin go rialta infheistíocht nach bhféadfadh iarratas doiléir "teastaíonn níos mó ama uainn d'fhiachas teicniúil" a oscailt choíche.

Tá an costas iomlán úinéireachta bailithe in dhá áit: an cleachtadh tosaigh mapála sruth luacha, a thógann fíor-am éascaíochta le déanamh go macánta, agus an comhtháthú uirlisithe a theastaíonn chun sonraí míreanna sreafa a choinneáil reatha gan chothabháil láimhe. Is costais aon uaire nó ísealchothabhála an dá cheann a luaithe a dhéantar go maith iad, rud a fhágann go bhfuil an creat i bhfad níos saoire a chothabháil ná a ghlacadh.

## Frithphatrúin agus gaistí

- **Caitheamh le mapáil sruth luacha mar cheardlann aon uaire, nach n-athchuairtítear riamh:** téann an léarscáil as dáta an nóiméad a athraíonn an eagraíocht, agus tomhaiseann méadrach a ríomhtar in aghaidh léarscáile as dáta an rud mícheart.
- **Córas rianaithe míreanna sreafa comhthreomhar, cothabhálta de láimh, a thógáil:** meathann sé go tapa faoi fhíorualach oibre; comhtháthaigh sna huirlisí reatha ina ionad.
- **Míreanna sreafa a rangú go cúlghabhálach seachas ag an iontógáil:** an veicteoir cluicheála i gcroílár an ábhair seo. Faoi bhrú seachadta, is féidir le foireann lipéad gné a chur go ciúin ar obair fhiachais nó riosca tar éis na fírinne chun cuma níos táirgiúla a bheith uirthi do pháirtithe leasmhara nach bhfeiceann ach cairt an dáilte sreafa, gan aon duine a dhéanamh cinneadh sainráite, infheicthe é sin a dhéanamh riamh. Is é an ráille cosanta rangú a éileamh ag an iontógáil, sula mbíonn an toradh ar eolas, agus sampla de mhíreanna rangaithe a iniúchadh go tréimhsiúil in aghaidh an méid a rinne an t-athrú bunúsach i ndáiríre, an disciplín céanna iniúchta a iarrann ábhar 1.2 le gach méadrach sa leabhar seo.
- **Méadrachtaí sreafa a choinneáil laistigh den innealtóireacht amháin:** cailltear príomhbhuntáiste an chreata, foclóir comhroinnte le páirtithe leasmhara gnó.
- **An chairt eagraíochta a mhapáil in ionad an tsrutha luacha iarbhír:** ceileann sé seachadtaí tras-fhoirne is minic a bhíonn ar an bhfoinse moille is mó.
- **An creat a ghlacadh ar fud na heagraíochta sula ndéantar é a bhailíochtú ar shruth luacha amháin:** contúirt infheistíocht mhór i méadrachtaí nach bhfuil muinín ag aon duine astu mar nár deimhníodh riamh go raibh an léarscáil bhunúsach cruinn.

## Samhail aibíochta

- **Leibhéal 1, Tosú:** Níl aon léarscáil sruth luacha ann; rianaítear obair mar thicéid ghinearálta gan rangú míreanna sreafa.
- **Leibhéal 2, Forbairt:** Mapáladh sruth luacha amháin agus rangaítear míreanna sreafa go neamhfhoirmiúil, ach tá an rianú láimhe agus curtha i bhfeidhm go neamhchomhsheasmhach.
- **Leibhéal 3, Caighdeánú:** Tá rangú míreanna sreafa comhtháite sna huirlisí reatha agus curtha i bhfeidhm go comhsheasmhach ag an iontógáil ar fud mórshrutha luacha.
- **Leibhéal 4, Bainistiú:** Athbhreithnítear an dáileadh sreafa go rialta le páirtithe leasmhara gnó, agus coinnítear léarscáileanna sruth luacha reatha go gníomhach de réir mar a athraíonn an eagraíocht.
- **Leibhéal 5, Comheagrú:** Leithdháileann an eagraíocht infheistíocht innealtóireachta d'aon ghnó ar fud sruth luacha ag úsáid sonraí sreafa, agus is féidir léi cinntí straitéiseacha sonracha a léiriú, buiséad laghdaithe fiachais, athstruchtúrú foirne, a rinneadh toisc go ndearna an creat comhbhabhtáil dhofheicthe infheicthe.

## Smaointe le plé

1. An bhféadfaimis léarscáil chruinn sruth luacha dár táirge ceannródaíoch a tharraingt inniu, gan buille faoi thuairim?
2. Cén céatadán d'acmhainn na ráithe seo caite a nochtfadh rangú macánta míreanna sreafa a chuaigh chuig fiachas agus riosca, i gcomparáid le gnéithe?
3. An sroicheann ár méadrachtaí sreafa páirtithe leasmhara gnó faoi láthair, nó an bhfanann siad laistigh den innealtóireacht?
4. Cad é an seachadadh tras-fhoirne is mó inár sruth luacha nach léiríonn ár gcairt eagraíochta?

## Príomhphointí

- Tomhaiseann an **Flow Framework**, ó *Project to Product* le Mik Kersten, cén cineál luacha a bhogann trí phíblíne seachadta, ní amháin cé chomh tapa a ritheann an phíblíne féin.
- Is é **sruth luacha**, ní foireann ná píblíne, aonad tomhais an chreata, agus tagann a mhapáil go macánta roimh ionstraimiú ar bith.
- Is é **rangú míreanna sreafa ag an iontógáil, ní tar éis na fírinne**, an ráille cosanta in aghaidh veicteoir cluicheála lárnach an ábhair seo: lipéad gné a chur go ciúin ar obair fhiachais nó riosca chun cuma níos táirgiúla a bheith ann.
- **Ceangail méadrachtaí sreafa leis na huirlisí reatha**, Jira, Azure DevOps, GitHub, seachas córas rianaithe láimhe comhthreomhar nach mairfidh faoi fhíorualach oibre.
- Cuir sonraí sreafa i láthair **páirtithe leasmhara gnó go díreach**; is é an comhrá sin, ní deais inmheánach innealtóireachta, príomhbhuntáiste an chreata thar mhéadrachtaí píblíne amháin.

## Tagairtí agus tuilleadh léitheoireachta

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Rother, Mike, agus John Shook. *Learning to See: Value Stream Mapping to Create Value and Eliminate Muda*. Lean Enterprise Institute, 1999.
- Kim, Gene, Kevin Behr, agus George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois, agus John Willis. *The DevOps Handbook*. IT Revolution Press, 2016.
