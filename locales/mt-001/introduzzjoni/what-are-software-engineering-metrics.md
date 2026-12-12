# X'inhuma l-metriki tal-inġinerija tas-softwer?

[Il-metriki tal-inġinerija tas-softwer](https://en.wikipedia.org/wiki/Software_metric) huma kejlijiet kwantitattivi użati biex jevalwaw, isegwu, u jtejbu l-kwalità, l-effiċjenza, u l-impatt tal-proċessi, il-prodotti, u t-timijiet tal-iżvilupp tas-softwer. Magħmula sew, jaġixxu bħala għodod dijanjostiċi sistemiċi: jiżvelaw ostakli operattivi, jiġġustifikaw ir-rimedju tad-dejn tekniku, u jallinjaw l-attività tal-inġinerija ma' riżultati konkreti tan-negozju. Magħmula ħażin, jgħawġu l-imġiba, jagħmlu ħsara lill-fiduċja, u jippremjaw eżattament l-affarijiet żbaljati.

Dan il-ktieb jeżisti għax il-biċċa l-kbira tat-timijiet jilħqu għall-metriki qabel ma jkunu ddeċidew *għalxiex* qiegħda metrika. Dashboard jimtela b'kulma huwa faċli biex jingħadd, tim tat-tmexxija jibda jistaqsi "dan in-numru tela' jew niżel," u fi żmien kwart it-tim qed jottimizza n-numru minflok ir-riżultat li kien maħsub li jirrappreżenta. Dak il-falliment għandu isem, il-[liġi ta' Goodhart](https://en.wikipedia.org/wiki/Goodhart%27s_law): meta kejl isir mira, ma jibqax kejl tajjeb. Kull suġġett f'dan il-ktieb huwa miktub b'dik il-liġi wieqfa warajh.

## Iż-żewġ oqfsa fundamentali

L-industrija fil-biċċa l-kbira kkonverġiet fuq żewġ oqfsa appoġġati mir-riċerka għall-kejl tal-konsenja tal-inġinerija u s-saħħa tat-tim.

**[Il-metriki DORA](https://dora.dev/guides/dora-metrics/)** (mill-programm DevOps Research and Assessment) ikejlu l-fluss ta' produzzjoni u l-istabbiltà tas-sistema: deployment frequency, lead time for changes, change failure rate, u failed deployment recovery time. Il-Parti 2 ta' dan il-ktieb tkopri l-erbgħa f'suġġett ta' referenza ddedikat, flimkien mal-Flow Framework li tuża biex torganizza l-metriki tal-konsenja u l-fluss b'mod usa', għax DORA tkejjel tajjeb il-mekkaniżmu tal-pipeline iżda ma tgħid xejn dwar x'tip ta' valur qed jgħaddi mill-pipeline.

**Il-[qafas SPACE](https://queue.acm.org/detail.cfm?id=3454124)**, maħluq minn riċerkaturi f'Microsoft, GitHub, u l-University of Victoria, jibbilanċja l-fluss ta' produzzjoni mhux ipproċessat mal-esperjenza tal-iżviluppatur fuq ħames dimensjonijiet: sodisfazzjon u benesseri, prestazzjoni, attività, komunikazzjoni u kollaborazzjoni, u effiċjenza u fluss. Il-Parti 3 tkopriha fil-fond.

Lil hinn minn dawn iż-żewġ oqfsa, it-timijiet isegwu metriki lokalizzati miġbura skont id-dominju: metriki tal-kodiċi u tal-kwalità (Parti 4), metriki tal-prodott u tan-negozju (Parti 5), u metriki tal-affidabbiltà, l-operazzjonijiet, u s-sigurtà (Parti 6). Il-Parti 7 tindirizza bidla li diġà għaddejja: l-għodda tal-AI ġenerattiva għamlu l-output tal-kodiċi mhux ipproċessat kważi b'xejn, li jfisser li bosta metriki li din l-industrija serrħet fuqhom għal deċennju ma għadhomx ifissru dak li kienu jfissru.

## Għal min huwa

L-udjenza primarja huma n-nies li jagħżlu x'tim ikejjel u għaliex: il-mexxejja tal-inġinerija, l-inġiniera staff u prinċipali, it-timijiet tal-pjattaforma u DevOps, u l-maniġers tal-programm u tal-prodott li qed jibnu dashboard jew scorecard tal-metriki għall-ewwel darba, jew qed isewwu wieħed li beda jgħawweġ l-imġiba. L-udjenza sekondarja hija kwalunkwe inġinier li jrid jifhem għaliex l-organizzazzjoni tagħhom issegwi dak li ssegwi, u kif jirreżisti meta metrika tiġi użata ħażin.

## Kif taqrah

Ibda minn hawn, imbagħad aqra l-[introduzzjoni](introduction.md) biex tara kif inhu organizzat il-ktieb, jew aqbeż direttament għall-[werrej](table-of-contents.md). Kull suġġett joqgħod waħdu: jiddikjara l-prinċipji tiegħu l-ewwel, jagħti rakkomandazzjonijiet konkreti, isemmi kif il-metrika li jkopri tiġi mmanipulata, u jispiċċa b'mudell ta' maturità, mistoqsijiet għad-diskussjoni, u referenzi. M'għandekx bżonn taqra l-ktieb minn qoxra sa qoxra biex tużah.
