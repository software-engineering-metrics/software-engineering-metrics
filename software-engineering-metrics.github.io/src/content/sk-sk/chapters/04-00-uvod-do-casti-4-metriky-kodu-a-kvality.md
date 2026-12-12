# 4.0 Úvod do časti 4: Metriky kódu a kvality

Časti 2 a 3 merali, ako sa práca pohybuje a ako sa darí ľuďom, ktorí ju
vytvárajú. Táto časť sa obracia na samotný artefakt: kód a to, čo o jeho
kvalite metrika môže a nemôže povedať. Metriky kvality kódu majú najdlhšiu
históriu zo všetkých rodín metrík v tejto knihe, cyklomatická zložitosť
pochádza z roku 1976, a rovnako dlhú históriu zneužívania. Táto časť berie tú
históriu vážne: každá téma menuje skutočne užitočný signál spolu s konkrétnym a
dobre zdokumentovaným spôsobom, ako sa tento signál obchádza, keď sa stane
cieľom.

Spoločnou niťou týchto šiestich tém je, že žiadna jediná metrika kódu sama
nezachytí kvalitu a niekoľko z najpopulárnejších aktívne zavádza, keď sa
sledujú izolovane. Vysoké percento pokrytia testmi môže existovať spolu s
testmi, ktoré neoverujú nič zmysluplné. Nízke skóre zložitosti môže
existovať spolu s kódom, ktorý je technicky jednoduchý, ale pojmovo
nesúrodý. Témy tejto časti párujú svoju hlavnú metriku s doplnkovou
kontrolou, ktorá zachytí jej konkrétne slepé miesto: zložitosť s kontextom
udržiavateľnosti, pokrytie s mutačným testovaním, obrat kódu s analýzou
horúcich miest, statickú analýzu s ľudským úsudkom a technický dlh s
prioritizovanou nápravou namiesto neustále rastúceho nemilovaného backlogu.

Pre veľké tímy sú metriky kódu a kvality tým, čo umožňuje spravovať kódovú
základňu priveľkú na to, aby ju jeden človek udržal v hlave. Päťčlenný tím sa
môže oprieť o spoločné nevyslovené vedomosti o tom, ktoré časti systému sú
krehké; organizácia s päťsto inžiniermi a desiatkami služieb potrebuje
inštrumentované signály, aby tú krehkosť systematicky našla. Podniky a štátne
organizácie, ktoré často nesú kódové základne merané skôr v desaťročiach než v
rokoch, sa na metriky tejto časti spoliehajú pri určovaní, kde obmedzená
investícia do údržby prinesie najviac.

## Témy v tejto časti

- **4.1 Metriky zložitosti kódu:** Cyklomatická zložitosť a jej príbuzné, čo
  skutočne predpovedajú a ich dobre zdokumentované riziko obchádzania.
- **4.2 Pokrytie testmi a účinnosť testov:** Prečo percento pokrytia samo
  hovorí menej, než sa zdá, a ako mutačné testovanie medzeru zapĺňa.
- **4.3 Obrat kódu a analýza horúcich miest:** Nájdenie konkrétneho malého
  zlomku kódovej základne zodpovedného za neúmerný podiel chýb a nákladov na
  údržbu.
- **4.4 Statická analýza a metriky zápachov kódu:** Automatizované signály
  kvality kódu, ich skutočná hodnota a hranice voči ľudskému úsudku.
- **4.5 Meranie technického dlhu:** Premena neviditeľného, neformálne
  rozoberaného záväzku na viditeľné, prioritizované a spravovateľné portfólio.
- **4.6 Metriky dokumentácie a znalostí:** Meranie toho, či dokumentácia
  skutočne pomáha, nie len či existuje.

## Ako tieto témy súvisia

Týchto šesť tém stavia od najmenšej jednotky kódu smerom von. Téma 4.1
začína na úrovni jednej funkcie či metódy; téma 4.2 sa pýta, či testy naozaj
overujú správanie tejto jednotky; téma 4.3 sa vzdiaľuje, aby našla, ktoré
súbory a moduly v celej kódovej základni si zaslúžia pozornosť ako prvé; téma
4.4 pridáva vrstvu automatizovaných nástrojov, ktoré ich všetky priebežne
prechádzajú; téma 4.5 mení nahromadené zistenia zo všetkých štyroch na
spravovaný a prioritizovaný backlog namiesto rozptýlenej neriešenej obavy; a
téma 4.6 uzatvára časť meraním toho, či sú znalosti potrebné na bezpečnú
údržbu toho všetkého naozaj zdokumentované a nájditeľné.

Táto časť sa priamo viaže späť na metriky stability z časti 2: miera
neúspešných zmien (téma 2.10) je z veľkej časti následným dôsledkom kvality
kódu, ktorú táto časť meria proti prúdu. Viaže sa aj dopredu na produktové
metriky časti 5, pretože uniknuté chyby (téma 5.1) sa často dajú vystopovať
presne k horúcim miestam zložitosti a medzerám v pokrytí, ktoré má táto časť
vyniesť skôr, než sa vôbec dostanú do produkcie.
