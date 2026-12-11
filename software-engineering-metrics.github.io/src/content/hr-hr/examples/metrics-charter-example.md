# Primjer: povelja o metrikama za tim platforme plaćanja

Razrađen primjer povelje o metrikama, vrste jednostranog dokumenta opisanog u [temi 1.4, Upravljanje metrikama i vlasništvo](../chapters/01-04-upravljanje-metrikama-i-vlasnistvo.md). Poanta je oblik: navedena svrha, izričit ne-cilj, imenovani vlasnici i ritam pregleda. Ovako kratka povelja namijenjena je čitanju, a ne arhiviranju.

- **Tim:** Platforma plaćanja
- **Vlasnik:** Voditelj inženjerstva platforme
- **Pregled:** Tromjesečno, na pregledu platforme

## Svrha

Ova povelja uređuje metrike koje tim platforme plaćanja prati o vlastitoj isporuci i pouzdanosti. Postoji da svatko, unutar i izvan tima, može vidjeti što se mjeri, zašto i za što nije namijenjeno.

## Što pratimo

| Metrika | Izvor istine | Vlasnik |
| --- | --- | --- |
| Učestalost postavljanja | CI/CD cjevovod | Voditelj platforme |
| Lead time za promjene | Git plus cjevovod postavljanja | Voditelj platforme |
| Stopa neuspjeha promjena | Praćenje incidenata, označeno po postavljanju | Voditelj dežurstva |
| Vrijeme oporavka od neuspjelog postavljanja | Praćenje incidenata | Voditelj dežurstva |
| P99 latencija API-ja (SLI) | Platforma opservabilnosti | Voditelj SRE-a |
| Trošenje proračuna pogrešaka | Platforma opservabilnosti | Voditelj SRE-a |

## Ne-ciljevi

Ove se metrike nikad ne koriste, pojedinačno ni u kombinaciji, za rangiranje inženjera, vrednovanje u ocjenama učinka ili usporedbu ovog tima s planom razvoja drugog tima bez usporedbe i opsega, popunjenosti i zrelosti sustava. Svaka uporaba izvan gore navedene svrhe traži odobrenje direktora inženjerstva i samog tima.

## Zaštitne ograde

Svaka gornja metrika koja nosi poticaj uparena je sa zaštitnom ogradom. Lead time za promjene prati se uz stopu neuspjeha promjena, tako da tim ne može poboljšati svoj broj brzine isporukom rizičnijih promjena. Učestalost postavljanja prati se uz trošenje proračuna pogrešaka, iz istog razloga.

## Ritam pregleda

Tim pregledava ovu povelju svaki kvartal. Metrika koja nije promijenila odluku u dva uzastopna kvartala kandidat je za povlačenje.
