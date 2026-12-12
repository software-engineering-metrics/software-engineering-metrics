# 4.5 Techninės skolos matavimas

## Apžvalga ir motyvacija

**[Techninė skola](https://en.wikipedia.org/wiki/Technical_debt)**, Ward Cunningham sukurta metafora, apibūdina sukauptą ankstesnių trumpinimų kainą: skubotus sprendimus, kurie leido kažką pristatyti greičiau, bet paliko kodo bazę sunkiau keičiamą vėliau, taip pat, kaip finansinė skola leidžia išleisti pinigus dabar už palūkanų kainą vėliau. Kiekviena kodo bazė neša šiek tiek techninės skolos, ir tai nėra automatiškai nesėkmė; metaforos tikroji vertė yra ta, kad ji įrėmina skolą kaip valdomą kompromisą, o ne kaip gėdingą paslaptį ar neišvengiamą, nuolatinę naštą. Ši tema yra apie to kompromiso padarymą matomu ir valdomu per matavimą, užuot palikus jį kaip neaiškų, nuolat deprioritetizuojamą rūpestį, kurį pajaučia kiekvienas inžinierius, bet niekas negali įrodymais pagrįstai spręsti.

Šią temą ankstesnės temos, sudėtingumas (4.1), padengimas (4.2), kaita ir karštieji taškai (4.3) ir statinė analizė (4.4), kiekviena išryškina vieną techninės skolos aspektą. Šios temos užduotis yra sintezė: paversti tuos atskirus signalus, plius elementus, kurie niekada nepasirodo jokiame automatiniame skenavime (nedokumentuotas architektūrinis trumpinimas, sąmoningai atidėta migracija), į vieną, prioritetizuotą, matomą užsakymų sąrašą, kuris sąžiningai konkuruoja dėl investicijų su funkcijų darbu, o ne pralaimi tą konkurenciją pagal numatytuosius nustatymus vien todėl, kad neturi metrikos ir gynėjo planavimo susitikimuose.

Didelėms komandoms nevaldoma techninė skola kaupiasi taip, kad tai tikrai pavojinga ir lengva nuvertinti: kiekvienas naujas trumpinimas padaro kitą pakeitimą šiek tiek sunkesnį, o tai sukuria spaudimą daugiau trumpinimų, kurie dar labiau kaupiasi. Įmonių ir valdžios organizacijos, prižiūrinčios sistemas daugelį metų, ypač veikiamos šio kaupimosi efekto, o pagrindinė šios temos rekomendacija, matomas, kiekybiškai įvertintas, prioritetizuotas skolos užsakymų sąrašas, yra mechanizmas, leidžiantis organizacijai iš tikrųjų valdyti kompromisą sąmoningai, užuot nuslydus į krizę.

## Pagrindiniai principai

- **Techninė skola yra sąmoninga metafora valdomam kompromisui, o ne gėdinga paslaptis.** Dalis skolos, prisiimtos sąmoningai, yra pagrįstas verslo sprendimas.
- **Neišmatuota skola pagal numatytuosius nustatymus pralaimi prioritetizavimo konkurenciją funkcijų darbui,** ne todėl, kad ji mažiau svarbi, o todėl, kad neturi matomo gynėjo.
- **Įvertinkite skolą kiekybiškai terminais, kuriuos sprendimų priėmėjai gali pasverti: taisymo kaina prieš nešimo kainą.** Neaiškus teiginys „kodas netvarkingas“ retai gerai konkuruoja su konkrečia funkcijos užklausa.
- **Skola kaupiasi.** Kiekvienas naujas trumpinimas daro būsimus pakeitimus šiek tiek sunkesnius, o tas efektas greitėja, jei nevaldomas.
- **Ne visą skolą reikia grąžinti.** Dalį verta nešti neribotą laiką, jei jos ištaisymo kaina viršija gyvenimo su ja kainą.

## Rekomendacijos

### Sukurkite matomą, vieną techninės skolos užsakymų sąrašą

Sujunkite signalus iš šios dalies ankstesnių temų, sudėtingumo išimtis, žemo mutantų nužudymo dažnio sritis, karštuosius taškus, neišspręstus statinės analizės radinius, kartu su skolos elementais, kuriuos gali nustatyti tik žmogus (architektūrinį trumpinimą, atidėtą priklausomybių atnaujinimą, nedokumentuotą apėjimą), į vieną matomą užsakymų sąrašą, sekamą tokiu pat griežtumu ir matomumu kaip jūsų funkcijų užsakymų sąrašas. Skola, gyvenanti tik individualių inžinierių atmintyje ar išsklaidytuose kodo komentaruose, prioritetizavimo tikslais faktiškai neegzistuoja.

### Įvertinkite kiekybiškai kiekvieno skolos elemento kainą ir nešimo kainą

Kiekvienam elementui įvertinkite du skaičius: ištaisymo kainą (inžinerinį laiką, paties taisymo riziką) ir neištaisyto elemento nešimo kainą (kiek lėčiau eina susijęs darbas, kiek papildomos defektų rizikos jis neša, kiek jis blokuoja kitą darbą). Šis įrėminimas, pasiskolintas tiesiogiai iš finansinės skolos metaforos pačios logikos, suteikia sprendimų priėmėjams tikrą pagrindą palyginti su funkcijų darbo kaina ir tikėtina verte, o ne abstraktų, neįvertintą skundą.

### Prioritetizuokite pagal poveikį, o ne amžių ar garsiausią gynėją

Reitinguokite skolos elementus pagal jų nešimo kainos ir to, kaip dažnai paveiktas kodas liečiamas, derinį (4.3 temos kaitos duomenys čia tiesiogiai naudingi): elementas retai keičiamame kodo bazės kampe, kad ir koks nemalonus, svarbus daug mažiau nei tas, kuris stovi tiesiogiai jūsų aktyviausio vystymo kelyje. Atsispirkite prioritetizavimui pagal tai, kuris elementas ilgiausiai buvo užsakymų sąraše ar kuris inžinierius jį nuolat labiausiai gina, nė vienas iš jų patikimai nekoreliuoja su faktiniu verslo poveikiu.

### Skirkite specialų, apsaugotą pajėgumą skolos taisymui

Skolos užsakymų sąrašas, kuris turi konkuruoti elementas po elemento su kiekviena gaunama funkcijos užklausa kiekviename planavimo cikle, linkęs nuosekliai pralaimėti, nes funkcijų darbas paprastai turi aiškesnį, tiesioginį verslo gynėją. Skirkite apsaugotą inžinerinio pajėgumo procentą, įprastas modelis yra kažkur tarp 10 % ir 20 %, būtent skolos taisymui, nuspręstą iš anksto, o ne derinamą iš naujo kiekvieną sprintą, kad skolos grąžinimas vyktų kaip savaime suprantamas dalykas, o ne tik po krizės.

### Priimkite dalį skolos kaip nuolatinę ir sakykite tai aiškiai

Ne kiekvienas elementas priklauso aktyviam taisymo planui. Kur ištaisymo kaina tikrai viršija elemento nešimo neribotą laiką kainą, ypač stabiliam, retai liečiamam, netrukus išjungiamos sistemos kodui, dokumentuokite tą sprendimą aiškiai ir perkelkite elementą į sąmoningai deprioritetizuotą kategoriją, užuot leidę jam neribotą laiką stovėti aktyviame užsakymų sąraše, kur jo tolesnis buvimas tyliai numano darbą, kuris niekada iš tikrųjų neįvyks.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Jokio formalaus skolos sekimo | Jokių pridėtinių sąnaudų | Skola pagal numatytuosius nustatymus pralaimi prioritetizavimo konkurenciją; nematomai kaupiasi |
| Neformalus, ad hoc skolos suvokimas | Mažos pridėtinės sąnaudos, šiek tiek matomumo | Nenuoseklus; remiasi individualia atmintimi ir gynimu |
| Formalus, kiekybiškai įvertintas skolos užsakymų sąrašas | Sąžiningai konkuruoja dėl investicijų; leidžia informuotus kompromisus | Reikalauja nuolatinės priežiūros ir kiekybinio vertinimo disciplinos |
| Apsaugotas, specialus taisymo pajėgumas | Užtikrina, kad grąžinimas vyksta nuosekliai, o ne tik reaktyviai | Trumpuoju laikotarpiu sumažina funkcijų darbui prieinamą pajėgumą |

Pagrindinė įtampa yra **tiesioginis pristatymo spaudimas prieš ilgalaikį prižiūrimumą**. Funkcijų darbas beveik visada turi aiškesnį, tiesioginį verslo gynėją nei skolos taisymas, o tai sukuria struktūrinį spaudimą skolai pralaimėti kiekvieną atskirą prioritetizavimo sprendimą, net kai jos kaupiamoji kaina didelė. Išspręskite įtampą visiškai pašalindami skolos taisymą iš elementas po elemento konkurencijos per apsaugotą, iš anksto paskirtą pajėgumą, kad kompromisas būtų sprendžiamas sąmoningai ir iš anksto, o ne iš naujo ginčijamas, ir dažniausiai pralaimimas, kiekviename planavimo cikle.

## Klausimai aptarti su komanda

1. **Ar turime vieną, matomą techninės skolos užsakymų sąrašą, ar skolos suvokimas daugiausia gyvena individualių inžinierių galvose?** Jei sąžiningas atsakymas yra antrasis, tai vienintelė didžiausia spraga, kurią ši tema rekomenduoja uždaryti pirmiausia.

2. **Mūsų didžiausiam skolos elementui, ar galėtume nurodyti jo ištaisymo kainą ir nešimo kainą pakankamai konkrečiai, kad sąžiningai palygintume su funkcijos užklausa?** Jei ne, pasipraktikuokite šį kiekybinį vertinimą kartu kaip grupės pratimą naudodami tikrą, dabartinį elementą.

3. **Koks inžinerinio pajėgumo procentas iš tikrųjų skiriamas skolos taisymui ir ar tas procentas buvo nuspręstas sąmoningai, ar tai tiesiog tai, kas išlieka po funkcijų darbo paskirstymo?** Pažvelkite į savo faktinius pastarųjų sprintų duomenis ir apskaičiuokite tikrą skaičių, o ne remkitės įspūdžiu.

4. **Ar mūsų skolos užsakymų sąrašas prioritetizuojamas pagal tikrą verslo poveikį, ar pagal tai, kuris elementas keltas nuolat ar ilgiausiai stovėjo?** Palyginkite savo dabartinį prioritetizavimą su kaitos duomenimis (4.3 tema) ir pažiūrėkite, ar jie sutampa.

5. **Kuriuos skolos elementus turėtume aiškiai priimti kaip nuolatinius, užuot leidę jiems neribotą laiką stovėti aktyviame užsakymų sąraše?** Nustatykite bent vieną tikrą elementą, kur ištaisymo kaina tikrai viršija nešimo kainą, ir aptarkite jo perkėlimą į aiškiai deprioritetizuotą būseną.

6. **Kaip mūsų skolos užsakymų sąrašas pasikeitė per pastaruosius metus, augo, mažėjo ar liko plokščias, ir ar ta tendencija atitinka mūsų intuiciją?** Sekite tai laikui bėgant, o ne tik žiūrėkite į vieną momentinę nuotrauką; tendencija dažnai informatyvesnė už absoliutų dydį bet kuriuo momentu.

## Sektorių perspektyva

**Startuolis.** Sąmoninga, informuota skola šiame etape dažnai yra pagrįsta strategija: greitas pristatymas hipotezei patvirtinti, su aiškiu planu grįžti prie konkrečių trumpinimų, jei produktas pasiteisins, yra teisėtas kompromisas, o ne nesėkmė. Rizika yra pamesti, kurie trumpinimai buvo sąmoningi ir grįžtami, o kurie tyliai tapo nuolatinėmis, netirtomis prievolėmis kodo bazei augant.

**Maža įmonė.** Paprastas, bendras sąrašas, net neformalus, įvardijantis jūsų žinomus trumpinimus ir apytikslę jų ištaisymo kainą, paprastai pakanka tokiu mastu. Pagrindinė verta priimti disciplina yra periodiškai peržiūrėti tą sąrašą, o ne leisti jam tyliai kauptis ir tapti nematomam dėl pažinimo.

**Didelė įmonė.** Apsaugotas, iš anksto paskirtas taisymo pajėgumas čia svarbiausias, nes atskira prioritetizavimo konkurencija tarp skolos ir funkcijų darbo patikimai palankesnė funkcijoms dešimtyse komandų vienu metu be struktūrinės atsvaros. Standartizuokite skolos kiekybinio įvertinimo praktiką visoje organizacijoje, kad skolos elementus būtų galima sąžiningai palyginti tarp komandų portfelio lygio investicijų sprendimams.

**Valdžios sektorius.** Ilgaamžės sistemos kaupia skolą per metus ar dešimtmečius laipsniškų, atskirai pagrįstų reikalavimų pakeitimų, dažnai be jokio formalaus skolos sekimo, kol krizė priverčia tai spręsti. Kiekybiškai įvertintas, matomas skolos užsakymų sąrašas yra tikrai įtikinamas įrankis modernizavimo biudžetui pagrįsti priežiūros institucijoms, nes jis paverčia neaiškų teiginį „sistema sena“ konkrečiu, įkainotu investicijos atveju.

## Pavyzdžiai

**Didelė įmonė.** Telekomunikacijų bendrovės atsiskaitymų platforma buvo sukaupusi daugiau nei dešimtmetį neformaliai pripažintos, bet niekada formaliai nesekamos techninės skolos, o inžinieriai reguliariai cituodavo „atsiskaitymų variklis yra netvarka“ retrospektyvose be jokio tolesnio veikimo. Naujas inžinerijos direktorius pareikalavo, kad kiekviena komanda sukurtų kiekybiškai įvertintą skolos užsakymų sąrašą, įvertindama ištaisymo ir nešimo kainą kiekvienam elementui, ir paskyrė fiksuotus 15 % inžinerinio pajėgumo skolos taisymui ateityje. Per metus penki didžiausios nešimo kainos elementai, sudarantys nedidelę visos užsakymų sąrašo dalį pagal skaičių, buvo išspręsti, o pakeitimų nesėkmių dažnis (2.10 tema) su atsiskaitymais susijusiems diegimams išmatuojamai pagerėjo, parodydamas neproporcingą poveikį, kai pirmiausia taikomasi į didžiausios nešimo kainos elementus, o ne dirbama per užsakymų sąrašą savavališka tvarka.

**Valdžios sektorius.** Nacionalinės statistikos agentūros pagrindinė duomenų apdorojimo sistema, pirmą kartą sukurta daugiau nei prieš dvidešimt metų, niekada neturėjo formalaus skolos vertinimo nepaisant plataus neformalaus darbuotojų pripažinimo, kad reikšmingos dalys yra trapios ir blogai suprantamos. Struktūruotas skolos vertinimas, derinantis statinės analizės radinius, karštųjų taškų duomenis ir pokalbius su nedaugeliu likusių inžinierių, suprantančių seniausius komponentus, sukūrė kiekybiškai įvertintą, prioritetizuotą užsakymų sąrašą, tiesiogiai pagrindusį kelerių metų modernizavimo biudžeto prašymą. Svarbiausia, vertinimas taip pat aiškiai nustatė kelis stabilius, retai liečiamus paveldėtus komponentus kaip pagrįstai paliktinus nepakeistus, išvengiant nereikalingai plataus ir brangaus viso sistemos perrašymo tikslinės investicijos į konkrečias sritis, kurias duomenys parodė turint didžiausią nuolatinę kainą, naudai.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už sąmoningą techninės skolos valdymą yra išvengta kaupiamoji kaina: kiekvienas neišspręstas trumpinimas daro būsimus pakeitimus šiek tiek sunkesnius, o tas efektas greitėja be įsikišimo, galiausiai sukurdamas kodo bazę, tokią trapią, kad net paprasti pakeitimai tampa lėti ir rizikingi. Aukščiau pateiktas telekomunikacijų pavyzdys rodo grąžą konkrečiai: taikymasis į nedidelį skaičių didžiausios nešimo kainos elementų davė išmatuojamą pristatymo ir kokybės pagerėjimą, neproporcingą kuklai viso užsakymų sąrašo daliai, kurią tie elementai sudarė.

Bendra nuosavybės kaina yra taisymui paskirtas apsaugotas pajėgumas, paprastai 10–20 % inžinerinio laiko, kuri yra tikra, matoma kaina, trumpuoju laikotarpiu konkuruojanti su funkcijų greičiu. Verta mokėti tą kainą, nes alternatyva, nevaldoma, kaupiasi skola, galiausiai kainuoja daug daugiau lėtesniu pristatymu ir padidėjusiu defektų dažniu visoje kodo bazėje, o ne tik konkrečiuose neišspręstuose elementuose.

## Antišablonai ir spąstai

- **Jokio matomo, sekamo skolos užsakymų sąrašo:** skola pagal numatytuosius nustatymus pralaimi prioritetizavimo konkurenciją ir nematomai kaupiasi.
- **Neaiškūs, nekiekybiški skolos teiginiai:** retai gerai konkuruoja su konkrečiomis, kiekybiškai įvertintomis funkcijų užklausomis planavime.
- **Skolos prioritetizavimas pagal amžių ar gynimo garsą, o ne poveikį:** nukreipia ribotą taisymo pajėgumą netinkamai.
- **Jokio apsaugoto taisymo pajėgumo:** skolos grąžinimas vyksta tik reaktyviai, po krizės, o ne kaip įprasta, sąmoninga praktika.
- **Visos skolos traktavimas kaip vienodai vertos taisyti:** švaisto pastangas mažo poveikio elementams, kai didelės nešimo kainos elementai lieka neišspręsti.
- **Skolos palikimas neribotą laiką aktyviame užsakymų sąraše niekada nenusprendžiant, kad ji nuolatinė:** numano būsimą darbą, kuris niekada neįvyks, ir teršia tikrą prioritetizavimą.

## Brandos modelis

- **1 lygis, Pradinis:** Techninė skola aptariama neformaliai, be sekamo užsakymų sąrašo ir kiekybinio vertinimo; ji nuolat pralaimi funkcijų darbui.
- **2 lygis, Plėtojimas:** Kai kurios komandos seka skolą neformaliai, bet nėra nuoseklaus kiekybinio vertinimo, tarpkomandinio matomumo ar apsaugoto taisymo pajėgumo.
- **3 lygis, Standartizavimas:** Visoje organizacijoje egzistuoja matomas, kiekybiškai įvertintas skolos užsakymų sąrašas su nuosekliai paskirtu apsaugotu taisymo pajėgumu.
- **4 lygis, Valdymas:** Skolos elementai prioritetizuojami pagal išmatuotą poveikį (nešimo kaina kartu su kaita), o nuolatinai priimta skola aiškiai dokumentuojama, o ne paliekama dviprasmiška.
- **5 lygis, Orkestravimas:** Organizacija gali nurodyti konkrečius, išmatuojamus pristatymo ar kokybės pagerėjimus, atsektus iki tikslinio skolos taisymo, o skolos valdymas yra įprasta, patikima inžinerijos investicijų sprendimų įvestis kartu su funkcijų darbu.

## Idėjos diskusijai

1. Koks yra mūsų vienintelis didžiausios nešimo kainos skolos elementas dabar ir ar galėtume jį įvertinti kiekybiškai?
2. Koks mūsų pajėgumo procentas šiandien iš tikrųjų skiriamas skolos taisymui?
3. Kurį skolos elementą turėtume aiškiai priimti kaip nuolatinį, užuot palikę jį dviprasmiškai savo užsakymų sąraše?
4. Ar mūsų skolos užsakymų sąrašas per pastaruosius metus išaugo, sumažėjo ar liko plokščias?
5. Ką kiekybiškai įvertintas skolos vertinimas atskleistų, ko mūsų dabartinis neformalus suvokimas nemato?

## Pagrindinės išvados

- Techninė skola yra **valdomas kompromisas, o ne gėdinga paslaptis**; įvertinkite ją kiekybiškai, užuot palikę kaip neaiškų, nuolat deprioritetizuojamą rūpestį.
- **Įvertinkite kiekybiškai ištaisymo kainą prieš nešimo kainą** kiekvienam elementui, kad jis sąžiningai konkuruotų su funkcijų darbu.
- **Prioritetizuokite pagal poveikį** (nešimo kaina kartu su kaita), o ne pagal amžių ar gynimo garsą.
- Skirkite **apsaugotą, specialų taisymo pajėgumą**, nuspręstą iš anksto, nes skola kitaip patikimai pralaimi elementas po elemento konkurenciją funkcijų darbui.
- **Aiškiai priimkite dalį skolos kaip nuolatinę**, kur ištaisymo kaina viršija nešimo kainą, užuot palikę ją dviprasmiškai aktyviame užsakymų sąraše.

## Šaltiniai ir papildoma literatūra

- Cunningham, Ward, „The WyCash Portfolio Management System“ (OOPSLA patirties ataskaita, 1992): techninės skolos metaforos kilmė.
- *Managing Technical Debt: Reducing Friction in Software Development*, autoriai Philippe Kruchten, Robert Nord ir Ipek Ozkaya (išsamus techninės skolos matavimo ir valdymo nagrinėjimas).
- *Refactoring: Improving the Design of Existing Code*, autorius Martin Fowler (taisymo metodai, į kuriuos galiausiai remiasi skolos užsakymų sąrašas).
- *Your Code as a Crime Scene*, autorius Adam Tornhill (karštųjų taškų analizė kaip skolos prioritetizavimo įvestis, 4.3 tema).
