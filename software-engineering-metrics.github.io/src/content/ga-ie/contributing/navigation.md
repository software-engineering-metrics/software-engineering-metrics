# Nascleanúint: conas a oibríonn na comhaid ghinte

In aghaidh an lógchaighdeáin, gintear ceithre dhéantán nascleanúna ó ábhair an
lógchaighdeáin sin, ní scríobhtar de láimh iad (móide `README.md`, a ghintear uair
amháin don lógchaighdeán tagartha, `en-gb-oxendict`):

- `README.md` (clár na n-ábhar ar leathanach baile an stórais; an lógchaighdeán tagartha amháin)
- `locales/<locale>/index.md` (leathanach baile an tsuímh fhoilsithe)
- `locales/<locale>/front-matter/table-of-contents.md`
- `locales/<locale>/topics/09-07-index.md` (an t-innéacs ábhar, le naisc)

Is é
[`tools/gen_nav.py`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/tools/gen_nav.py)
a tháirgeann iad. Ná cuir in eagar de láimh iad, mar scríobhfaidh an chéad
ghiniúint eile thar d'athrú.

## Cathain a athghinfidh tú

Rith `just nav` (nó `python3 tools/gen_nav.py`) aon uair a:

- chuireann tú ábhar leis, a bhaineann tú ceann, a athainmníonn tú ceann, nó a
  athuimhríonn tú ceann, nó
- a athraíonn tú ceannteideal `# N.M Title` ábhair (úsáideann clár na n-ábhar é).

Rith `python3 tools/localize.py` ar dtús má d'athraigh tú aon rud faoi
`locales/en-gb-oxendict/`, ionas go mbeidh ábhair na dtrí lógchaighdeán eile (agus
a dteidil ghinte) cothrom le dáta sula léifidh `gen_nav.py` iad; féach
[`spec/locales.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md).

## Conas a oibríonn sé

I gcás gach lógchaighdeáin, léann `gen_nav.py` gach comhad
`locales/<locale>/topics/*.md`, sórtálann sé de réir uimhir dheachúlach iad,
grúpálann sé de réir coda iad, agus:

- tógann sé clár na n-ábhar cuid ar chuid ó theideal H1 gach ábhair,
- scríobhann sé é isteach in `locales/<locale>/index.md` agus in
  `locales/<locale>/front-matter/table-of-contents.md` (agus, don lógchaighdeán
  tagartha amháin, `README.md`),
- scanann sé na hábhair shubstainteacha (Codanna 1 go 8) ar liosta seasta
  príomhthéarmaí agus scríobhann sé an t-innéacs ábhar chuig
  `locales/<locale>/topics/09-07-index.md`.

Déantar an téacs comhroinnte buncloiche (alt an réamhrá, "Conas an leabhar seo a
léamh", "Téamaí trasghearrthacha", agus teidil na gcodanna) a logánú ar an
mbealach céanna le prós na n-ábhar, trí fheidhmeanna lógchaighdeáin
`tools/localize.py`, ionas go léifidh na leathanaigh ghinte go nádúrtha i ngach
lógchaighdeán.

Maireann teidil na gcodanna san fhoclóir `PART_TITLES` gar do bharr na scripte.
Úsáideann an gineadóir ceannteidil choda le hidirstad ("Part 2: Delivery and Flow
Metrics"), gan daiseanna fada choíche.

## Cad nach mbaineann sé leis

Is í an tsonraíocht ag fréamh an stórais (`spec/index.md`, `spec/structure.md`,
agus a compánaigh) foinse na fírinne a scríobhtar de láimh. Ní scríobhann an
gineadóir í, agus ní cuid den suíomh foilsithe í. Má athraíonn tú an struchtúr,
nuashonraigh `spec/structure.md` tú féin, ansin rith `just nav` do na comhaid
dhíorthaithe agus `just test` chun a dheimhniú go bhfuil gach rud i gceart.
