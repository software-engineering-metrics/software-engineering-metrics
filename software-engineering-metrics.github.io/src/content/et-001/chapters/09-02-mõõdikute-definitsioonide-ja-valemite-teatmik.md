# 9.2 Mõõdikute definitsioonide ja valemite teatmik

Kõik raamatu valemid ühes kohas. Iga kirje nimetab teema, kus on täielik arutelu koos mängimise riski ja kaitsemõõdikuga. Kasutage seda kiireks järelevaatamiseks, mitte teema enda asendajana.

## Voomõõdikud (2. osa)

| Mõõdik | Valem | Teema |
| --- | --- | --- |
| Voo kiirus | Ajaühikus lõpetatud voo elementide arv | 2.3 |
| Voo jaotus | (Ühe voo elemendi tüübi lõpetatud elemendid) / (Lõpetatud elemente kokku) x 100% | 2.3 |
| Voo aeg | Aeg voo elemendi sisenemisest väärtusvoogu kuni selle tarnimiseni | 2.4 |
| Voo koormus | Väärtusvoos praegu aktiivsete või ootel olevate voo elementide arv | 2.4 |
| Little'i seadus | Voo koormus (pooleli olev töö) = saabumismäär x voo aeg (tsükliaeg) | 2.4, 2.7 |
| Voo tõhusus | Aktiivne tööaeg / kogu kulunud aeg x 100% | 2.5 |
| Tsükliaeg | Etappide kestuste summa: kodeerimine + töösse võtmine + ülevaatus + test + juurutus | 2.6 |
| Kasutusaste | Saabumismäär / teenindusmäär | 2.7 |
| Täieliku ja täpse protsent (%C/A) | (Allavoolu ümbertegemiseta kasutatavad ühikud) / (Ühikuid kokku) x 100% | 2.8 |
| Kumulatiivne läbilaske saagis | 1. etapi %C/A x 2. etapi %C/A x ... x N. etapi %C/A | 2.8 |
| Taktiaeg | Saadaolev tööaeg / kliendi nõudlus samal perioodil | 2.8 |
| Aeg esimese ülevaatuseni | Aeg pull requesti avamisest ülevaataja esimese sisulise vastuseni | 2.9 |
| Juurutussagedus | Edukate tootmisjuurutuste arv ajaühikus | 2.10 |
| Muudatuste täitmisaeg | Aeg esimesest commit'ist eduka tootmisjuurutuseni (teatage mediaan ja 90. protsentiil) | 2.10 |
| Muudatuste ebaõnnestumise määr | (Tõrke põhjustanud juurutused) / (Juurutusi kokku) x 100% | 2.10 |
| Ebaõnnestunud juurutusest taastumise aeg | Aeg tõrke tuvastamisest teenuse tegeliku taastamiseni | 2.10 |

## Arendajakogemus (3. osa)

| Mõõdik | Valem | Teema |
| --- | --- | --- |
| Süvatöö aeg | Nädalas katkestusteta vähemalt kahetunniste plokkide arv ja kestus kalendriandmete põhjal | 3.6 |
| Vastamismäär | (Saadud küsitluse vastused) / (Saadetud küsitluse kutsed) x 100% | 3.7 |

## Kood ja kvaliteet (4. osa)

| Mõõdik | Valem | Teema |
| --- | --- | --- |
| Tsüklomaatiline keerukus | Sõltumatud teed juhtimisvoos (servad − tipud + 2, McCabe järgi) | 4.1 |
| Testikatvus | (Testidega täidetud read/harud) / (Ridu/harusid kokku) x 100% | 4.2 |
| Mutantide tapmise määr | (Testikomplekti tapetud mutandid) / (Lisatud mutante kokku) x 100% | 4.2 |
| Koodi muutlikkus | Faili kohta lisatud + muudetud + kustutatud read ajaakna jooksul | 4.3 |
| Kuuma punkti skoor | Muutlikkus x keerukus, järjestatuna failide kaupa | 4.3 |
| Võla hoidmise kulu | Hinnanguline jätkuv kulu, kui elementi ei parandata (aeglasem seotud töö, suurenenud defektirisk) | 4.5 |

## Toode ja äri (5. osa)

| Mõõdik | Valem | Teema |
| --- | --- | --- |
| Läbilipsanud defektide määr | (Tõsiduse järgi kaalutud läbilipsanud defektid) / (Tarne- või ajaühik) | 5.1 |
| Esialgne omaksvõtt | (Funktsiooni vähemalt korra proovinud kasutajad) / (Sihtrühm) x 100% | 5.2 |
| Säilinud omaksvõtt | (Funktsiooni N nädala pärast veel kasutavad kasutajad) / (Esialgu proovinud kasutajad) x 100% | 5.2 |
| Ühikukulu | Kogukulu (inimesed + taristu + tööriistad) / tähenduslik ühik (klient, tehing) | 5.4 |
| ROI | (Kogutulu − omamise kogukulu) / omamise kogukulu, esitatuna vahemikuna | 5.5 |

## Töökindlus, käitamine ja turve (6. osa)

| Mõõdik | Valem | Teema |
| --- | --- | --- |
| Veaeelarve | (1 − SLO eesmärk) x ajaaken (nt 0,1% 30 päevast ≈ 43 minutit) | 6.1 |
| Veaeelarve põlemiskiirus | Tarbitud veaeelarve / eraldatud veaeelarve antud ajaakna jooksul | 6.1 |
| MTTD | Aeg intsidendi algusest tuvastamiseni | 6.2 |
| MTTA | Aeg intsidendi teavitusest kinnitamiseni | 6.2 |
| MTTR (intsident) | Aeg kinnitamisest teenuse tegeliku taastamiseni | 6.2 |
| Valveväljakutsete jaotus | Üksikisiku kohta saadud väljakutsed libiseva akna jooksul (mitte meeskonna keskmine) | 6.3 |
| Haavatavuse parandamise aeg | Aeg avastamisest tegeliku parandamiseni, jälgituna tõsiduse järgi | 6.4 |

## Märkused nende valemite kasutamiseks

- **Pange iga kiiruse- või väljundivalem alati paari selle kaitsemõõdikuga** (teema 1.2): muudatuste ebaõnnestumise määr juurutussageduse ja täitmisajaga; läbilipsanud defektide määr tarnekiirusega; veaeelarve põlemine juurutustegevusega.
- **Kasutage ajapõhistes valemites mediaane ja protsentiile, mitte keskmisi** (teema 1.6), välja arvatud juhul, kui valem nõuab selgelt keskmist.
- **Iga valem vajab dokumenteeritud allikasüsteemi ja kogumismeetodit** (teema 1.5) matemaatilise definitsiooni kõrval; kaks meeskonda, kes arvutavad sama valemit eri allikatest, ei saa võrreldavaid numbreid.
- **Tõsiduse kaalumist pole igas ülaltoodud valemis selgelt näidatud,** kuid see kehtib kõikjal, kus esineb „tõsiduse järgi kaalutud"; täielikku liigitusskeemi vaadake asjakohasest teemast.
