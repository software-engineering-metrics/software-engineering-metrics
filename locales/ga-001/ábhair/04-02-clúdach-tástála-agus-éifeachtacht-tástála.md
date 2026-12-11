# 4.2 Clúdach tástála agus éifeachtacht tástála

## Forbhreathnú agus spreagadh

Tomhaiseann **[clúdach tástála](https://en.wikipedia.org/wiki/Code_coverage)** céatadán an chóid a ritheann sraith tástálacha: clúdach línte, clúdach brainsí, nó an clúdach cosán níos déine. Tá sé ar cheann de na méadrachtaí is forleithne a rianaítear sa leabhar seo ar fad, saor a ríomh, éasca a léirshamhlú mar chéatadán aonair, agus mar thoradh air sin ar cheann de na cinn is minice a chluicheáiltear, díreach ar an mbealach a thuarann ábhar 1.2 d'aon mhéadrach a dhéantar ina sprioc. Is féidir le sraith tástálacha clúdach ard a bhaint amach fad nach bhfíoraíonn sí beagnach aon rud bríoch, mar go dtomhaiseann clúdach cé acu a rith cód le linn rite tástála, ní cé acu ar sheiceáil an tástáil i ndáiríre gur iompair an cód i gceart.

Ní fonóta beag í an bhearna seo idir clúdach agus fíoréifeachtacht tástála; is í imní lárnach an ábhair seo í. Méadaíonn tástáil a ghlaonn feidhm agus nach ndearbhaíonn aon rud faoina toradh an clúdach go díreach mar a dhéanann tástáil a fhíoraíonn iompar na feidhme go críochnúil thar chásanna imeallacha. Is é an deisiú a mholann an t-ábhar seo, **tástáil mhutation**, a thugann lochtanna beaga saorga isteach sa chód d'aon ghnó agus a sheiceálann an ngabhann an tsraith tástálacha iad i ndáiríre, an freagra díreach ar an mbearna seo, agus caitheann an t-ábhar seo léi mar chomhlánú riachtanach an chlúdaigh, ní mar bhreis roghnach.

D'fhoirne móra, is minic a ghlactar le spriocanna clúdaigh ar fud na heagraíochta mar gheata cáilíochta, an cineál méadraí dreasaithe, ard-infheictheachta sin go díreach a dtugann ábhar 1.2 rabhadh gurb í is mó atá oscailte don chluicheáil. Eagraíochtaí fiontair agus rialtais a shocraíonn riachtanas céatadáin clúdaigh cuimsitheach gan seiceáil éifeachtachta péireáilte, tá siad, i ndáiríre, ag dreasú an phatrúin chluicheála tairsí go díreach a ndéanann an leabhar seo cur síos air: tástálacha suaracha a scríobhtar go hiomlán chun uimhir a bhaint amach, gan aon fheabhsú comhfhreagrach i gcosc iarbhír lochtanna.

## Príomhphrionsabail

- **Tomhaiseann clúdach cur i gcrích, ní fíorú.** Ní insíonn líne a bheith á rith ag tástáil aon rud faoi cé acu ar sheiceáil an tástáil aon rud bríoch fúithi.
- **Is socrú téacsleabhair de dhlí Goodhart é sprioc clúdaigh gan seiceáil éifeachtachta** (ábhar 1.2): feabhsaíonn an uimhir fad nach bhfeabhsaíonn an fhíorcháilíocht.
- **Is í tástáil mhutation comhlánú riachtanach an chlúdaigh,** ní ionadaí air; úsáid an dá cheann le chéile.
- **Is úsáidí clúdach mar urlár ná mar sprioc le huasmhéadú.** Nochtann uimhir íseal cód atá gan tástáil go fírinneach; is minic a tháirgeann an tóir ar 100% torthaí atá ag laghdú nó diúltacha.
- **Is mó an tábhacht atá le clúdach na gcosán criticiúil ná le clúdach aonfhoirmeach, cuimsitheach.** Ní hionann an riosca a iompraíonn gach cód má theipeann air.

## Moltaí

### Úsáid clúdach chun cód gan tástáil a aimsiú, ní mar sprioc le huasmhéadú

Caith le tuarascáil chlúdaigh go príomha mar léarscáil ar a bhfuil gan tástáil ar bith, eolas atá fíor-úsáideach, seachas mar scór le brú i dtreo 100%. Is fíorbhearna is fiú a dhúnadh é cód gan aon chlúdach; is gnách gur i bhfad níos ísle an luach imeallach ar chlúdach a bhrú ó 85% go 95% agus is minic nach fiú an iarracht a theastaíonn, go háirithe má tháirgeann an iarracht sin tástálacha ísealluacha díreach chun an uimhir níos airde a bhaint amach.

### Péireáil gach sprioc clúdaigh le tástáil mhutation

Tugann uirlisí **tástála mutation** lochtanna beaga isteach i do chód go huathoibríoch, oibreoir comparáide a iompú, coinníoll teorann a athrú, agus ansin ritheann siad do shraith tástálacha in aghaidh gach leagain mhutated. Tá sraith tástálacha a "mharaíonn" (a theipeann in aghaidh) formhór na mutants ag fíorú iompair go fírinneach; tá sraith tástálacha le clúdach ard línte ach ráta íseal marfa mutation ag rith cóid gan é a sheiceáil go bríoch. Is é an péireáil seo an ráille cosanta aonair is éifeachtaí in aghaidh cluicheáil spriocanna clúdaigh, agus molann an leabhar seo é mar ghnáthchleachtas, ní mar theicníc ardleibhéil nó roghnach.

### Tabhair tosaíocht do chlúdach agus tástáil mhutation ar chosáin chriticiúla ar dtús

Ní hionann an riosca a iompraíonn gach cód. Tá tástáil i bhfad níos déine tuillte ag conair próiseála íocaíochtaí, seiceáil fíordheimhnithe, nó script aistrithe sonraí ná ag tuarascáil riaracháin nach n-úsáidtear ach go hannamh. Seachas clúdach aonfhoirmeach a shaothrú ar fud bonn cóid ar fad, aithin do chonairí cóid is airde riosca agus is troime iarmhairtí agus dírigh iarracht clúdaigh agus tástála mutation orthu sin ar dtús, ag glacadh le clúdach níos ísle ar chód atá ísealriosca go fírinneach mar chomhbhabhtáil d'aon ghnó, eolasach seachas mar dhearmad.

### Bí ar airdeall faoi na patrúin shonracha chluicheála clúdaigh

Áirítear ar na bealaí is coitianta a gcluicheáiltear clúdach, a luaithe a dhéantar sprioc de: tástálacha a ghlaonn feidhm ach nach ndearbhaíonn aon rud bríoch faoin toradh (cluicheáil tairsí ábhar 1.2 curtha i bhfeidhm ar an méadrach seo), tástálacha a theipeann a dhíchumasú nó a scriosadh seachas an fhadhb bhunúsach a dheisiú, agus cód atá deacair a thástáil a eisiamh ón ríomh clúdaigh go hiomlán seachas aghaidh a thabhairt ar an gcúis go bhfuil sé deacair a thástáil. Déan iniúchadh tréimhsiúil díreach ar shampla tástálacha, ag léamh a ndearbhuithe iarbhír, seachas brath ar an gcéatadán clúdaigh amháin.

### Socraigh urlár clúdaigh, ní síleáil chlúdaigh, i do phíblíne CI

Cumraigh do phíblíne tógála le teip má thiteann an clúdach faoi bhun urláir comhaontaithe do chód nua, ag cosc aischéimnithe, seachas a éileamh ar gach athrú an uimhir iomlán a bhrú níos airde. Tá tábhacht leis an idirdhealú seo: cosnaíonn urlár in aghaidh sleamhnú siar gan an brú gan stad céanna suas a chruthú a tháirgeann tástálacha ísealluacha a scríobhtar go hiomlán chun an uimhir a ardú orlach ar orlach.

## Comhbhabhtáil: buntáistí agus míbhuntáistí

| Cur chuige | Buntáistí | Míbhuntáistí |
| --- | --- | --- |
| Céatadán clúdaigh amháin | Saor, simplí, tacaíocht fhorleathan ó uirlisiú | Éasca a chluicheáil; tomhaiseann cur i gcrích, ní fíorú |
| Clúdach móide tástáil mhutation | Fíoraíonn go seiceálann tástálacha iompar i ndáiríre, cuireann i gcoinne cluicheála | Níos costasaí ó thaobh ríomhaireachta; teastaíonn infheistíocht uirlisithe |
| Sprioc aonfhoirmeach clúdaigh ar fud an bhoinn chóid | Simplí a lua agus a chur i bhfeidhm | Cuireann iarracht amú ar chód ísealriosca; tearc-infheistíocht i gcomparáid le riosca in áiteanna eile |
| Clúdach bunaithe ar riosca, cosáin chriticiúla ar dtús | Díríonn iarracht san áit is mó a bhfuil tábhacht léi | Teastaíonn breithiúnas chun conairí atá criticiúil go fírinneach a aithint i gceart |

Is í an phríomhtheannas **simplíocht in aghaidh macántachta**. Is éasca céatadán aonair clúdaigh a thuairisciú agus éasca a shocrú mar sprioc, ach is í an tsimplíocht sin go díreach a fhágann gur éasca é a chluicheáil a luaithe a dhéantar uimhir dhreasaithe de. Réitigh an teannas trí ghlacadh le castacht bhreise na tástála mutation agus na tosaíochta bunaithe ar riosca mar chostas comhartha mhacánta, agus trína mhíniú go sainráite do d'fhoireann cén fáth gur luachmhaire uimhir chlúdaigh iomláin níos ísle, dírithe i gceart ar chosáin chriticiúla agus le ráta láidir marfa mutation taobh thiar di, ná uimhir níos airde, scaipthe níos aonfhoirmí ach fíoraithe níos lú éifeacht.

## Ceisteanna le plé le d'fhoireann

1. **Cad é ár ráta marfa mutation ar ár gconairí cóid is airde riosca, agus conas a chuirtear i gcomparáid é lenár gcéatadán clúdaigh ar an gcód céanna?** Is í bearna mhór idir uimhir ard chlúdaigh agus ráta íseal marfa mutation an comhartha is soiléire is féidir nach bhfuil an clúdach leis féin ag insint duit cad a cheapann tú atá sé ag insint duit.

2. **Ar scríobhamar tástáil riamh go príomha chun uimhir chlúdaigh a mhéadú, gan mórán fíormhachnaimh faoin méid ba cheart di a fhíorú?** Bígí macánta anseo; tarlaíonn sé seo níos minice ná mar is maith le foirne a admháil, go háirithe faoi bhrú spriocama nuair atá geata clúdaigh ag bac cumaisc.

3. **An bhfuil ár n-iarracht clúdaigh dírithe ar ár gconairí cóid is airde riosca, nó scaipthe go haonfhoirmeach beag beann ar an iarmhairt má theipeann an cód sin?** Mapálaigí bhur ndáileadh reatha clúdaigh in aghaidh measúnaithe riosca mhacánta ar bhur mbonn cóid agus lorgaígí an neamhréir.

4. **Ar dhíchumasaíomar nó ar scriosamar tástáil a bhí ag teip riamh seachas an fhadhb bhunúsach a nocht sí a dheisiú?** Is é seo ceann de na cineálacha cluicheála clúdaigh is dochraí, mar go mbaineann sé fíorchosaint go gníomhach fad is a d'fhéadfadh nach mbogfadh an uimhir chlúdaigh thuairiscithe ach ar éigean.

5. **An gcuireann ár bpíblíne CI urlár clúdaigh i bhfeidhm do chód nua, nó an mbrúnn sí ar shíleáil atá ag síorardú beag beann ar thorthaí atá ag laghdú?** Pléigí an gcruthaíonn dearadh bhur ngeata reatha an dreasacht cheart, cosaint in aghaidh aischéimnithe, nó an ceann mícheart, brú gan stad suas a thugann luach saothair do stuáil tástálacha ísealluacha.

6. **Cén cód inár mbonn cóid atá eisiata ón ríomh clúdaigh, agus an bhfuil údar leis an eisiamh sin nó an bhfuil sé ag ceilt fíorbhearna tástála?** Déanaigí athbhreithniú ar bhur gcumraíocht iarbhír eisiaimh; is coitianta don liosta seo fás go ciúin thar am gan aon duine ag athbhreithniú an bhfuil údar fós le gach eisiamh.

## Lionsa na hearnála

**Gnólacht nuathionscanta.** Is minic nach bhfuil spriocanna foirmiúla clúdaigh riachtanach chomh luath seo; dírígí iarracht scríofa tástálacha go díreach ar bhur gconairí cóid is rioscúla, is criticiúla don ghnó (loighic íocaíochta nó príomhshreabhadh oibre de ghnáth) seachas céatadán cuimsitheach a shaothrú ar fud bonn cóid atá fós ag athrú go tapa agus a d'fhéadfadh a bheith athscríofa go mór go luath ar aon nós.

**Gnó beag.** Tuairiscíonn formhór na n-ardán CI clúdach go huathoibríoch ar chostas íosta socraithe; úsáidigí é go príomha chun cód criticiúil atá gan tástáil ar bith a aimsiú seachas céatadán sprice ar leith a shaothrú, agus ná smaoinígí ar thástáil mhutation ach nuair a bheidh an cumas innealtóireachta agaibh gníomhú ar a nochtann sí.

**Fiontar.** Is botún coitianta, iarmhartach iad spriocanna cuimsitheacha clúdaigh ar fud na heagraíochta ag an scála seo, mar go ndreasaíonn siad an chluicheáil go díreach a ndéanann an t-ábhar seo cur síos uirthi thar dhosaenacha foirne ag an am céanna. Bunaigí ionchais chlúdaigh bunaithe ar riosca a athraíonn de réir criticiúlacht na seirbhíse, agus infheistígí i mbonneagar tástála mutation do bhur gcórais is airde riosca go sonrach.

**Rialtas.** Uaireanta nochtann riachtanais chlúdaigh i gcáipéisíocht soláthair nó chomhlíontachta mar sheachfhreagróir garbh, éasca a shonrú, ar ráthaíocht cáilíochta. San áit ar féidir, péireálaigí aon chéatadán clúdaigh a éilítear de réir conartha le riachtanas éifeachtachta tástála mutation nó bunaithe ar lochtanna, ionas nach dtabharfaidh an dreasacht chonarthach, gan chuimhneamh, luach saothair don stuáil tástálacha ísealluacha go díreach a dtugann an t-ábhar seo rabhadh faoi.

## Samplaí

**Fiontar.** Bhí riachtanas clúdaigh 95% ar fud na cuideachta socraithe ag ceannaireacht ardáin ríomhthráchtála do gach cód nua, curtha i bhfeidhm mar gheata crua CI. Fuair iniúchadh dhá bhliain níos déanaí, spreagtha ag tonn lochtanna táirgthe i gcód a bhí ceaptha a bheith dea-thástáilte, ráta marfa mutation faoi bhun 40% trasna cuid mhór den bhonn cóid: bhí foirne ag scríobh tástálacha a rith conairí cóid gan a n-iompar a dhearbhú go bríoch, go hiomlán chun an geata a shásamh faoi bhrú spriocama. Chuir an chuideachta beartas sraitheach de réir riosca in ionad an riachtanais chuimsithigh clúdaigh: clúdach dian móide tástáil mhutation éigeantach os cionn tairsí 80% ráta marfa do chód íocaíochtaí agus fíordheimhnithe, agus urlár clúdaigh i bhfad níos éadroime d'uirlisiú inmheánach ísealriosca, rud a laghdaigh an iarracht tástála a bhí á cur amú agus a d'fheabhsaigh go hintomhaiste na rátaí lochtanna sna conairí a bhí criticiúil go fírinneach.

**Rialtas.** Bhí sé de riachtanas conarthach ar chóras incháilitheachta sochar gníomhaireachta sláinte poiblí 90% clúdaigh tástála a choinneáil faoina comhaontú leis an díoltóir forbartha. Fuair athbhreithniú iarthheagmhais, tar éis locht suntasach ríofa incháilitheachta a seoladh cé gur comhlíonadh an riachtanas clúdaigh, go raibh clúdach na feidhme sonraí a bhí freagrach bainte amach go hiomlán trí thástálacha a ghlaoigh an fheidhm le hionchuir bhailí ach nach ndearna tástáil riamh ar choinníollacha teorann ná ar ionchuir neamhbhailí, díreach an áit ar tharla an locht. Éilíonn conradh athbhreithnithe na gníomhaireachta leis an díoltóir anois scór tástála mutation doiciméadaithe in éineacht leis an gclúdach d'aon chód ríofa incháilitheachta, ag dúnadh na bearna sonraí a lig do thástáil a bhí comhlíontach ach neamhéifeachtach an conradh a shásamh.

## Cás gnó: spreagadh, ROI, agus TCO

Is é an toradh ar chlúdach a phéireáil le tástáil mhutation an bhearna idir cáilíocht dhealraitheach agus cáilíocht iarbhír na tástála a ghabháil sula gcosnaíonn sí locht táirgthe. Léiríonn an sampla ríomhthráchtála thuas an patrún go soiléir: bhí mothú bréagach slándála táirgthe ag riachtanas clúdaigh leis féin a nocht tonn lochtanna sa deireadh ar chostas i bhfad níos mó ná an infheistíocht i dtástáil mhutation a ghabhfadh an bhearna níos luaithe.

Áirítear sa chostas iomlán úinéireachta costas ríomhaireachtúil na tástála mutation, atá níos costasaí le rith ná ionstraimiú simplí clúdaigh agus mar sin a choinnítear de ghnáth do chód na gcosán criticiúil seachas do bhonn cóid ar fad, móide an t-am innealtóireachta chun torthaí a léirmhíniú agus gníomhú orthu. Tá údar leis an gcostas sin go sonrach don chód is airde riosca, áit arb airde costas bhearna gan bhrath i éifeachtacht na tástála.

## Frithphatrúin agus gaistí

- **Caitheamh le céatadán clúdaigh mar bhreithiúnas díreach cáilíochta:** tomhaiseann sé cur i gcrích, ní fíorú.
- **Tástálacha a scríobh go príomha chun geata clúdaigh a shásamh:** táirgeann sé an patrún cluicheála tairsí ísealluacha go díreach a dtugann ábhar 1.2 rabhadh faoi.
- **Tástálacha atá ag teip a dhíchumasú nó a scriosadh in ionad an fhadhb bhunúsach a dheisiú:** baineann sé fíorchosaint agus is ar éigean a théann sé i bhfeidhm ar an uimhir thuairiscithe.
- **Sprioc aonfhoirmeach clúdaigh a chur i bhfeidhm beag beann ar riosca an chóid:** cuireann sé iarracht amú ar chód ísealriosca agus déanann tearc-infheistíocht i gconairí atá criticiúil go fírinneach.
- **Liosta eisiaimh a fhás go ciúin thar am:** ceileann sé fíorbhearnaí tástála taobh thiar d'fhigiúr clúdaigh atá cruinn go teicniúil ach míthreorach.
- **Síleáil chlúdaigh a shaothrú in ionad urláir chlúdaigh:** cruthaíonn sé brú gan stad suas a thugann luach saothair do stuáil tástálacha thar fhíorú fíor.

## Samhail aibíochta

- **Leibhéal 1, Tosú:** Ní thomhaistear clúdach, nó tomhaistear go neamhchomhsheasmhach é gan urlár, sprioc, ná seiceáil éifeachtachta.
- **Leibhéal 2, Forbairt:** Tá sprioc clúdaigh ann agus rianaítear í, ach ní chuireann tástáil mhutation ná tosaíocht bunaithe ar riosca aon eolas ar an gcaoi a leithdháiltear iarracht.
- **Leibhéal 3, Caighdeánú:** Cuirtear urláir chlúdaigh i bhfeidhm go comhsheasmhach sa CI, le tosaíocht bunaithe ar riosca ag treorú an áit a ndírítear iarracht clúdaigh.
- **Leibhéal 4, Bainistiú:** Ritheann tástáil mhutation ar chód na gcosán criticiúil, le tairseach rianaithe ráta marfa a chaithfear a bhaint amach taobh leis an gclúdach, agus déantar iniúchadh tréimhsiúil ar liostaí eisiaimh.
- **Leibhéal 5, Comheagrú:** Is féidir leis an eagraíocht laghduithe sonracha lochtanna a rianaíodh chuig tosaíocht bunaithe ar thástáil mhutation a léiriú, agus cuireann sonraí clúdaigh agus éifeachtachta le chéile cinntí infheistíochta tástála ar an eolas go díreach.

## Smaointe le plé

1. Cad é ár ráta marfa mutation ar ár gconair chóid aonair is criticiúla, agus an bhfuil a fhios againn fiú é?
2. Ar scríobhamar tástáil ísealluacha riamh go hiomlán chun geata clúdaigh a shásamh?
3. An bhfuil ár n-iarracht reatha clúdaigh dírithe san áit is airde riosca, nó scaipthe go haonfhoirmeach?
4. Cén cód atá eisiata faoi láthair ón ríomh clúdaigh, agus an bhfuil údar fós leis an eisiamh sin?
5. Arbh fhiú infheistíocht i dtástáil mhutation ar ár gcóras is airde riosca a costas ríomhaireachtúil?

## Príomhphointí

- Tomhaiseann clúdach tástála **cur i gcrích, ní fíorú**; ní insíonn líne chlúdaithe aon rud faoi cé acu a seiceáladh go bríoch í.
- Péireáil clúdach le **tástáil mhutation** lena fhíorú go ngabhann tástálacha fíorlochtanna i ndáiríre, ní amháin go ritheann siad an cód.
- Dírigh iarracht tástála ar **chonairí criticiúla, ardriosca** seachas clúdach aonfhoirmeach a shaothrú ar fud bonn cóid ar fad.
- Úsáid clúdach mar **urlár chun cosaint in aghaidh aischéimnithe**, ní mar shíleáil le huasmhéadú gan stad.
- Bí ar airdeall faoi na patrúin shonracha chluicheála: **tástálacha ísealluacha, tástálacha díchumasaithe atá ag teip, agus liostaí eisiaimh ag fás go ciúin**.

## Tagairtí agus tuilleadh léitheoireachta

- *Working Effectively with Legacy Code*, le Michael Feathers (straitéis clúdaigh tástála do bhoinn chóid atá ann cheana, deacair a thástáil).
- Jia, Yue, agus Mark Harman, "An Analysis and Survey of the Development of Mutation Testing," *IEEE Transactions on Software Engineering* (2011): suirbhé cuimsitheach ar theicnící tástála mutation agus a n-éifeachtacht.
- *xUnit Test Patterns*, le Gerard Meszaros (patrúin deartha tástála ábhartha do scríobh tástálacha atá fíor-éifeachtach, ní díreach a shásaíonn clúdach).
- *Accelerate: The Science of Lean Software and DevOps*, le Nicole Forsgren, Jez Humble, agus Gene Kim (an gaol idir cleachtais tástála agus feidhmíocht seachadta).
