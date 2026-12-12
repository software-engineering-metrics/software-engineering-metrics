# 6.0 Úvod do časti 6: Metriky spoľahlivosti, prevádzky a bezpečnosti

Časť 2 sa venovala tomu, ako sa zmena dostane od commitu do produkcie; táto
časť sa venuje tomu, čo sa deje, keď tam už beží, bez časového obmedzenia, v
skutočných podmienkach, ktoré tím nevie úplne ovládať. Metriky spoľahlivosti,
prevádzky a bezpečnosti sú miestom, kde sa sľuby softvérového inžinierstva
stretávajú s trvalou skutočnosťou: nie „podarilo sa toto nasadenie“, ale
„funguje tento systém ďalej, noc za nocou, pod záťažou, pod útokom a pod
napätím pohotovostnej rotácie, ktorá musí byť udržateľná roky, nie len do
ďalšieho incidentu“.

Štyri témy tejto časti majú zámerný oblúk. Ukazovatele a ciele úrovne služby
(téma 6.1) zavádzajú slovník a disciplínu stanovovania cieľov, od ktorej závisí
všetko ostatné v tejto časti. Metriky incidentov (téma 6.2) merajú, čo sa
deje, keď sa cieľ nesplní. Metriky pohotovosti a kapacity (téma 6.3) merajú
ľudské a infraštruktúrne náklady udržiavania cieľa. Metriky bezpečnosti a
zraniteľností (téma 6.4) rozširujú tú istú disciplínu spoľahlivosti na
odlišné, ale úzko súvisiace riziko: nie „zlyhá to samo“, ale „dokáže to niekto
zámerne zlyhať“. Všetky štyri témy zdieľajú hlavnú disciplínu tejto knihy:
pomenovať metriku, pomenovať, ako sa obchádza, a spárovať ju s ochrannou
metrikou, ktorá toto obchádzanie zachytí.

Pre veľké tímy sú metriky tejto časti miestom, kde sa sľuby inžinierstva
stávajú zmluvnými a v štátnom kontexte niekedy aj právnymi. Podniky píšu
zmluvy o úrovni služieb voči metrikám zavádzaným v téme 6.1 so skutočnými
finančnými sankciami za ich nesplnenie; štátne organizácie prevádzkujú
kritickú verejnú infraštruktúru, kde zlyhanie spoľahlivosti či bezpečnosti
nesie následky ďaleko nad rámec súvahy jedinej firmy. Táto časť berie túto
váhu vážne od začiatku do konca.

## Témy v tejto časti

- **6.1 Ukazovatele a ciele úrovne služby a rozpočty chýb:** Slovník a
  disciplína stanovovania cieľov, ktoré tvoria základ celého inžinierstva
  spoľahlivosti, a to, ako rozpočet chýb mení spoľahlivosť na spotrebovateľný a
  riaditeľný zdroj namiesto nedosiahnuteľného absolútna.
- **6.2 Metriky incidentov: detekcia, reakcia a obnova:** Meranie toho, ako
  rýchlo organizácia zlyhanie postrehne, reaguje naň a vyrieši ho, a
  disciplína bez obviňovania, ktorá toto meranie udržiava poctivým.
- **6.3 Metriky pohotovosti, kapacity a prevádzkovej záťaže:** Ľudské a
  infraštruktúrne náklady udržiavania spoľahlivosti a prečo sa neudržateľné
  pohotovostné bremeno nakoniec samo ukáže ako problém spoľahlivosti.
- **6.4 Metriky riadenia bezpečnosti a zraniteľností:** Rozšírenie toho istého
  disciplinovaného prístupu s ochrannými metrikami na bezpečnostné riziko, od
  objavenia zraniteľnosti po nápravu.

## Ako tieto témy súvisia

Téma 6.1 kladie základ, na ktorom stavajú všetky ďalšie témy tejto časti: bez
jasného cieľa úrovne služby nemajú otázky „aký zlý bol tento incident“ (téma
6.2) a „je naša pohotovostná záťaž udržateľná“ (téma 6.3) spoločný referenčný
bod na meranie. Metriky incidentov z témy 6.2 sú v skutočnom zmysle záznamom
míňania rozpočtu chýb zavedeného v téme 6.1; téma 6.3 meria udržateľnosť
ľudského systému zodpovedného za to, aby to míňanie ostalo v rámci rozpočtu; a
téma 6.4 uplatňuje to isté premýšľanie o cieľoch a rozpočtoch na bezpečnostný
stav, ktorému sa bez merania spravidla venuje pozornosť len reaktívne, po
incidente, nie proaktívne.

Táto časť sa priamo viaže späť na časť 2: miera neúspešných zmien a čas
obnovy po neúspešnom nasadení z DORA (obe v téme 2.10) sú predbiehajúcim
ukazovateľom, respektíve jedným prípadom metrík incidentov tejto časti. Viaže
sa aj dopredu na časť 8, kde sa usmernenie o dashboardoch a zrelosti programu
výrazne opiera o model rozpočtu chýb z tejto časti ako o vzorový príklad
premeny abstraktného cieľa (spoľahlivosť, bezpečnosť) na konkrétny,
sledovateľný a neabsolútny cieľ, ktorý tím dokáže naozaj každodenne riadiť.
