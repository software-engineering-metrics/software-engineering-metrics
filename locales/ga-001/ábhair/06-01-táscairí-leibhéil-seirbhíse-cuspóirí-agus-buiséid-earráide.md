# 6.1 Táscairí leibhéil seirbhíse, cuspóirí, agus buiséid earráide

## Forbhreathnú agus spreagadh

Chuir **[innealtóireacht iontaofachta suímh](https://en.wikipedia.org/wiki/Site_reliability_engineering) (SRE)**, an disciplín a ceannródaíodh ag Google agus a dhoiciméadaítear sa leabhar *Site Reliability Engineering*, stór focal ar fáil a dtógann an t-ábhar seo air go díreach: is é **táscaire leibhéil seirbhíse (SLI)** comhartha a thomhaistear go díreach ar shláinte seirbhíse, aga moille iarratais, ráta earráide, infhaighteacht. Is é **cuspóir leibhéil seirbhíse (SLO)** an raon sprice don táscaire sin, go n-éiríonn le 99.9% d'iarratais laistigh de 200 milleasoicind, mar shampla. Agus is é **buiséad earráide** an easnamh ceadaithe, an 0.1% d'iarratais a gceadaítear dóibh teip, a gcaitear leis ní mar locht le díchur ach mar acmhainn inchaite ar féidir í a úsáid d'aon ghnó chun riosca a ghlacadh: athrú rioscúil a sheoladh, turgnamh a rith, nó glacadh go simplí nach féidir iontaofacht fhoirfe a bhaint amach agus nach fiú, thar phointe áirithe, a costas.

Is é an smaoineamh deireanach seo, an buiséad earráide mar acmhainn inchaite seachas mar uimhir le híoslaghdú i dtreo náid, an coincheap aonair is tábhachtaí san ábhar seo agus, is féidir a áitiú, sa chuid seo ar fad. Réitíonn sé teannas a chráann go leor eagraíochtaí: teastaíonn ón innealtóireacht gnéithe a sheoladh agus rioscaí réasúnta a ghlacadh; teastaíonn uasmhéid cobhsaíochta ó oibríochtaí. Gan buiséad earráide comhroinnte, cainníochtaithe, éiríonn sé seo ina chaibidlíocht síoraí, lucht polaitiúil. Le ceann, éiríonn sé ina riail shimplí, oibiachtúil: caith go saor fad atá buiséad fágtha, moilligh agus tabhair tosaíocht d'obair chobhsaíochta go huathoibríoch a luaithe atá sé ídithe. Casann sé seo easaontas fealsúnachta ina cheann uimhríochta.

D'fhoirne móra, is iad SLOanna agus buiséid earráide a fhágann gur féidir iontaofacht a thomhas agus a chaibidliú seachas í a bheith ina hidéal absalóideach doshroichte, gan lua, a theipeann ar gach foireann go ciúin í a bhaint amach agus iad ag mothú ciontach go doiléir faoi. Úsáideann eagraíochtaí fiontair SLOanna chun ionchais shoiléire, chonarthacha a leagan síos idir foirne agus le custaiméirí; úsáideann eagraíochtaí rialtais a oibríonn bonneagar poiblí criticiúil iad chun spriocanna iontaofachta a shocrú atá inchosanta agus inléirithe go poiblí seachas caighdeán dodhéanta foirfeachta nach féidir le haon fhíorchóras a chothú.

## Príomhphrionsabail

- **Is í iontaofacht 100% an sprioc mhícheart do bheagnach aon chóras.** De ghnáth ní féidir í a bhaint amach, agus má leantar í thar phointe áirithe, malartaítear treoluas go gníomhach gan aon sochar bríoch d'úsáideoirí.
- **Ba cheart go léireodh SLO an rud a thugann úsáideoirí faoi deara i ndáiríre agus a bhfuil cúram orthu faoi,** ní uimhir chruinn threallach a roghnaíodh toisc go bhfuil cuma shuaimhneach uirthi.
- **Casann an buiséad earráide iontaofacht ina hacmhainn inchaite,** ag tabhairt riail chomhroinnte, oibiachtúil don innealtóireacht agus d'oibríochtaí araon faoi cathain a sheolfar go tapa agus cathain a mhoilleofar.
- **Ní mór SLIanna a thomhas ó eispéireas iarbhír an úsáideora** san áit ar féidir, ní díreach ó shláinte féintuairiscithe córais inmheánaigh.
- **Spreagann ídiú an bhuiséid earráide freagra réamhshocraithe, comhaontaithe,** ní argóint ad hoc gach uair a tharlaíonn sé.

## Moltaí

### Roghnaigh SLIanna a léiríonn fíor-eispéireas úsáideora

Roghnaigh táscairí a thomhaistear chomh gar agus is féidir d'eispéireas iarbhír an úsáideora: ráta ratha iarratas agus aga moille tomhaiste ag an imeall nó ag an gcothromóir ualaigh, ní díreach seiceálacha sláinte seirbhíse inmheánacha ar féidir leo "sláintiúil" a thuairisciú fad a bhíonn fíorfhadhbanna ag úsáideoirí. Tá SLI a thomhaiseann rud nach dtugann an t-úsáideoir faoi deara riamh, comhpháirt inmheánach a bheith ar bun go teicniúil fad a theipeann ar an iarratas iomlán fós, ag tomhas an ruda mhícheart, dá éasca a d'fhéadfadh sé a bheith é a ionstraimiú.

### Socraigh sprioc an SLO bunaithe ar a bhfuil ag teastáil ó úsáideoirí i ndáiríre, ní uimhir chruinn threallach

Cuir i gcoinne an fhrithluail chun sprioc amhail "99.99% aga fónaimh" a shocrú díreach toisc go bhfuil cuma dhian iontach uirthi. Ina ionad sin, déan taighde ar an leibhéal iontaofachta a thugann úsáideoirí faoi deara i ndáiríre agus a bhfuil cúram orthu faoi, bunaithe ar shonraí stairiúla teagmhais, taighde úsáideoirí, agus an costas léirithe a bhaineann le gach incrimint bhreise iontaofachta a bhaint amach, ós rud é go gcosnaíonn dul ó 99.9% go 99.99% i bhfad níos mó iarrachta innealtóireachta go minic ná mar a chosain dul ó 99% go 99.9%, le haghaidh sochair atá ag laghdú agus sa deireadh neamhshuntasach don úsáideoir.

### Caith leis an mbuiséad earráide mar acmhainn inchaite le freagra réamhshocraithe ar a ídiú

Ríomh an buiséad earráide go díreach ón SLO (ceadaíonn sprioc infhaighteachta 99.9% thar 30 lá thart ar 43 nóiméad d'aga neamhfhónaimh ceadaithe) agus rianaigh caiteachas ina choinne go leanúnach. Comhaontaigh, roimh ré agus roimh aon teagmhas sonrach, cad a tharlaíonn nuair a bhíonn an buiséad ídithe: is beartas coitianta, éifeachtach é go stopann obair ghnéithe agus go n-aistrítear tosaíocht na foirne go huathoibríoch chuig obair iontaofachta go dtí go dtéarnaíonn an buiséad. Baineann an riail réamhshocraithe seo an gá an chomhbhabhtáil a athphlé faoi bhrú le linn gach teagmhais aonair.

### Úsáid an buiséad earráide chun cinntí riosca d'aon ghnó, eolasacha a dhéanamh

Ní rud le taisceadh é buiséad earráide sláintiúil, neamhchaite; is cead é chun rioscaí réasúnta a ghlacadh, athrú le riosca ardaithe ach inghlactha a sheoladh, turgnamh innealtóireachta chaos a rith (clúdaíonn ábhar innealtóireachta chaos an leabhair chomhlántaigh `software-engineering-guide` é seo go díreach), nó glacadh le hathrú ailtireachta níos rioscúla, mar go bhfuil an buiséad ann go sonrach le caitheamh d'aon ghnó seachas é a choinneáil gan lámh a leagan air. Tugann buiséad earráide nach gcaitear riamh le fios go bhfuil foireann róchoimeádach ann nó go bhfuil SLO socraithe róscaoilte i gcomparáid leis an iontaofacht a baineadh amach iarbhír, an dá cheann ar fiú iad a fhiosrú.

### Athbhreithnigh agus athchóirigh SLOanna go tréimhsiúil, bunaithe ar fhianaise, ní ar thámhaí

D'fhéadfadh SLO a socraíodh blianta ó shin gan ionchais reatha na n-úsáideoirí, ailtireacht an chórais, ná tosaíochtaí gnó a léiriú a thuilleadh. Athbhreithnigh SLOanna ar rithim rialta, ag seiceáil iontaofacht stairiúil a baineadh amach, aiseolas úsáideoirí, agus cé acu a léiríonn an sprioc fós pointe bríoch comhbhabhtála seachas sprioc a bhaintear amach go héasca a d'fhéadfaí a theannadh chun níos mó treoluais a chumasú in áiteanna eile, nó ceann neamhréadúil a bhfuil an fhoireann tar éis éirí as, i ndáiríre, í a bhaint amach.

## Comhbhabhtáil: buntáistí agus míbhuntáistí

| Cur chuige | Buntáistí | Míbhuntáistí |
| --- | --- | --- |
| Gan SLO foirmiúil ("chomh hiontaofa agus is féidir" intuigthe) | Gan forchostas socraithe | Caibidlíocht shíoraí, gan bhunús idir treoluas agus cobhsaíocht; gan riail chomhroinnte |
| SLO uaillmhianach, an-ard (99.99%+) | Comharthaíonn dáiríreacht faoi iontaofacht | Costas gan ghá go minic; torthaí ag laghdú thar a dtugann úsáideoirí faoi deara i ndáiríre |
| SLO bunaithe ar fhianaise, ar eispéireas úsáideora | Léiríonn fíorluach; inchosanta agus insroichte | Teastaíonn fíorshonraí agus anailís chun é a shocrú i gceart |
| Buiséad earráide le freagra réamhshocraithe ar ídiú | Baineann caibidlíocht ad hoc; cinnteoireacht oibiachtúil, thapa | Teastaíonn tacaíocht eagraíochtúil agus disciplín chun an riail réamhshocraithe a chomhlíonadh i ndáiríre |

Is í an phríomhtheannas **uaillmhian in aghaidh insroichteachta**. Mothaítear go gcomharthaíonn SLO ard, uaillmhianach dáiríreacht faoi cháilíocht, ach má shaothraítear iontaofacht thar a dtugann úsáideoirí faoi deara i ndáiríre, malartaítear fíorthreoluas gan aon sochar fíor, agus múineann sprioc neamhréadúil nach mbaineann an fhoireann amach riamh í do gach duine stopadh ag glacadh leis an SLO i ndáiríre ar chor ar bith. Réitigh an teannas trí an SLO a bhunú i bhfíorfhianaise, cad a thugann úsáideoirí faoi deara, cad a bhain an córas amach go stairiúil, cad a chosnaíonn gach incrimint bhreise, seachas in uaillmhian nó i mian chun cuma dhian a chur ar chárta scór.

## Ceisteanna le plé le d'fhoireann

1. **An bhfuil ár SLO reatha bunaithe ar fhianaise faoin rud a thugann úsáideoirí faoi deara i ndáiríre, nó ar socraíodh é go huaillmhianach toisc gur mhothaigh uimhir ard dáiríre go leor?** Rianaigh bunús bhur sprice reatha, más féidir, agus measaigí go macánta cé acu a léiríonn sí fíorthaighde úsáideoirí nó intinn innealtóireachta amháin.

2. **An bhfuil freagra réamhshocraithe, comhaontaithe againn ar ídiú an bhuiséid earráide, nó an athphléitear an chomhbhabhtáil gach uair a tharlaíonn sé?** Más é an dara freagra an ceann macánta, is bearna í sin is fiú a dhúnadh sula gcuirfidh an chéad teagmhas eile an argóint faoi bhrú.

3. **An gcaitear ár mbuiséad earráide d'aon ghnó riamh, ar athrú riosca ríofa nó ar thurgnamh, nó an ndéantar é a ídiú de thaisme trí theagmhais amháin?** D'fhéadfadh buiséad nach gcaitear d'aon ghnó riamh a léiriú go bhfuil foireann ró-aireach ag cailleadh deiseanna dlisteanacha a bhfuil an buiséad ann chun iad a chumasú.

4. **An dtomhaistear ár SLIanna ó fhíor-eispéireas úsáideora, nó ó shláinte córais inmheánaigh a d'fhéadfadh gan an rud a bhíonn ag úsáideoirí i ndáiríre a léiriú?** Seiceálaigí bhur n-ionstraimiú reatha in aghaidh an idirdhealaithe shonraigh seo; is bearna choitianta í fiú i gcláir iontaofachta atá aibí ar shlí eile.

5. **Cathain a rinneamar athbhreithniú deireanach ar ár SLO in aghaidh na fianaise reatha, agus ar athraigh aon rud, ionchais úsáideoirí, ailtireacht an chórais, tosaíochtaí gnó, a thabharfadh údar lena athchóiriú?** Mura féidir libh athbhreithniú le déanaí a thabhairt chun cuimhne, is fiú an easpa sin féin a phlé.

6. **Cad a chosnódh sé dúinn, i dtéarmaí iarrachta innealtóireachta, ár SLO reatha a ardú aon "naoi" bhreise iontaofachta, agus an mbeadh údar leis an gcostas sin ag aon fhíorshochar úsáideora?** Cuidíonn an frámú nithiúil costais is sochair seo leis an teannas idir uaillmhian agus insroichteacht a bhunú i bhfíoruimhreacha seachas i rogha theibí.

## Lionsa na hearnála

**Gnólacht nuathionscanta.** Is minic nach bhfuil SLOanna foirmiúla riachtanach an-luath, nuair is féidir leis an bhfoireann freagairt d'fhadhbanna iontaofachta go díreach agus go neamhfhoirmiúil. Glacaigí le SLO garbh, neamhfhoirmiúil ar a laghad a luaithe a bhíonn fíorchustaiméirí a íocann ag brath ar aga fónaimh, ós rud é go gcuidíonn disciplín sprice sainráite, fiú ceann a rianaítear go scaoilte, le tosaíocht a thabhairt d'obair iontaofachta in aghaidh brú gnéithe níos luaithe ná mar a smaoiníonn formhór na gcuideachtaí óga air.

**Gnó beag.** Tuairiscíonn formhór na n-ardán nua-aimseartha óstála agus inbhraiteachta sonraí bunúsacha aga fónaimh agus aga moille le socrú íosta; úsáidigí é seo chun SLO simplí, insroichte a shocrú seachas ceann uaillmhianach nach féidir libh a rianú ná gníomhú air go réadúil le cumas oibríochtúil teoranta.

**Fiontar.** Is minic a bhíonn SLOanna ag an scála seo mar bhonn le comhaontuithe leibhéil seirbhíse conarthacha le fíoriarmhairtí airgeadais, rud a fhágann go bhfuil socrú spriocanna bunaithe ar fhianaise agus bainistiú disciplínithe an bhuiséid earráide thar a bheith tábhachtach. Infheistígí i SLIanna atá bunaithe go fírinneach ar eispéireas úsáideora seachas seiceálacha áisiúla sláinte inmheánaí, agus bunaigí an beartas réamhshocraithe freagartha ar ídiú go foirmiúil, le tacaíocht feidhmeannach, sula mbeidh sé de dhíth faoi bhrú.

**Rialtas.** Uaireanta iompraíonn spriocanna iontaofachta na hearnála poiblí do bhonneagar criticiúil meáchan dlíthiúil nó rialála, agus déanann sprioc neamhréadúil, gan bhaint amach a aimsítear le linn iniúchta nó teagmhais phoiblí damáiste suntasach do chreidiúnacht institiúideach. Socraígí spriocanna bunaithe ar fhíorriachtanais doiciméadaithe úsáideoirí agus misin, agus bígí trédhearcach go poiblí faoin gcomhbhabhtáil d'aon ghnó a léiríonn buiséad earráide, seachas caighdeán doshroichte foirfeachta a thabhairt le tuiscint.

## Samplaí

**Fiontar.** Bhí cuideachta stórála néil tar éis díriú ar "uasmhéid aga fónaimh" ar feadh blianta gan SLO foirmiúil, rud a d'fhág teannas ainsealach, gan réiteach idir an fhoireann táirge (ag iarraidh gnéithe a sheoladh go tapa) agus an fhoireann bonneagair (ag iarraidh an t-uasmhéid cúraim), á phlé as an nua i ngach cruinniú pleanála eisiúna. Réitigh glacadh le SLO foirmiúil infhaighteachta 99.95% le buiséad earráide sainráite agus beartas réamhshocraithe, stopann obair ghnéithe go huathoibríoch nuair a bhíonn an buiséad ídithe, an chaibidlíocht athfhillteach go hiomlán: d'fhéadfadh an dá fhoireann an uimhir chéanna a fheiceáil agus aontú ar an riail chéanna, agus thuairiscigh an chuideachta méadú intomhaiste ar ghnéithe seolta le linn tréimhsí buiséid shláintiúil in éineacht le moilliú intomhaiste, d'aon ghnó le linn an dá thréimhse sa bhliain ina dhiaidh sin nuair a bhí an buiséad ídithe go fírinneach, díreach mar a bhí beartaithe ag an mbeartas.

**Rialtas.** Bhí córas foláirimh phoiblí seirbhís náisiúnta aimsire á oibriú ar feadh blianta faoi ionchas neamhfhoirmiúil "ar fáil i gcónaí," gan sprioc dhoiciméadaithe agus le strus oibríochtúil suntasach, gan aghaidh air, ar an bhfoireann ar glaoch ag iarraidh caighdeán neamhluaite, dodhéanta i ndáiríre a bhaint amach. Thug SLO foirmiúil nua-ghlactha, infhaighteacht 99.9% le míniú poiblí an bhuiséid earráide curtha in iúl go soiléir, cead sainráite, inchosanta don fhoireann oibríochtaí fuinneoga cothabhála pleanáilte a chur sa sceideal laistigh den bhuiséad, rud a d'fhág an t-ionchas neamhluaite roimhe "ar fáil i gcónaí" deacair go polaitiúil le déanamh fiú nuair a bhí sé fíor-riachtanach do shláinte fhadtéarmach an chórais. Glacadh go fabhrach le cumarsáid phoiblí a mhínigh coincheap an bhuiséid earráide go díreach, seachas é a cheilt, mar chomhartha ar chleachtas oibríochtúil macánta, aibí seachas mar lagú ar an tiomantas do cháilíocht na seirbhíse.

## Cás gnó: spreagadh, ROI, agus TCO

Is é an toradh ar SLOanna agus buiséid earráide a ghlacadh go foirmiúil caibidlíocht a réiteach, a bheadh síoraí agus costasach go polaitiúil ar shlí eile, idir treoluas agus cobhsaíocht le riail aonair, chomhroinnte, oibiachtúil. Léiríonn sampla na stórála néil thuas é seo go nithiúil: réitíodh blianta de theannas athfhillteach, gan réiteach idir dhá fhoireann le sprioc fhoirmiúil aonair agus beartas réamhshocraithe, ag saoradh fuinneamh eagraíochtúil suntasach a bhí ag dul roimhe sin isteach in athphlé arís agus arís eile ar an gcomhbhabhtáil chéanna.

Áirítear sa chostas iomlán úinéireachta an iarracht anailíse chun sprioc bunaithe ar fhianaise a shocrú i gceart agus an disciplín chun an freagra réamhshocraithe ar ídiú a chomhlíonadh fiú faoi bhrú chun gné a bhfuil an-tóir uirthi a sheoladh ar aon nós. Is fíor an costas disciplíne sin, ach tá sé i bhfad níos ísle ná costas leanúnach caibidlíochta ainsealaí, gan réiteach a ídíonn fuinneamh eagraíochtúil i ngach timthriall pleanála go deo.

## Frithphatrúin agus gaistí

- **SLO uaillmhianach a shocrú gan fianaise taobh thiar de:** táirgeann sé sprioc neamhréadúil a stopann an fhoireann ag glacadh léi i ndáiríre, nó ceann atá rí-chostasach sa tóir ar shochar nach dtugann úsáideoirí faoi deara.
- **Gan freagra réamhshocraithe ar ídiú an bhuiséid earráide:** cuireann sé iallach an argóint dheacair chéanna chomhbhabhtála a dhéanamh faoi bhrú gach uair a tharlaíonn sé.
- **SLIanna a thomhas ó shláinte córais inmheánaigh seachas fíor-eispéireas úsáideora:** is féidir leis "sláintiúil" a thuairisciú fad a bhíonn fíorfhadhbanna ag úsáideoirí.
- **Gan buiséad earráide sláintiúil a chaitheamh d'aon ghnó riamh:** d'fhéadfadh sé a léiriú go bhfuil an iomarca cúraim ann agus go bhfuil deis dhlisteanach á cailleadh.
- **Sprioc a shocrú uair amháin agus gan athchuairt a thabhairt uirthi choíche:** is féidir le SLO éirí seanchaite de réir mar a athraíonn ionchais úsáideoirí, ailtireacht, agus tosaíochtaí.
- **Caitheamh le beartas an bhuiséid earráide mar rud roghnach faoi bhrú:** ní sholáthraíonn riail réamhshocraithe a sháraítear cibé uair a bhíonn sí míchaoithiúil aon fhíorluach cinnteoireachta.

## Samhail aibíochta

- **Leibhéal 1, Tosú:** Tá spriocanna iontaofachta intuigthe nó uaillmhianach, gan SLO, SLI, ná buiséad earráide foirmiúil sainmhínithe.
- **Leibhéal 2, Forbairt:** Tá SLO neamhfhoirmiúil ag roinnt seirbhísí, ach d'fhéadfadh sé nach léiríonn SLIanna fíor-eispéireas úsáideora agus níl aon bheartas réamhshocraithe ar ídiú ann.
- **Leibhéal 3, Caighdeánú:** Tá SLOanna bunaithe ar fhianaise le SLIanna fíoreispéiris úsáideora agus beartas réamhshocraithe ar ídiú an bhuiséid earráide bunaithe go comhsheasmhach ar fud seirbhísí criticiúla.
- **Leibhéal 4, Bainistiú:** Caitear buiséid earráide go gníomhach agus d'aon ghnó ar ghlacadh riosca ríofa, agus déantar SLOanna a athbhreithniú agus a athchóiriú ar rithim rialta bunaithe ar fhianaise.
- **Leibhéal 5, Comheagrú:** Tá SLOanna agus buiséid earráide comhtháite ar fud na heagraíochta mar an mheicníocht chomhroinnte, oibiachtúil chun treoluas agus cobhsaíocht a chothromú, agus is féidir leis an eagraíocht cinntí sonracha a léiriú a chumasaigh an creat nach réiteodh caibidlíocht gan bhunús chomh héifeachtach céanna.

## Smaointe le plé

1. An bhfuil ár SLO reatha bunaithe ar fhianaise, nó ar uaillmhian?
2. An bhfuil freagra réamhshocraithe againn ar ídiú an bhuiséid earráide a chomhlíonfaimis i ndáiríre faoi bhrú?
3. Cathain a chaitheamar buiséad earráide sláintiúil d'aon ghnó deireanach ar riosca ríofa?
4. An bhfuil ár SLIanna ag tomhas fíor-eispéireas úsáideora nó seiceálacha áisiúla sláinte inmheánaí?
5. Cad a chosnódh sé dúinn ár SLO a ardú aon "naoi" bhreise, agus an mbeadh údar leis an gcostas sin?

## Príomhphointí

- Tomhaiseann **táscaire leibhéil seirbhíse (SLI)** fíor-eispéireas úsáideora; is é **cuspóir leibhéil seirbhíse (SLO)** a sprioc bunaithe ar fhianaise; is é **buiséad earráide** an easnamh ceadaithe is féidir a chaitheamh d'aon ghnó.
- Is gnách gurb í **iontaofacht 100% an sprioc mhícheart**; bunaigh do SLO sa mhéid a thugann úsáideoirí faoi deara i ndáiríre agus sa mhéid a chosnaíonn gach incrimint bhreise go fírinneach.
- Caith leis an mbuiséad earráide mar **acmhainn inchaite le freagra réamhshocraithe ar a ídiú**, ag baint an ghá treoluas in aghaidh cobhsaíochta a athphlé faoi bhrú gach uair.
- Tomhais SLIanna ó **fhíor-eispéireas úsáideora**, ní díreach seiceálacha áisiúla sláinte inmheánaí.
- **Athbhreithnigh agus athchóirigh SLOanna go tréimhsiúil**, bunaithe ar fhianaise, ós rud é go gcailleann sprioc sheanchaite a húsáideacht de réir mar a athraíonn an córas agus a úsáideoirí.

## Tagairtí agus tuilleadh léitheoireachta

- *Site Reliability Engineering: How Google Runs Production Systems*, le Betsy Beyer, Chris Jones, Jennifer Petoff, agus Niall Richard Murphy, eag. (an téacs bunaidh a shainmhíníonn SLIanna, SLOanna, agus buiséid earráide).
- *The Site Reliability Workbook*, le Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara, agus Stephen Thorne, eag. (treoir phraiticiúil ar SLOanna agus buiséid earráide a chur i bhfeidhm).
- *Implementing Service Level Objectives*, le Alex Hidalgo (treoir chuimsitheach, dírithe ar chleachtóirí, ar SLOanna a dhearadh agus a oibriú).
- *Accelerate: The Science of Lean Software and DevOps*, le Nicole Forsgren, Jez Humble, agus Gene Kim (an gaol idir cleachtas iontaofachta agus feidhmíocht seachadta).
