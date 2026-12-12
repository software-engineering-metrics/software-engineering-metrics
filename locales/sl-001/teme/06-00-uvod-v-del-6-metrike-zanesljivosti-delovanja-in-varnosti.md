# 6.0 Uvod v del 6: Metrike zanesljivosti, delovanja in varnosti

Del 2 je obravnaval, kako sprememba pride od commita v produkcijo; ta del
obravnava, kaj se zgodi, ko tam teče, neomejeno dolgo, v resničnih razmerah, ki
jih ekipa ne more povsem nadzirati. Metrike zanesljivosti, delovanja in varnosti
so kraj, kjer se obljube programskega inženirstva srečajo z vzdržano
resničnostjo: ne »ali je to uvajanje uspelo«, temveč »ali sistem še naprej
deluje, noč za nočjo, pod obremenitvijo, pod napadom in pod bremenom dežurne
rotacije, ki mora biti vzdržna leta, ne le do naslednjega incidenta«.

Štiri teme tega dela sledijo namernemu loku. Kazalniki in cilji ravni storitve
(tema 6.1) vzpostavijo besedišče in disciplino postavljanja ciljev, na katerih
temelji vse drugo v tem delu. Metrike incidentov (tema 6.2) merijo, kaj se
zgodi, ko je cilj zgrešen. Metrike dežurstva in zmogljivosti (tema 6.3) merijo
človeški in infrastrukturni strošek ohranjanja cilja. Metrike varnosti in
ranljivosti (tema 6.4) isto disciplino zanesljivosti razširijo na ločeno, a tesno
povezano tveganje: ne »ali bo to samo odpovedalo«, temveč »ali bo nekdo namenoma
povzročil, da odpove«. Vse štiri teme delijo osrednjo disciplino te knjige:
poimenujte metriko, poimenujte, kako se izigra, in jo parite z varovalom, ki to
izigravanje ujame.

Za velike ekipe so metrike tega dela kraj, kjer inženirske obljube postanejo
pogodbene in, v javnem okolju, včasih pravne. Velika podjetja sklepajo pogodbe o
ravni storitve na metrikah, ki jih uvaja tema 6.1, z resničnimi finančnimi kaznimi
za zgrešitev; javne organizacije upravljajo kritično javno infrastrukturo, kjer
ima odpoved zanesljivosti ali varnosti posledice daleč onkraj bilance enega
podjetja. Ta del to težo ves čas jemlje resno.

## Teme v tem delu

- **6.1 Kazalniki in cilji ravni storitve ter proračuni napak:** Besedišče in
  disciplina postavljanja ciljev, na katerih temelji ves inženiring
  zanesljivosti, in kako proračun napak zanesljivost spremeni v vir, ki ga je
  mogoče porabiti in upravljati, namesto nedosegljivega absoluta.
- **6.2 Metrike incidentov: zaznavanje, odziv in okrevanje:** Merjenje, kako hitro
  organizacija opazi, se odzove in odpravi odpoved, ter disciplina brez
  obtoževanja, ki to merjenje ohranja pošteno.
- **6.3 Metrike dežurstva, zmogljivosti in operativne obremenitve:** Človeški in
  infrastrukturni strošek ohranjanja zanesljivosti in zakaj se nevzdržno dežurno
  breme sčasoma pokaže kot težava zanesljivosti.
- **6.4 Metrike upravljanja varnosti in ranljivosti:** Razširitev istega
  discipliniranega, z varovali parnega pristopa na varnostno tveganje, od odkritja
  ranljivosti do sanacije.

## Kako se te teme povezujejo

Tema 6.1 postavi temelj, na katerem gradi vsaka poznejša tema tega dela: brez
jasnega cilja ravni storitve vprašanji »kako hud je bil ta incident« (tema 6.2)
in »ali je naše dežurno breme vzdržno« (tema 6.3) nimata skupne referenčne točke.
Metrike incidentov iz teme 6.2 so v pravem pomenu zapis porabe proračuna napak,
ki ga uvaja tema 6.1; tema 6.3 meri vzdržnost človeškega sistema, odgovornega, da
ta poraba ostane v proračunu; tema 6.4 pa isto razmišljanje s ciljem in
proračunom uporabi na varnostni drži, ki, neizmerjena, dobi pozornost praviloma le
odzivno, po incidentu, namesto proaktivno.

Ta del se neposredno navezuje na del 2: stopnja neuspešnih sprememb in čas
okrevanja po neuspelem uvajanju po DORA (oboje v temi 2.10) sta vodilni kazalnik
oziroma primer metrik incidentov tega dela. Navezuje se tudi naprej na del 8,
kjer se napotki o nadzornih ploščah in zrelosti programa močno opirajo na model
proračuna napak tega dela kot izdelan primer, kako abstraktni cilj
(zanesljivost, varnost) spremeniti v konkretnega, sledljivega, neabsolutnega, ki
ga ekipa lahko res upravlja iz dneva v dan.
