# 9.4 Mudelli

Mudelli biex tikkopja u twaħħal għal dokumenti rikorrenti. Eżempji maħduma u mimlija tal-ewwel tnejn jinsabu f'[`docs/examples/`](../examples/index.md).

## Mudell ta' karta tal-metriki

```markdown
# Karta tal-metriki: [isem tat-tim jew tas-sett tal-metriki]

- **Tim:** [it-tim sid]
- **Sid:** [persuna jew irwol imsemmi]
- **Riveduta:** [kadenza, eż. kull tliet xhur]

## Skop

[Sentenza jew tnejn: x'tiggverna din il-karta u għaliex.]

## X'insegwu

| Metrika | Sors tal-verità | Sid |
| --- | --- | --- |
| [metrika] | [sistema] | [sid imsemmi] |

## Dak li mhux l-iskop

[Dikjarazzjoni espliċita ta' għalxiex dawn il-metriki ma jintużawx, eż.
evalwazzjoni tal-prestazzjoni individwali, klassifikazzjoni bejn it-timijiet mingħajr kuntest.]

## Garanziji

[Għal kull metrika b'inċentiv, semmi l-garanzija mqabbla tagħha u liema mudell ta' manipulazzjoni taqbad.]

## Kadenza ta' reviżjoni

[Meta u kif din il-karta terġa' tiġi riveduta; x'iqanqal l-irtirar ta' metrika.]
```

## Mudell ta' speċifikazzjoni ta' dashboard

```markdown
# Speċifikazzjoni ta' dashboard: [isem id-dashboard]

## Udjenza

[Għal min huwa dan id-dashboard, u liema deċiżjoni jinforma. Iddikjara
b'mod espliċitu jekk mhuwiex għall-evalwazzjoni individwali.]

## Tiles (fl-ordni tal-wiri)

1. **[Isem il-metrika]**, [tieqa taż-żmien], [tip ta' ċart]. [Kwalunkwe noti speċifiċi ta'
   viżwalizzazzjoni: regoli tal-assi, annotazzjonijiet.]
2. ...

## Regoli ta' viżwalizzazzjoni

- L-assi jibdew minn żero sakemm ma jiġix iddikjarat mod ieħor, bl-eċċezzjoni
  dokumentata fuq it-tile.
- [Kwalunkwe regoli oħra ta' onestà speċifiċi għall-proġett.]

## Kadenza tal-aġġornament

[Kemm-il darba tiġi aġġornata kull tile, u minn liema sors.]

## X'dan id-dashboard jeskludi deliberatament

[Semmi kwalunkwe ħaġa li tħalliet barra intenzjonalment, u għaliex, eż. għadd tal-attività individwali.]
```

## Mudell ta' aġenda ta' laqgħa ta' reviżjoni tal-metriki

```markdown
# Reviżjoni tal-metriki: [data]

## Attendenti

[Ismijiet u rwoli]

## Metriki riveduti

Għal kull metrika:
- Qari kurrenti u tendenza
- Kwalunkwe moviment barra l-varjazzjoni normali (suġġett 1.6)
- Status tal-garanzija mqabbla, jekk applikabbli
- Deċiżjoni li dan il-qari jinforma, jekk hemm

## Metriki ġodda proposti

[Għaddi kull waħda mil-lista ta' kontroll għar-reviżjoni ta' metrika ġdida, suġġett 9.3.]

## Metriki kkunsidrati għall-irtirar

[Liema metriki ma nformaw l-ebda deċiżjoni fl-aħħar żewġ ċikli?]

## Azzjonijiet

| Azzjoni | Sid | Skadenza |
| --- | --- | --- |
| | | |
```

## Mudell ta' postmortem mingħajr tort

```markdown
# Postmortem: [isem l-inċident], [data]

## Sommarju

[Paragrafu wieħed: x'ġara, impatt fuq l-utenti, tul.]

## Kronoloġija

- Detezzjoni: [ħin, kif ġiet identifikata]
- Rikonoxximent: [ħin, min irrisponda]
- Riżoluzzjoni: [ħin, x'irranġaha]

## Severità

[Klassifikazzjoni kontra kriterji dokumentati, suġġett 6.2.]

## Kawża fundamentali

[X'ippermetta li dan iseħħ, imfassal bħala mistoqsija dwar is-sistema, mhux dwar
individwu.]

## X'mar tajjeb

[Affarijiet speċifiċi li ħadmu fir-rispons.]

## Azzjonijiet

| Azzjoni | Sid | Skadenza |
| --- | --- | --- |
| | | |

## Segwitu

[Konferma li l-azzjonijiet ġew segwiti sat-tlestija, skont iċ-ċiklu ta'
reviżjoni li jmiss.]
```

## Mudell ta' każ tar-ROI

```markdown
# Każ tar-ROI: [isem l-inizjattiva]

## Spiża (spiża totali tas-sjieda, suġġett 5.5)

- Bil-quddiem: [spiża tal-iżvilupp]
- Kontinwa: [manutenzjoni, infrastruttura, appoġġ, fis-sena]
- Spiża tal-opportunità: [x'ieħor setgħet tagħmel din il-kapaċità]

## Benefiċċju (evidenza dokumentata, suġġetti 5.1-5.3)

- [Benefiċċju 1], muri minn [sors tad-data]
- [Benefiċċju 2], muri minn [sors tad-data]

## Firxa u suppożizzjonijiet

- Każ konservattiv: [figura]
- Każ ottimist: [figura]
- Suppożizzjoni ewlenija li tmexxi l-firxa: [semmiha]

## Fatturi li jħawdu kkunsidrati u esklużi

[X'ieħor jista' jispjega l-benefiċċju mbassar, u għaliex ġie eskluż
jew ikkunsidrat.]

## Kontroll wara t-tlestija (imla wara li l-inizjattiva titlesta)

- Riżultat attwali: [figura]
- Imqabbel mal-firxa mbassra: ['il fuq / fi ħdan / taħt]
- X'jgħallimna dan għall-istima li jmiss: [nota]
```
