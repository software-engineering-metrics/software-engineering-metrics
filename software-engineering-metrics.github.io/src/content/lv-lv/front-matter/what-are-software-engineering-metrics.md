# Kas ir programmatūras inženierijas metrikas?

[Programmatūras inženierijas metrikas](https://en.wikipedia.org/wiki/Software_metric) ir kvantitatīvi mēri, ko izmanto, lai novērtētu, izsekotu un uzlabotu programmatūras izstrādes procesu, produktu un komandu kvalitāti, efektivitāti un ietekmi. Labi izmantotas, tās darbojas kā sistēmiski diagnostikas rīki: tās atklāj operacionālos vājos posmus, pamato tehniskā parāda novēršanu un saskaņo inženierijas aktivitāti ar konkrētiem biznesa rezultātiem. Slikti izmantotas, tās kropļo uzvedību, grauj uzticību un apbalvo tieši nepareizās lietas.

Šī grāmata pastāv tāpēc, ka lielākā daļa komandu sniedzas pēc metrikām, pirms ir izlēmušas, kam metrika ir *paredzēta*. Informācijas panelis piepildās ar visu, ko ir viegli saskaitīt, vadības komanda sāk jautāt „vai šis skaitlis ir uz augšu vai uz leju“, un ceturkšņa laikā komanda optimizē skaitli, nevis rezultātu, ko tas bija paredzēts attēlot. Šai kļūmei ir nosaukums, [Goodharta likums](https://en.wikipedia.org/wiki/Goodhart%27s_law): kad mērs kļūst par mērķi, tas pārstāj būt labs mērs. Katra šīs grāmatas tēma ir rakstīta, šim likumam stāvot aiz muguras.

## Divi pamatietvari

Nozare lielā mērā ir vienojusies par diviem uz pētījumiem balstītiem ietvariem inženierijas piegādes un komandas veselības mērīšanai.

**[DORA metrikas](https://dora.dev/guides/dora-metrics/)** (no DevOps Research and Assessment programmas) mēra sistēmas caurlaidību un stabilitāti: izvietošanas biežumu, izmaiņu izpildes laiku, izmaiņu kļūmju īpatsvaru un neveiksmīgas izvietošanas atkopšanas laiku. Šīs grāmatas 2. daļa aptver visas četras īpašā atsauces tēmā, līdzās Flow Framework plūsmas sistēmai, ko tā izmanto, lai plašāk organizētu piegādes un plūsmas metrikas, jo DORA labi mēra cauruļvada mehāniku, bet neko nesaka par to, kāda veida vērtība pa cauruļvadu virzās.

**[SPACE ietvars](https://queue.acm.org/detail.cfm?id=3454124)**, ko radīja pētnieki no Microsoft, GitHub un Viktorijas Universitātes, līdzsvaro neapstrādātu caurlaidību ar izstrādātāju pieredzi piecās dimensijās: apmierinātība un labsajūta, sniegums, aktivitāte, komunikācija un sadarbība, kā arī efektivitāte un plūsma. 3. daļa to aptver dziļumā.

Papildus šiem diviem ietvariem komandas izseko lokalizētas metrikas, grupētas pa jomām: koda un kvalitātes metrikas (4. daļa), produkta un biznesa metrikas (5. daļa), kā arī uzticamības, operāciju un drošības metrikas (6. daļa). 7. daļa aplūko jau notiekošu nobīdi: ģeneratīvā MI rīki ir padarījuši neapstrādātu koda izvadi gandrīz bezmaksas, kas nozīmē, ka vairākas metrikas, uz kurām nozare ir paļāvusies desmit gadus, vairs nenozīmē to, ko agrāk.

## Kam tā paredzēta

Primārā auditorija ir cilvēki, kas izvēlas, ko komanda mēra un kāpēc: inženierijas vadītāji, vecākie un galvenie inženieri, platformas un DevOps komandas, kā arī programmu un produktu vadītāji, kas pirmo reizi veido metriku informācijas paneli vai rezultātu kartīti vai labo tādu, kas sācis kropļot uzvedību. Sekundārā auditorija ir jebkurš inženieris, kas vēlas saprast, kāpēc viņa organizācija izseko to, ko izseko, un kā pretoties, kad metrika tiek nepareizi izmantota.

## Kā to lasīt

Sāciet šeit, pēc tam izlasiet [ievadu](introduction.md), lai uzzinātu, kā grāmata ir organizēta, vai pārejiet tieši uz [satura rādītāju](table-of-contents.md). Katra tēma stāv pati par sevi: tā vispirms izklāsta savus principus, sniedz konkrētus ieteikumus, nosauc, kā tās aptvertā metrika tiek manipulēta, un beidzas ar brieduma modeli, diskusiju jautājumiem un avotiem. Jums nav jāizlasa grāmata no vāka līdz vākam, lai to izmantotu.
