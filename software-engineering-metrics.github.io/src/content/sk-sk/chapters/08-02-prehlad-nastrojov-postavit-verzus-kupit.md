# 8.2 Prehľad nástrojov: postaviť verzus kúpiť

## Prehľad a motivácia

Každá organizácia uplatňujúca usmernenia tejto knihy nakoniec stojí pred
praktickým infraštruktúrnym rozhodnutím: budovať nástroje na metriky interne,
kúpiť komerčnú platformu inžinierskej analytiky alebo, v praxi najčastejšie,
nejaká kombinácia oboch. Táto téma pristupuje k rozhodnutiu s rovnakou
dôslednosťou, akú téma 5.5 uplatňuje na akúkoľvek inú inžiniersku investíciu:
poctivá analýza nákladov a prínosov špecifická pre rozsah vašej organizácie,
existujúce zdroje údajov a konkrétne metriky z tejto knihy, ktoré skutočne
zamýšľate sledovať, namiesto predvolenej odpovede platnej rovnako bez ohľadu na
kontext.

Trh komerčných nástrojov inžinierskej analytiky výrazne dozrel a mnohé
platformy dnes ponúkajú solídnu, prevažne automatizovanú inštrumentáciu metrík
DORA (časť 2), údajov o pull requestoch a revízii (téma 2.9) a čoraz viac aj
infraštruktúru prieskumov skúsenosti vývojárov (téma 3.7). Táto zrelosť
posunula u mnohých organizácií kalkul smerom ku kúpe aspoň základnej vrstvy,
ale neodstránila skutočné výhody vlastného budovania pre špecifické
prispôsobené potreby, najmä okolo telemetrie výsledkov, o ktorej téma 7.4
tvrdí, že je teraz nevyhnutným stredom programu metrík, a ktorá býva najmenej
štandardizovanou, najviac organizačne špecifickou kategóriou merania v tejto
knihe.

Pre veľké tímy má toto rozhodnutie skutočné priebežné dôsledky pre rozpočet a
inžiniersku kapacitu. Podniky často potrebujú integrovať nástroje na metriky do
skutočne rôznorodej krajiny starších a moderných systémov, čo výrazne formuje
kalkul postaviť verzus kúpiť; štátne organizácie často čelia obstarávacím
obmedzeniam a požiadavkám na suverenitu údajov či bezpečnosť, ktoré podstatne
ovplyvňujú, ktoré komerčné možnosti sú vôbec životaschopné, a niekedy nakláňajú
rozhodnutie k budovaniu či ku konkrétnym preverením dodávateľom bez ohľadu na
to, čo by naznačovala samotná analýza nákladov a prínosov.

## Kľúčové zásady

- **Zriedka ide o rozhodnutie všetko alebo nič.** Väčšina zrelých programov
  metrík spája kúpené nástroje pre dobre štandardizované metriky s postavenými
  nástrojmi pre organizačne špecifickú telemetriu výsledkov.
- **Kupujte dobre štandardizované, široko potrebné metriky; budujte skutočne
  organizačne špecifické.** Metriky DORA a analytika pull requestov sú komoditou;
  vaša konkrétna korelácia s obchodnými výsledkami (téma 5.3) zvyčajne nie.
- **Na vlastníctve a prenosnosti údajov záleží rovnako ako na porovnaní
  funkcií.** Nástroj, ktorý vaše údaje o metrikách uzamyká, je trvalým rizikom,
  nie len nepríjemnosťou.
- **Náklady na integráciu sa v analýze postaviť verzus kúpiť často podceňujú,**
  pri oboch možnostiach.
- **Obmedzenia obstarávania, bezpečnosti a suverenity údajov môžu prebiť čistý
  výpočet nákladov a prínosov,** najmä v štátnych organizáciách.

## Odporúčania

### Komoditnú vrstvu kúpte: DORA, revízie a infraštruktúru prieskumov

Pri rodinách metrík so zrelými, široko dostupnými komerčnými nástrojmi,
inštrumentácii metrík DORA (časť 2), analytike pull requestov a revízie kódu
(téma 2.9) a platformách prieskumov skúsenosti vývojárov (téma 3.7), je kúpa pre
väčšinu organizácií pod určitým rozsahom zvyčajne ekonomicky lepšia, pretože
budovanie rovnocennej infraštruktúry duplikuje inžinierske úsilie, do ktorého
mnohí dodávatelia už výrazne investovali, s obmedzeným skutočným odlíšením,
ktoré by vlastná verzia priniesla.

### Budujte skutočne organizačne špecifickú telemetriu výsledkov

Pre metriky výsledkov, o ktorých téma 7.4 tvrdí, že majú byť ťažiskom programu
metrík, koreláciu s obchodnými výsledkami (téma 5.3), prijatie funkcií viazané
na váš konkrétny produkt (téma 5.2), jednotkovú ekonomiku viazanú na vašu
konkrétnu štruktúru nákladov (téma 5.4), sú komerčné nástroje oveľa menej
štandardizované a často nedokážu zachytiť konkrétnu obchodnú logiku a dátový
model organizácie bez rozsiahleho drahého prispôsobenia, ktoré môže nakoniec
stáť viac než vybudovanie rovnocennej schopnosti interne s plnou kontrolou nad
výsledkom.

### Pred záväzkom k dodávateľovi posúďte vlastníctvo a prenosnosť údajov

Pred podpisom komerčnej zmluvy si potvrďte, že môžete exportovať všetky
historické údaje o metrikách v použiteľnom štandardnom formáte, a zistite, čo sa
s nimi a ich históriou stane pri zmene dodávateľa či ukončení služby. Vzťah s
dodávateľom, z ktorého sa ťažko odchádza pre [uzamknutie](https://en.wikipedia.org/wiki/Vendor_lock-in) údajov, je trvalým
organizačným rizikom, nie len nepríjemnosťou, a toto posúdenie si zaslúži
rovnakú vážnosť ako akýkoľvek iný významný viacročný infraštruktúrny záväzok.

### Náklady na integráciu rozpočtujte realisticky na oboch stranách rozhodnutia

Či staviate, alebo kupujete, náklady na integráciu, napojenie nástroja na vašu
skutočnú správu verzií, CI/CD, sledovanie incidentov a obchodné systémy, sa v
počiatočnom plánovaní oboch ciest často podceňujú. Na toto integračné úsilie
výslovne vyčleňte v analýze postaviť verzus kúpiť samostatnú významnú položku
namiesto predpokladu, že komerčný nástroj bude fungovať hneď po vybalení s
minimálnym nastavením, alebo že integrácia vlastného riešenia je len drobným
prídavkom k nákladom na vývoj.

### Obmedzenia obstarávania, bezpečnosti a suverenity zohľadnite výslovne a včas

U štátnych a regulovaných podnikových organizácií môžu požiadavky na suverenitu
údajov, bezpečnostné certifikácie a obstarávacie procesy podstatne zúžiť či
vylúčiť niektoré komerčné možnosti bez ohľadu na kvalitu funkcií a niekedy
nakloniť rozhodnutie k budovaniu či k menšiemu okruhu konkrétne preverených
dodávateľov. Tieto obmedzenia identifikujte výslovne a včas v procese
hodnotenia namiesto toho, aby ste ich objavili až po vynaložení značného úsilia
na hodnotenie možnosti, ktorá sa ukáže neživotaschopnou z dôvodov nesúvisiacich
s jej skutočnými schopnosťami.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Kúpa komerčných nástrojov | Rýchle nasadenie, zrelá sada funkcií, udržiava dodávateľ | Menej prispôsobiteľné pre organizačne špecifické výsledkové metriky; potenciálne uzamknutie |
| Budovanie vlastných nástrojov | Plne prispôsobené, plné vlastníctvo a kontrola údajov | Významná priebežná inžinierska investícia; duplikuje úsilie pri komoditných metrikách |
| Hybrid: kúpiť komoditnú vrstvu, postaviť výsledkovú | Vyvažuje nákladovú efektivitu so skutočným prispôsobením tam, kde na ňom najviac záleží | Vyžaduje integračnú prácu na súdržné prepojenie kúpených a postavených súčastí |
| Kúpiť všetko vrátane telemetrie výsledkov cez rozsiahle prispôsobenie u dodávateľa | Jediný vzťah s dodávateľom, potenciálne jednoduchšie obstarávanie | Môže stáť rovnako ako budovanie s menšou konečnou kontrolou nad výsledkom |

Hlavným napätím je **potreba prispôsobenia verzus náklady na vývoj**. Metriky,
ktorým prispôsobenie prospieva najviac, telemetria výsledkov viazaná konkrétne
na vaše podnikanie, sa zároveň budujú najdrahšie; metriky, ktoré sa kupujú
najlacnejšie, DORA a analytika revízií, sú zároveň tie, kde na skutočnom
prispôsobení záleží najmenej. Napätie vyriešte priamym priradením rozhodnutia k
tomuto vzoru: kupujte tam, kde vám štandardizácia dobre slúži, budujte tam, kde
to váš konkrétny kontext skutočne vyžaduje, a náklady na integráciu rozpočtujte
realisticky na oboch stranách deliacej čiary.

## Otázky na diskusiu s vaším tímom

1. **Pri každej rodine metrík tejto knihy: skutočne by nám prospelo
   prispôsobenie, alebo by štandardizovaný komerčný nástroj poslúžil rovnako
   dobre?** Výslovne prejdite časti 2 až 6 a každú rodinu metrík roztrieďte do
   stĺpca kúpiť či postaviť podľa tejto konkrétnej skúšky.

2. **Posúdili sme možnosti exportu a prenosnosti údajov u súčasného či
   potenciálneho dodávateľa, alebo predpokladáme, že by sme v prípade potreby
   mohli ľahko odísť?** Priamo to overte namiesto predpokladu; uzamknutie
   údajov sa často objaví až vtedy, keď sa organizácia naozaj pokúsi prejsť
   inam.

3. **Zohľadnila naša pôvodná analýza postaviť verzus kúpiť realisticky náklady
   na integráciu, alebo sa sústredila najmä na licenčné poplatky oproti
   hodinám vývoja?** Vráťte sa k nedávnemu rozhodnutiu o nástrojoch a overte,
   či sa náklady na integráciu skutočne odhadli, alebo výrazne podcenili.

4. **Čelíme obmedzeniam obstarávania, bezpečnosti či suverenity údajov, ktoré by
   vylúčili niektoré komerčné možnosti bez ohľadu na kvalitu ich funkcií?** Tieto
   obmedzenia identifikujte výslovne pred, nie po investovaní značného úsilia
   do hodnotenia možností, ktoré sa môžu ukázať neživotaschopné.

5. **Je naša súčasná krajina nástrojov zámerným hybridom, v ktorom budovanie a
   kúpa zodpovedajú tomu, kde dávajú zmysel, alebo sa nahromadila cez náhodné,
   jednotlivo rozumné rozhodnutia v čase?** Buďte úprimní, ktorý vzor v
   skutočnosti opisuje vašu súčasnú situáciu.

6. **Čo by nás dnes v úsilí a riziku stálo vymeniť súčasného dodávateľa
   nástrojov na metriky, keby sme museli?** Táto konkrétna otázka overuje vaše
   skutočné vystavenie riziku uzamknutia údajov nad rámec toho, čo zmluva
   dodávateľa nominálne sľubuje.

## Pohľad podľa sektorov

**Startup.** V tomto rozsahu predvolene kupujte komoditné nástroje; budovanie
vlastnej infraštruktúry metrík je zriedka dobrým využitím vzácnej ranej
inžinierskej kapacity, keď pre metriky DORA a revízie existujú zrelé lacné
komerčné možnosti. Akékoľvek budovacie úsilie si nechajte pre jedinú
výsledkovú metriku (téma 5.3), ktorá najpriamejšie odráža hlavnú hodnotu
produktu.

**Malá firma.** Väčšina komerčných nástrojov sa rozumne škáluje nadol a má
dostupné ceny pre menšie organizácie; kúpa komoditnej vrstvy je takmer vždy
správnou voľbou a budovanie čohokoľvek vlastného je zriedka opodstatnené, kým
organizácia výrazne nevyrastie a nevyvinie skutočne špecifické potreby.

**Podnik.** Hybridný prístup odporúčaný touto témou sa tu za svoju zložitosť
oplatí: komoditnú vrstvu kúpte vo veľkom (často so zmysluplnou vyjednávacou
pákou na výhodné podmienky) a zámerne investujte do budovania organizačne
špecifickej vrstvy telemetrie výsledkov, pretože zložitosť vašej obchodnej
logiky a dátového modelu v tomto rozsahu zvyčajne presahuje to, čo všeobecné
komerčné nástroje zvládnu bez rozsiahleho drahého prispôsobenia.

**Štát.** Obstarávacie procesy, požiadavky na bezpečnostnú certifikáciu a
obmedzenia suverenity údajov často ovládajú toto rozhodnutie viac, než by
naznačovalo samotné porovnanie funkcií či nákladov. Zainteresovaných z
obstarávania a bezpečnosti zapojte skoro do hodnotenia a buďte pripravení, že
možnosť budovania tu bude skutočne lákavejšia než v porovnateľnom kontexte
súkromného sektora, práve kvôli týmto obmedzeniam, nie preto, že by budovanie
bolo z podstaty lepšie.

## Príklady

**Podnik.** Softvérová firma sa najprv pokúsila vybudovať plne vlastnú
platformu metrík pokrývajúcu každú rodinu metrík od časti 2 po časť 6,
viacročné úsilie, ktoré spotrebovalo značnú inžiniersku kapacitu a pri
štandardizovaných metrikách DORA a revízií stále zaostávalo za zrelými
komerčnými ponukami. Revidovaná stratégia pre tieto komoditné metriky prijala
komerčnú platformu a uvoľnila interný platformový tím, aby sa sústredil výlučne
na budovanie telemetrie korelácie s obchodnými výsledkami a jednotkovej
ekonomiky (témy 5.3, 5.4) skutočne špecifickej pre obchodný model firmy, ktorú
by žiadny komerčný nástroj neposkytol z krabice. Tento hybridný prístup
priniesol úplnejší, skutočne užitočnejší program metrík za jediný rok, než
stratégia budovania všetkého dosiahla za dva.

**Štát.** Počiatočné hodnotenie komerčných platforiem inžinierskej analytiky
vo federálnej agentúre zistilo, že žiadny dostupný dodávateľ nespĺňa požiadavky
agentúry na suverenitu údajov, ktoré prikazovali, aby všetky údaje o
inžinierskych metrikách ostali v konkrétnych certifikovaných štátnych dátových
centrách. Namiesto úplného opustenia možnosti kúpy agentúra identifikovala
menší okruh dodávateľov ponúkajúcich štátom certifikované nasadenie v
suverénnom cloude za miernu prirážku k bežným komerčným cenám a úspešne
nasadila hybridný program: kúpené nástroje pre komoditnú vrstvu metrík v rámci
požadovanej hranice suverenity a vlastné nástroje pre špecifické potreby
telemetrie výsledkov pre občanov, ktoré žiadny dostupný komerčný dodávateľ
neriešil bez ohľadu na suverenitu.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom zámernej hybridnej stratégie postaviť verzus kúpiť je vyhnutie sa obom
režimom zlyhania, ktoré ilustrujú príklady tejto témy: premárnenej viacročnej
inžinierskej investícii do budovania komoditnej schopnosti, ktorá na trhu už
lacno existuje, a frustrácii a prípadným nákladom na prispôsobenie pri
vtláčaní skutočne organizačne špecifickej potreby do nevhodného komerčného
nástroja. Podnikový príklad vyššie to ukazuje konkrétne: hybridný prístup
priniesol za rok viac skutočnej hodnoty než budovanie všetkého za dva.

Celkové náklady vlastníctva oboch ciest zahŕňajú náklady na integráciu, často
podceňované, a pri kúpených nástrojoch priebežné riziko uzamknutia u
dodávateľa, ak prenosnosť údajov nie je vopred zmluvne potvrdená a chránená.
Realistické rozpočtovanie oboch namiesto úzkeho zamerania na licenčné poplatky
či samotné hodiny vývoja dáva pri oboch možnostiach oveľa presnejší obraz
celkových nákladov.

## Antivzory a úskalia

- **Budovanie vlastných nástrojov pre dobre štandardizované komoditné
  metriky:** duplikuje inžinierske úsilie, do ktorého mnohí dodávatelia už
  výrazne investovali.
- **Kúpa komerčných nástrojov pre skutočne organizačne špecifickú telemetriu
  výsledkov bez predchádzajúceho overenia vhodnosti:** hrozí drahé nevhodné
  prispôsobenie či nenaplnená potreba.
- **Žiadne posúdenie exportu a prenosnosti údajov pred záväzkom k
  dodávateľovi:** hrozí trvalé drahé uzamknutie objavené až pri pokuse o
  odchod.
- **Podcenenie nákladov na integráciu na ktorejkoľvek strane rozhodnutia:**
  vytvára nepresné porovnanie celkových nákladov a nereálne harmonogramy.
- **Ignorovanie obmedzení obstarávania, bezpečnosti či suverenity do neskorej
  fázy hodnotenia:** premárni úsilie na možnosti, ktoré sa ukážu
  neživotaschopné z dôvodov nesúvisiacich so schopnosťami.
- **Brať to ako jediné rozhodnutie všetko alebo nič:** prehliadne hybridný
  prístup, ktorý najlepšie zodpovedá skutočným zmiešaným potrebám väčšiny
  organizácií.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Rozhodnutia o nástrojoch sa robia náhodne bez
  zámernej analýzy postaviť verzus kúpiť či zváženia prenosnosti údajov.
- **Úroveň 2, Rozvoj:** Nejaká analýza prebieha, ale náklady na integráciu sa
  bežne podceňujú a hybridný prístup sa zámerne nezvažuje.
- **Úroveň 3, Štandardizácia:** Zámerná hybridná stratégia dôsledne priraďuje
  komoditné metriky kúpeným nástrojom a organizačne špecifickú telemetriu
  výsledkov postaveným.
- **Úroveň 4, Riadenie:** Prenosnosť údajov je potvrdená a zmluvne chránená pri
  všetkých kúpených nástrojoch a obmedzenia obstarávania, bezpečnosti a
  suverenity sa zohľadňujú výslovne a včas.
- **Úroveň 5, Orchestrácia:** Krajina nástrojov organizácie odráža zrelú zámernú
  hybridnú stratégiu, pravidelne prehodnocovanú, ako sa vyvíjajú komerčné
  ponuky a potreby organizácie, s preukázanou hodnotou kúpených aj postavených
  súčastí.

## Námety na diskusiu

1. Ktorej našej súčasnej metrike by najviac prospelo prispôsobenie, ktoré dnes nedostávame?
2. Potvrdili sme, že by sme v prípade zmeny dodávateľa mohli exportovať všetky historické údaje o metrikách?
3. Zohľadnilo naše posledné rozhodnutie o nástrojoch realisticky náklady na integráciu?
4. Ktoré obmedzenie obstarávania, bezpečnosti či suverenity možno podceňujeme?
5. Ako by vyzerala zámerná hybridná stratégia pre našu konkrétnu sadu metrík?

## Hlavné poznatky

- Zriedka ide o všetko alebo nič; väčšina zrelých programov **spája kúpené
  nástroje pre komoditné metriky s postavenými pre organizačne špecifickú
  telemetriu výsledkov**.
- **Štandardizované metriky kupujte** (DORA, analytika revízií, infraštruktúra
  prieskumov); **skutočne organizačne špecifické** meranie výsledkov
  **budujte**.
- Pred záväzkom k dodávateľovi posúďte **vlastníctvo a prenosnosť údajov**;
  uzamknutie je trvalým rizikom, nie len nepríjemnosťou.
- **Náklady na integráciu rozpočtujte realisticky** na oboch stranách
  rozhodnutia; často sa podceňujú.
- **Obmedzenia obstarávania, bezpečnosti a suverenity** môžu prebiť čistý
  výpočet nákladov a prínosov, najmä v štátnych organizáciách.

## Odkazy a ďalšie čítanie

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (rodiny metrík, na ktoré sa analýza tejto témy
  uplatňuje).
- *Cloud FinOps*, by J.R. Storment and Mike Fuller (zásady analýzy nákladov
  použiteľné na rozhodnutia o investíciách do nástrojov).
- Rámec FinOps nadácie FinOps, [finops.org](https://www.finops.org/) (usmernenia praktikov na
  hodnotenie a riadenie nákladov na cloudové a SaaS nástroje).
- Dokumentácia programu U.S. Federal Risk and Authorization Management Program
  (FedRAMP): smerodajné usmernenie k požiadavkám na bezpečnosť a suverenitu
  štátnych cloudových nástrojov.
