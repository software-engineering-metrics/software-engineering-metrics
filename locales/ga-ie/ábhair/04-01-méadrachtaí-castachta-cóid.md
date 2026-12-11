# 4.1 Méadrachtaí castachta cóid

## Forbhreathnú agus spreagadh

Comhaireann **[castacht chioglamatach](https://en.wikipedia.org/wiki/Cyclomatic_complexity)**, a thug Thomas J. McCabe isteach i 1976, líon na gcosán neamhspleách trí shreabhadh rialaithe píosa cóid: cuireann gach `if`, lúb, agus brainse leis an gcomhaireamh. Fanann sí mar an méadrach chastachta cóid is forleithne in úsáid beagnach caoga bliain ina dhiaidh sin, in éineacht le gaolta amhail castacht chognaíoch (a thugann níos mó meáchain do shreabhadh rialaithe neadaithe agus deacair a leanúint ná comhaireamh línearach bunaidh McCabe) agus doimhneacht neadaithe. Tá léargas fíor, bailíochtaithe i gcomhar ag na méadrachtaí seo: is deacra cód a bhfuil níos mó cosán neamhspleách tríd a thástáil go hiomlán, is deacra réasúnaíocht a dhéanamh faoi, agus, i ndeicheanna de bhlianta de thaighde eimpíreach, is dóchúla go hintomhaiste go mbeidh lochtanna ann.

Glacann an t-ábhar seo leis an léargas sin le fíormheas fad a ghlacann sé lena theorainneacha leis an dáiríreacht chéanna. Tomhaiseann méadrachtaí castachta airí sonrach amháin cóid, agus is féidir le bonn cóid a bheith simplí de réir gach méadraí castachta agus fós a bheith drochdheartha, drochainmnithe, nó neamhleanúnach go coincheapúil ar bhealaí nach féidir le haon algartam comhairimh brainsí a bhrath. Os a choinne sin, teastaíonn cód casta go fírinneach chun roinnt fadhbanna atá casta gan laghdú a réiteach i gceart, agus foireann atá faoi bhrú chun scór castachta a íoslaghdú, is féidir léi cód a tháirgeadh a scórálann go maith fad atá sé níos deacra a thuiscint i ndáiríre, ag leathadh castachta riachtanaí trasna níos mó comhad agus sraitheanna indíreachta seachas í a laghdú.

D'fhoirne móra, tuilleann méadrachtaí castachta a gcuid mar uirlis triáise: bealach chun an fo-thacar beag a aimsiú, as na mílte comhad, is dóchúla a chúiteoidh féachaint níos géire, ní mar bhreithiúnas neamhspleách ar cháilíocht an chóid. Braitheann eagraíochtaí fiontair agus rialtais a chothaíonn boinn chóid atá rómhór d'aon duine a bheith léite acu go hiomlán ar an bhfeidhm triáise seo chun iarracht ghann athchóirithe agus athbhreithnithe a dhíriú san áit a ndéanfaidh sí an mhaitheas is mó.

## Príomhphrionsabail

- **Tuarann méadrachtaí castachta deacracht tástála agus lochtanna; ní thomhaiseann siad cáilíocht go díreach.** Caith leo mar ionchur amháin, ní mar bhreithiúnas.
- **Tá scór castachta oscailte don chluicheáil trí dhoiléiriú, ní amháin trí fhíorshimpliú.** Is féidir leis an scór a ísliú má scartar castacht trasna níos mó comhad gan an cód a dhéanamh níos éasca a thuiscint i ndáiríre.
- **Is riachtanach, ní teagmhasach, roinnt castachta.** D'fhéadfadh cód casta go fírinneach a bheith ag teastáil ó fhadhb fíor-chrua; is é an sprioc castacht theagmhasach a íoslaghdú, ní an chastacht go léir a dhíchur go neamh-idirdhealaitheach.
- **Úsáid méadrachtaí castachta le haghaidh triáise, ní mar chárta scór aonair nó foirne.** Díríonn siad méar ar an áit le féachaint, ní ar an duine leis an milleán a chur air.
- **Is mó an tábhacht atá le treocht agus asluiteoirí ná le haon tairseach absalóideach.** Is inghníomhaithe treocht atá ag ardú nó asluiteoir foircneach ná meán aonair ar fud na foirne.

## Moltaí

### Úsáid méadrachtaí castachta chun iarracht athbhreithnithe agus athchóirithe a thriáiseáil

Rith anailís chastachta trasna an bhoinn chóid agus úsáid na torthaí chun tosaíocht a thabhairt don áit ina gcúiteodh athbhreithniú daonna níos géire nó infheistíocht athchóirithe is mó: is iad feidhmeanna nó comhaid a scórálann i bhfad os cionn ghnáthraon an bhoinn chóid féin na háiteanna is luachmhaire le féachaint orthu ar dtús. Is í an úsáid triáise seo, an áit le féachaint a aimsiú, an cur i bhfeidhm is inchosanta agus is luachmhaire atá ag méadrachtaí castachta, i bhfad níos mó ná iad a úsáid mar gheata absalóideach pas nó teip.

### Socraigh tairseacha i gcomparáid le do bhonn cóid féin, ní uimhir uilíoch

Is féidir le tairseacha absalóideacha castachta a fhaightear gan cheistiú ó choinbhinsiún na tionsclaíochta (riail ordóige a luaitear go coitianta is ea scór castachta a deich) a bheith róbhog nó ródhian ag brath ar do réimse: d'fhéadfadh castacht bhunlíne níos airde go dlisteanach a bheith ag parsálaí nó inneall rialacha ná ag gnáthsheirbhís CRUD. Calabraigh do thairseacha féin in aghaidh dháileadh iarbhír do bhoinn chóid, agus caith le sárú tairsí mar spreagadh chun féachaint níos géire, ní mar theip uathoibríoch tógála, mura roghnaigh d'fhoireann an beartas níos déine sin d'aon ghnó agus lánfheasacht ar a chuid comhbhabhtálacha.

### Bí ar airdeall faoi chluicheáil trí dhí-chumadh gan fíorshimpliú

Is é an bealach is coitianta a gcluicheáiltear scóir chastachta patrún ionaid ábhar 1.2 curtha i bhfeidhm ar an méadrach shonrach seo: feidhm amháin atá fíor-chasta a roinnt ina roinnt feidhmeanna níos lú a scórálann go maith ina n-aonar, fad a fhanann an córas iomlán chomh deacair céanna a thuiscint, nó uaireanta éiríonn sé níos deacra, mar go bhfuil an loighic scaipthe anois trasna níos mó comhad le níos mó indíreachta eatarthu. Péireáil méadrachtaí castachta le hathbhreithniú cáilíochtúil ar cé acu ar shoiléirigh an dí-chumadh an cód i ndáiríre, nó nár bhog sé an chastacht ach go háit nach bhfeicfeadh an mhéadrach a thuilleadh í.

### Déan idirdhealú idir castacht riachtanach agus castacht theagmhasach sula bhfreagraíonn tú

Sula gcaitheann tú le scór ard castachta mar fhadhb le deisiú, fiafraigh an dteastaíonn an méid sin cosán neamhspleách go fírinneach ón bhfadhb bhunúsach, tá go leor brainsí go dlisteanach ag loighic ríofa cánach, mar shampla, nó an dtagann an chastacht ó chúiseanna inseachanta: coinníollacha doimhne neadaithe a d'fhéadfaí a leibhéalú, loighic dhúblaithe a d'fhéadfaí a chomhdhlúthú, nó teorainneacha doiléire freagrachta a d'fhéadfaí a athtarraingt. Ní fíorfhadhb cháilíochta ach an dara catagóir ba cheart don mhéadrach seo tú a thiomáint chun í a dheisiú.

### Rianaigh treocht agus asluiteoirí, ní meán pointe ama amháin

Is annamh a bhíonn gluaiseacht bheag i meánscór castachta ar fud an bhoinn chóid inghníomhaithe léi féin; is comharthaí i bhfad níos úsáidí iad castacht chomhaid ar leith ag ardú go géar thar roinnt athruithe, nó líon beag asluiteoirí foircneacha i mbonn cóid atá dea-iompartha ar shlí eile. Rianaigh an treocht thar am agus eireaball na n-asluiteoirí araon, agus úsáid iad chun fiosrúchán sonrach, spriocdhírithe a spreagadh seachas tionscnamh leathan, neamhdhírithe chun castacht a laghdú.

## Comhbhabhtáil: buntáistí agus míbhuntáistí

| Cur chuige | Buntáistí | Míbhuntáistí |
| --- | --- | --- |
| Tairseach uilíoch absalóideach | Simplí, comhsheasmhach, éasca a uathoibriú | Déanann neamhaird de dhifríochtaí dlisteanacha réimse; is féidir í a chluicheáil le dí-chumadh |
| Tairseach i gcomparáid leis an mbonn cóid | Calabraithe níos fearr don chomhthéacs iarbhír | Teastaíonn níos mó socraithe agus athchalabrú tréimhsiúil |
| Castacht mar gheata uathoibrithe tógála | Cuireann comhsheasmhacht i bhfeidhm gan forchostas athbhreithnithe daonna | Is féidir leis cód casta go dlisteanach ach dea-dheartha a bhac, nó luach saothair a thabhairt do dhí-chumadh doiléirithe |
| Castacht mar chomhartha triáise d'athbhreithniú daonna | Gabhann fíorfhadhbanna cáilíochta a chaillfeadh an dí-chumadh amháin | Teastaíonn níos mó ama athbhreithnithe daonna ná geata lánuathoibrithe |

Is í an phríomhtheannas **uathoibriú in aghaidh breithiúnais**. Is saor agus comhsheasmhach geata castachta lánuathoibrithe a chur i bhfeidhm, ach is féidir leis cód casta go dlisteanach, dea-dheartha a bhac agus luach saothair a thabhairt do dhí-chumadh éadomhain a chluicheálann an scór gan aon rud a shimpliú go fírinneach. Réitigh an teannas trí anailís uathoibrithe chastachta a úsáid chun iarrthóirí athbhreithnithe a thabhairt chun solais, agus an breithiúnas iarbhír, an bhfuil an chastacht seo riachtanach nó teagmhasach, ar shoiléirigh an t-athchóiriú seo i ndáiríre é nó nár athlonnaigh sé an chastacht amháin, a fhágáil faoi athbhreithneoir daonna seachas faoi gheata crua uathoibrithe amháin.

## Ceisteanna le plé le d'fhoireann

1. **An bhfuil ár dtairseacha castachta calabraithe do dháileadh iarbhír ár mboinn chóid féin, nó an bhfuarthas iad gan cheistiú ó choinbhinsiún ginearálta na tionsclaíochta?** Tarraingígí dáileadh fíorchastachta bhur mboinn chóid agus seiceálaigí an bhfuil ciall le bhur dtairseacha reatha ina choinne, seachas glacadh leis go mbaineann uimhir a luaitear go coitianta go huilíoch le bhur réimse.

2. **An bhfacamar riamh feidhm roinnte ina roinnt cinn níos lú gan an cód a lean as a bheith níos éasca a thuiscint i ndáiríre?** Is é seo an comhartha is soiléire ar an bpatrún cluicheála trí dhí-chumadh a dtugann an t-ábhar seo rabhadh faoi. Féachaigí ar athchóiriú le déanaí a spreagadh go príomha ag scór castachta agus measaigí go macánta ar fheabhsaigh sé an intuigtheacht i ndáiríre.

3. **Cá háit inár mbonn cóid atá castacht riachtanach don fhadhb, agus cá bhfuil sí teagmhasach agus inréitithe?** Siúlaigí trí bhur n-asluiteoirí is airde castachta agus sórtálaigí iad go sainráite sa dá chatagóir seo, ós rud é nach ionann ach an dara catagóir agus fíorfhadhb cháilíochta inghníomhaithe.

4. **An úsáidimid méadrachtaí castachta chun iarracht athbhreithnithe a thriáiseáil, nó mar gheata crua uathoibrithe gan aon bhreithiúnas daonna i gceist?** Pléigí an bhfágann bhur gcur chuige reatha forfheidhmithe spás don idirdhealú idir riachtanach agus teagmhasach a mholann an t-ábhar seo, nó an gcaitheann sé le gach sárú ar an mbealach céanna beag beann ar chomhthéacs.

5. **Ar úsáideadh scór castachta riamh, fiú go neamhfhoirmiúil, chun cáilíocht oibre innealtóra aonair a mheas?** Tá riosca na gaiste meastóireachta aonair céanna leis seo a dtugann ábhar 3.4 rabhadh faoi maidir le méadrachtaí gníomhaíochta, curtha i bhfeidhm anseo ar mhéadrachtaí cóid ina ionad, agus tugann sé cuireadh don fhreagra cluicheála céanna.

6. **Cén chuma atá ar ár dtreocht chastachta thar an mbliain seo caite do na comhaid is criticiúla, is minice a athraítear?** Comhcheangail é seo leis an anailís ar chorraíl agus pointí teo ó ábhar 4.3, ós rud é go bhfuil aird tuillte i bhfad roimh am ag comhad atá an-chasta agus a athraítear go minic ná ag ceann atá casta ach is annamh a leagtar lámh air.

## Lionsa na hearnála

**Gnólacht nuathionscanta.** Is gnách go mbíonn méadrachtaí castachta níos lú práinneach ag an scála seo; tá méid an bhoinn chóid beag go leor gur minic a ghlacann cur amach neamhfhoirmiúil ionad tomhais fhoirmiúil. Is é an nós is fiú a ghlacadh go luath ná scanadh castachta a rith ó am go chéile chun comhad ar leith a ghabháil atá ag éirí doláimhsithe go ciúin sula bhfásann an fhoireann rómhór chun é a thabhairt faoi deara go neamhfhoirmiúil.

**Gnó beag.** Tuairiscíonn formhór na n-uirlisí nua-aimseartha anailíse staitigh méadrachtaí castachta mar chuid de shocrú linting níos leithne, saor in aisce nó ísealchostais; úsáid an t-aschur mar chomhartha triáise tréimhsiúil seachas infheistiú in uirlisiú tiomnaithe. Dírigh aird ar na comhaid is minice a mhodhnaítear ar dtús.

**Fiontar.** Is luachmhaire méadrachtaí castachta ag scála nuair a chomhcheanglaítear iad le sonraí corraíola (ábhar 4.3) chun tosaíocht a thabhairt d'infheistíocht athchóirithe trasna bonn cóid atá rómhór d'aon duine a shuirbhéireacht de láimh. Calabraigh tairseacha in aghaidh na seirbhíse nó an réimse seachas uimhir amháin ar fud na heagraíochta a chur i bhfeidhm, ós rud é go n-athraíonn castacht dhlisteanach go suntasach thar chineálacha éagsúla córas.

**Rialtas.** Is minic a charnann córais rialtais fhadsaolacha castacht de réir a chéile thar blianta nó deicheanna de bhlianta d'athruithe incriminteacha riachtanas, agus is féidir le hiniúchadh castachta a bheith ina uirlis áititheach, nithiúil chun infheistíocht nuachóirithe nó athchóirithe a chosaint do pháirtithe leasmhara a d'fhéadfadh a fheiceáil ar shlí eile go bhfuil an córas "ag obair" agus mar sin nach fiú infheistiú ann.

## Samplaí

**Fiontar.** Rith cuideachta próiseála íocaíochtaí iniúchadh castachta ar fud an bhoinn chóid den chéad uair agus fuair sí feidhm aonair bailíochtaithe idirbheart a raibh scór castachta cioglamataí aici níos mó ná deich n-uaire airmheán an bhoinn chóid. Fuair an fiosrúchán amach go raibh an chastacht beagnach go hiomlán teagmhasach: bhí blianta de láimhseáil cásanna speisialta, curtha leis de réir a chéile, do sholáthraithe íocaíochta ar leith tar éis carnadh ina coinníollacha doimhne neadaithe a d'fhéadfaí a athstruchtúrú ina phatrún straitéise níos glaine a scarfadh loighic shonrach an tsoláthraí. Laghdaigh an t-athchóiriú, a tugadh tosaíocht dó go díreach toisc gur aithin an t-iniúchadh castachta é mar an sprioc aonair ba luachmhaire sa bhonn cóid, scór castachta na feidhme os cionn 80% agus, níos tábhachtaí, laghdaigh sé an ráta lochtanna sa chonair chóid shonrach sin go hintomhaiste thar an dá ráithe ina dhiaidh sin.

**Rialtas.** Scóráil inneall ríofa sochar údaráis chánach, a bhí na deicheanna de bhlianta d'aois, thar a bheith ard ar mhéadrachtaí castachta trasna beagnach gach feidhme, rud a spreag toimhde tosaigh go raibh athscríobh ón mbonn aníos de dhíth ar an gcóras iomlán. Fuair athbhreithniú níos dlúithe, feidhm ar fheidhm, a rinne idirdhealú idir castacht riachtanach agus castacht theagmhasach, go raibh formhór na castachta ag léiriú go fírinneach na rialacha dlíthiúla bunúsacha, a raibh an méid sin brainsí dlisteanacha agus cásanna speisialta iontu i ndáiríre a d'éiligh an reacht, fad a tháinig fo-thacar níos lú ó dhúbailt inseachanta trasna conairí ríofa cosúla. Níor dhírigh an fhoireann ach ar fho-thacar na castachta teagmhasaí don athchóiriú, ag seachaint athscríobh iomlán costasach, rioscúil agus fós ag feabhsú go bríoch na réimsí ba fhadhbaí go fírinneach sa chóras.

## Cás gnó: spreagadh, ROI, agus TCO

Is é an toradh ar mhéadrachtaí castachta a úsáid go maith infheistíocht athchóirithe spriocdhírithe, ard-luacha: léiríonn sampla na cuideachta íocaíochtaí thuas deisiú aonair, dea-dhírithe, a aithníodh trí anailís chastachta, a laghdaigh lochtanna go hintomhaiste sa chonair chóid ba riosca airde, ar chodán den chostas a theastódh ó thionscnamh leathan athchóirithe gan sprioc.

Tá an costas iomlán úinéireachta íseal: ríomhann formhór na slabhraí uirlisí forbartha nua-aimseartha méadrachtaí castachta go huathoibríoch mar chuid den anailís statach (ábhar 4.4), agus is é an fhíorinfheistíocht am an bhreithiúnais dhaonna chun torthaí a léirmhíniú i gceart, ag idirdhealú castacht riachtanach ó chastacht theagmhasach agus ag gabháil cluicheáil trí dhí-chumadh, seachas aon chostas suntasach uirlisithe nua.

## Frithphatrúin agus gaistí

- **Caitheamh le scór castachta mar bhreithiúnas díreach cáilíochta:** tomhaiseann sé airí sonrach amháin, ní cáilíocht iomlán an chóid.
- **Feidhm a roinnt chun an scór a chluicheáil gan fíorshimpliú:** an patrún cluicheála trí dhí-chumadh a ainmníonn an t-ábhar seo go sonrach.
- **Tairseach uilíoch a chur i bhfeidhm gan calabrú do do bhonn cóid féin:** táirgeann sé forfheidhmiú róbhog nó ródhian ag brath ar an réimse.
- **Méadrachtaí castachta a úsáid chun innealtóirí a mheas ina n-aonar:** tugann sé cuireadh don chluicheáil agus mí-úsáideann méadrach atá ceaptha le haghaidh triáise, ní breithiúnais.
- **Caitheamh leis an gcastacht go léir mar rud chomh hinréitithe céanna:** ní locht le díchur í an chastacht riachtanach ó fhadhb fíor-chrua.
- **Neamhaird a dhéanamh ar threocht agus asluiteoirí ar son meáin chothroim ar fud an bhoinn chóid:** cailleann sé an comhartha is inghníomhaithe a sholáthraíonn an teaghlach méadrachtaí seo.

## Samhail aibíochta

- **Leibhéal 1, Tosú:** Ní thomhaistear castacht, nó tomhaistear í le tairseach uilíoch ghinearálta gan scrúdú a chuirtear i bhfeidhm gan cheistiú.
- **Leibhéal 2, Forbairt:** Bailítear méadrachtaí castachta ach is annamh a ghníomhaítear orthu, agus ní dhéantar idirdhealú idir castacht riachtanach agus theagmhasach.
- **Leibhéal 3, Caighdeánú:** Calabraítear tairseacha do dháileadh an bhoinn chóid féin, agus tiomáineann méadrachtaí castachta triáis athbhreithnithe agus athchóirithe go comhsheasmhach ar fud na heagraíochta.
- **Leibhéal 4, Bainistiú:** Déantar monatóireacht ghníomhach ar threocht agus asluiteoirí castachta agus comhcheanglaítear iad le sonraí corraíola (ábhar 4.3) chun tosaíocht a thabhairt d'infheistíocht athchóirithe; bítear ar airdeall go gníomhach faoi chluicheáil trí dhí-chumadh.
- **Leibhéal 5, Comheagrú:** Is féidir leis an eagraíocht feabhsuithe sonracha, intomhaiste sa ráta lochtanna a rianaíodh go díreach chuig infheistíocht athchóirithe bunaithe ar chastacht a léiriú, agus is gnáthionchur iontaofa iad sonraí castachta i gcinntí infheistíochta innealtóireachta.

## Smaointe le plé

1. Cad í ár bhfeidhm nó ár gcomhad is casta, agus an bhfuil a castacht riachtanach nó teagmhasach?
2. Ar chluicheálamar scór castachta riamh trí dhí-chumadh gan fíorshimpliú?
3. An bhfuil ár dtairseacha calabraithe dár mbonn cóid féin, nó an bhfuarthas iad gan cheistiú?
4. Cá háit a bhforluíonn castacht ard le corraíl ard inár mbonn cóid faoi láthair?
5. Ar chuir sonraí castachta cinneadh infheistíochta athchóirithe ar an eolas riamh, nó an luíonn siad gan úsáid?

## Príomhphointí

- Tuarann méadrachtaí castachta amhail **castacht chioglamatach** deacracht tástála agus lochtanna; ní thomhaiseann siad cáilíocht iomlán an chóid go díreach.
- Déan idirdhealú idir **castacht riachtanach** (ó fhadhb fíor-chrua) agus **castacht theagmhasach** (inseachanta trí dhearadh níos fearr) sula bhfreagraíonn tú do scór ard.
- Bí ar airdeall faoi **chluicheáil trí dhí-chumadh**: cód a roinnt chun scór a ísliú gan aon rud a shimpliú go fírinneach.
- Úsáid méadrachtaí castachta le haghaidh **triáise**, ag díriú athbhreithniú daonna agus iarracht athchóirithe, ní mar chárta scór aonair ná mar gheata docht uathoibrithe.
- Calabraigh tairseacha do **dháileadh do bhoinn chóid féin**, agus rianaigh **treocht agus asluiteoirí**, ní meán cothrom amháin.

## Tagairtí agus tuilleadh léitheoireachta

- McCabe, Thomas J., "A Complexity Measure," *IEEE Transactions on Software Engineering* (1976): an páipéar bunaidh ar chastacht chioglamatach.
- *Code Complete*, le Steve McConnell (treoir phraiticiúil ar chastacht a bhainistiú i dtógáil bogearraí).
- *Working Effectively with Legacy Code*, le Michael Feathers (teicnící chun castacht a laghdú go sábháilte i gcód atá ann cheana agus deacair a athrú).
- Campbell, G. Ann, "Cognitive Complexity: A New Way of Measuring Understandability" (SonarSource, 2018): an mhéadrach chastachta cognaíche agus a idirdhealú ón gcastacht chioglamatach.
