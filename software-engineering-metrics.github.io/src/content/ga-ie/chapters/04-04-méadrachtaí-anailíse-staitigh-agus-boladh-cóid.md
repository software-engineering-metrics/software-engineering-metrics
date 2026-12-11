# 4.4 Méadrachtaí anailíse staitigh agus boladh cóid

## Forbhreathnú agus spreagadh

Scanann uirlisí **[anailíse staitigh](https://en.wikipedia.org/wiki/Static_program_analysis)** cód foinseach gan é a rith, ag marcáil patrún ar eol go bhfuil comhghaol acu le lochtanna, leochaileachtaí slándála, nó fadhbanna inchothaitheachta: cód nach sroichtear, acmhainní nár dúnadh, athruithe cineáil amhrasacha, loighic dhúblaithe, agus an chatagóir níos leithne **boladh cóid**, patrúin struchtúracha nach fabhtanna iad de riachtanas ach a dhéanann cód níos deacra a thuiscint, a thástáil, nó a athrú go sábháilte. Is í an anailís statach an ciseal uathoibrithe, leanúnach faoi na méadrachtaí níos spriocdhírithe in ábhair eile na coda seo, á rith ar gach gealltanas agus ag tabhairt saincheisteanna chun solais tráth a dtugtar isteach iad seachas fanacht le hiniúchadh tréimhsiúil.

Is í imní lárnach an ábhair seo an bhearna idir cad a thuairiscíonn uirlisí anailíse staitigh agus cad a bhfuil tábhacht leis i ndáiríre. Is féidir le huirlis na mílte torthaí a mharcáil trasna bonn cóid mhóir, agus is droch-mhéadrach líon na dtorthaí léi féin, mar go measann sé roghanna suaracha stíle le fíorriosca géar, agus is féidir é a thiomáint anuas trí chur faoi chois chomh héasca agus trí fhíordheisiúcháin. Ní ón gcomhaireamh amh torthaí a thagann luach na hanailíse staitigh ach ó chomh maith agus a thriáiseálann eagraíocht déine, a choscann sí aischéimniú, agus a chuireann sí i gcoinne an chathaithe chun caitheamh le breithiúnas na huirlise mar ionadaí ar athbhreithniú daonna seachas mar chomhlánú air.

D'fhoirne móra, is í an anailís statach an t-aon bhealach praiticiúil chun bunlíne cáilíochta cóid agus sláinteachais slándála a chur i bhfeidhm trasna bonn cóid atá níos mó ná mar is féidir le haon fhoireann a athbhreithniú de láimh go hiomlán. Braitheann eagraíochtaí fiontair agus rialtais, a mbíonn riachtanais chomhlíontachta rompu go minic maidir le cleachtais shlána códaithe, ar an anailís statach mar fhianaise dhoiciméadaithe, in-iniúchta gur cuireadh leibhéal bunúsach grinnscrúdaithe i bhfeidhm go comhsheasmhach, ní díreach nuair a tharla d'athbhreithneoir daonna fadhb a thabhairt faoi deara.

## Príomhphrionsabail

- **Is droch-mhéadrach comhaireamh amh torthaí léi féin.** Measann sé saincheisteanna suaracha agus géara, agus is féidir é a chluicheáil trí chur faoi chois seachas fíordheisiúcháin.
- **Is mó an tábhacht atá le triáis déine ná le toirt.** Tá níos mó airde tuillte ag líon beag torthaí criticiúla ná ag líon mór cinn suaracha.
- **Comhlánaíonn anailís statach athbhreithniú daonna; ní thagann sí ina áit.** Gabhann uirlisí patrúin; ní thuigeann siad rún ná comhthéacs gnó.
- **Is inghníomhaithe treocht "saincheisteanna nua a tugadh isteach" ná comhaireamh iomlán riaráiste.** Insíonn sí duit cé acu an bhfuil an cleachtas reatha ag feabhsú nó ag aischéimniú.
- **Creimeann deimhnigh bhréagacha muinín san uirlis.** Má bhíonn ráta deimhneach bréagach gan bhainistiú ann, déanann foirne neamhaird de thorthaí ina n-iomláine, na cinn fhíora san áireamh.

## Moltaí

### Rianaigh torthaí ualaithe de réir déine, ní comhaireamh amh

Cumraigh d'uirlisiú anailíse staitigh chun torthaí a aicmiú de réir déine (criticiúil, ard, meánach, íseal, nó scála coibhéiseach), agus rianaigh treocht ualaithe de réir déine seachas comhaireamh cothrom iomlán. Tá bonn cóid gan aon toradh criticiúil agus cúig chéad moladh stíle íseal-déine i staid an-difriúil ó cheann le caoga toradh criticiúil agus gan aon saincheist stíle ar chor ar bith, agus caitheann comhaireamh amh leo mar rudaí atá coibhéiseach den chuid is mó nuair nach bhfuil.

### Cuir geata ar thorthaí nua a tugadh isteach, ní ar an riaráiste stairiúil iomlán

Iompraíonn formhór na mbonn cóid seanbhunaithe riaráiste oidhreachta torthaí atá níos sine ná an cleachtas reatha agus a bheadh rí-chostasach a dheisiú go léir ag an am céanna. Seachas gach obair a bhac go dtí go nglanfar an riaráiste iomlán, cuir geata CI ar cé acu a thugann athrú sonrach torthaí nua isteach os cionn tairsí déine comhaontaithe, ag ligean don riaráiste crapadh de réir a chéile trí ghnáthchothabháil fad a choscann tú carnadh breise. Tá an t-idirdhealú seo ina scáthán ar mholadh urláir chlúdaigh ábhar 4.2: cosain in aghaidh aischéimnithe seachas deisiú neamhréadúil, uile ag an am céanna, a éileamh.

### Bainistigh an ráta deimhneach bréagach go gníomhach

Déan athbhreithniú tréimhsiúil ar shampla torthaí, go háirithe aon chatagóir le toirt ard, agus seiceáil cé mhéad atá ina ndeimhnigh bhréagacha fhíora, cásanna inar mharcáil an uirlis patrún nach fadhb é i ndáiríre sa chomhthéacs. Mionchoigeartaigh cumraíocht na rialacha chun catagóirí rialacha atá fíor-challánach, ísealluach a chur faoi chois go sonrach, seachas ligean d'fhoirne nós a fhorbairt chun neamhaird a dhéanamh d'aschur na huirlise ina iomláine mar go bhfuil an iomarca de ina challán. Is é ráta ard deimhneach bréagach gan bhainistiú an bealach aonair is tapúla chun creidiúnacht cláir anailíse staitigh a scriosadh.

### Úsáid torthaí anailíse staitigh mar spreagadh athbhreithnithe, ní mar bhreithiúnas uathoibríoch

Ní theastaíonn deisiú uathoibríoch, éigeantach i gcónaí fiú ó thoradh dlisteanach, nach deimhneach bréagach é; is inghlactha roinnt patrún marcáilte mar gheall ar chomhthéacs sonrach nach féidir le huirlis a fheiceáil. Tóg próiseas éadrom do dhuine chun athbhreithniú a dhéanamh agus toradh a dheisiú nó a tharscaoileadh go sainráite, go hinfheicthe le cúis dhoiciméadaithe, seachas gach toradh a chur i bhfeidhm go dall mar éigeantach nó ligean do chur faoi chois ciúin, gan doiciméadú a chreimeann luach na huirlise thar am.

### Comhcheangail anailís statach leis na méadrachtaí cáilíochta cóid eile sa chuid seo

Is fianaise chomhlántach iad torthaí anailíse staitigh, scóir chastachta (ábhar 4.1), agus sonraí pointí teo (ábhar 4.3), ní méadrachtaí iomaíocha. Is iarrthóir thar a bheith láidir ar aird curtha in ord tosaíochta é comhad a bhfuil tiúchan ard torthaí anailíse staitigh gan réiteach ann agus atá ina phointe teo corraíola-castachta freisin, ós rud é go bhfuil iliomad comharthaí neamhspleácha ag teacht le chéile ar an gconclúid chéanna.

## Comhbhabhtáil: buntáistí agus míbhuntáistí

| Cur chuige | Buntáistí | Míbhuntáistí |
| --- | --- | --- |
| Comhaireamh amh torthaí mar mhéadrach | Simplí a thuairisciú | Measann saincheisteanna suaracha agus géara; éasca a chluicheáil trí chur faoi chois |
| Treocht ualaithe de réir déine | Léiríonn an fíorriosca níos cruinne | Teastaíonn cothabháil leanúnach ar aicmiú déine |
| Geata ar an riaráiste stairiúil iomlán | Uasmhéadaíonn glaineacht chóid sa deireadh | Go minic neamhphraiticiúil do bhoinn chóid sheanbhunaithe; is féidir leis gach obair a stopadh |
| Geata ar thorthaí nua amháin | Praiticiúil, coscann aischéimniú, ligeann don riaráiste crapadh de réir a chéile | Maireann saincheisteanna oidhreachta níos faide gan phlean leighis d'aon ghnó |

Is í an phríomhtheannas **críochnúlacht in aghaidh praiticiúlachta**. Tá beartas anailíse staitigh a éilíonn go réiteofaí an riaráiste stairiúil iomlán sula rachaidh aon obair nua ar aghaidh críochnúil ach de ghnáth neamhphraiticiúil d'aon bhonn cóid a bhfuil fíorstair aige, agus is gnách le foirne faoin mbrú sin torthaí a chur faoi chois ina n-iomláine seachas iad a dheisiú go fírinneach. Réitigh an teannas trí gheata dian a chur ar thorthaí nua fad a ritheann tú iarracht leighis ar leith, le luas d'aon ghnó, in aghaidh an riaráiste oidhreachta, curtha in ord tosaíochta ag úsáid na dteicnící déine agus cros-tagartha a mholann an t-ábhar seo agus ábhar 4.3.

## Ceisteanna le plé le d'fhoireann

1. **An rianaímid treocht ualaithe de réir déine, nó díreach comhaireamh amh iomlán torthaí?** Tarraingígí bhur ndeais iarbhír agus seiceálaigí; is gnáthrud an comhaireamh amh de réir réamhshocraithe i go leor uirlisí agus is minic a theastaíonn cumraíocht d'aon ghnó chun déine a nochtadh i gceart ina ionad.

2. **Cad é ár riaráiste oidhreachta reatha torthaí gan réiteach, agus an bhfuil plean d'aon ghnó, le luas rialaithe againn chun é a laghdú, nó an bhfuil sé ag carnadh gan teorainn?** Is gnáthrud riaráiste gan aghaidh a thabhairt air, ag fás go ciúin, agus is fiú é a ainmniú go macánta seachas é a fhágáil gan scrúdú.

3. **Cad é ár ráta measta deimhneach bréagach do na catagóirí torthaí is airde toirt, agus ar mhionchoigeartaíomar cumraíocht na rialacha mar fhreagra?** Murar sheiceáil sibh é seo riamh, samplálaigí baisc torthaí ón gcatagóir is callánaí agaibh agus measaigí go macánta cé mhéad atá fíor-inghníomhaithe.

4. **An bhfuil muinín ag innealtóirí ar ár bhfoireann as torthaí anailíse staitigh, nó an bhfuil foghlamtha acu neamhaird a dhéanamh díobh mar go bhfuil an iomarca den aschur ina challán?** Is ceist dhíreach, mhacánta ón gcroí í seo is fiú a chur ar an bhfoireann, ós rud é nach soláthraíonn uirlis a ndéantar neamhaird di aon fhíorluach beag beann ar a cumas teoiriciúil.

5. **Conas a láimhseálaimid faoi láthair toradh dlisteanach a gcreideann foireann gur chóir é a tharscaoileadh mar gheall ar chomhthéacs sonrach?** Seiceálaigí an ndéanann bhur bpróiseas cinneadh infheicthe, doiciméadaithe de seo, nó an dtarlaíonn sé trí chur faoi chois ciúin, gan doiciméadú a chreimeann comhartha na huirlise thar am.

6. **Cá háit a dtagann torthaí anailíse staitigh, scóir chastachta, agus sonraí pointí teo le chéile ar an gcomhad nó modúl céanna?** Déanaigí cros-tagairt idir na trí chomhartha seo go sainráite; is comhartha tosaíochta níos láidre é an teacht le chéile trasna iliomad méadrachtaí neamhspleácha ná aon cheann ina aonar.

## Lionsa na hearnála

**Gnólacht nuathionscanta.** Is árachas saor é uirlis anailíse staitigh éadrom, saor in aisce a chomhtháthú sa CI ón tús, agus gabhann sí fíorshaincheisteanna go luath, sula mbíonn seans ag aon riaráiste oidhreachta carnadh. Coinnígí an tacar rialacha dírithe ar chatagóirí atá fíor-ardluacha, ísealchalláin seachas gach riail atá ar fáil a chumasú láithreach.

**Gnó beag.** Áirítear uirlisiú inniúil saor in aisce anailíse staitigh i bhformhór éiceachórais nua-aimseartha teangacha; ní theastaíonn mórán infheistíochta chun é a chumasú sa CI le tacar réamhshocraithe ciallmhar rialacha. Dírígí ar gheata a chur ar thorthaí nua seachas iarracht a dhéanamh aon riaráiste réamhshaolach a réiteach ag an am céanna.

**Fiontar.** Éiríonn bainistiú an ráta deimhneach bréagach agus na triáise déine d'aon ghnó riachtanach ag an scála seo, mar go ndéanfar neamhaird ar fud na heagraíochta d'uirlis drochmhionchoigeartaithe a ghineann callán iomarcach trasna dosaenacha foirne. Infheistígí in úinéir tiomnaithe do chumraíocht an uirlisithe anailíse staitigh féin, ag caitheamh le mionchoigeartú rialacha mar dhisciplín leanúnach seachas tasc socraithe aon uaire.

**Rialtas.** Is minic a bhíonn torthaí anailíse staitigh, go háirithe cinn a bhaineann le slándáil, ábhartha go díreach do riachtanais chomhlíontachta agus iniúchta. Coinnígí próiseas doiciméadaithe, in-iniúchta chun torthaí a thriáiseáil, a dheisiú, nó a tharscaoileadh go foirmiúil le húdar taifeadta, ós rud é gurb é an doiciméadú seo féin an rud a theastaíonn ó iniúchóir seachtrach a fheiceáil go minic.

## Samplaí

**Fiontar.** Bhí breis is daichead míle toradh gan réiteach carnaithe ar dheais anailíse staitigh cuideachta bogearraí trasna a boinn chóid tar éis roinnt blianta gan triáis ualaithe de réir déine, uimhir chomh mór sin gur stop innealtóirí den chuid is mó ag féachaint ar an deais ar chor ar bith. D'aicmigh cur chuige athbhreithnithe torthaí de réir déine, fuair sé amach go raibh níos lú ná dhá chéad díobh fíor-chriticiúil, agus chuir sé geata CI go sonrach ar thorthaí nua criticiúla agus ard-déine fad a lig sé don riaráiste íseal-déine crapadh de réir a chéile trí ghnáthchothabháil cóid. Laistigh de shé mhí, bhí torthaí criticiúla tite go huimhreacha aon dhigit, agus, níos tábhachtaí, léirigh sonraí suirbhé innealtóirí muinín athnuaite in aschur na huirlise anois go raibh sí ag tabhairt comhartha inbhainistithe, fíor-inghníomhaithe chun solais seachas riaráiste ollmhór a ndearnadh neamhaird de.

**Rialtas.** D'éiligh beartas slándála slabhra soláthair bogearraí gníomhaireachta cosanta scanadh anailíse staitigh gan aon toradh gan réiteach roimh aon eisiúint, beartas a threoraigh foirne forbartha, i ndáiríre, chun líon mór torthaí a chur faoi chois, lena n-áirítear roinnt fíorshaincheisteanna slándála, díreach chun sprioclá eisiúna a bhaint amach faoi gheata dindiúirí nó faic nach bhféadfadh oibriú. D'éiligh beartas athbhreithnithe gan aon toradh nua criticiúil ná ard-déine a thabhairt isteach le haon eisiúint, in éineacht le plean leighis doiciméadaithe, rianaithe agus amlíne don riaráiste oidhreachta, á athbhreithniú gach ráithe ag bord rialachais slándála. D'athbhunaigh an cur chuige praiticiúil, céimnithe seo fíorghrinnscrúdú slándála ar chód nua agus rinne sé dul chun cinn intomhaiste i gcoinne an riaráiste oidhreachta thar ocht mí dhéag, murab ionann agus an beartas roimhe nach bhféadfadh oibriú a tháirg cur faoi chois den chuid is mó seachas fíordheisiúcháin.

## Cás gnó: spreagadh, ROI, agus TCO

Is é an toradh ar anailís statach dea-bhainistithe fíorlochtanna agus leochaileachtaí slándála a ghabháil sula sroicheann siad táirgeadh, ar chostas i bhfad níos ísle ná mar a theastódh ó iarracht athbhreithnithe daonna choibhéiseach don chlúdach céanna. Léiríonn sampla na gníomhaireachta cosanta thuas an costas a bhaineann lena fháil mícheart: bhí beartas dindiúirí nó faic nach bhféadfadh oibriú tar éis fíorghrinnscrúdú slándála a laghdú i ndáiríre trí chur faoi chois a thiomáint, a mhalairt dá rún.

Áirítear sa chostas iomlán úinéireachta an uirlisiú féin, go minic saor in aisce nó ar chostas íseal do ghnátheiceachórais teangacha, agus an disciplín leanúnach de thriáis déine, bainistiú deimhneach bréagach, agus pleanáil leighis an riaráiste oidhreachta. Is é an disciplín leanúnach sin, níos mó ná an uirlis féin, a chinneann cé acu a sholáthraíonn clár anailíse staitigh fíorluach muiníneach nó a mheathann sé ina challán a ndéantar neamhaird de.

## Frithphatrúin agus gaistí

- **Caitheamh le comhaireamh amh torthaí mar an méadrach:** measann sé saincheisteanna suaracha agus géara agus is éasca é a chluicheáil trí chur faoi chois.
- **A éileamh go réiteofaí an riaráiste stairiúil iomlán sula rachaidh aon obair nua ar aghaidh:** de ghnáth neamhphraiticiúil agus tiomáineann sé cur faoi chois seachas fíordheisiúcháin.
- **Neamhaird a dhéanamh ar ráta deimhneach bréagach:** má bhíonn leibhéal calláin gan bhainistiú ann, déanann foirne neamhaird d'aschur na huirlise go hiomlán, fíorthorthaí san áireamh.
- **Cur faoi chois ciúin, gan doiciméadú ar thorthaí dlisteanacha:** creimeann sé comhartha na huirlise agus ní fhágann sé aon rian iniúchta chun críocha comhlíontachta.
- **Caitheamh le toradh anailíse staitigh mar bhreithiúnas uathoibríoch gan athbhreithniú daonna:** cailleann sé comhthéacs nach féidir le huirlis a fheiceáil.
- **Gan cros-tagairt a dhéanamh riamh idir torthaí agus sonraí castachta agus pointí teo:** cailleann sé an comhartha tosaíochta níos láidre a sholáthraíonn fianaise atá ag teacht le chéile.

## Samhail aibíochta

- **Leibhéal 1, Tosú:** Ní ritear anailís statach, nó carnann torthaí gan bhainistiú gan triáis déine ná rianú treochta.
- **Leibhéal 2, Forbairt:** Ritheann roinnt anailíse staitigh sa CI, ach tá an triáis déine neamhchomhsheasmhach agus ní dhéantar an ráta deimhneach bréagach a bhainistiú.
- **Leibhéal 3, Caighdeánú:** Tá torthaí ualaithe de réir déine agus cuireann CI geata ar thorthaí nua criticiúla agus ard-déine, ar fud na heagraíochta.
- **Leibhéal 4, Bainistiú:** Mionchoigeartaítear an ráta deimhneach bréagach go gníomhach, tá plean leighis doiciméadaithe, le luas rialaithe ag an riaráiste oidhreachta, agus tá tarscaoileadh infheicthe agus doiciméadaithe.
- **Leibhéal 5, Comheagrú:** Déantar cros-tagairt go rialta idir torthaí anailíse staitigh, sonraí castachta, agus sonraí pointí teo chun tosaíocht a thabhairt d'infheistíocht, agus is féidir leis an eagraíocht feabhsuithe sonracha, intomhaiste lochtanna nó slándála a rianaíodh chuig an gclár a léiriú.

## Smaointe le plé

1. Cad é ár dtreocht reatha ualaithe de réir déine, agus an bhfuil sí ag feabhsú nó ag dul in olcas?
2. Cé chomh mór is atá ár riaráiste torthaí oidhreachta, agus an bhfuil plean d'aon ghnó againn chun é a laghdú?
3. Cad é ár ráta measta deimhneach bréagach don chatagóir torthaí is callánaí againn?
4. An bhfuil muinín ag innealtóirí ar ár bhfoireann as aschur ár n-anailíse staitigh faoi láthair, nó an ndéanann siad neamhaird de?
5. Cá háit a dtagann torthaí anailíse staitigh le chéile le sonraí castachta nó pointí teo inár mbonn cóid?

## Príomhphointí

- Rianaigh **treocht ualaithe de réir déine**, ní comhaireamh amh torthaí, a mheasann saincheisteanna suaracha agus géara.
- Cuir geata CI ar **thorthaí nua a tugadh isteach**, ní ar an riaráiste stairiúil iomlán, chun aischéimniú a chosc gan deisiú neamhphraiticiúil uile ag an am céanna a éileamh.
- Bainistigh **ráta deimhneach bréagach** go gníomhach; scriosann callán gan bhainistiú muinín san uirlis agus fágann sé go ndéantar neamhaird de thorthaí ina n-iomláine.
- Caith le torthaí mar **spreagadh athbhreithnithe daonna**, le tarscaoileadh infheicthe, doiciméadaithe, ní mar bhreithiúnas uathoibríoch ná cur faoi chois ciúin.
- Déan cros-tagairt idir anailís statach agus **sonraí castachta agus pointí teo** (ábhair 4.1, 4.3) le haghaidh fianaise tosaíochta níos láidre atá ag teacht le chéile.

## Tagairtí agus tuilleadh léitheoireachta

- *Static Program Analysis*, le Anders Møller agus Michael I. Schwartzbach (bunsraitheanna teoiriciúla agus praiticiúla theicnící na hanailíse staitigh).
- Treoir OWASP ar thástáil statach slándála feidhmchlár (SAST), mar chuid d'acmhainní níos leithne Fhondúireacht OWASP ar chleachtais shlána forbartha bogearraí.
- *Refactoring: Improving the Design of Existing Code*, le Martin Fowler (an chatalóg boladh cóid a dtarraingíonn cuid mhór den uirlisiú anailíse staitigh air).
- *Working Effectively with Legacy Code*, le Michael Feathers (riaráiste oidhreachta saincheisteanna cáilíochta a bhainistiú i mbonn cóid seanbhunaithe).
