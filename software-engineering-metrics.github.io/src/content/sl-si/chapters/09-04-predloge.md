# 9.4 Predloge

Predloge za kopiranje za ponavljajoče se dokumente. Izpolnjeni primeri prvih
dveh so v [`docs/examples/`](../examples/index.md).

## Predloga listine metrik

```markdown
# Listina metrik: [ime ekipe ali nabora metrik]

- **Ekipa:** [ekipa lastnica]
- **Lastnik:** [imenovana oseba ali vloga]
- **Pregledano:** [ritem, npr. četrtletno]

## Namen

[Ena ali dve povedi: kaj ta listina ureja in zakaj.]

## Kaj spremljamo

| Metrika | Vir resnice | Lastnik |
| --- | --- | --- |
| [metrika] | [sistem] | [imenovani lastnik] |

## Nenameni

[Izrecna izjava, za kaj te metrike niso uporabljene, npr. ocenjevanje
uspešnosti posameznikov, razvrščanje ekip brez konteksta.]

## Varovala

[Za vsako spodbujeno metriko imenujte parno varovalo in vzorec
izigravanja, ki ga ujame.]

## Ritem pregleda

[Kdaj in kako se listina ponovno pregleda; kaj sproži upokojitev
metrike.]
```

## Predloga specifikacije nadzorne plošče

```markdown
# Specifikacija nadzorne plošče: [ime plošče]

## Občinstvo

[Komu je plošča namenjena in katero odločitev informira. Izrecno navedite,
če ni za ocenjevanje posameznikov.]

## Ploščice (v vrstnem redu prikaza)

1. **[Ime metrike]**, [časovno okno], [vrsta grafa]. [Posebne opombe k
   prikazu: pravila osi, označbe.]
2. ...

## Pravila prikaza

- Osi se začnejo pri ničli, razen če je navedeno drugače, z izjemo,
  dokumentirano na ploščici.
- [Druga pravila poštenosti, lastna projektu.]

## Ritem osveževanja

[Kako pogosto se vsaka ploščica posodobi in iz katerega vira.]

## Kaj ta plošča namerno izključuje

[Imenujte vse namerno izpuščeno in zakaj, npr. števila dejavnosti
posameznikov.]
```

## Predloga dnevnega reda pregleda metrik

```markdown
# Pregled metrik: [datum]

## Udeleženci

[Imena in vloge]

## Pregledane metrike

Za vsako metriko:
- Trenutni odčitek in trend
- Vsak premik zunaj običajnega nihanja (tema 1.6)
- Stanje parnega varovala, če velja
- Odločitev, ki jo ta odčitek informira, če obstaja

## Predlagane nove metrike

[Vsako preverite s kontrolnim seznamom za novo metriko, tema 9.3.]

## Metrike, ki jih razmišljamo upokojiti

[Katere metrike v zadnjih dveh ciklih niso informirale nobene odločitve?]

## Ukrepi

| Ukrep | Lastnik | Rok |
| --- | --- | --- |
| | | |
```

## Predloga neobtoževalnega pregleda po dogodku

```markdown
# Pregled po dogodku: [ime incidenta], [datum]

## Povzetek

[En odstavek: kaj se je zgodilo, vpliv na uporabnike, trajanje.]

## Časovnica

- Zaznava: [čas, kako zaznano]
- Potrditev: [čas, kdo se je odzval]
- Razrešitev: [čas, kaj je popravilo]

## Resnost

[Razvrstitev po dokumentiranih merilih, tema 6.2.]

## Temeljni vzrok

[Kaj je to dopustilo, zastavljeno kot vprašanje sistema, ne
posameznika.]

## Kaj je šlo dobro

[Konkretne stvari, ki so delovale pri odzivu.]

## Ukrepi

| Ukrep | Lastnik | Rok |
| --- | --- | --- |
| | | |

## Spremljanje

[Potrditev, da so bili ukrepi spremljani do dokončanja, po naslednjem
ciklu pregleda.]
```

## Predloga primera ROI

```markdown
# Primer ROI: [ime pobude]

## Strošek (skupni stroški lastništva, tema 5.5)

- Začetni: [strošek razvoja]
- Tekoči: [vzdrževanje, infrastruktura, podpora, na leto]
- Oportunitetni strošek: [kaj drugega bi ta zmogljivost lahko naredila]

## Korist (dokumentirani dokazi, teme 5.1 do 5.3)

- [Korist 1], dokazana z [vir podatkov]
- [Korist 2], dokazana z [vir podatkov]

## Razpon in predpostavke

- Konservativni primer: [številka]
- Optimistični primer: [številka]
- Ključna predpostavka, ki določa razpon: [imenujte jo]

## Upoštevani in izločeni moteči dejavniki

[Kaj drugega bi lahko pojasnilo predvideno korist in zakaj je bilo
izločeno ali upoštevano.]

## Preverjanje po dokončanju (izpolnite po končani pobudi)

- Dejanski izid: [številka]
- V primerjavi s predvidenim razponom: [nad / znotraj / pod]
- Kaj nas to nauči za naslednjo oceno: [opomba]
```
