# 4.5 Tomhas an fhiachais theicniúil

## Forbhreathnú agus spreagadh

Cuireann **[fiachas teicniúil](https://en.wikipedia.org/wiki/Technical_debt)**, meafar a chum Ward Cunningham, síos ar chostas carntha aicearraí san am atá thart, cinntí áisiúla a sheol rud éigin níos luaithe ach a d'fhág an bonn cóid níos deacra a athrú ina dhiaidh sin, ar an mbealach céanna a ligeann fiachas airgeadais duit airgead a chaitheamh anois ar chostas úis níos déanaí. Tá roinnt fiachais theicniúil ag gach bonn cóid, agus ní teip é sin go huathoibríoch; is é fíorluach an mheafair go bhfrámaíonn sé fiachas mar chomhbhabhtáil inbhainistithe seachas mar rún náireach nó mar ualach buan, dosheachanta. Is é ábhar an ábhair seo an chomhbhabhtáil sin a dhéanamh infheicthe agus inbhainistithe trí thomhas, seachas í a fhágáil mar imní dhoiléir, a chuirtear ar an méar fhada go síoraí, a mhothaíonn gach innealtóir ach nach féidir le haon duine gníomhú uirthi le fianaise.

Tugann na hábhair roimh an gceann seo, castacht (4.1), clúdach (4.2), corraíl agus pointí teo (4.3), agus anailís statach (4.4), gné amháin den fhiachas teicniúil chun solais, gach ceann díobh. Is é jab an ábhair seo an sintéis: na comharthaí ar leith sin a chasadh, móide míreanna nach nochtann riamh in aon scanadh uathoibrithe (aicearra ailtireachta gan doiciméadú, aistriú a cuireadh siar d'aon ghnó), ina riaráiste aonair, curtha in ord tosaíochta, infheicthe a théann in iomaíocht go cothrom le hobair ghnéithe ar infheistíocht, seachas an iomaíocht sin a chailleadh de réir réamhshocraithe díreach toisc nach bhfuil méadrach ceangailte leis ná abhcóide aige i gcruinnithe pleanála.

D'fhoirne móra, carnann fiachas teicniúil gan bhainistiú ar bhealach atá fíor-chontúirteach agus éasca a mheas faoi bhun a mhéide: déanann gach aicearra nua an chéad athrú eile rud beag níos deacra, rud a chruthaíonn brú le haghaidh tuilleadh aicearraí, a charnann tuilleadh fós. Tá eagraíochtaí fiontair agus rialtais a chothaíonn córais thar mhórán blianta nochta go háirithe don éifeacht charnach seo, agus is é príomh-mholadh an ábhair seo, riaráiste fiachais infheicthe, cainníochtaithe, curtha in ord tosaíochta, an mheicníocht a ligeann d'eagraíocht an chomhbhabhtáil a bhainistiú i ndáiríre d'aon ghnó seachas sleamhnú isteach i ngéarchéim.

## Príomhphrionsabail

- **Is meafar d'aon ghnó é an fiachas teicniúil ar chomhbhabhtáil inbhainistithe, ní rún náireach.** Is cinneadh réasúnta gnó é roinnt fiachais, a ghlactar air go feasach.
- **Cailleann fiachas gan tomhas an iomaíocht tosaíochta in aghaidh obair ghnéithe de réir réamhshocraithe,** ní toisc go bhfuil níos lú tábhachta leis, ach toisc nach bhfuil abhcóide infheicthe aige.
- **Cainníochtaigh fiachas i dtéarmaí ar féidir le lucht déanta cinntí a mheá: costas na deisithe in aghaidh costas a iompartha.** Is annamh a théann éileamh doiléir "tá an cód messy" in iomaíocht go maith le hiarratas nithiúil gnéithe.
- **Carnann fiachas.** Déanann gach aicearra nua athruithe amach anseo rud beag níos deacra, agus luathaíonn an éifeacht sin má fhágtar gan bhainistiú í.
- **Níor cheart gach fiachas a íoc.** Is fiú cuid a iompar go deo má sháraíonn costas na deisithe an costas a bhaineann le maireachtáil leis.

## Moltaí

### Tóg riaráiste fiachais theicniúil infheicthe, aonair

Comhdhlúthaigh na comharthaí ó ábhair níos luaithe na coda seo, asluiteoirí castachta, réimsí le ráta íseal marfa mutation, pointí teo, torthaí anailíse staitigh gan réiteach, in éineacht le míreanna fiachais nach féidir ach le duine a aithint (aicearra ailtireachta, uasghrádú spleáchais a cuireadh siar, réiteach sealadach gan doiciméadú), ina riaráiste infheicthe amháin, rianaithe leis an déine agus an infheictheacht chéanna le do riaráiste gnéithe. Níl fiachas nach gcónaíonn ach i gcuimhne innealtóirí aonair nó i dtráchtanna cóid scaipthe ann go héifeachtach chun críocha tosaíochta.

### Cainníochtaigh costas gach míre fiachais agus a chostas iompartha

I gcás gach míre, meas dhá fhigiúr: an costas chun í a dheisiú (am innealtóireachta, riosca na deisithe féin) agus an costas a bhaineann léi a iompar gan deisiú (cé mhéad níos moille a théann obair ghaolmhar, cé mhéad riosca breise lochtanna a iompraíonn sí, cé mhéad a bhacann sí obair eile). Tugann an frámú seo, a fhaightear ar iasacht go díreach ó loighic an mheafair fiachais airgeadais féin, bunús fíor do lucht déanta cinntí le comparáid a dhéanamh le costas agus luach ionchais na hoibre gnéithe, seachas gearán teibí, gan chainníochtú.

### Cuir in ord tosaíochta de réir tionchair, ní aoise ná an abhcóide is airde

Rangaigh míreanna fiachais de réir a dteaglama de chostas iompartha agus cé chomh minic a leagtar lámh ar an gcód atá buailte (tá sonraí corraíola ábhar 4.3 úsáideach go díreach anseo): tá i bhfad níos lú tábhachta le mír i gcúinne den bhonn cóid is annamh a mhodhnaítear, dá mhíthaitneamhaí í, ná le ceann a shuíonn go díreach i gconair d'fhorbartha is gníomhaí. Cuir i gcoinne tosaíocht a thabhairt de réir cén mhír is faide atá ar an riaráiste nó cén t-innealtóir is leanúnaí a dhéanann abhcóideacht di, nach gcomhghaolaíonn ceachtar díobh go hiontaofa le fíorthionchar gnó.

### Leithdháil acmhainn thiomnaithe, chosanta le haghaidh leigheas fiachais

Is gnách go gcailleann riaráiste fiachais a chaithfidh dul in iomaíocht, mír ar mhír, in aghaidh gach iarratais ghnéithe isteach i ngach timthriall pleanála go comhsheasmhach, mar go mbíonn curadh gnó níos soiléire, níos láithrí ag obair ghnéithe de ghnáth. Leithdháil céatadán cosanta d'acmhainn innealtóireachta, is patrún coitianta é áit éigin idir 10% agus 20%, go sonrach le haghaidh leigheas fiachais, arna chinneadh roimh ré seachas a chaibidliú as an nua gach sprint, ionas go dtarlóidh íoc fiachais mar ghnáthchúrsa seachas ach amháin i ndiaidh géarchéime.

### Glac le roinnt fiachais mar bhuan, agus abair go sainráite é

Ní bhaineann gach mír le plean gníomhach leighis. San áit a sáraíonn an costas chun mír a dheisiú go fírinneach an costas a bhaineann léi a iompar go deo, go háirithe do chód i gcóras cobhsaí, is annamh a leagtar lámh air, atá le dul ar scor go luath, doiciméadaigh an cinneadh sin go sainráite agus bog an mhír go catagóir atá íslithe tosaíochta d'aon ghnó seachas ligean di suí go deo ar riaráiste gníomhach áit a dtugann a láithreacht leanúnach le tuiscint go ciúin go ndéanfar obair nach ndéanfar choíche.

## Comhbhabhtáil: buntáistí agus míbhuntáistí

| Cur chuige | Buntáistí | Míbhuntáistí |
| --- | --- | --- |
| Gan rianú foirmiúil fiachais | Gan forchostas | Cailleann fiachas an iomaíocht tosaíochta de réir réamhshocraithe; carnann sé go dofheicthe |
| Feasacht neamhfhoirmiúil, ad hoc ar fhiachas | Forchostas íseal, roinnt infheictheachta | Neamhchomhsheasmhach; braitheann ar chuimhne agus abhcóideacht aonair |
| Riaráiste fiachais foirmiúil, cainníochtaithe | Téann in iomaíocht go cothrom ar infheistíocht; cumasaíonn comhbhabhtálacha eolasacha | Teastaíonn cothabháil leanúnach agus disciplín cainníochtaithe |
| Acmhainn leighis chosanta, thiomnaithe | Cinntíonn go dtarlaíonn íoc go comhsheasmhach, ní go frithghníomhach amháin | Laghdaíonn an acmhainn atá ar fáil d'obair ghnéithe sa ghearrthéarma |

Is í an phríomhtheannas **brú seachadta láithreach in aghaidh inchothaitheacht fhadtéarmach**. Bíonn curadh gnó níos soiléire, níos láithrí beagnach i gcónaí ag obair ghnéithe ná ag leigheas fiachais, rud a chruthaíonn brú struchtúrach ar fhiachas chun gach cinneadh tosaíochta aonair a chailleadh fiú nuair is ard a chostas carnach. Réitigh an teannas trí leigheas fiachais a bhaint amach as an iomaíocht mír ar mhír ar fad trí acmhainn chosanta, réamhleithdháilte, ionas go ndéanfar an chomhbhabhtáil a chinneadh d'aon ghnó agus roimh ré seachas í a athphlé, agus de ghnáth a chailleadh, i ngach timthriall pleanála aonair.

## Ceisteanna le plé le d'fhoireann

1. **An bhfuil riaráiste fiachais theicniúil aonair, infheicthe againn, nó an gcónaíonn feasacht fiachais den chuid is mó i gcloigne innealtóirí aonair?** Más é an dara freagra an ceann macánta, is é sin an bhearna aonair is mó a mholann an t-ábhar seo a dhúnadh ar dtús.

2. **Maidir lenár bpríomh-mhír fiachais, an bhféadfaimis a costas deisithe agus a costas iompartha a lua i dtéarmaí atá sonrach go leor le comparáid chothrom a dhéanamh le hiarratas gnéithe?** Mura féidir, cleachtaigí an cainníochtú seo le chéile mar chleachtadh grúpa ag úsáid míre fíor, reatha.

3. **Cén céatadán dár n-acmhainn innealtóireachta a théann i ndáiríre i dtreo leigheas fiachais, agus ar cinneadh an céatadán sin d'aon ghnó nó an tarlaíonn sé a bheith ina chibé rud a mhaireann tar éis obair ghnéithe a leithdháileadh?** Féachaigí ar bhur spreanna iarbhír le déanaí agus ríomhaigí an fíoruimhir seachas brath ar thuiscint.

4. **An bhfuil ár riaráiste fiachais curtha in ord tosaíochta de réir fíorthionchair ghnó, nó de réir cén mhír a ardaíodh is leanúnaí nó is faide atá ann?** Déanaigí cros-tagairt idir bhur dtosaíocht reatha agus sonraí corraíola (ábhar 4.3) agus féachaigí an ailíníonn an dá cheann.

5. **Cad iad na míreanna fiachais ar cheart dúinn glacadh leo go sainráite mar bhuan, seachas ligean dóibh suí go deo ar riaráiste gníomhach?** Aithin mír fíor amháin ar a laghad ina sáraíonn costas na deisithe go fírinneach an costas iompartha, agus pléigí í a bhogadh go stádas atá íslithe tosaíochta go sainráite.

6. **Conas a d'athraigh ár riaráiste fiachais thar an mbliain seo caite, ag fás, ag crapadh, nó ag fanacht cothrom, agus an meaitseálann an treocht sin ár dtuiscint?** Rianaigh é seo thar am seachas féachaint go deo ar phointe ama aonair amháin; is minic gur eolasaí an treocht ná an méid absalóideach tráth ar bith.

## Lionsa na hearnála

**Gnólacht nuathionscanta.** Is minic gur straitéis réasúnta é fiachas d'aon ghnó, eolasach ag an gcéim seo: seoladh go tapa chun hipitéis a bhailíochtú, le plean soiléir chun filleadh ar aicearraí sonracha má chruthaíonn an táirge é féin, is comhbhabhtáil dhlisteanach é, ní teip. Is é an riosca an rianú a chailleadh ar cé na haicearraí a bhí d'aon ghnó agus inchúlaithe i gcomparáid leo siúd a d'éirigh ina ndliteanais bhuana, gan scrúdú go ciúin de réir mar a fhásann an bonn cóid.

**Gnó beag.** Is gnách gur leor liosta simplí, comhroinnte, fiú ceann neamhfhoirmiúil, a ainmníonn bhur n-aicearraí aitheanta agus a gcostas garbh deisithe ag an scála seo. Is é an príomhdhisciplín is fiú a ghlacadh athchuairt thréimhsiúil a thabhairt ar an liosta sin seachas ligean dó carnadh go ciúin agus a bheith dofheicthe trí chur amach.

**Fiontar.** Is mó an tábhacht atá le hacmhainn leighis chosanta, réamhleithdháilte anseo, mar go bhfabhraíonn an iomaíocht tosaíochta aonair idir fiachas agus obair ghnéithe gnéithe go hiontaofa trasna dosaenacha foirne ag an am céanna gan frithmheáchan struchtúrach. Caighdeánaigí cleachtas cainníochtaithe fiachais ar fud na heagraíochta ionas gur féidir míreanna fiachais a chur i gcomparáid go cothrom trasna foirne le haghaidh cinntí infheistíochta ar leibhéal punainne.

**Rialtas.** Carnann córais fhadsaolacha fiachas thar blianta nó deicheanna de bhlianta d'athruithe incriminteacha riachtanas, atá réasúnta ina n-aonar, go minic gan aon rianú foirmiúil fiachais ar chor ar bith go dtí go gcuireann géarchéim iallach an cheist a ardú. Is uirlis fíor-áititheach é riaráiste fiachais cainníochtaithe, infheicthe chun buiséad nuachóirithe a chosaint do chomhlachtaí maoirseachta, mar go n-iompaíonn sé éileamh doiléir "tá an córas sean" ina chás sonrach, costáilte d'infheistíocht.

## Samplaí

**Fiontar.** Bhí breis is deich mbliana de fhiachas teicniúil a aithníodh go neamhfhoirmiúil ach nár rianaíodh go foirmiúil riamh carnaithe ag ardán billeála cuideachta teileachumarsáide, agus innealtóirí ag lua go rialta "tá an t-inneall billeála ina phraiseach" i siarghabhálacha gan aon ghníomh leantach. D'éiligh stiúrthóir nua innealtóireachta ar gach foireann riaráiste fiachais cainníochtaithe a thógáil, ag meas costas deisithe agus costas iompartha gach míre, agus leithdháil sé 15% socraithe d'acmhainn innealtóireachta do leigheas fiachais as sin amach. Laistigh de bhliain, bhí na cúig mhír ab airde costas iompartha, a bhí ina gcodán beag den riaráiste iomlán de réir comhairimh, réitithe, agus d'fheabhsaigh an ráta teipe athraithe (ábhar 2.10) d'imlonnuithe a bhain le billeáil go hintomhaiste, ag léiriú an tionchair dhíréireach a bhaineann le díriú ar na míreanna is airde costas iompartha ar dtús seachas oibriú tríd an riaráiste in ord treallach.

**Rialtas.** Ní dhearnadh measúnú foirmiúil fiachais riamh ar chóras lárnach próiseála sonraí gníomhaireachta staidrimh náisiúnta, a tógadh breis is fiche bliain roimhe, d'ainneoin go raibh sé aitheanta go forleathan go neamhfhoirmiúil i measc na foirne go raibh codanna suntasacha leochaileach agus gur beag a tuigeadh iad. Tháirg measúnú struchtúrtha fiachais, a chomhcheangail torthaí anailíse staitigh, sonraí pointí teo, agus agallaimh leis na beagán innealtóirí a bhí fágtha a thuig na comhpháirteanna ba shine, riaráiste cainníochtaithe, curtha in ord tosaíochta a thacaigh go díreach le hiarratas ilbhliantúil buiséid nuachóirithe. Go criticiúil, d'aithin an measúnú go sainráite freisin roinnt comhpháirteanna oidhreachta cobhsaí, is annamh a leagtar lámh orthu, mar chinn a bhí réasúnta a fhágáil gan athrú, ag seachaint athscríobh iomlán córais nach raibh gá leis chomh leathan sin agus costasach, ar son infheistíocht spriocdhírithe sna réimsí sonracha a léirigh na sonraí a raibh an costas leanúnach ab airde orthu.

## Cás gnó: spreagadh, ROI, agus TCO

Is é an toradh ar fhiachas teicniúil a bhainistiú d'aon ghnó costas carnach a sheachaint: déanann gach aicearra gan aghaidh athruithe amach anseo rud beag níos deacra, agus luathaíonn an éifeacht sin gan idirghabháil, ag táirgeadh sa deireadh bonn cóid chomh leochaileach sin go n-éiríonn fiú athruithe simplí mall agus rioscúil. Léiríonn an sampla teileachumarsáide thuas an toradh go nithiúil: tháirg díriú ar líon beag de na míreanna is airde costas iompartha feabhas intomhaiste seachadta agus cáilíochta, díréireach leis an gcodán measartha den riaráiste iomlán a bhí iontu.

Is é an costas iomlán úinéireachta an acmhainn chosanta a leithdháiltear ar leigheas, 10% go 20% d'am innealtóireachta de ghnáth, atá ina fíorchostas infheicthe a théann in iomaíocht le treoluas gnéithe sa ghearrthéarma. Is fiú an costas sin a íoc mar go gcosnaíonn an rogha eile, fiachas gan bhainistiú, carnach, i bhfad níos mó sa deireadh i seachadadh moillithe agus rátaí lochtanna ardaithe trasna an bhoinn chóid ar fad, ní díreach sna míreanna sonracha a fágadh gan aghaidh a thabhairt orthu.

## Frithphatrúin agus gaistí

- **Gan riaráiste fiachais infheicthe, rianaithe:** cailleann fiachas an iomaíocht tosaíochta de réir réamhshocraithe agus carnann sé go dofheicthe.
- **Éilimh dhoiléire, gan chainníochtú faoi fhiachas:** is annamh a théann siad in iomaíocht go maith le hiarratais nithiúla, chainníochtaithe ghnéithe sa phleanáil.
- **Fiachas a chur in ord tosaíochta de réir aoise nó toirt abhcóideachta seachas tionchair:** míthreoraíonn sé acmhainn theoranta leighis.
- **Gan acmhainn chosanta le haghaidh leighis:** ní tharlaíonn íoc fiachais ach go frithghníomhach, tar éis géarchéime, seachas mar ghnáthchleachtas d'aon ghnó.
- **Caitheamh leis an bhfiachas go léir mar rud chomh fiúntach céanna a dheisiú:** cuireann sé iarracht amú ar mhíreanna ísealtionchair fad a fhanann míreanna ardchostais iompartha gan aghaidh a thabhairt orthu.
- **Ligean d'fhiachas suí go deo ar riaráiste gníomhach gan cinneadh riamh go bhfuil sé buan:** tugann sé le tuiscint go ndéanfar obair amach anseo nach ndéanfar choíche agus cuireann sé truflais ar an bhfíorthosaíocht.

## Samhail aibíochta

- **Leibhéal 1, Tosú:** Pléitear fiachas teicniúil go neamhfhoirmiúil, gan riaráiste rianaithe ná cainníochtú; cailleann sé go comhsheasmhach in aghaidh obair ghnéithe.
- **Leibhéal 2, Forbairt:** Rianaíonn roinnt foirne fiachas go neamhfhoirmiúil, ach níl cainníochtú comhsheasmhach, infheictheacht tras-fhoirne, ná acmhainn chosanta leighis ann.
- **Leibhéal 3, Caighdeánú:** Tá riaráiste fiachais infheicthe, cainníochtaithe ar fud na heagraíochta, le hacmhainn chosanta leighis leithdháilte go comhsheasmhach.
- **Leibhéal 4, Bainistiú:** Cuirtear míreanna fiachais in ord tosaíochta de réir tionchair thomhaiste (costas iompartha in éineacht le corraíl), agus doiciméadaítear fiachas a nglactar leis go buan go sainráite seachas é a fhágáil débhríoch.
- **Leibhéal 5, Comheagrú:** Is féidir leis an eagraíocht feabhsuithe sonracha, intomhaiste seachadta nó cáilíochta a rianaíodh chuig leigheas fiachais spriocdhírithe a léiriú, agus is gnáthionchur iontaofa é bainistiú fiachais i gcinntí infheistíochta innealtóireachta taobh le hobair ghnéithe.

## Smaointe le plé

1. Cad é an mhír fiachais aonair is airde costas iompartha againn faoi láthair, agus an bhféadfaimis í a chainníochtú?
2. Cén céatadán dár n-acmhainn a théann chuig leigheas fiachais inniu i ndáiríre?
3. Cén mhír fiachais ar cheart dúinn glacadh léi go sainráite mar bhuan seachas í a fhágáil débhríoch ar ár riaráiste?
4. Ar fhás, ar chrap, nó ar fhan ár riaráiste fiachais cothrom thar an mbliain seo caite?
5. Cad a nochtfadh measúnú cainníochtaithe fiachais atá á chailleadh ag ár bhfeasacht neamhfhoirmiúil reatha?

## Príomhphointí

- Is **comhbhabhtáil inbhainistithe, ní rún náireach** an fiachas teicniúil; cainníochtaigh é seachas é a fhágáil mar imní dhoiléir a chuirtear ar an méar fhada go síoraí.
- **Cainníochtaigh costas na deisithe in aghaidh costas an iompartha** do gach mír ionas go rachaidh sí in iomaíocht go cothrom le hobair ghnéithe.
- **Cuir in ord tosaíochta de réir tionchair** (costas iompartha in éineacht le corraíl), ní de réir aoise ná toirt abhcóideachta.
- Leithdháil **acmhainn leighis chosanta, thiomnaithe**, arna cinneadh roimh ré, ós rud é go gcailleann fiachas go hiontaofa an iomaíocht mír ar mhír in aghaidh obair ghnéithe ar shlí eile.
- **Glac go sainráite le roinnt fiachais mar bhuan** san áit a sáraíonn costas na deisithe an costas iompartha, seachas é a fhágáil débhríoch ar riaráiste gníomhach.

## Tagairtí agus tuilleadh léitheoireachta

- Cunningham, Ward, "The WyCash Portfolio Management System" (tuarascáil taithí OOPSLA, 1992): bunús mheafar an fhiachais theicniúil.
- *Managing Technical Debt: Reducing Friction in Software Development*, le Philippe Kruchten, Robert Nord, agus Ipek Ozkaya (plé cuimsitheach ar thomhas agus bainistiú fiachais theicniúil).
- *Refactoring: Improving the Design of Existing Code*, le Martin Fowler (na teicnící leighis a dtarraingíonn riaráiste fiachais orthu sa deireadh).
- *Your Code as a Crime Scene*, le Adam Tornhill (anailís ar phointí teo mar ionchur i dtosaíocht fiachais, ábhar 4.3).
