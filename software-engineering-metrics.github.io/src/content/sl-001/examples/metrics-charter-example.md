# Primer: listina metrik za ekipo plačilne platforme

Izdelan primer listine metrik, enostranskega dokumenta, kakršnega opisuje
[tema 1.4, Upravljanje in lastništvo metrik](../chapters/01-04-upravljanje-in-lastnistvo-metrik.md).
Bistvo je oblika: naveden namen, izrecni nenamen, imenovani lastniki in ritem
pregleda. Tako kratka listina je namenjena branju, ne arhiviranju.

- **Ekipa:** plačilna platforma
- **Lastnik:** vodja inženiringa platforme
- **Pregledano:** četrtletno, na pregledu platforme

## Namen

Ta listina ureja metrike, ki jih ekipa plačilne platforme spremlja o lastni
dostavi in zanesljivosti. Obstaja, da lahko vsakdo, znotraj in zunaj ekipe,
vidi, kaj se meri, zakaj in čemu ni namenjeno.

## Kaj spremljamo

| Metrika | Vir resnice | Lastnik |
| --- | --- | --- |
| Pogostost uvajanja | Cevovod CI/CD | Vodja platforme |
| Lead time za spremembe | Git in cevovod uvajanja | Vodja platforme |
| Stopnja neuspešnih sprememb | Sledilnik incidentov, označen po uvajanju | Vodja dežurstva |
| Čas okrevanja po neuspelem uvajanju | Sledilnik incidentov | Vodja dežurstva |
| Zakasnitev API P99 (SLI) | Platforma za opazljivost | Vodja SRE |
| Poraba proračuna napak | Platforma za opazljivost | Vodja SRE |

## Nenameni

Te metrike se nikoli, posamično ali v kombinaciji, ne uporabljajo za razvrščanje
inženirjev, ocenjevanje v ocenah uspešnosti ali primerjavo te ekipe z
načrtom druge brez primerjave obsega, kadrov in zrelosti sistema. Vsaka raba
zunaj zgoraj navedenega namena zahteva odobritev direktorja inženiringa in ekipe
same.

## Varovala

Vsaka zgornja metrika s spodbudo je v paru z varovalom. Lead time za spremembe se
spremlja ob stopnji neuspešnih sprememb, da ekipa hitrosti ne more izboljšati z
dostavljanjem tveganejših sprememb. Pogostost uvajanja se iz istega razloga
spremlja ob porabi proračuna napak.

## Ritem pregleda

Ekipa to listino pregleda vsako četrtletje. Metrika, ki dve zaporedni
četrtletji ni spremenila odločitve, je kandidatka za upokojitev.
