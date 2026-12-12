# 4.2 Test coverage at bisa ng pagsubok

## Pangkalahatang-ideya at motibasyon

Sinusukat ng **[test coverage](https://en.wikipedia.org/wiki/Code_coverage)** ang porsiyento ng code na naisakatuparan
ng test suite: line coverage, branch coverage, o ang mas mahigpit na path coverage. Isa ito sa mga pinakamalawakang
sinusubaybayang sukatan sa buong aklat, murang kalkulahin, madaling ipakita bilang iisang porsiyento, at kaya isa sa
mga pinakamadalas ni-game, sa mismong paraang hinuhulaan ng paksa 1.2 para sa anumang sukatang naging target. Maaaring
umabot ng mataas na coverage ang test suite habang halos walang makabuluhang pinatutunayan, dahil sinusukat ng
coverage kung naisakatuparan ang code habang tumatakbo ang pagsubok, hindi kung talagang tiningnan ng pagsubok kung
tama ang asal ng code.

Ang puwang na ito sa pagitan ng coverage at tunay na bisa ng pagsubok ay hindi maliit na talababa; ito ang
pangunahing usapin ng paksang ito. Ang pagsubok na tumatawag sa function at walang ina-assert tungkol sa resulta ay
nagpapataas ng coverage nang kapareho ng pagsubok na lubusang nagpapatunay sa asal ng function sa mga edge case. Ang
lunas na inirerekomenda ng paksang ito, **mutation testing**, na sadyang nagpapasok ng maliliit at artipisyal na
depekto sa code at tinitingnan kung talagang nahuhuli ng test suite, ang direktang sagot sa puwang na ito, at
itinuturing ng paksang ito na kailangang kumplemento ng coverage, hindi opsiyonal na dagdag.

Sa malalaking team, madalas pinagtitibay sa buong organisasyon ang target sa coverage bilang quality gate, mismong uri
ng may-insentibo at lubhang nakikitang sukatan na babala ng paksa 1.2 na pinakanalalantad sa paggi-game. Ang
malalaking organisasyon at pamahalaang nagtatakda ng pangkalahatang kinakailangang porsiyento ng coverage nang walang
kaparehang pagsusuri sa bisa ay, sa epekto, nagbibigay ng insentibo sa mismong padrong paggi-game sa hangganan na
inilalarawan ng aklat: mga walang-saysay na pagsubok na isinulat para lang maabot ang numero, nang walang kaukulang
pagbuti sa aktuwal na pag-iwas sa depekto.

## Mga pangunahing prinsipyo

- **Pagsasakatuparan, hindi pagpapatunay, ang sinusukat ng coverage.** Walang sinasabi ang pagtakbo ng linya sa
  pagsubok kung may tiningnang makabuluhan tungkol dito.
- **Ang target sa coverage na walang pagsusuri sa bisa ay huwarang pagkakaayos ng batas ni Goodhart** (paksa 1.2):
  bumubuti ang numero habang hindi ang tunay na kalidad.
- **Kailangang kumplemento ng coverage ang mutation testing**, hindi pamalit; gamitin nang magkasama.
- **Mas kapaki-pakinabang ang coverage bilang sahig kaysa target na palalakihin.** Ipinakikita ng mababang numero ang
  talagang di-nasubok na code; madalas lumilikha ng lumiliit o negatibong balik ang paghabol sa 100%.
- **Mas mahalaga ang coverage sa kritikal na landas kaysa pare-pareho at pangkalahatang coverage.** Hindi pare-pareho
  ang panganib ng lahat ng code kapag pumalya.

## Mga rekomendasyon

### Gamitin ang coverage para hanapin ang di-nasubok na code, hindi bilang target na palalakihin

Ituring ang ulat ng coverage pangunahin bilang mapa ng walang anumang pagsubok, na tunay na kapaki-pakinabang na
impormasyon, sa halip na markang itutulak patungong 100%. Tunay na puwang na sulit isara ang code na zero ang
coverage; karaniwang higit na mas mababa ang dagdag na halaga ng pagtulak mula 85% hanggang 95% at madalas hindi sulit
ang pagsisikap, lalo kung lumilikha ang pagsisikap ng mababang-halagang pagsubok para lang maabot ang numero.

### Ipareha ang bawat target sa coverage sa mutation testing

Awtomatikong nagpapasok ng maliliit na depekto sa code ang mga tool ng **mutation testing**, binabaligtad ang
comparison operator, binabago ang kondisyon sa hangganan, saka pinatatakbo ang test suite laban sa bawat binagong
bersiyon. Talagang nagpapatunay ng asal ang test suite na "pumapatay" (bumabagsak laban) sa karamihan ng mutant; ang
test suite na mataas ang line coverage pero mababa ang antas ng pagpatay sa mutant ay nagsasakatuparan ng code nang
walang makabuluhang pagtingin. Ang pagparehang ito ang iisang pinakamabisang guardrail laban sa paggi-game sa target sa
coverage, at inirerekomenda ng aklat bilang karaniwang gawi, hindi abanse o opsiyonal na teknik.

### Unahin ang coverage at mutation testing sa mga kritikal na landas

Hindi pare-pareho ang panganib ng lahat ng code. Ang landas ng pagproseso ng bayad, pagsusuri sa authentication, o
script sa paglipat ng datos ay karapat-dapat sa higit na mahigpit na pagsubok kaysa sa bihirang gamiting
administratibong ulat. Sa halip na habulin ang pare-parehong coverage sa buong codebase, tukuyin ang mga landas na
pinakamapanganib at pinakamabigat ang bunga at doon unang ituon ang coverage at mutation testing, tinatanggap ang mas
mababang coverage sa talagang mababang-panganib na code bilang sadya at may-kabatirang kapalit, hindi pagkaligta.

### Bantayan ang tiyak na mga padron ng paggi-game sa coverage

Ang pinakakaraniwang paraan ng paggi-game sa coverage, kapag naging target, ay: pagsubok na tumatawag sa function pero
walang makabuluhang ina-assert sa resulta (paggi-game sa hangganan ng paksa 1.2 na inilapat sa sukatang ito), pag-disable
o pagbura ng pumapalyang pagsubok sa halip na ayusin ang pinagbabatayang problema, at tuluyang pag-alis ng mahirap
subuking code sa pagkalkula ng coverage sa halip na tugunan kung bakit mahirap subukin. Pana-panahong direktang i-audit
ang sample ng pagsubok, binabasa ang aktuwal na assertion, sa halip na magtiwala sa porsiyento lang.

### Magtakda ng sahig sa coverage, hindi kisame, sa CI pipeline

I-configure ang build pipeline na bumagsak kung bumaba ang coverage sa napagkasunduang sahig para sa bagong code, na
pumipigil sa pag-urong, sa halip na hilinging itaas ng bawat pagbabago ang kabuuang numero. Mahalaga ang pagkakaibang
ito: nagpoprotekta ang sahig laban sa pagdulas nang hindi lumilikha ng parehong walang-tigil na presyong pataas na
nagbubunga ng mababang-halagang pagsubok na isinulat para lang itulak pa ang numero.

## Mga kapalit: kalamangan at kahinaan

| Paraan | Kalamangan | Kahinaan |
| --- | --- | --- |
| Porsiyento ng coverage lang | Mura, simple, malawakang suportado ng tool | Madaling i-game; pagsasakatuparan, hindi pagpapatunay, ang sinusukat |
| Coverage kasama ang mutation testing | Pinatutunayang talagang tinitingnan ng pagsubok ang asal, lumalaban sa paggi-game | Mas mabigat sa komputasyon; kailangan ng pamumuhunan sa tool |
| Pare-parehong target sa coverage sa codebase | Simpleng sabihin at ipatupad | Nasasayang ang pagsisikap sa mababang-panganib na code; kulang ang pamumuhunan kaugnay ng panganib sa iba |
| Coverage batay sa panganib, kritikal na landas muna | Nakatuon ang pagsisikap kung saan pinakamahalaga | Kailangan ng paghusga para tamang matukoy ang talagang kritikal na landas |

Ang pangunahing tensiyon ay **kasimplehan laban sa katapatan**. Madaling iulat at gawing target ang iisang porsiyento ng
coverage, pero ang kasimplehang iyon mismo ang nagpapadaling ni-game ito kapag naging numerong may insentibo. Lutasin
ito sa pagtanggap ng dagdag na kasalimuotan ng mutation testing at pag-uuna batay sa panganib bilang gastos ng tapat na
senyales, at sa hayag na pagpapaliwanag sa team kung bakit mas mahalaga ang mas mababang kabuuang coverage na tamang
nakatuon sa kritikal na landas at suportado ng malakas na antas ng pagpatay sa mutant kaysa sa mas mataas at pantay
na ipinamahagi pero mas mahina ang pagpapatunay.

## Mga tanong na pag-uusapan kasama ang inyong team

1. **Ano ang antas ng pagpatay sa mutant sa pinakamapanganib naming landas ng code, at paano ito naihahambing sa
   porsiyento ng coverage sa parehong code?** Ang malaking agwat ng mataas na coverage at mababang antas ang
   pinakamalinaw na tanda na hindi sinasabi ng coverage ang inaakala ninyo.

2. **Nakasulat na ba kami ng pagsubok pangunahin para pataasin ang numero ng coverage, na kaunti ang inisip kung ano
   ang dapat patunayan?** Maging tapat; mas madalas itong mangyari kaysa gustong aminin ng team, lalo sa presyon ng
   deadline kapag hinaharang ng gate ang merge.

3. **Nakatuon ba ang pagsisikap sa coverage sa pinakamapanganib na landas, o pantay na kalat anuman ang bunga kapag
   pumalya ang code?** Imapa ang kasalukuyang distribusyon laban sa tapat na pagtatasa ng panganib at hanapin ang
   di-pagtugma.

4. **Nag-disable o nagbura na ba kami ng pumapalyang pagsubok sa halip na ayusin ang problemang inilantad nito?** Isa
   ito sa pinakamapinsalang anyo ng paggi-game, dahil aktibong inaalis ang tunay na proteksiyon habang halos hindi
   gumagalaw ang iniulat na numero.

5. **Sahig ba para sa bagong code ang ipinatutupad ng CI pipeline, o itinutulak ang laging mas mataas na kisame anuman
   ang lumiliit na balik?** Talakayin kung lumilikha ang disenyo ng gate ng tamang insentibo, proteksiyon sa pag-urong,
   o mali, walang-tigil na presyong pataas na gumagantimpala sa mababang-halagang pagpapalaman.

6. **Anong code ang inalis sa pagkalkula ng coverage, at makatwiran ba o nagtatago ng tunay na puwang sa pagsubok?**
   Suriin ang aktuwal na configuration ng pag-aalis; karaniwang tahimik na lumalaki ang listahang ito nang walang
   bumabalik kung makatwiran pa ang bawat isa.

## Pananaw ayon sa sektor

**Startup.** Madalas di-kailangan sa ganitong kaaga ang pormal na target; direktang ituon ang pagsulat ng pagsubok sa
pinakamapanganib at pinakakritikal sa negosyo na landas (karaniwang bayad o lohika ng ubod na workflow) sa halip na
habulin ang pangkalahatang porsiyento sa codebase na mabilis pang nagbabago at baka malakihang muling isulat.

**Maliit na negosyo.** Awtomatikong iniuulat ng karamihan ng CI platform ang coverage sa kaunting gastos sa pag-setup;
gamitin pangunahin para mapansin ang lubos na di-nasubok na kritikal na code sa halip na habulin ang tiyak na
porsiyento, at isaalang-alang ang mutation testing kapag may kapasidad na kayong kumilos sa inilalantad.

**Malaking organisasyon.** Karaniwan at mabigat ang bungang pagkakamali sa lawak na ito ang pangkalahatang target sa
buong organisasyon, dahil sabay-sabay na nagbibigay ng insentibo sa paggi-game na inilalarawan ng paksa sa
dose-dosenang team. Magtatag ng inaasahang coverage batay sa panganib na nag-iiba ayon sa pagiging kritikal ng
serbisyo, at partikular na mamuhunan sa imprastruktura ng mutation testing para sa pinakamapanganib na sistema.

**Pamahalaan.** Minsan lumilitaw ang kinakailangang coverage sa dokumento ng procurement o pagsunod bilang magaspang at
madaling tukuying kinatawan ng quality assurance. Kung maaari, ipareha ang anumang porsiyentong hinihingi ng kontrata
sa kinakailangang bisa batay sa mutation testing o depekto, para hindi di-sinasadyang gantimpalaan ng insentibo sa
kontrata ang mababang-halagang pagpapalaman na babala ng paksang ito.

## Mga halimbawa

**Malaking organisasyon.** Nagtakda ang pamunuan ng isang e-commerce platform ng 95% na kinakailangang coverage sa
buong kompanya para sa lahat ng bagong code, ipinatupad bilang matigas na CI gate. Natuklasan ng audit makalipas ang
dalawang taon, na udyok ng bugso ng depekto sa production sa diumano'y mahusay na nasubok na code, ang antas ng
pagpatay sa mutant na wala pang 40% sa malaking bahagi ng codebase: nagsusulat ang mga team ng pagsubok na
nagsasakatuparan ng landas nang walang makabuluhang assertion sa asal, para lang malusutan ang gate sa presyon ng
deadline. Pinalitan ng kompanya ang pangkalahatang kinakailangan ng patakarang may antas ayon sa panganib: mahigpit na
coverage at sapilitang mutation testing na lampas 80% ang antas ng pagpatay para sa bayad at authentication, at higit
na mas magaang sahig para sa mababang-panganib na panloob na tool, na kapwa nagbawas ng nasayang na pagsisikap at
masusukat na nagpabuti sa antas ng depekto sa talagang kritikal na landas.

**Pamahalaan.** Kinailangan sa kontrata ng vendor na panatilihin ng sistema ng pagiging karapat-dapat sa benepisyo ng
isang ahensiya sa kalusugan ng publiko ang 90% na coverage. Natuklasan ng pagsusuri matapos ang insidente, kasunod ng
malaking depekto sa pagkalkula ng pagiging karapat-dapat na naipadala kahit natugunan ang coverage, na ganap na naabot
ng responsableng function ang coverage sa mga pagsubok na tumatawag dito na may wastong input pero hindi kailanman
sumubok ng kondisyon sa hangganan o di-wastong input, mismong kung saan naganap ang depekto. Hinihingi na ngayon ng
binagong kontrata ang nakadokumentong marka ng mutation testing kasabay ng coverage para sa anumang code sa pagkalkula
ng pagiging karapat-dapat, na isinara ang tiyak na puwang na nagpahintulot sa sumusunod pero di-mabisang pagsubok na
tumugon sa kontrata.

## Katwirang pangnegosyo: motibasyon, ROI, at TCO

Ang balik ng pagpareha ng coverage sa mutation testing ay paghuli sa agwat ng mukhang at aktuwal na kalidad ng
pagsubok bago ito magdulot ng depekto sa production. Malinaw na ipinakikita ng halimbawa ng e-commerce ang padron:
lumikha ang kinakailangang coverage lang ng huwad na pakiramdam ng seguridad na kalaunan ay inilantad ng bugso ng
depekto sa higit na mas malaking gastos kaysa sa pamumuhunan sa mutation testing na nakahuli sana nang mas maaga.

Kasama sa kabuuang gastos ang gastos sa komputasyon ng mutation testing, na mas mahal patakbuhin kaysa simpleng
instrumentasyon ng coverage at kaya karaniwang nakalaan sa kritikal na landas sa halip na buong codebase, kasama ang
oras ng engineering sa pagbibigay-kahulugan at pagkilos sa resulta. Makatwiran ang gastos partikular sa pinakamapanganib
na code, kung saan pinakamataas ang gastos ng di-natuklasang puwang sa bisa ng pagsubok.

## Mga anti-pattern at patibong

- **Pagturing sa porsiyento ng coverage na direktang hatol sa kalidad:** pagsasakatuparan, hindi pagpapatunay, ang
  sinusukat.
- **Pagsulat ng pagsubok pangunahin para malusutan ang gate:** lumilikha ng mismong mababang-halagang paggi-game sa
  hangganan na babala ng paksa 1.2.
- **Pag-disable o pagbura ng pumapalyang pagsubok sa halip na ayusin ang problema:** inaalis ang tunay na proteksiyon
  habang halos hindi naaapektuhan ang iniulat na numero.
- **Paglalapat ng pare-parehong target anuman ang panganib ng code:** nasasayang ang pagsisikap sa mababang-panganib at
  kulang ang pamumuhunan sa talagang kritikal.
- **Tahimik na pagpapalaki ng listahan ng pag-aalis sa paglipas ng panahon:** itinatago ang tunay na puwang sa likod ng
  teknikal na tumpak pero mapanlinlang na numero.
- **Paghabol sa kisame sa halip na sahig ng coverage:** lumilikha ng walang-tigil na presyong pataas na gumagantimpala
  sa pagpapalaman kaysa tunay na pagpapatunay.

## Modelo ng pagkahinog

- **Antas 1, Pagsisimula:** Hindi sinusukat ang coverage, o di-pare-parehong sinusukat nang walang sahig, target, o
  pagsusuri sa bisa.
- **Antas 2, Pagpapaunlad:** May target sa coverage na sinusubaybayan, pero walang mutation testing o pag-uuna batay sa
  panganib na nagpapabatid sa pamamahagi ng pagsisikap.
- **Antas 3, Pag-iistandardisa:** Pare-parehong ipinatutupad sa CI ang sahig, at itinutuon ng pag-uuna batay sa panganib
  ang pagsisikap.
- **Antas 4, Pamamahala:** Tumatakbo ang mutation testing sa kritikal na landas, na may sinusubaybayang hangganan ng
  pagpatay na kailangang matugunan kasabay ng coverage, at pana-panahong ina-audit ang listahan ng pag-aalis.
- **Antas 5, Pag-oorkestra:** Makapagtuturo ang organisasyon ng tiyak na pagbawas ng depekto mula sa pag-uunang
  pinabatiran ng mutation testing, at magkasamang direktang nagpapabatid ang datos ng coverage at bisa sa pamumuhunan
  sa pagsubok.

## Mga ideyang pag-uusapan

1. Ano ang antas ng pagpatay sa mutant sa pinakakritikal naming landas, at alam ba namin?
2. Nakasulat na ba kami ng mababang-halagang pagsubok para lang malusutan ang gate?
3. Nakatuon ba ang kasalukuyang coverage kung saan pinakamataas ang panganib, o pantay na kalat?
4. Anong code ang inalis ngayon sa pagkalkula, at makatwiran pa ba?
5. Sulit ba ang gastos sa komputasyon ng mutation testing sa pinakamapanganib naming sistema?

## Mahahalagang punto

- **Pagsasakatuparan, hindi pagpapatunay**, ang sinusukat ng test coverage; walang sinasabi ang natakpang linya kung
  makabuluhan itong tiningnan.
- Ipareha ang coverage sa **mutation testing** para patunayang talagang nahuhuli ng pagsubok ang tunay na depekto, hindi
  lang pinatatakbo ang code.
- Ituon ang pagsubok sa **kritikal at mapanganib na landas** sa halip na habulin ang pare-parehong coverage.
- Gamitin ang coverage bilang **sahig laban sa pag-urong**, hindi kisameng walang-tigil na palalakihin.
- Bantayan ang tiyak na mga padron ng paggi-game: **mababang-halagang pagsubok, naka-disable na pumapalyang pagsubok,
  at tahimik na lumalaking listahan ng pag-aalis**.

## Mga sanggunian at karagdagang babasahin

- *Working Effectively with Legacy Code*, by Michael Feathers (estratehiya sa test coverage para sa umiiral at mahirap
  subuking codebase).
- Jia, Yue, and Mark Harman, "An Analysis and Survey of the Development of
  Mutation Testing," *IEEE Transactions on Software Engineering* (2011): komprehensibong survey ng mga teknik ng
  mutation testing at bisa nila.
- *xUnit Test Patterns*, by Gerard Meszaros (mga pattern sa disenyo ng pagsubok para sa talagang mabisa, hindi lang
  pumupuno ng coverage, na pagsubok).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (ugnayan ng gawi sa pagsubok at pagganap sa paghahatid).
