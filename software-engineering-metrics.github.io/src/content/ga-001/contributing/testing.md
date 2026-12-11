# Tástáil: an tsraith bhailíochtaithe

## Rith í

```sh
just test
# nó
python3 tests/validate.py
```

Ritheann sí ó áit ar bith agus ní theastaíonn uaithi ach Python 3 (gan pacáistí
tríú páirtí, gan líonra). Priontálann sí líne amháin in aghaidh gach seiceála agus
scoireann sí le cód neamh-nialasach má theipeann ar aon seiceáil, mar sin oibríonn
sí in CI agus mar chrúca réamhghealltanais.

## Cad a sheiceálann sí

- **An líon ábhar a bhfuiltear ag súil leis** (an tairiseach ag barr na scripte).
- **Uimhriú leanúnach** laistigh de gach cuid, ag tosú ag N.0.
- **Meaitseálann an H1 uimhir dheachúlach ainm an chomhaid** do gach ábhar.
- **Meaitseálann teidil H1 `spec/structure.md`** carachtar ar charachtar, ní
  díreach an uimhir dheachúlach tosaigh.
- **Tá na rannáin riachtanacha** i ngach ábhar ábhair (Codanna 1 go 8, ábhar N.1
  agus os a chionn), **in ord beacht an teimpléid**.
- **Íoslíon focal** do gach ábhar ábhair (1,500 focal), le liosta eisceachtaí sa
  script d'eisceachtaí d'aon ghnó.
- **Gan daiseanna fada** in aon chomhad Markdown.
- **Daiseanna gearra idir dhigití amháin**, mar sin éiríonn le "2.1–2.8" agus
  teipeann ar gach rud eile.
- **Gan frásaí coiscthe** ("not only", "but also", "load-bearing").
- **Réitíonn gach nasc inmheánach `.md`.**
- **Díríonn crostagairtí próis ar fhíorábhair**: teipeann ar thagairt d'uimhir
  ábhair nach bhfuil comhad comhfhreagrach di ar diosca, ag úsáid an phatrúin
  tagartha chéanna a úsáideann nascadh uathoibríoch an tsuímh fhoilsithe.
- **Tá naisc Wikipedia dea-fhoirmithe** (`https://en.wikipedia.org/wiki/...`).
- **Meaitseálann `spec/structure.md` na comhaid ar diosca**, sa dá threo.
- **Nascann README, an leathanach baile, agus leathanach an chláir gach ábhar.**

## Nuair a theipeann ar sheiceáil

Ainmníonn an líne theipthe an comhad agus an fhadhb. Réitigh choitianta:

- Dais fhada aimsithe: athfhoclaigh an abairt chun an dais fhada a bhaint. Ná scrios
  díreach é.
- Rannán ar iarraidh: cuir leis an rannán `##` atá ar iarraidh ó theimpléad an
  ábhair.
- Neamhréir struchtúir: chuir tú ábhar leis nó d'athainmnigh tú ceann gan
  `spec/structure.md` a nuashonrú, nó a mhalairt. Tabhair ar ais i líne iad.
- Nasc briste: ceartaigh an cosán, nó nuashonraigh é tar éis athainmnithe.
- Bearna uimhrithe: athuimhrigh ionas go mbeidh an chuid leanúnach ó N.0.

## Thar an tsraith bhailíochtaithe

- Ritheann `just spell` [codespell](https://github.com/codespell-project/codespell)
  thar an stóras. Is é an rannán `[tool.codespell]` in `pyproject.toml` an
  chumraíocht, lena n-áirítear liosta na ndearfach bréagach a ndéantar neamhaird
  díobh.
- Priontálann `just stats` tuarascáil Markdown (comhairimh focal in aghaidh an
  ábhair, ábhair thanaí, naisc Wikipedia, iontrálacha tagartha) ó `tools/stats.py`.

## Comhtháthú leanúnach

- Ritheann `.github/workflows/test.yml` ar gach iarratas tarraingthe agus ar
  bhrúnna chuig brainsí nach bhfuil ina bpríomhbhrainse: an tsraith bhailíochtaithe
  agus codespell. Ní thógann ná ní imlonnaíonn an stóras seo suíomh; tarlaíonn an
  rindreáil sa stóras ar leith `software-engineering-metrics.github.io`.
- Seiceálann `.github/workflows/links.yml` naisc sheachtracha go seachtainiúil le
  [lychee](https://github.com/lycheeverse/lychee) (patrúin neamhairde in
  `.lycheeignore`) agus coinníonn sé na torthaí in aon saincheist amháin "Link
  checker report". Fanann naisc sheachtracha amach ó chosán na PR d'aon ghnó.

## Nach gclúdaíonn na tástálacha

Seiceálann an tsraith struchtúr agus stíl, ní fírinne. Ní féidir léi a rá an
bhfuil tagairt fíor ná an bhfuil prós cruinn. Fíoraigh tagairtí agus fíricí de
láimh nó le pas taighde. Teastaíonn seiceáil líonra freisin chun a dheimhniú go
bhfuil naisc Wikipedia ann (seachas foirm an naisc), rud a fhágann an tsraith amach
d'aon ghnó ionas gur féidir í a rith as líne.
