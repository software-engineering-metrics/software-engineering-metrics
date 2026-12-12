# Eżempju: speċifikazzjoni ta' dashboard għal dashboard tal-metriki tal-konsenja

Speċifikazzjoni maħduma ta' dashboard, skont is-[suġġett 8.1, Id-disinn ta' dashboard tal-metriki tal-inġinerija](../chapters/08-01-id-disinn-ta-dashboard.md). L-iskop huwa l-forma: udjenza msemmija, numru żgħir ta' tiles, standard ta' viżwalizzazzjoni onest, u kadenza tal-aġġornament iddikjarata.

## Udjenza

Il-mexxejja tal-inġinerija u t-tim tal-pjattaforma, riveduta fir-reviżjoni tal-konsenja kull ġimagħtejn. Mhux maħsuba għall-evalwazzjoni tal-prestazzjoni individwali.

## Tiles (fl-ordni tal-wiri)

1. **Deployment frequency**, l-aħħar 4 ġimgħat, skont it-tim. Ċart tal-linji, gruppi ta' ġimgħa, l-assi jibda minn żero.
2. **Lead time for changes**, medjan u d-90 perċentil, l-aħħar 4 ġimgħat. Ċart tal-vireg biż-żewġ serje murija, mhux biss il-medjan.
3. **Change failure rate**, l-aħħar 4 ġimgħat, bid-definizzjoni miftiehma tat-tim ta' "falliment" marbuta mit-tile.
4. **Ħin ta' rkupru minn deployment fallut**, medjan, l-aħħar 4 ġimgħat.
5. **Baġit tal-iżbalji li fadal**, il-kwart kurrenti, għal kull servizz, bħala perċentwal.

## Regoli ta' viżwalizzazzjoni

- Kull ċart ta' tendenza turi mill-inqas tmien punti tad-data, qatt snapshot waħdieni.
- L-assi jibdew minn żero sakemm ma tiġix dokumentata eċċezzjoni ddikjarata fuq it-tile.
- Id-deployments, l-inċidenti, u l-festi jiġu annotati fuq il-kronoloġija sabiex qarrej ikun jista' jgħaraf bidla reali minn ħoss.
- L-ebda assi doppju, l-ebda effetti 3-D, l-ebda firxiet ta' dati magħżula apposta.

## Kadenza tal-aġġornament

It-tiles li joriġinaw mill-pipeline (deployment frequency, lead time) jiġu aġġornati kull siegħa. It-tiles li joriġinaw mill-inċidenti (change failure rate, ħin ta' rkupru) jiġu aġġornati meta jingħalaq il-postmortem. Id-dashboard jiddikjara l-ħin tiegħu stess tal-aħħar aġġornament.

## X'dan id-dashboard jeskludi deliberatament

L-għadd ta' commits individwali, l-għadd ta' pull requests individwali, u l-linji ta' kodiċi. Dawn huma metriki tal-attività bi storja dokumentata tajjeb li jiġu mmanipulati u li jkejlu l-isforz minflok ir-riżultat (suġġett 3.4).
