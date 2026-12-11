# Rannpháirtíocht

Go raibh maith agat as cuidiú leis an leabhar seo a fheabhsú. Tá fáilte roimh
rannpháirtíochtaí de gach méid, ó bhotún cló a cheartú go hábhar nua a scríobh.

## Bunrialacha

Leanann an leabhar stíl tí dhian. Na bunghnéithe:

- Gan daiseanna fada. Úsáid camóg, idirstad, lúibíní, nó dhá abairt.
- Gan frásaíocht stoc (na foirmlí "ní hamháin ... ach freisin" agus a leithéidí).
- Scríbhneoireacht the, shimplí, dhíreach. Labhair leis an léitheoir mar "tú."
  Abairtí gearra.
- Sainmhínigh téarmaí ar an gcéad úsáid. Nasc príomhchoincheapa le Wikipedia ar
  an gcéad lua.
- Tagairtí fíora amháin.
- Ainmníonn gach ábhar faoi theaghlach méadrachtaí a veicteoir cluicheála agus a
  ráille cosanta.

Tá na rialacha iomlána in `spec/conventions.md` ag fréamh an stórais, agus is iad
na [rialacha stíle](rialacha-stíle.md) an leagan gairid. Cuireann na tástálacha na
codanna meicniúla i bhfeidhm.

## Socrú

Teastaíonn Python 3 agus [just](https://github.com/casey/just) uait. Coinníonn
an stóras seo ábhar agus sonraíocht an leabhair, móide an suíomh SvelteKit
(`software-engineering-metrics.github.io/`) a dhéanann an suíomh gréasáin
foilsithe de.

```sh
just         # liostaigh na tascanna
just test    # rith an tsraith bhailíochtaithe
just nav     # athghin na comhaid nascleanúna ginte
just stats   # comhairimh ábhar agus focal
```

## Athrú a dhéanamh

1. Léigh an treoir ábhartha: [údarú](údarú.md) d'ábhair,
   [nascleanúint](nascleanúint.md) do na comhaid ghinte,
   [tástáil](tástáil.md) do na tástálacha.
2. Déan an t-athrú is lú a dhéanann an obair.
3. Má chuir tú ábhar leis, má bhain tú ceann, má d'athainmnigh tú ceann, nó má
   d'athuimhrigh tú ceann, nuashonraigh `spec/structure.md` ag fréamh an stórais
   agus rith `just nav`.
4. Rith `just test`. Caithfidh sé pas a fháil.
5. Cuir iontráil aon líne leis an [loga athruithe](../tionscadal/loga-athruithe.md) faoi
   **Unreleased**.

## Cad air ar cheart oibriú

- Ceartaigh botúin, sleachta doiléire, nó tagairtí as dáta.
- Feabhsaigh samplaí, go háirithe cinn nithiúla fiontair agus rialtais.
- Fíoraigh tagairtí in aghaidh foinsí fíora.
- Líon bearnaí i gclúdach ábhair gan an teimpléad a bhriseadh.

## Cad ba cheart a sheachaint

- Ná cuir na comhaid ghinte in eagar de láimh (`README.md`, `index.md` gach
  lógchaighdeáin, `front-matter/table-of-contents.md`, agus
  `topics/09-07-index.md`). Athraigh na hábhair agus rith `just nav` ina ionad.
- Ná cuir `en-001`, `en-gb`, ná `en-us` in eagar go díreach; díorthaítear iad ó
  `en-gb-oxendict` ag `tools/localize.py`.
- Ná cuir ábhar leis gan `spec/structure.md` a nuashonrú freisin.
- Ná tabhair isteach daiseanna fada ná na frásaí coiscthe; teipfidh ar na
  tástálacha.

## Fadhbanna a thuairisciú

Oscail saincheist a chuireann síos ar an bhfadhb, ar an gcomhad agus ar an ábhar,
agus, san áit a mbaineann, ar an bhfoinse nó an tagairt cheart. Is fusa gníomhú
ar thuairiscí beaga, sonracha.
