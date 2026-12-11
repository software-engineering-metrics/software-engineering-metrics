# 2.9 Méadrachtaí iarratas tarraingthe agus athbhreithnithe cóid

## Forbhreathnú agus spreagadh

Is gnách gurb é an [athbhreithniú cóid](https://en.wikipedia.org/wiki/Code_review) an rannchuiditheoir aonair is mó le ham feithimh laistigh den mhiondealú ama timthrialla ó ábhar 2.6, agus is é an chéim freisin is dírí atá faoi smacht na foirne féin le feabhsú, murab ionann agus scrogall comhroinnte ardáin nó spleáchas seachtrach. Clúdaíonn an t-ábhar seo na méadrachtaí sonracha a chónaíonn laistigh den chéim athbhreithnithe: am go dtí an chéad athbhreithniú, méid an iarratais tarraingthe, comhaireamh atriallta athbhreithnithe, agus dáileadh ualaigh na n-athbhreithneoirí, agus conas iad a úsáid chun luas athbhreithnithe a fheabhsú gan an sochar cáilíochta iarbhír atá an t-athbhreithniú in ainm is a sholáthar a íobairt.

Is é an riosca is mó a bhfuil an t-ábhar seo ar airdeall faoi ceann nár chlúdaigh an leabhar seo go díreach go fóill: is féidir le barrfheabhsú luas athbhreithnithe cáilíocht an athbhreithnithe a chreimeadh go ciúin má dhéantar é go míchúramach. Foireann a ghearrann a ham go dtí an chéad athbhreithniú ina leath trí gach rud a cheadú le stampa rubair, d'fheabhsaigh sí méadrach agus scrios sí luach iarbhír an chleachtais. Tá gach moladh san ábhar seo scríofa leis an gcomhbhabhtáil sin os comhair na súl, mar go bhfuil méadrachtaí iarratas tarraingthe i measc na gcinn is éasca sa leabhar seo a chluicheáil ar bhealach a bhfuil cuma mhaith air ar dheais agus a fhágann an bunachar cóid bunúsach níos measa go hintomhaiste.

D'fhoirne móra, nochtann méadrachtaí athbhreithnithe fadhbanna cothromaithe ualaigh atá dofheicthe ar shlí eile: líon beag innealtóirí sinsearacha ag sú sciar díréireach den ualach athbhreithnithe, foireann shonrach nó réimse den bhunachar cóid ina stadann athbhreithnithe go comhsheasmhach, nó patrún iarratas tarraingthe rómhór a fhágann athbhreithniú cúramach dodhéanta go praiticiúil beag beann ar dhúthracht an athbhreithneora. Carnann na patrúin seo ag scála i bhfad níos mó ná mar a charnann siad ar fhoireann bheag, áit a bhfeiceann gach duine an míchothrom go díreach gan méadrach a bheith ag teastáil chun é a thabhairt chun solais.

## Príomhphrionsabail

- **Is é an t-am go dtí an chéad athbhreithniú an luamhán is mó de ghnáth, ní cúramacht an athbhreithnithe féin.** Tagann formhór na moille ó iarratas tarraingthe ag fanacht le go mbreathnófaí air, ní ón gcomhrá athbhreithnithe a bheith ag tógáil i bhfad a luaithe a thosaíonn sé.
- **Athbhreithnítear iarratais tarraingthe níos lú níos tapúla agus níos cúramaí, ní níos tapúla amháin.** Is pointe luamháin é an méid do luas agus do cháilíocht ag an am céanna.
- **Ní hionann luas athbhreithnithe agus cáilíocht athbhreithnithe a bheith i dteannas go huathoibríoch, ach is féidir iad a mhalartú go míchúramach.** Cosain in aghaidh na malartaithe sin go sainráite.
- **Is coitianta míchothrom ualaigh na n-athbhreithneoirí agus bíonn sé dofheicthe de ghnáth gan méadrach.** Is minic a shúnn líon beag daoine sciar díréireach.
- **Tá na méadrachtaí seo nochta don riosca cluicheála stampa rubair.** Sáraíonn ceadú tapa gan fíorghrinnscrúdú cuspóir iomlán an athbhreithnithe.

## Moltaí

### Rianaigh am go dtí an chéad athbhreithniú mar phríomh-mhéadrach luais

Tomhais an t-eatramh ó oscailt iarratais tarraingthe go dtí céad trácht substainteach nó ceadú athbhreithneora, ionstraimithe go huathoibríoch ó d'ardán rialaithe leaganacha. Is é seo de ghnáth an rannchuiditheoir is mó le ham feithimh laistigh den chéim athbhreithnithe (ábhar 2.5, ábhar 2.6), agus is gnách go dtáirgeann a fheabhsú, trí noirm shannta athbhreithnithe níos soiléire, cleachtais fógraí, nó bloic ama tiomnaithe athbhreithnithe, an feabhas aonair is mó ar am timthrialla foriomlán atá ar fáil d'fhoireann.

### Rianaigh méid an iarratais tarraingthe agus spreag athruithe níos lú go gníomhach

Tomhais línte athraithe nó comhaid ar bhain leo in aghaidh an iarratais tarraingthe, agus caith le meánmhéid atá mór go leanúnach mar chomhartha is fiú aghaidh a thabhairt air go díreach. Athbhreithnítear iarratais tarraingthe níos lú níos tapúla, níos cúramaí (is féidir le hathbhreithneoir an t-athrú iomlán a choinneáil ina cheann i ndáiríre), agus is fusa iad a chur ar ceal má théann rud éigin amú, ag ceangal go díreach siar leis an bprionsabal méide baisce taobh thiar de mhinicíocht imlonnaithe in ábhar 2.10. Spreag roinnt athruithe móra ina seicheamh iarratas tarraingthe níos lú, in-athbhreithnithe go neamhspleách, cibé áit a gceadaíonn an obair é.

### Déan monatóireacht ar dháileadh ualaigh na n-athbhreithneoirí go sainráite

Rianaigh líon na n-athbhreithnithe a chríochnaítear in aghaidh an duine thar fhuinneog rollach, agus bí ar airdeall go sonrach faoi líon beag daoine ag sú sciar díréireach. Is coitianta an patrún seo, is minic a thiteann sé ar na hinnealtóirí is sinsearaí nó is iontaofa, agus cruthaíonn sé scrogall (cuireann a n-infhaighteacht uasteorainn le tréchur athbhreithnithe na foirne iomláine) agus riosca dó amach araon (clúdaíonn ábhar 3.2 méadrachtaí folláine níos doimhne). Rothlaigh freagracht athbhreithnithe d'aon ghnó seachas ligean di bailiú de réir réamhshocraithe timpeall ar cibé duine is tapúla ag freagairt.

### Cosain go sainráite in aghaidh riosca cluicheála an stampa rubair

Péireáil am go dtí an chéad athbhreithniú le comhartha cáilíochta: ráta na lochtanna nó na dteagmhas a rianaítear siar go dtí athruithe a ceadaíodh gan aon trácht athbhreithnithe, nó ráta na gceartúchán iar-chumaisc a theastaíonn do chód a athbhreithníodh le déanaí. Ba cheart d'fhoireann a fheabhsaíonn luas athbhreithnithe trí cheadú gan fíorghrinnscrúdú an ráille cosanta seo a fheiceáil ag meathlú, arb é sin go díreach prionsabal péireála ábhar 1.2 curtha i bhfeidhm ar an teaghlach sonrach méadrachtaí seo. Ná téigh sa tóir ar luas athbhreithnithe riamh gan an fhrith-mhéadrach seo in amharc.

### Úsáid comhaireamh atriallta athbhreithnithe chun frithchuimilt a aimsiú, ní chun breithiúnas a thabhairt ar dhaoine aonair

Is féidir le líon na mbabhtaí athbhreithnithe a ndeachaigh iarratas tarraingthe tríothu sular cumascadh é fíorfhrithchuimilt a léiriú, riachtanais neamhshoiléire, easaontas faoin gcur chuige, ionchais neamhchomhsheasmhacha stíle, is fiú a fhiosrú ar leibhéal an phróisis. Seachain an uimhir seo a úsáid chun breithiúnas a thabhairt ar údair nó athbhreithneoirí aonair go díreach; is comhartha córais nó cumarsáide níos minice ná comhartha pearsanta é comhaireamh ard atriallta, agus má chaitear leis mar chárta scór aonair téitear sa seans ar an sleamhnú measúnaitheach a dtugann ábhar 1.1 rabhadh faoi go díreach.

## Comhbhabhtáil: buntáistí agus míbhuntáistí

| Cur chuige | Buntáistí | Míbhuntáistí |
| --- | --- | --- |
| Barrfheabhsú go hiomlán d'am go dtí an chéad athbhreithniú | Comhartha tapa, soiléir, éasca a ionstraimiú | Is féidir leis athbhreithniú éadomhain, stampa rubair a dhreasú gan chosaint |
| Barrfheabhsú go hiomlán do laghdú mhéid na n-iarratas tarraingthe | Feabhsaíonn luas agus cúramacht ag an am céanna | Ní roinntear gach obair go glan ina hincrimintí beaga |
| Ualach athbhreithnithe a rothlú go cothrom | Laghdaíonn sé riosca scrogaill agus dó amach | Is féidir leis moill a chur ar athbhreithniú ar chód speisialaithe, deacair a athbhreithniú a theastaíonn saineolas sonrach uaidh |
| Athbhreithniú a bhailiú i measc innealtóirí sinsearacha | Saineolas domhain fearainn curtha i bhfeidhm go comhsheasmhach | Cruthaíonn sé scrogall agus riosca dó amach thar am |

Is í an phríomhtheannas **luas in aghaidh doimhneacht an ghrinnscrúdaithe**. Gach teicníc san ábhar seo chun athbhreithniú a luasghéarú, céad fhreagairt níos tapúla, iarratais tarraingthe níos lú, ualach athbhreithneoirí níos scaipthe, tá riosca éigin ag baint léi go ndéanfar fíorghrinnscrúdú a mhalartú má leantar í gan an ráille cosanta cáilíochta a mholann an t-ábhar seo. Réitigh an teannas trí gach méadrach luais a phéireáil le comhartha cáilíochta, rianaithe thar an tréimhse chéanna, ionas gur féidir le foireann fíorfheabhsú próisis a aithint ó chaighdeán athbhreithnithe atá á chreimeadh go ciúin.

## Ceisteanna le plé le d'fhoireann

1. **Cad é ár n-am iarbhír go dtí an chéad athbhreithniú, agus cé mhéad dár n-am timthrialla foriomlán a ídíonn an chéim athbhreithnithe?** Tarraing an fhíoruimhir seachas brath ar an tuiscint; is minic a bhíonn am feithimh ar athbhreithniú níos mó ná mar a ghlacann foirne leis, díreach toisc gur furasta a mheas faoina bun an t-am a chaitear ag feitheamh seachas ag obair go gníomhach.

2. **Cad é ár meánmhéid iarratais tarraingthe, agus cé mhéad dár moill athbhreithnithe a chraptar dá dtiocfadh an méid sin anuas?** Athbhreithnítear iarratais mhóra tarraingthe níos moille agus is dóichí go bhfaighidh siad athbhreithniú éadomhain díreach toisc nach féidir le hathbhreithneoir an rud ar fad a choinneáil ina cheann ag an am céanna. Féach ar dháileadh iarbhír bhur méideanna, ní ar an airmheán amháin.

3. **An bhfuil an t-ualach athbhreithnithe bailithe i measc líon beag daoine, agus cad a tharlódh dár dtréchur athbhreithnithe dá mbeadh duine acu as láthair ar feadh coicíse?** Tugann an cheist seo riosca scrogaill agus riosca dó amach chun solais ag an am céanna. Tarraingígí sonraí iarbhír ar ualach na n-athbhreithneoirí seachas brath ar an tuiscint.

4. **Ar fheabhsaíomar méadrach luais athbhreithnithe riamh ar bhealach a laghdaigh an fíorghrinnscrúdú, ar athmhachnamh?** Bígí macánta anseo; is é seo go díreach an riosca stampa rubair a ainmníonn an t-ábhar seo, agus is furasta sleamhnú isteach ann gan aon chinneadh d'aon ghnó é sin a dhéanamh.

5. **Cad a chuireann comhaireamh ard atriallta athbhreithnithe in iúl de ghnáth ar ár bhfoireann: fíoreasaontas, riachtanais neamhshoiléire, nó ionchais neamhchomhsheasmhacha stíle?** Féachaigí ar shampla d'iarratais tarraingthe le comhairimh atriallta neamhghnách ard agus diagnóisígí an patrún iarbhír, seachas glacadh leis go léiríonn sé go dona ar an údar nó ar an athbhreithneoir.

6. **An bhfuil ráille cosanta cáilíochta péireáilte lenár méadrachtaí luais athbhreithnithe, nó an bhfuilimid ag rianú luais ina aonar?** Más é an freagra macánta nach bhfuil aon ráille cosanta den sórt sin ann, is bearna í sin is fiú a dhúnadh sula mbrúitear luas an athbhreithnithe níos faide, de réir phrionsabal péireála ábhar 1.2.

## Lionsa na hearnála

**Gnólacht nuathionscanta.** Is minic a bhíonn athbhreithniú tapa de réir réamhshocraithe le foireann bheag, uaireanta beagnach róthapa, athbhreithniú le ceadaitheoir aonair le fíorbheagán grinnscrúdaithe mar go gcuireann gach duine muinín i ngach duine. Is é an riosca le faire air de réir mar a fhásann an fhoireann nach scálaíonn cáilíocht an athbhreithnithe in éineacht le méid na foirne, mar nach n-oibríonn muinín neamhfhoirmiúil a d'oibrigh do chúigear innealtóirí go huathoibríoch do chaoga.

**Gnó beag.** Tuairiscíonn formhór na n-ardán rialaithe leaganacha staitisticí am go dtí cumasc agus comhaireamh athbhreithnithe as an mbosca; úsáidigí iad sin seachas ionstraimiú saincheaptha a thógáil. Is é an príomhdhisciplín is fiú a ghlacadh ná a thabhairt faoi deara an bhfuil an t-ualach athbhreithnithe bailithe go ciúin ar dhuine nó beirt de réir mar a d'fhás an fhoireann.

**Fiontar.** Tá míchothrom ualaigh na n-athbhreithneoirí agus scrogaill eolais speisialaithe coitianta go háirithe anseo, áit ar féidir le saineolas domhain fearainn i gcóras criticiúil freagracht athbhreithnithe a bhailiú ar ghrúpa beag beag beann ar mhéid na foirne. Infheistígí i roinnt eolais d'aon ghnó agus i rothlú athbhreithnithe chun saineolas a leathadh, ag laghdú an scrogaill agus riosca an fhachtóra bus a bheadh ann dá mbeadh an saineolas sin ag cónaí i mbeagán daoine.

**Rialtas.** Is minic a iompraíonn próisis athbhreithnithe anseo meáchan comhlíontachta in éineacht le spriocanna cáilíochta, rud ar féidir leis iarratais tarraingthe a dhéanamh níos mó agus athbhreithnithe níos moille de réir dearaidh. San áit a n-éilíonn riachtanais fhíora comhlíontachta athbhreithniú críochnúil, díriugí an iarracht feabhsaithe ar am feithimh a laghdú (sannadh athbhreithnithe níos tapúla, triáiseáil níos soiléire) seachas fíordhoimhneacht an athbhreithnithe a chur i mbaol, agus doiciméadaigí an chomhbhabhtáil go sainráite má chaithfidh an grinnscrúdú fanacht trom ar chúiseanna rialála.

## Samplaí

**Fiontar.** Fuair eagraíocht innealtóireachta cuideachta cibearshlándála amach go raibh dornán príomhinnealtóirí ag críochnú breis is 40% de na hathbhreithnithe cóid go léir ar fud eagraíochta dhá chéad duine, míchothrom nár thomhais aon duine go díreach go dtí gur tarraingíodh sonraí ualaigh na n-athbhreithneoirí. Ba scrogall an bailiúchán seo, mar gur chuir infhaighteacht na n-innealtóirí sin uasteorainn le tréchur athbhreithnithe na heagraíochta iomláine, agus riosca dó amach freisin a léirigh suirbhé rannpháirtíochta ar leithligh (ábhar 3.2). Thug an eagraíocht isteach clár struchtúrtha rothlaithe athbhreithnithe péireáilte le seisiúin dhírithe roinnte eolais, agus laistigh de dhá ráithe bhí an t-ualach athbhreithnithe scaipthe thar ghrúpa i bhfad níos leithne, le feabhas ar am go dtí an chéad athbhreithniú mar iarmhairt dhíreach den scrogall laghdaithe.

**Rialtas.** Shocraigh foireann innealtóireachta údaráis chánach, faoi bhrú chun luas seachadta a fheabhsú, sprioc chun am go dtí an chéad athbhreithniú a leathnú. Laistigh de ráithe amháin, baineadh amach an sprioc, ach fuair iniúchadh cáilíochta ina dhiaidh sin ardú géar in iarratais tarraingthe deisithe lochtanna iar-chumaisc, bailithe in athruithe a ceadaíodh le trácht aonair gairid. Phéireáil réiteach na foirne an sprioc luais le ráille cosanta sainráite cáilíochta, ráta na gceartúchán iar-chumaisc a theastaigh laistigh de choicís ón athbhreithniú, agus d'athoil an fhoireann ar cad a theastaigh ó athbhreithniú substainteach i ndáiríre, ag athbhunú fíorghrinnscrúdaithe agus ag coinneáil formhór an fheabhais luais a tháinig ó shannadh athbhreithnithe níos fearr agus ó mhéideanna iarratas tarraingthe níos lú.

## Cás gnó: spreagadh, ROI, agus TCO

Is é an toradh ar mhéadrachtaí athbhreithnithe dea-bhainistithe seachadadh níos tapúla gan cáilíocht a íobairt, teaglaim neamhchoitianta: déanann formhór na bhfeabhsuithe seachadta luas a mhalartú ar riosca áit éigin, ach feabhsaíonn feabhsuithe ar chéim an athbhreithnithe, iarratais tarraingthe níos lú, dáileadh níos fearr ualaigh, céad fhreagairt níos tapúla, an dá rud ag an am céanna go fírinneach nuair a leantar iad leis an ráille cosanta cáilíochta a mholann an t-ábhar seo. Is tipiciúil an sampla cibearshlándála thuas: d'fheabhsaigh deisiú scrogaill luas fad a d'fheabhsaigh cáilíocht bhunúsach an athbhreithnithe, más rud é, de réir mar a leathnaigh an saineolas níos forleithne.

Is íseal an costas iomlán úinéireachta: tagann formhór na méadrachtaí seo go díreach ó shonraí reatha an ardáin rialaithe leaganacha le híosmhéid ionstraimithe breise, agus cosnaíonn na hathruithe próisis a dtugann siad le fios, rothlú athbhreithnithe, spreagadh iarratas tarraingthe níos lú, disciplín den chuid is mó seachas infheistíocht uirlisithe.

## Frithphatrúin agus gaistí

- **Am go dtí an chéad athbhreithniú a bharrfheabhsú gan ráille cosanta cáilíochta péireáilte:** tugann sé cuireadh do cheadú stampa rubair a sháraíonn cuspóir an athbhreithnithe.
- **Neamhaird a dhéanamh ar bhailiú ualaigh na n-athbhreithneoirí:** cruthaíonn sé scrogall agus riosca dó amach a fhanann dofheicthe go dtí go dtomhaistear é.
- **Caitheamh le comhaireamh atriallta athbhreithnithe mar chárta scór aonair:** is comhartha córais nó cumarsáide níos minice é ná comhartha pearsanta.
- **Glacadh le hiarratais tarraingthe atá mór go leanúnach mar rud dosheachanta:** is féidir formhór na n-athruithe móra a roinnt tuilleadh ná mar a ghlacann foirne leis ar dtús.
- **Doimhneacht aonfhoirmeach athbhreithnithe a chur i bhfeidhm beag beann ar riosca an athraithe:** cuireann sé grinnscrúdú amú ar athruithe ísealriosca fad a d'fhéadfadh sé tearc-ghrinnscrúdú a dhéanamh ar chinn ardriosca.
- **Luas athbhreithnithe a thomhas ach gan seiceáil riamh ar thit an fíorghrinnscrúdú in éineacht leis:** an bealach aonair is coitianta a gcluicheáiltear an teaghlach méadrachtaí seo gan rún.

## Samhail aibíochta

- **Leibhéal 1, Tosú:** Ní rianaítear méadrachtaí athbhreithnithe; tá dáileadh ualaigh na n-athbhreithneoirí agus méid na n-iarratas tarraingthe dofheicthe.
- **Leibhéal 2, Forbairt:** Tá roinnt sonraí luais athbhreithnithe ann ó réamhshocruithe ardáin, ach níl aon ráille cosanta cáilíochta ná bainistíocht ghníomhach ar ualach na n-athbhreithneoirí.
- **Leibhéal 3, Caighdeánú:** Rianaítear am go dtí an chéad athbhreithniú, méid iarratas tarraingthe, agus ualach athbhreithneoirí go comhsheasmhach, le ráille cosanta sainráite cáilíochta péireáilte le feabhsuithe luais.
- **Leibhéal 4, Bainistiú:** Athchothromaítear ualach na n-athbhreithneoirí go gníomhach trí rothlú agus roinnt eolais; fiosraítear patrúin chomhairimh atriallta ar leibhéal an phróisis seachas ar leibhéal an duine aonair.
- **Leibhéal 5, Comheagrú:** Cuireann méadrachtaí céime athbhreithnithe infheistíocht phróisis ar an eolas go díreach, agus is féidir leis an eagraíocht feabhsú comhuaineach a léiriú i luas athbhreithnithe agus i dtorthaí cáilíochta atá nasctha le hathbhreithniú thar thréimhse leanúnach.

## Smaointe le plé

1. Cad é ár n-airmheán reatha ama go dtí an chéad athbhreithniú, agus cá dtéann an t-am sin i ndáiríre?
2. An bhfuil ár n-ualach athbhreithnithe bailithe ar líon beag daoine, agus cad é an riosca mura bhfuil duine acu ar fáil?
3. Ar fheabhsaíomar luas athbhreithnithe riamh ar chostas an fhíorghrinnscrúdaithe, fiú gan rún?
4. Cad é ár meánmhéid iarratais tarraingthe, agus cé mhéad níos lú a d'fhéadfadh formhór na n-athruithe a bheith go réalaíoch?
5. An gcaithimid le comhaireamh ard atriallta athbhreithnithe mar chomhartha córais nó mar bhreithiúnas aonair?

## Príomhphointí

- Is é an **t-am go dtí an chéad athbhreithniú** an luamhán aonair is mó de ghnáth laistigh den chéim athbhreithnithe, níos mó ná fad an chomhrá athbhreithnithe féin.
- Feabhsaíonn **iarratais tarraingthe níos lú** luas agus cúramacht an athbhreithnithe ag an am céanna.
- Is coitianta **míchothrom ualaigh na n-athbhreithneoirí** agus bíonn sé dofheicthe de ghnáth gan tomhas díreach; cruthaíonn sé scrogall agus riosca dó amach.
- Péireáil gach méadrach luais athbhreithnithe le **ráille cosanta cáilíochta** sainráite chun an riosca cluicheála stampa rubair a ghabháil, a bhfuil an teaghlach méadrachtaí seo an-tugtha dó.
- Úsáid **comhaireamh atriallta athbhreithnithe** chun frithchuimilt ar leibhéal an chórais a dhiagnóisiú, ní chun breithiúnas a thabhairt ar údair nó athbhreithneoirí aonair.

## Tagairtí agus tuilleadh léitheoireachta

- *Accelerate: The Science of Lean Software and DevOps*, le Nicole Forsgren, Jez Humble, agus Gene Kim (cleachtais athbhreithnithe cóid agus a ngaol le feidhmíocht seachadta).
- Taighde *Modern Code Review* le Alberto Bacchelli agus Christian Bird (staidéar eimpíreach ar chleachtais athbhreithnithe cóid ag scála).
- *Peer Reviews in Software: A Practical Guide*, le Karl E. Wiegers (dearadh próisis athbhreithnithe agus a chomhbhabhtáil).
- *The Principles of Product Development Flow*, le Donald G. Reinertsen (réasúnaíocht méide baisce curtha i bhfeidhm ar mhéid iarratas tarraingthe).
