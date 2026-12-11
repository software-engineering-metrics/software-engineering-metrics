# 2.2 Míreanna sreafa: gnéithe, lochtanna, rioscaí, agus fiachas

## Forbhreathnú agus spreagadh

Is é **mír sreafa** aonad oibre an Flow Framework, agus baineann gach mír sreafa le ceann amháin go díreach de cheithre chineál: **gnéithe**, luach nó cumas nua gnó a sheachadtar do chustaiméir; **lochtanna**, ceartúcháin cáilíochta ar fhabhtanna a fuair úsáideoirí nó tástáil; **rioscaí**, obair shlándála, chomhlíontachta, phríobháideachais, agus rialachais a chosnaíonn an gnó; agus **fiachas**, [fiachas teicniúil](https://en.wikipedia.org/wiki/Technical_debt), feabhsú ailtireachta, agus obair bhonneagair a chumasaíonn luas amach anseo. Chuir ábhar 2.1 an creat lena mbaineann na ceithre chatagóir seo i láthair; téann an t-ábhar seo go domhain sa tacsanomaíocht féin, mar ní sheachadann na catagóirí luach ach amháin má rangaíonn foireann a cuid oibre iontu go macánta agus go comhsheasmhach.

Is é an tréith shainiúil de mhíreanna sreafa gur **cluiche suime nialas** é an leithdháileadh ar fud na gceithre chineál: tá méid seasta acmhainne innealtóireachta ann in aon tréimhse ar leith, agus is uair í gach uair a chaitear ar ghné nach gcaitear ar obair fhiachais, riosca, ná lochta. Ní fíric nua í seo faoi sheachadadh bogearraí, tá a fhios ag gach ceannaire innealtóireachta cheana go bhfuil an acmhainn teoranta, ach níl aon bhealach comhsheasmhach, macánta ag formhór na n-eagraíochtaí chun an roinnt iarbhír a fheiceáil. Comhaireann treoluas sprinte pointí scéil beag beann ar chineál; tá cuma chomhionann ar riaráiste dóite síos cibé an sreabhadh seiceála nua nó trí mhí de fheabhsú slándála neamhghalánta a bhí taobh thiar de. Tá míreanna sreafa ann go sonrach chun an roinnt dhofheicthe sin a dhéanamh infheicthe.

D'fhoirne móra, athraíonn an infheictheacht seo nádúr comhrá acmhainní. In ionad ceannaire innealtóireachta a bheith ag argóint gan chainníocht go "dteastaíonn níos mó ama uainn d'fhiachas teicniúil", táirgeann rangú míreanna sreafa fíoruimhir, d'ídigh fiachas 30% d'acmhainn na ráithe seo caite, ar féidir í a phlé, a chosaint, agus a choigeartú d'aon ghnó le páirtithe leasmhara gnó. Braitheann eagraíochtaí fiontair a reáchtálann go leor línte táirge comhuaineacha agus gníomhaireachtaí rialtais a chothromaíonn feidhmiúlacht nua os comhair an tsaoránaigh le riosca córais oidhreachta ar an gcineál seo comhbhabhtála inchosanta, cainníochtaithe i bhfad níos mó ná ar thuiscint phríobháideach, neamhfhoirmiúil go "bhfuilimid ag caitheamh an iomarca ama ar chothabháil".

## Príomhphrionsabail

- **Baineann gach mír sreafa le cineál amháin go díreach.** Is é rangú aonair a chur i bhfeidhm, seachas ceann measctha nó débhríoch a cheadú, a fhágann gur féidir an tacsanomaíocht a úsáid le haghaidh tuairisciú comhiomlán.
- **Is suim nialas an leithdháileadh, ní suimitheach.** Níos mó acmhainne do ghnéithe is gá gur lú acmhainn do lochtanna, riosca, agus fiachas sa tréimhse chéanna é.
- **Níl aon dáileadh sláintiúil uilíoch ann.** Ba cheart do tháirge óg i gcéim fáis claonadh go dlisteanach i dtreo gnéithe; ba cheart do chóras aibí a iompraíonn fíorriosca teicniúil claonadh go dlisteanach i dtreo obair fhiachais agus riosca.
- **Tuairiscítear obair fhiachais agus riosca faoina bun go ainsealach gan an disciplín seo.** Is gnách go dtarlaíonn sí go ciúin, súite isteach i "dtascanna innealtóireachta" ginearálta, go dtí go gcuireann rangú míreanna sreafa os comhair na súl í.
- **Cinneann cáilíocht an rangaithe luach iomlán na tacsanomaíochta.** Tacsanomaíocht a chuirtear i bhfeidhm go neamhchomhsheasmhach nó a chluicheáiltear tar éis na fírinne, táirgeann sí uimhreacha a mhíthreoraíonn go gníomhach seachas a chuireann ar an eolas.

## Moltaí

### Rangaigh gach mír ag an iontógáil, ag úsáid sainmhíniú scríofa do gach cineál

Aontaígí ar shainmhíniú gonta, scríofa ar cad a chomhaireann mar ghné, locht, riosca, agus fiachas i do chomhthéacs sonrach, agus éiligh go rangófaí gach píosa nua oibre in aghaidh an tsainmhínithe sin an nóiméad a théann sé isteach sa sruth luacha, ní tar éis é a chríochnú. Cuireann sainmhíniú a aontaítear roimh ré i gcoinne an chathaithe rangú go cúlghabhálach bunaithe ar an gcuma a tháinig ar phíosa oibre sa deireadh, agus is é sin go díreach an riosca cluicheála a ainmníonn an t-ábhar seo go díreach thíos.

### Tuairiscigh an dáileadh sreafa mar threocht, ní mar léargas aonair

Insíonn dáileadh tréimhse amháin níos lú duit ná an treocht thar roinnt tréimhsí. Is comhartha i bhfad níos láidre é sleamhnú seasta i dtreo chineál míre amháin, gnéithe ag dreapadh fad a chrapann fiachas go ciúin ráithe i ndiaidh ráithe, ná uimhir aon tréimhse aonair, agus is gnách gurb é an patrún is fiú a ardú le páirtithe leasmhara sula n-éiríonn sé ina ghéarchéim seachas ina diaidh.

### Socraigh dáileadh sprice d'aon ghnó le páirtithe leasmhara gnó, ní leis an innealtóireacht amháin

Cinnigí, in éineacht le ceannaireacht táirge agus gnó, cad é cuma dáilte shláintiúil do chéim reatha bhur sruth luacha sonrach, agus athchuairtigh an sprioc sin go tréimhsiúil seachas ligean di sleamhnú de réir réamhshocraithe. Tá spriocanna sláintiúla dlisteanacha difriúla ag táirge óg i gcéim fáis agus ag córas aibí i gcéim chobhsaíochta, agus ba cheart don sprioc féin a bheith ina cinneadh gnó idirbheartaithe, ní rud a chinneann an innealtóireacht go ciúin ina haonar.

### Cros-seiceáil rangú míreanna sreafa le fianaise neamhspleách

Cuir do dháileadh sreafa i gcomparáid go tréimhsiúil le méadrachtaí nach mbraitheann ar fhéinrangú: ráta lochtanna éalaithe (ábhar 5.1), tomhas fiachais theicniúil (ábhar 4.5), agus méadrachtaí bainistíochta leochaileachtaí (ábhar 6.4). Má tá lochtanna nó leochaileachtaí ag ardú fad a fhanann sciartha na míreanna sreafa "lochtanna" agus "riosca" cothrom nó ag crapadh, is é an neamhréir sin an comhartha is soiléire atá ar fáil go bhfuil an rangú tar éis sleamhnú ón réaltacht.

### Bí ar airdeall go sonrach faoi phatrún na monarchan gnéithe

Nuair a thaispeánann an dáileadh sreafa gnéithe ag sú beagnach na hacmhainne go léir go comhsheasmhach, ráithe i ndiaidh ráithe, gan obair fhiachais agus riosca ag ardú os cionn sciar siombalach riamh, is gnách go gciallaíonn an patrún sin (ar a dtugtar "monarcha gnéithe" uaireanta) go bhfuil fiachas agus riosca á gcur chun ocrais, ní go fírinneach nach dteastaíonn aon chothabháil ón gcóras. Tá an patrún seo compordach sa ghearrthéarma agus costasach níos déanaí, ag nochtadh sa deireadh mar ghéarchéim cháilíochta nó slándála a thagann gan rabhadh sa chairt dáilte sreafa, mar nach raibh an carnadh bunúsach infheicthe riamh.

## Comhbhabhtáil: buntáistí agus míbhuntáistí

| Cur chuige | Buntáistí | Míbhuntáistí |
| --- | --- | --- |
| Gan rangú foirmiúil (riaráiste ginearálta) | Gan forchostas próisis | Fanann obair fhiachais, riosca, agus lochta dofheicthe; deacair cinntí acmhainní a chosaint |
| Rangú míreanna sreafa i gceithre chineál | Déanann an leithdháileadh acmhainne infheicthe agus inphléite le páirtithe leasmhara | Teastaíonn disciplín ag am na hiontógála agus sainmhíniú scríofa, aontaithe in aghaidh an chineáil |
| Rangú níos mínghrámaí (go leor fochineálacha) | Níos mó sonraí diagnóiseacha | Níos mó iarrachta rangaithe; níos mó uimhreacha le míniú do pháirtithe leasmhara |
| Rangú cúlghabhálach | Is fusa a chur i bhfeidhm, gan athrú próisis roimh ré | An-nochta don chluicheáil; sleamhnaíonn an rangú i dtreo cibé rud is fearr cuma |

Is í an phríomhtheannas **disciplín rangaithe in aghaidh forchostas próisis**. Is tacsanomaíocht gharbh d'aon ghnó í na ceithre chineál, garbh go leor go dtógann rangú míre soicindí, ní díospóireacht, ach ní sheasann an gharbhacht sin ach má choinnítear suas i ndáiríre an disciplín rangaithe ag an iontógáil, in aghaidh sainmhíniú scríofa. Réitigh an teannas tríd an tacsanomaíocht a choinneáil díreach chomh simplí seo, ceithre chineál, gan níos mó, agus aon déine bhreise a infheistiú sa chéim iniúchta (cros-seiceáil le fianaise neamhspleách) seachas i scéim rangaithe níos casta a chreimeann faoi fhíorualach oibre.

## Ceisteanna le plé le d'fhoireann

1. **Dá rangóimis gach rud a sheol ár bhfoireann an ráithe seo caite, cad é cuma na roinnte iarbhír ar fud gnéithe, lochtanna, riosca, agus fiachais, agus an gcuirfeadh sé sin iontas ar ár bpáirtithe leasmhara?** Ní dhearna formhór na bhfoirne an cleachtadh seo go macánta riamh. Déan iarracht air le fíorshonraí sula nglacann tú leis go bhfuil an freagra ar eolas agat cheana.

2. **An bhfuil sainmhíniú scríofa, aontaithe againn ar cad a chomhaireann mar ghné in aghaidh fiachais in aghaidh riosca inár gcomhthéacs sonrach, nó an mbraitheann an rangú ar cibé duine atá ag cur lipéid ar an ticéad?** Táirgeann sainmhíniú neamhfhoirmiúil, neamhchomhsheasmhach uimhreacha a bhfuil cuma bheacht orthu ach nach bhfuil inchomparáide i ndáiríre ó thréimhse go tréimhse.

3. **Ar shleamhnaigh ár ndáileadh sreafa go seasta riamh i dtreo chineál míre amháin gan aon duine á chinneadh sin d'aon ghnó?** Is furasta sleamhnú mall a chailleadh tréimhse ar thréimhse ach tá sé soiléir a luaithe a bhreactar mar threocht é. Tarraing sonraí roinnt tréimhsí, má tá siad agat, agus lorg an patrún seo go macánta.

4. **Cad é cuma dáilte shláintiúil sreafa do chéim reatha ár dtáirge, agus an bhfuil aontú déanta againn i ndáiríre ar an sprioc sin le páirtithe leasmhara gnó?** Ní dhearna formhór na n-eagraíochtaí an sprioc seo sainráite riamh, rud a chiallaíonn nach bhfuil aon bhonn comhroinnte ann chun a thabhairt faoi deara nuair a shleamhnaíonn an dáileadh iarbhír uaithi.

5. **An dtagann ár ndáileadh sreafa le fianaise neamhspleách, amhail ráta lochtanna éalaithe nó comhairimh leochaileachtaí oscailte, nó an bhfuil neamhréir ann is fiú a fhiosrú?** Is neamhréir anseo an comhartha is soiléire atá ar fáil go bhfuil an rangú tar éis sleamhnú ón méid atá san obair i ndáiríre.

6. **An bhféadfadh duine ar ár bhfoireann mír fhiachais nó riosca a athlipéadú go ciúin mar ghné faoi bhrú seachadta, agus an dtabharfaimis faoi deara faoi láthair dá ndéanfadh?** Is é seo riosca cluicheála lárnach an ábhair ráite go díreach. Pléigí an ngabhfadh bhur bpróiseas reatha é seo i ndáiríre, ní amháin an ndéanfadh aon duine d'aon ghnó é.

## Lionsa na hearnála

**Gnólacht nuathionscanta.** Is minic a mhothaítear rangú foirmiúil mar fhorchostas nuair a bhíonn a fhios ag an bhfoireann ar fad cheana cad air a bhfuil gach duine ag obair. Is é an t-íosmhéid úsáideach ag an scála seo na ceithre chatagóir a ainmniú os ard le linn pleanála, ionas nach ndéantar obair fhiachais agus riosca a ísliú ó thosaíocht go ciúin gach uair a chruthaíonn spriocdháta gné brú, patrún a charnann go dona a luaithe a fhásann an bunachar cóid agus an fhoireann.

**Gnó beag.** Is leor réimse saincheaptha amháin nó lipéad i d'uirlis rianaithe reatha chun cineál na míre sreafa a ghabháil gan aon infheistíocht tiomnaithe uirlisithe. Is mó i bhfad an tábhacht atá le disciplín rangaithe go comhsheasmhach ag an iontógáil ná le haon sofaisticiúlacht uirlisithe.

**Fiontar.** Is anseo ag scála a thuilleann rangú míreanna sreafa a luach, mar níl aon bhealach iontaofa, comhiomlán eile ag eagraíocht mhór a reáchtálann go leor sruth luacha comhuaineach chun a fheiceáil conas a roinntear an acmhainn i ndáiríre ar fud gnéithe, lochtanna, riosca, agus fiachais. Infheistígí i rangú comhtháite le huirlisí agus i gcros-seiceálacha tréimhsiúla le fianaise neamhspleách; ní mhaireann rangú láimhe, ad hoc fíorscála eagraíochtúil.

**Rialtas.** Tugann dáileadh sreafa freagra inchosanta, cainníochtaithe do cheannaire teicneolaíochta san earnáil phoiblí nuair a fhiafraítear cén fáth nach bhfuil níos mó gnéithe nua os comhair an tsaoránaigh á seoladh, nuair is é an freagra macánta go bhfuil ualach riosca agus fiachais córais oidhreachta ag ídiú sciar fíor, inchosanta den acmhainn. Má dhéantar an chomhbhabhtáil sin sainráite agus idirbheartaithe, seachas súite go ciúin, is gnách go dtógann sé níos mó muiníne le comhlachtaí maoirseachta ná achomharc gan chainníocht chuig "riachtanas teicniúil".

## Samplaí

**Fiontar.** Chreid foireann ardáin ríomhthráchtála cuideachta mór mhiondíola, bunaithe ar threoluas sprinte, go raibh sí ag seachadadh aschur seasta gnéithe. Fuair an chéad chleachtadh macánta rangaithe míreanna sreafa amach nach raibh i "ngnéithe" ach 40% den obair chríochnaithe i ndáiríre, agus fiachas, cuid mhór de ceangailte le córas seiceála atá ag dul in aois, ag ídiú beagnach trian den acmhainn gan é a ainmniú mar sin in aon tuarascáil roimhe riamh. Le cur i láthair na roinnte seo do cheannaireacht an táirge, in éineacht le ráta ardaithe lochtanna éalaithe a dheimhnigh an t-ualach fiachais, fuarthas buiséad tiomnaithe nuachóirithe a d'iarr an fhoireann gan rath ar feadh dhá bhliain gan ach argóintí cáilíochtúla.

**Rialtas.** Rangaigh foireann cheadúnaithe dhigitigh gníomhaireachta stáit mótarfheithiclí a riaráiste den chéad uair tar éis do bhriseadh seirbhíse poiblí grinndearcadh a tharraingt ar chobhsaíocht an chórais bhunúsaigh. Nocht an cleachtadh gur chrap obair "riosca", paisteáil slándála go príomha a ísliodh ó thosaíocht arís agus arís eile ar son gnéithe infheicthe os comhair an tsaoránaigh, go faoi bhun 5% den acmhainn sa bhliain roimhe, patrún nach raibh infheicthe riamh i ngnáth-thuairisciú na foirne. D'úsáid ceannaireacht na gníomhaireachta an toradh chun leithdháileadh íosta oibre riosca a shainordú as sin amach, tacaithe ag sonraí an dáilte sreafa seachas ag ráiteas ginearálta beartais amháin.

## Cás gnó: spreagadh, ROI, agus TCO

Is é an toradh ar rangú míreanna sreafa bunús inchosanta, cainníochtaithe do chinntí acmhainní a ndearnadh argóint cháilíochtúil fúthu roimhe agus a cailleadh go minic ar son cibé obair ba mhó a bhí le feiceáil ag páirtithe leasmhara. Is é an patrún a tháirgeann an disciplín seo go hiontaofa ná an sampla miondíola thuas, buiséad nuachóirithe a fháil le fíorshonraí acmhainne seachas achomharc ginearálta: is deacra i bhfad uimhir shonrach a dhíbhe ná tuiscint ghinearálta go "dteastaíonn níos mó ama uainn don chothabháil".

Is íseal an costas iomlán úinéireachta a luaithe a aontaítear ar an tacsanomaíocht agus a sainmhínithe: cuireann rangú soicindí leis an iontógáil, ní ualach próisis bríoch, agus is gnách gur réimse saincheaptha nó lipéad amháin é an comhtháthú uirlisithe a theastaíonn chun é a rianú. Is é an fíorchostas leanúnach an disciplín chun rangú macánta a chothú faoi bhrú seachadta, agus sin an fáth a bhfuil an chros-seiceáil thréimhsiúil le fianaise neamhspleách chomh tábhachtach leis an nglacadh tosaigh.

## Frithphatrúin agus gaistí

- **Obair a rangú go cúlghabhálach, tar éis an toradh a bheith ar eolas:** an veicteoir cluicheála i gcroílár an ábhair seo. Faoi bhrú seachadta, is féidir le foireann lipéad gné a chur go ciúin ar obair fhiachais nó riosca tar éis na fírinne, nó mír dhébhríoch a shlánú i dtreo cibé cineál is fearr cuma ar an gcairt dáilte, gan cuma mhímhacánta ar aon chinneadh aonair leis féin. Is é an ráille cosanta rangú ag an iontógáil in aghaidh sainmhíniú scríofa, in éineacht le hiniúchtaí tréimhsiúla a chuireann an dáileadh sreafa i gcomparáid le fianaise neamhspleách amhail ráta lochtanna éalaithe (ábhar 5.1) agus méadrachtaí leochaileachtaí (ábhar 6.4), an disciplín céanna iniúchta-in-aghaidh-fianaise-neamhspleáiche a iarrann ábhar 1.2 le gach méadrach sa leabhar seo.
- **Ligean do ghnéithe beagnach an acmhainn go léir a shú go comhsheasmhach (patrún na monarchan gnéithe):** cuireann sé obair fhiachais agus riosca chun ocrais go ciúin go dtí go nochtann sí mar ghéarchéim.
- **Caitheamh le dáileadh tréimhse amháin mar an pictiúr iomlán:** cailltear an sleamhnú mall, carnach a nochtann radharc treochta go soiléir.
- **Dáileadh sprice a shocrú gan páirtithe leasmhara gnó:** cailltear príomhluach an chreata, tuiscint chomhroinnte, idirbheartaithe ar an gcomhbhabhtáil.
- **Sainmhíniú neamhchomhsheasmhach nó gan doiciméadú a úsáid in aghaidh an chineáil:** táirgeann sé uimhreacha a bhfuil cuma bheacht orthu ach nach bhfuil inchomparáide i ndáiríre thar am.
- **An tacsanomaíocht a ró-innealtóireacht le go leor fochineálacha:** cuireann sé forchostas rangaithe leis a chreimeann an disciplín gan léargas comhréireach a chur leis.

## Samhail aibíochta

- **Leibhéal 1, Tosú:** Rianaítear obair go ginearálta, gan rangú míreanna sreafa; tá obair fhiachais agus riosca dofheicthe sa tuairisciú.
- **Leibhéal 2, Forbairt:** Rangaíonn roinnt foirne míreanna sreafa go neamhfhoirmiúil, ach tá sainmhínithe neamhchomhsheasmhach agus is minic a tharlaíonn rangú go cúlghabhálach.
- **Leibhéal 3, Caighdeánú:** Rangaíonn gach foireann ag an iontógáil in aghaidh sainmhíniú comhroinnte scríofa, agus rianaítear an dáileadh sreafa mar threocht.
- **Leibhéal 4, Bainistiú:** Cros-seiceáiltear an dáileadh sreafa go tréimhsiúil le fianaise neamhspleách, agus socraítear dáiltí sprice d'aon ghnó le páirtithe leasmhara gnó.
- **Leibhéal 5, Comheagrú:** Cuireann sonraí míreanna sreafa cinntí acmhainní agus infheistíochta ar an eolas go díreach ar fud na heagraíochta, agus is féidir leis an gceannaireacht cinntí sonracha a léiriú a rinneadh toisc go ndearna an rangú comhbhabhtáil dhofheicthe sainráite.

## Smaointe le plé

1. Cad a thaispeánfadh roinnt mhacánta míreanna sreafa ar obair na ráithe seo caite, agus an gcuirfeadh sí iontas ar aon duine?
2. An bhfuil sainmhíniú scríofa againn do gach ceann de na ceithre chineál míre sreafa, nó an mbraitheann an rangú ar cé atá ag cur lipéid ar an obair?
3. Ar shleamhnaigh ár ndáileadh sreafa riamh i dtreo chineál míre amháin gan cinneadh d'aon ghnó taobh thiar de?
4. Cén fhianaise neamhspleách a d'fhéadfaimis ár ndáileadh sreafa a chros-seiceáil ina haghaidh inniu?

## Príomhphointí

- Baineann **mír sreafa** le ceann amháin go díreach de cheithre chineál, gnéithe, lochtanna, rioscaí, nó fiachas, agus is **suim nialas** an leithdháileadh acmhainne eatarthu.
- Níl **aon dáileadh sláintiúil uilíoch** ann; braitheann an meascán ceart ar chéim táirge agus ba cheart dó a bheith ina sprioc d'aon ghnó, idirbheartaithe le páirtithe leasmhara gnó.
- Is é veicteoir cluicheála lárnach an ábhair ná **rangú cúlghabhálach**, lipéad gné a chur go ciúin ar obair fhiachais nó riosca tar éis na fírinne; is é an ráille cosanta rangú ag an iontógáil móide iniúchtaí tréimhsiúla in aghaidh fianaise neamhspleách.
- Bí ar airdeall go sonrach faoi **phatrún na monarchan gnéithe**, gnéithe ag sú beagnach na hacmhainne go léir go comhsheasmhach, a chuireann obair fhiachais agus riosca chun ocrais go dtí go nochtann sí mar ghéarchéim.
- Is mar **threocht** is luachmhaire an dáileadh sreafa, agus tagann a thoradh is mó óna roinnt go díreach le páirtithe leasmhara gnó.

## Tagairtí agus tuilleadh léitheoireachta

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Kim, Gene, Kevin Behr, agus George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow: Second Generation Lean Product Development*. Celeritas Publishing, 2009.
