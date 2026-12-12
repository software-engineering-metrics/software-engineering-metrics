# 9.4 Mga template

Mga template na kokopyahin at idi-dikit para sa paulit-ulit na dokumento. Nasa [`docs/examples/`](../mga-halimbawa/index.md) ang napunan nang
halimbawa ng unang dalawa.

## Template ng metrics charter

```markdown
# Metrics charter: [pangalan ng team o hanay ng sukatan]

- **Team:** [may-aring team]
- **May-ari:** [pinangalanang tao o tungkulin]
- **Sinusuri:** [ritmo, hal. quarterly]

## Layunin

[Isa o dalawang pangungusap: ano ang pinamamahalaan ng charter na ito at bakit.]

## Ano ang sinusubaybayan

| Sukatan | Pinagkukunan ng katotohanan | May-ari |
| --- | --- | --- |
| [sukatan] | [sistema] | [pinangalanang may-ari] |

## Mga di-layunin

[Hayag na pahayag kung para saan hindi ginagamit ang mga sukatang ito, hal.
ebalwasyon ng pagganap ng indibidwal, pagraranggo ng mga team nang walang konteksto.]

## Mga guardrail

[Para sa bawat may-insentibong sukatan, pangalanan ang kaparehang guardrail at kung anong
padron ng paggi-game ang nahuhuli.]

## Ritmo ng pagsusuri

[Kailan at paano babalikan ang charter; ano ang magbubunsod ng pagreretiro ng isang
sukatan.]
```

## Template ng espesipikasyon ng dashboard

```markdown
# Espesipikasyon ng dashboard: [pangalan ng dashboard]

## Tagapakinig

[Para kanino ang dashboard, at anong desisyon ang pinababatiran. Hayag na isaad kung
hindi para sa ebalwasyon ng indibidwal.]

## Mga tile (ayon sa pagkakasunod ng pagpapakita)

1. **[Pangalan ng sukatan]**, [takdang panahon], [uri ng tsart]. [Anumang tiyak na
   tala sa biswalisasyon: tuntunin sa axis, anotasyon.]
2. ...

## Mga tuntunin sa biswalisasyon

- Nagsisimula sa zero ang mga axis maliban kung iba ang nakasaad, na nakadokumento sa
  tile ang eksepsiyon.
- [Anumang iba pang tuntunin ng katapatan na tiyak sa proyekto.]

## Ritmo ng pag-refresh

[Kung gaano kadalas nag-a-update ang bawat tile, at mula sa anong pinagkunan.]

## Sadyang hindi isinama ng dashboard na ito

[Pangalanan ang anumang sadyang iniwan, at bakit, hal. bilang ng aktibidad ng
indibidwal.]
```

## Template ng agenda ng pulong sa pagsusuri ng sukatan

```markdown
# Pagsusuri ng sukatan: [petsa]

## Mga dumalo

[Mga pangalan at tungkulin]

## Mga sinuring sukatan

Sa bawat sukatan:
- Kasalukuyang basa at takbo
- Anumang paggalaw na labas sa normal na pagbabago (paksa 1.6)
- Katayuan ng kaparehang guardrail, kung nalalapat
- Desisyong pinababatiran ng basang ito, kung mayroon

## Mga iminumungkahing bagong sukatan

[Idaan ang bawat isa sa checklist sa pagsusuri ng bagong sukatan, paksa 9.3.]

## Mga sukatang isinasaalang-alang na iretiro

[Aling sukatan ang walang pinabatirang desisyon sa huling dalawang siklo?]

## Mga aksiyon

| Gawain | May-ari | Takda |
| --- | --- | --- |
| | | |
```

## Template ng postmortem na walang paninisi

```markdown
# Postmortem: [pangalan ng insidente], [petsa]

## Buod

[Isang talata: ano ang nangyari, epekto sa user, tagal.]

## Takbo ng pangyayari

- Pagtuklas: [oras, paano natuklasan]
- Pagkilala: [oras, sino ang tumugon]
- Paglutas: [oras, ano ang nag-ayos]

## Kalubhaan

[Pag-uuri laban sa nakadokumentong pamantayan, paksa 6.2.]

## Ugat na sanhi

[Ano ang nagpahintulot na mangyari ito, ibinalangkas na tanong sa sistema, hindi sa
indibidwal.]

## Ano ang naging maayos

[Mga tiyak na bagay na gumana sa pagtugon.]

## Mga aksiyon

| Gawain | May-ari | Takda |
| --- | --- | --- |
| | | |

## Pagsubaybay

[Kumpirmasyong sinubaybayan hanggang matapos ang mga aksiyon, ayon sa
susunod na siklo ng pagsusuri.]
```

## Template ng kaso ng ROI

```markdown
# Kaso ng ROI: [pangalan ng inisyatiba]

## Gastos (total cost of ownership, paksa 5.5)

- Paunang gastos: [gastos sa pagbuo]
- Tuluy-tuloy: [maintenance, imprastruktura, suporta, bawat taon]
- Opportunity cost: [ano pa sana ang nagawa ng kapasidad na ito]

## Pakinabang (nakadokumentong ebidensiya, paksa 5.1-5.3)

- [Pakinabang 1], pinatutunayan ng [pinagkunan ng datos]
- [Pakinabang 2], pinatutunayan ng [pinagkunan ng datos]

## Saklaw at mga palagay

- Konserbatibong kaso: [numero]
- Optimistikong kaso: [numero]
- Pangunahing palagay na nagtutulak ng saklaw: [pangalanan]

## Mga nakalilitong salik na isinaalang-alang at inalis

[Ano pa ang maaaring magpaliwanag sa inaasahang pakinabang, at bakit inalis
o isinaalang-alang.]

## Pagsusuri pagkatapos makumpleto (punan matapos ang inisyatiba)

- Aktuwal na kinalabasan: [numero]
- Kumpara sa inaasahang saklaw: [lampas / loob / kulang]
- Ano ang itinuturo nito sa susunod na pagtataya: [tala]
```
