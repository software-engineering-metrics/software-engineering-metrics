# 9.4 Šablóny

Šablóny na skopírovanie pre opakujúce sa dokumenty. Vypracované vyplnené
príklady prvých dvoch sú v [`docs/examples/`](../priklady/index.md).

## Šablóna charty metrík

```markdown
# Charta metrík: [názov tímu alebo sady metrík]

- **Tím:** [vlastniaci tím]
- **Vlastník:** [menovaná osoba alebo rola]
- **Revízia:** [rytmus, napr. štvrťročne]

## Účel

[Jedna až dve vety: čo táto charta riadi a prečo.]

## Čo sledujeme

| Metrika | Zdroj pravdy | Vlastník |
| --- | --- | --- |
| [metrika] | [systém] | [menovaný vlastník] |

## Neciele

[Výslovné vyhlásenie, na čo sa tieto metriky nepoužívajú, napr. individuálne
hodnotenie výkonu či porovnávanie tímov bez kontextu.]

## Ochranné metriky

[Pri každej stimulovanej metrike menujte jej párovú ochrannú metriku a vzor
obchádzania, ktorý zachytáva.]

## Rytmus revízií

[Kedy a ako sa k charte vracia; čo spúšťa vyradenie metriky.]
```

## Šablóna špecifikácie dashboardu

```markdown
# Špecifikácia dashboardu: [názov dashboardu]

## Publikum

[Pre koho je dashboard a aké rozhodnutie informuje. Ak nie je na individuálne
hodnotenie, výslovne to uveďte.]

## Dlaždice (v poradí zobrazenia)

1. **[Názov metriky]**, [časové okno], [typ grafu]. [Prípadné konkrétne
   poznámky k vizualizácii: pravidlá osí, anotácie.]
2. ...

## Pravidlá vizualizácie

- Osi začínajú od nuly, ak nie je uvedené inak, pričom výnimka je
  zdokumentovaná na dlaždici.
- [Ďalšie pravidlá poctivosti špecifické pre projekt.]

## Rytmus obnovovania

[Ako často sa každá dlaždica aktualizuje a z akého zdroja.]

## Čo tento dashboard zámerne vynecháva

[Menujte všetko zámerne vynechané a prečo, napr. počty aktivity jednotlivcov.]
```

## Šablóna programu stretnutia k revízii metrík

```markdown
# Revízia metrík: [dátum]

## Účastníci

[Mená a roly]

## Preberané metriky

Pri každej metrike:
- Aktuálna hodnota a trend
- Akýkoľvek pohyb mimo bežného kolísania (téma 1.6)
- Stav párovej ochrannej metriky, ak je relevantná
- Rozhodnutie, ktoré táto hodnota informuje, ak nejaké

## Navrhované nové metriky

[Každú prejdite kontrolným zoznamom revízie novej metriky, téma 9.3.]

## Metriky zvažované na vyradenie

[Ktoré metriky v posledných dvoch cykloch neinformovali žiadne rozhodnutie?]

## Úlohy

| Úloha | Vlastník | Termín |
| --- | --- | --- |
| | | |
```

## Šablóna retrospektívy bez obviňovania

```markdown
# Retrospektíva: [názov incidentu], [dátum]

## Zhrnutie

[Jeden odsek: čo sa stalo, vplyv na používateľov, trvanie.]

## Časová os

- Odhalenie: [čas, ako sa odhalilo]
- Potvrdenie: [čas, kto reagoval]
- Vyriešenie: [čas, čo to opravilo]

## Závažnosť

[Klasifikácia podľa zdokumentovaných kritérií, téma 6.2.]

## Koreňová príčina

[Čo umožnilo, aby sa to stalo, zarámované ako otázka o systéme, nie o
jednotlivcovi.]

## Čo fungovalo dobre

[Konkrétne veci, ktoré pri reakcii zafungovali.]

## Úlohy

| Úloha | Vlastník | Termín |
| --- | --- | --- |
| | | |

## Následné kroky

[Potvrdenie, že úlohy sa sledovali do dokončenia, v ďalšom cykle revízie.]
```

## Šablóna obchodného prípadu ROI

```markdown
# Prípad ROI: [názov iniciatívy]

## Náklady (celkové náklady vlastníctva, téma 5.5)

- Počiatočné: [náklady na vývoj]
- Priebežné: [údržba, infraštruktúra, podpora, za rok]
- Náklady ušlej príležitosti: [čo iné mohla táto kapacita urobiť]

## Prínos (zdokumentované dôkazy, témy 5.1-5.3)

- [Prínos 1], doložený [zdroj údajov]
- [Prínos 2], doložený [zdroj údajov]

## Rozsah a predpoklady

- Konzervatívny scenár: [číslo]
- Optimistický scenár: [číslo]
- Kľúčový predpoklad určujúci rozsah: [pomenujte ho]

## Zvážené a vylúčené skresľujúce vplyvy

[Čo iné by mohlo vysvetliť predpokladaný prínos a prečo sa to vylúčilo alebo
zohľadnilo.]

## Kontrola po dokončení (vyplňte po skončení iniciatívy)

- Skutočný výsledok: [číslo]
- V porovnaní s predpokladaným rozsahom: [nad / v rámci / pod]
- Čo nás to učí pre ďalší odhad: [poznámka]
```
