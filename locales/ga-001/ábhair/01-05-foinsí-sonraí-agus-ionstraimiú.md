# 1.5 Foinsí sonraí agus ionstraimiú

## Forbhreathnú agus spreagadh

Níl méadrach ach chomh hiontaofa leis na sonraí atá faoina bun, agus caitheann formhór na gclár méadrachtaí i bhfad níos mó iarrachta ag dearadh deaiseanna ná ag fíorú na píblíne a bheathaíonn iad. Is bun os cionn é sin. Is measa cairt atá deartha go hálainn ach tógtha ar ionstraimiú neamhchomhsheasmhach, féintuairiscithe, nó briste go ciúin ná gan chairt ar bith, mar tá cuma údarásach uirthi fad atá sí mícheart. Baineann an t-ábhar seo leis an mbunsraith neamhghalánta a ghlacann an chuid eile den leabhar leis: cad as a dtagann sonraí innealtóireachta i ndáiríre, cathain ba cheart muinín a chur in ionstraimiú uathoibrithe thar fhéintuairisciú, agus na teipeanna cáilíochta sonraí a chuireann méadrach ó bhail go ciúin sula dtugann aon duine faoi deara.

Tagann sonraí innealtóireachta bogearraí ó dhornán cineálacha foinse, gach ceann le tréithe iontaofachta difriúla. Gineann rialú leaganacha agus píblínte [CI/CD](https://en.wikipedia.org/wiki/CI/CD) taifid oibiachtúla, stampáilte le ham, deacra a fhalsú, ar cad a tharla i ndáiríre. Gineann córais rianaithe saincheisteanna agus uirlisí bainistíochta tionscadail taifid a bhraitheann ar dhaoine ag nuashonrú stádais i gceart agus go pras, rud a dhéanann siad go minic go neamhchomhsheasmhach. Gineann suirbhéanna sonraí féintuairiscithe atá thar a bheith luachmhar do rudaí nach féidir le córas ar bith a bhreathnú, amhail sástacht, ach atá faoi réir claontachta athchuimhne agus éifeachtaí inmhianaitheachta sóisialta. Gineann ardáin inbhreathnaitheachta teiliméadracht ar leibhéal an chórais atá oibiachtúil ach nach gclúdaíonn ach a ndearnadh ionstraimiú air. Má tá a fhios agat cén chatagóir óna dtagann sonraí méadracha ar leith, insíonn sé sin duit cé mhéad muiníne is ceart a chur iontu agus cé na modhanna teipe a bheith ar airdeall fúthu.

Ag scála fiontair agus rialtais, carnann fadhbanna cáilíochta sonraí toisc go bhfásann an fad idir bunús na sonraí agus a n-úsáid dheiridh ar dheais trí iliomad córas, comhtháthuithe agus claochluithe. Is féidir le réimse a chiallaíonn rud amháin sa chóras foinse rud beagán difriúil a chiallú faoin am a sroicheann sé sraith thuairiscithe, agus ní thugann aon duine anuas an líne faoi deara mar go bhfuil cuma inchreidte ar an uimhir fós. Is lú an spreagúlacht a bhaineann le hionstraimiú a fháil i gceart ná creataí a fháil i gceart, ach is é an bunsraith ar a seasann gach rud eile sa leabhar seo.

## Príomhphrionsabail

- **Tabhair tús áite d'ionstraimiú thar fhéintuairisciú cibé áit is féidir leis an gcóras an teagmhas a bhreathnú go díreach.** Is iontaofa stampa ama imlonnaithe ón bpíblíne ná comhaireamh imlonnuithe féintuairiscithe foirne.
- **Ná húsáid féintuairisciú ach do rudaí nach féidir a bhreathnú go díreach.** Níl aon ionadach córas taifid do shástacht, d'fhrithchuimilt bhraite, ná d'fholláine; fiafraigh go díreach agus dear an suirbhé go maith (ábhar 3.7). Coinnigh féintuairisciú don chatagóir sin go sonrach.
- **Tá córas foinse, modh bailiúcháin, agus modh teipe aitheanta ag sonraí gach méadracha.** Doiciméadaigh na trí cinn, ní an sainmhíniú amháin.
- **Meathann cáilíocht sonraí go ciúin.** Is féidir le píblíne a d'oibrigh i gceart bliain ó shin a bheith briste go ciúin inniu, agus leanfaidh deais ag rindreáil uimhreach mícheart gan gearán.
- **Ionstraimigh ag pointe na fírinne, ní anuas an líne ó aistriúchán.** Is deis don bhrí sleamhnú gach léim idir an teagmhas agus an deais.

## Moltaí

### Mapáil gach méadrach chuig a córas foinse iarbhír sula gcuireann tú muinín inti

I gcás gach méadracha ar dheais, ainmnigh an córas sonrach a ghineann an teagmhas bunúsach: an phíblíne CI/CD do theagmhais imlonnaithe, an t-óstach rialaithe leaganacha do theagmhais ghealltanais agus chumaisc, an rianaire teagmhas do thaifid ghearrtha seirbhíse, an t-ardán suirbhé do shástacht fhéintuairiscithe. Mura féidir leat an córas beacht a ainmniú, níl a fhios agat i ndáiríre cad as a dtagann an uimhir, agus ní féidir leat a hiontaofacht a mheas. Is réamhriachtanas é an mapáil seo don chairt rialachais in ábhar 1.4, ní cleachtadh ar leith.

### Ionstraimigh ag an teagmhas, ní ag an tuarascáil

Is iad na sonraí is iontaofa a ghabhann teagmhas go huathoibríoch an nóiméad a tharlaíonn sé: taifeadann píblíne imlonnú an nóiméad a chríochnaíonn sé, taifeadann córas rialaithe leaganacha cumasc an nóiméad a thagann sé i dtír. Sonraí a bhraitheann ar dhuine ag cuimhneamh réimse stádais a nuashonrú ina dhiaidh sin, ticéad a mharcáil "déanta", imlonnú a logáil de láimh i scarbhileog, meathann siad ó thaobh cruinnis dá fhaide a bhíonn siad ón teagmhas iarbhír agus dá ghnóthaí a éiríonn an duine atá freagrach. Cibé áit a bhfuil teagmhas uathoibrithe ann, tabhair tús áite dó thar sheachfhreagróir tuairiscithe ag duine ar an bhfíric chéanna.

### Coinnigh suirbhéanna do na rudaí nach féidir ach le duine a insint duit

Tá rudaí áirithe nach féidir a bhreathnú go fírinneach ó theiliméadracht chórais: an mothaíonn innealtóir go bhfuil brí lena chuid oibre, an mothaítear próiseas frustrach, an bhfuil riosca dó amach ag ardú. Teastaíonn ceisteanna díreacha chuige seo, agus is é suirbhé dea-dheartha (clúdaíonn ábhar 3.7 na meicníochtaí) an uirlis cheart. Is é an botún féintuairisciú a úsáid do rudaí a d'fhéadfadh córas a bhreathnú go díreach ina ionad sin, ag iarraidh ar innealtóirí a minicíocht imlonnaithe féin a mheas seachas í a tharraingt ón bpíblíne, rud a thugann callán agus claontacht gan ghá isteach i sonraí a d'fhéadfadh a bheith oibiachtúil.

### Tóg seiceálacha cáilíochta sonraí isteach sa phíblíne féin

Caith le píblínte méadrachtaí leis an déine chéanna agus a chaitheann tú le cód táirgeachta: cuir seiceálacha uathoibrithe leis a chuireann bratach nuair a stopann foinse ag seoladh sonraí, nuair a athraíonn dáileadh réimse gan choinne, nó nuair a thiteann comhaireamh go náid gan choinne. Is measa deais a rindreálann go ciúin sonraí as dáta nó briste amhail is go bhfuil siad reatha ná deais a thaispeánann go hinfheicthe "níl sonraí ar fáil", mar creimeann an chéad cheann muinín go dofheicthe fad a insíonn an dara ceann an fhírinne faoina teorainneacha féin ar a laghad.

### Doiciméadaigh an modh bailiúcháin in éineacht leis an sainmhíniú

Níl sainmhíniú méadracha ("am ceannais le haghaidh athruithe") iomlán gan a modh bailiúcháin (tomhaiste ó stampa ama an chéad ghealltanais sa rialú leaganacha go stampa ama an imlonnaithe táirgeachta sa phíblíne, gan brainsí hotfix san áireamh). Táirgfidh dhá fhoireann leis an sainmhíniú céanna ach modhanna bailiúcháin difriúla uimhreacha dochomparáide fós. Taifead an dá cheann sa chairt méadrachtaí ó ábhar 1.4, agus caith le hathrú ar cheachtar acu mar athrú a dteastaíonn an t-athbhreithniú doiciméadaithe céanna uaidh.

## Comhbhabhtáil: buntáistí agus míbhuntáistí

| Cineál foinse | Buntáistí | Míbhuntáistí |
| --- | --- | --- |
| Ionstraimiú píblíne uathoibrithe (CI/CD, rialú leaganacha) | Oibiachtúil, stampáilte le ham, deacair a fhalsú, iarracht leanúnach íseal | Teastaíonn infheistíocht innealtóireachta roimh ré chun é a thógáil agus a chothabháil |
| Sonraí rianaire saincheisteanna agus bainistíochta tionscadail | Ar fáil go forleathan, aithnidiúil d'fhoirne | Braitheann ar dhúthracht dhaonna; go minic neamhchomhsheasmhach ar fud foirne |
| Suirbhéanna agus féintuairisciú | An t-aon fhoinse d'eispéireas suibiachtúil (sástacht, folláine) | Claontacht athchuimhne, claontacht inmhianaitheachta sóisialta, tuirse freagartha |
| Ardáin inbhreathnaitheachta agus teiliméadrachta | Comhartha saibhir, fíor-ama, ar leibhéal an chórais | Ní chlúdaíonn ach a ndearnadh ionstraimiú sainráite air; is féidir bheith costasach ag scála |

Is í an phríomhtheannas **oibiachtúlacht in aghaidh clúdaigh**. Is é an t-ionstraimiú uathoibrithe an fhoinse is iontaofa ach ní féidir leis eispéireas suibiachtúil a bhreathnú ar chor ar bith, fad is féidir le suirbhéanna sroicheadh go díreach ar an méid nach féidir leis an uathoibriú ach a bhfuil fíorriosca claontachta ag baint leo. Réitigh an teannas trí ionstraimiú uathoibrithe a úsáid cibé áit is féidir teagmhas a bhreathnú go díreach, agus trí fhéintuairisciú a choinneáil go sonrach agus amháin don mhéid a dteastaíonn ceist a chur ar dhuine faoi, riamh mar ionadach leisciúil do shonraí a d'fhéadfadh córas a sholáthar.

## Ceisteanna le plé le d'fhoireann

1. **I gcás ár gcúig mhéadrach is tábhachtaí, an féidir linn an córas foinse beacht agus an modh bailiúcháin do gach ceann a ainmniú, nó an bhfuilimid ag glacadh le sainmhíniú gan a fhios againn cad as a dtagann na sonraí i ndáiríre?** Is bearna iontach coitianta í seo: glactar méadrach ó chreat nó ó dheais réamhshocraithe díoltóra, agus níl a fhios ag aon duine ar an bhfoireann reatha cén córas a ghineann na sonraí bunúsacha ná conas. Rianaigh gach ceann acu ar ais go dtí a bhunús mar chleachtadh grúpa.

2. **Cé acu dár méadrachtaí a bhraitheann ar fhéintuairisciú le haghaidh rud a d'fhéadfadh córas a bhreathnú go díreach, agus cad a theastódh chun an féintuairisciú sin a ionadú le fíor-ionstraimiú?** Is samplaí coitianta iad comhairimh imlonnuithe féintuairiscithe, uaireanta oibrithe féintuairiscithe, agus am timthrialla féinmheasta d'fhoinse mhícheart sonraí a úsáid le haghaidh rud a d'fhéadfadh an uathoibriú a ghabháil go hiontaofa. Aithin iad seo agus tabhair tosaíocht do na cinn is airde geallta a ionadú.

3. **Conas a bheadh a fhios againn dá mbrisfeadh ceann dár bpíblínte sonraí go ciúin?** Ní fhaigheann formhór na n-eagraíochtaí amach go bhfuil píblíne méadrachtaí briste go dtí go dtugann duine faoi deara go bhfuil cuma dhochreidte ar uimhir, rud a fhéadfaidh míonna a thógáil. Pléigí an bhfuil seiceálacha sláinte uathoibrithe ag aon cheann de bhur bpíblínte inniu, agus mura bhfuil, cé na cinn is mó a theastaíonn iad ar dtús.

4. **Cá háit ar athraigh aistriúchán idir córais brí méadracha gan aon duine á chinneadh sin d'aon ghnó?** Is féidir le réimse a chiallaíonn rud amháin i gcóras foinse rud beagán difriúil a chiallú tar éis comhtháthaithe nó imirce, agus is féidir cuma inchreidte a bheith ar an uimhir a eascraíonn fad atá sí mícheart. Siúil trí chosán iomlán sonraí bhur méadracha is mó tionchar agus lorg pointí aistriúcháin.

5. **An ndoiciméadaímid modhanna bailiúcháin, ní sainmhínithe amháin, inár gcairt méadrachtaí?** Is féidir le dhá fhoireann ainm agus sainmhíniú méadracha a roinnt fad a ríomhann siad í ó mhodhanna bailiúcháin difriúla, ag táirgeadh uimhreacha nach bhfuil inchomparáide i ndáiríre. Déan iniúchadh ar shampla de bhur gcairteanna in aghaidh na bearna sonraí seo.

6. **Conas a dhéanaimid idirdhealú idir fíorthreocht agus déantán cáilíochta sonraí nuair a bhogann uimhir gan choinne?** Is minic gurb é athrú tobann i méadrach an chéad chomhartha d'fhíorathrú nó de phíblíne bhriste, agus chun an dá rud a idirdhealú ní mór an fhoinse sonraí a bheith ar eolas sách maith chun fiosrú go tapa. Pléigí próiseas iarbhír bhur bhfoirne don athrú méadrachta deireanach gan mhíniú a casadh oraibh.

## Lionsa na hearnála

**Gnólacht nuathionscanta.** Le cruach bheag, is féidir le formhór bhur méadrachtaí teacht go díreach ó bhur soláthraí CI/CD, ó óstach rialaithe leaganacha, agus ó uirlis shuirbhé éadrom, gan píblínte saincheaptha a thógáil. Is é an riosca fiú seiceálacha sláinte bunúsacha a scipeáil toisc go bhfuil an fhoireann ag bogadh go tapa; is árachas saor é seiceáil uathoibrithe chúig nóiméad go bhfuil foinse sonraí fós ag seoladh teagmhas in aghaidh eitilt dall go ciúin.

**Gnó beag.** Bain leas as tuairisciú ionsuite bhur n-uirlisí reatha seachas píblínte sonraí saincheaptha a thógáil nach bhfuil acmhainn agaibh iad a chothabháil. Bígí sainráite faoi cé na huimhreacha a thagann ó chórais uathoibrithe agus cé na cinn ar meastacháin iad a chlóscríobhann duine isteach i scarbhileog, mar tá iontaofacht an-difriúil ag an dá cheann, fiú má chríochnaíonn siad ar an leathanach céanna.

**Fiontar.** Carnann fadhbanna cáilíochta sonraí ar fud comhtháthuithe, imircí, agus teorainneacha aonad gnó. Infheistígí i bpíblínte sonraí láraithe, dea-mhonatóireacht, do bhur méadrachtaí is mó tionchar, tógaigí seiceálacha uathoibrithe cáilíochta sonraí mar ghnáthchleachtas, agus déanaigí iniúchadh ar mhodhanna bailiúcháin, ní ar shainmhínithe amháin, aon uair a chuirtear méadrachtaí i gcomparáid thar aonaid ghnó.

**Rialtas.** Is féidir meáchan dlíthiúil agus iniúchta a bheith ag bunús sonraí: b'fhéidir go gcaithfidh figiúr feidhmíochta foilsithe iniúchadh seachtrach a sheasamh ní ar a luach amháin ach ar a shlabhra bailiúcháin iomlán. Doiciméadaigh líneáil na sonraí go sainráite, coinnigh taifid stairiúla modhanna bailiúcháin fiú tar éis modheolaíocht a athrú, agus bí ullamh le léiriú go díreach conas a táirgeadh uimhir, ní cad a léann sí faoi láthair amháin.

## Samplaí

**Fiontar.** Bhí ceannaireacht innealtóireachta cuideachta seirbhísí airgeadais tar éis a bheith ag rianú "am ceannais le haghaidh athruithe" ar feadh dhá bhliain sula bhfuair siad amach gur athraigh imirce píblíne sonraí ocht mí dhéag roimhe sin foinse an stampa ama go ciúin ón gcéad ghealltanas go cruthú an iarratais tarraingthe, ag giorrú an ama ceannais dealraithigh ar an meán roinnt uaireanta an chloig ar fud gach foirne gan aon duine á thabhairt faoi deara ná á cheadú. Bhunaigh an réiteach seiceáil cáilíochta sonraí a chuireann dáileadh gach méadracha i gcomparáid ó sheachtain go seachtain agus a chuireann bratach ar athruithe neamhghnácha go staitistiúil lena n-athbhreithniú ag duine, ag gabháil dhá fhadhb chiúine eile píblíne laistigh den bhliain ina dhiaidh sin.

**Rialtas.** Bhí deais iontaofachta seirbhíse gníomhaireachta iompair os comhair an phobail ag brath ar mheascán de theiliméadracht uathoibrithe braiteoirí agus de thuairiscí teagmhas a iontráladh de láimh ó oifigí réigiúnacha. Fuair iniúchadh amach go raibh réigiúin le níos lú acmhainne foirne ag tuairisciú faoi bhun teagmhas beag go córasach, ní de bharr mí-ionracais ach toisc go raibh iontráil de láimh in iomaíocht am le hobair níos práinní, rud a d'fhág go raibh an figiúr iontaofachta foilsithe níos fearr ná an réaltacht sna réigiúin is lú a bhí in acmhainn cothabháil ghann a ligean thar a súile. Chuir réiteach na gníomhaireachta logáil uathoibrithe spreagtha ag braiteoirí in ionad iontráil de láimh cibé áit a raibh sé indéanta, agus chuir sé meastachán doiciméadaithe ar chlúdach an tuairiscithe láimhe leis an bhfigiúr foilsithe.

## Cás gnó: spreagadh, ROI, agus TCO

Is é an toradh ar ionstraimiú láidir muinín: foireann ceannaireachta a bhfuil muinín aici ina sonraí is féidir léi gníomhú orthu go diongbháilte, fad a thosaíonn foireann a dódh le píblíne bhriste go ciúin ag amhras faoi gach uimhir, rud a chuireann moill ar gach cinneadh a bhraitheann ar mhéadrachtaí. Is costasach an caillteanas muiníne sin agus is deacair é a dheisiú, go minic ag tógáil i bhfad níos faide le hatógáil ná mar a chosnódh an infheistíocht ionstraimithe bhunaidh.

Áirítear i gcostas iomlán úinéireachta dea-ionstraimithe an obair innealtóireachta roimh ré chun píblínte iontaofa a thógáil agus costas leanúnach monatóireachta cáilíochta sonraí, agus is furasta tearc-infheistiú sa dá cheann mar nach dtáirgeann ceachtar acu tíl deaise infheicthe dá cuid féin. Is geilleagar bréagach an tearc-infheistíocht sin: is airde i bhfad an costas píblíne bhriste go ciúin a fháil amach tar éis míonna de chinntí a rinneadh ar dhrochshonraí ná an costas na seiceálacha sláinte a ghabhfadh é ar an gcéad lá a thógáil.

## Frithphatrúin agus gaistí

- **Muinín a chur in uimhir gan a córas foinse a bheith ar eolas:** méadrach a glacadh ó chreat nó ó réamhshocrú díoltóra gan aon duine a rianaigh cad as a dtagann na sonraí.
- **Féintuairisciú ar rud a d'fhéadfadh córas a bhreathnú go díreach:** tugann sé callán agus claontacht gan ghá isteach i sonraí a d'fhéadfadh a bheith oibiachtúil.
- **Gan seiceálacha uathoibrithe cáilíochta sonraí ar phíblíne méadrachtaí:** is féidir le píblíne bhriste go ciúin uimhreacha míchearta a rindreáil ar feadh míonna gan aireachtáil.
- **An sainmhíniú amháin a dhoiciméadú, ní an modh bailiúcháin:** is féidir le dhá fhoireann leis an ainm méadracha céanna uimhreacha dochomparáide a ríomh fós.
- **Deais a rindreálann "0" nó sonraí as dáta amhail is go bhfuil siad reatha, gan aon chomhartha ar theip foinse:** is measa ná teachtaireacht infheicthe "níl sonraí ar fáil".
- **Réigiúin nó foirne gannacmhainneacha ag tuairisciú faoi bhun go córasach de bharr ualaigh iontrála láimhe:** bearna cáilíochta sonraí a chomhghaolaíonn go díreach leis na réimsí is mó a theastaíonn aird uathu.

## Samhail aibíochta

- **Leibhéal 1, Tosú:** Ní féidir le haon duine méadrach a rianú go hiontaofa ar ais go dtí a córas foinse; níl seiceálacha sláinte ar phíblínte agus ní aireofar teipeanna.
- **Leibhéal 2, Forbairt:** Tá foinsí doiciméadaithe ag roinnt méadrachtaí, ach tá modhanna bailiúcháin neamhchomhsheasmhach agus tá seiceálacha cáilíochta sonraí ad hoc ar a mhéad.
- **Leibhéal 3, Caighdeánú:** Doiciméadaíonn gach méadrach rialaithe a córas foinse agus a modh bailiúcháin; tugtar tús áite do phíblínte uathoibrithe thar fhéintuairisciú cibé áit is féidir teagmhas a bhreathnú go díreach.
- **Leibhéal 4, Bainistiú:** Déanann seiceálacha uathoibrithe cáilíochta sonraí monatóireacht ar gach píblíne tábhachtach, cuireann siad bratach ar neamhrialtachtaí lena n-athbhreithniú, agus tá líneáil na sonraí doiciméadaithe agus iniúchta.
- **Leibhéal 5, Comheagrú:** Caitheann an eagraíocht le cáilíocht sonraí mar dhisciplín innealtóireachta den chéad scoth lena monatóireacht agus a freagairt teagmhas féin, agus is féidir léi bunús iomlán aon mhéadrach fhoilsithe a léiriú ar iarratas.

## Smaointe le plé

1. An bhféadfaimis ár dtrí mhéadrach is airde a rianú ar ais go dtí a gcóras foinse beacht anois díreach, beo, sa chruinniú seo?
2. Cé acu dár méadrachtaí reatha a bhraitheann ar fhéintuairisciú le haghaidh rud a d'fhéadfadh córas a thomhas go díreach?
3. An bhfuil seiceálacha sláinte uathoibrithe ag aon cheann dár bpíblínte méadrachtaí inniu?
4. Cathain a fuaireamar amach go deireanach faoi phíblíne sonraí a bhí briste go ciúin, agus cé chomh fada a bhí sí mícheart?
5. Cá háit a gcruthaíonn iontráil sonraí de láimh bearna idir an réaltacht thuairiscithe agus an fhíor-réaltacht?

## Príomhphointí

- Tabhair tús áite d'**ionstraimiú uathoibrithe** thar fhéintuairisciú cibé áit is féidir le córas an teagmhas a bhreathnú go díreach; coinnigh féintuairisciú d'eispéireas atá fíor-shuibiachtúil.
- Teastaíonn **córas foinse agus modh bailiúcháin** doiciméadaithe ó gach méadrach, ní sainmhíniú amháin.
- **Meathann cáilíocht sonraí go ciúin**; tóg seiceálacha uathoibrithe isteach sa phíblíne féin seachas briseadh a fháil amach de thaisme.
- Ionstraimigh **ag an teagmhas**, ní anuas an líne ó aistriúchán, chun an sleamhnú idir cad a tharla agus cad a thaispeánann an deais a íoslaghdú.
- Sáraíonn costas píblíne bhriste go ciúin, míonna de chinntí ar dhrochshonraí, costas na seiceálacha sláinte a ghabhfadh é.

## Tagairtí agus tuilleadh léitheoireachta

- *Observability Engineering*, le Charity Majors, Liz Fong-Jones, agus George Miranda (prionsabail dearaidh ionstraimithe agus teiliméadrachta).
- *Accelerate: The Science of Lean Software and DevOps*, le Nicole Forsgren, Jez Humble, agus Gene Kim (an cur chuige ionstraimithe taobh thiar de mhéadrachtaí DORA).
- *Data Quality: The Accuracy Dimension*, le Jack E. Olson (coincheapa cáilíochta sonraí atá infheidhme ar phíblínte méadrachtaí).
- *How to Measure Anything*, le Douglas W. Hubbard (modhanna tomhais do chainníochtaí a bhfuil cuma dhodhéanta orthu a bhreathnú go díreach).
