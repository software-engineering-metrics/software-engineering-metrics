# 9.4 Predlošci

Predlošci za kopiranje i lijepljenje za dokumente koji se ponavljaju. Razrađeni, popunjeni primjeri prva dva nalaze se u [`docs/examples/`](../primjeri/pregled.md).

## Predložak povelje o metrikama

```markdown
# Povelja o metrikama: [naziv tima ili skupa metrika]

- **Tim:** [tim vlasnik]
- **Vlasnik:** [imenovana osoba ili uloga]
- **Pregled:** [ritam, npr. tromjesečno]

## Svrha

[Jedna ili dvije rečenice: što ova povelja uređuje i zašto.]

## Što pratimo

| Metrika | Izvor istine | Vlasnik |
| --- | --- | --- |
| [metrika] | [sustav] | [imenovani vlasnik] |

## Ne-ciljevi

[Izričita izjava za što se ove metrike ne koriste, npr. vrednovanje
učinka pojedinaca, rangiranje među timovima bez konteksta.]

## Zaštitne ograde

[Za svaku poticanu metriku imenujte njezinu uparenu zaštitnu ogradu i
koji obrazac igranja hvata.]

## Ritam pregleda

[Kada i kako se ova povelja ponovno razmatra; što pokreće povlačenje
metrike.]
```

## Predložak specifikacije nadzorne ploče

```markdown
# Specifikacija nadzorne ploče: [naziv nadzorne ploče]

## Publika

[Za koga je ova nadzorna ploča i koju odluku informira. Izričito navedite
ako nije za vrednovanje pojedinaca.]

## Pločice (redoslijedom prikaza)

1. **[Naziv metrike]**, [vremenski prozor], [vrsta grafikona]. [Sve
   specifične napomene o vizualizaciji: pravila osi, bilješke.]
2. ...

## Pravila vizualizacije

- Osi počinju od nule osim ako je drugačije navedeno, uz iznimku
  dokumentiranu na pločici.
- [Sva druga pravila iskrenosti specifična za projekt.]

## Ritam osvježavanja

[Koliko često se svaka pločica ažurira i iz kojeg izvora.]

## Što ova nadzorna ploča namjerno isključuje

[Imenujte sve što je namjerno izostavljeno i zašto, npr. brojeve
aktivnosti pojedinaca.]
```

## Predložak dnevnog reda sastanka za pregled metrika

```markdown
# Pregled metrika: [datum]

## Sudionici

[Imena i uloge]

## Pregledane metrike

Za svaku metriku:
- Trenutno očitanje i trend
- Svako kretanje izvan uobičajene varijacije (tema 1.6)
- Stanje uparene zaštitne ograde, ako je primjenjivo
- Odluka koju ovo očitanje informira, ako je ima

## Predložene nove metrike

[Provedite svaku kroz kontrolni popis za pregled nove metrike, tema 9.3.]

## Metrike razmatrane za povlačenje

[Koje metrike nisu informirale nijednu odluku u zadnja dva ciklusa?]

## Stavke akcije

| Stavka | Vlasnik | Rok |
| --- | --- | --- |
| | | |
```

## Predložak postmortema bez okrivljavanja

```markdown
# Postmortem: [naziv incidenta], [datum]

## Sažetak

[Jedan odlomak: što se dogodilo, utjecaj na korisnike, trajanje.]

## Vremenski slijed

- Otkrivanje: [vrijeme, kako je otkriveno]
- Potvrda: [vrijeme, tko je odgovorio]
- Rješavanje: [vrijeme, što je popravilo]

## Ozbiljnost

[Klasifikacija prema dokumentiranim kriterijima, tema 6.2.]

## Korijenski uzrok

[Što je dopustilo da se ovo dogodi, uokvireno kao pitanje sustava, a ne
pojedinca.]

## Što je dobro prošlo

[Specifične stvari koje su djelovale u odgovoru.]

## Stavke akcije

| Stavka | Vlasnik | Rok |
| --- | --- | --- |
| | | |

## Nastavak

[Potvrda da su stavke akcije praćene do dovršetka, prema sljedećem
ciklusu pregleda.]
```

## Predložak ROI argumenta

```markdown
# ROI argument: [naziv inicijative]

## Trošak (ukupni trošak vlasništva, tema 5.5)

- Početni: [trošak razvoja]
- Trajni: [održavanje, infrastruktura, podrška, godišnje]
- Oportunitetni trošak: [što je drugo ovaj kapacitet mogao napraviti]

## Korist (dokumentirani dokazi, teme 5.1-5.3)

- [Korist 1], potkrijepljena [izvor podataka]
- [Korist 2], potkrijepljena [izvor podataka]

## Raspon i pretpostavke

- Konzervativan slučaj: [brojka]
- Optimističan slučaj: [brojka]
- Ključna pretpostavka koja pokreće raspon: [imenujte je]

## Razmotreni i isključeni zbunjujući čimbenici

[Što bi drugo moglo objasniti projiciranu korist i zašto je isključeno ili
uračunato.]

## Provjera nakon dovršetka (popunite nakon što inicijativa završi)

- Stvarni ishod: [brojka]
- U usporedbi s projiciranim rasponom: [iznad / unutar / ispod]
- Što nas to uči za sljedeću procjenu: [napomena]
```
