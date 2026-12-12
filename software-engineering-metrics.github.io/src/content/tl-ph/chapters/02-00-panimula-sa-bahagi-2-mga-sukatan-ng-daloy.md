# 2.0 Panimula sa Bahagi 2: Mga sukatan ng daloy

Kung pilosopiya ng pagsukat ang Bahagi 1, dito naman sa Bahagi 2 humaharap ang pilosopiyang iyon sa
mismong paghahatid: mga sukatang naglalarawan hindi lang kung gaano kabilis at kaligtas inililipat ng
team ang code mula ideya tungo sa tumatakbong sistema, kundi kung anong uri ng halaga ang dumadaloy sa
pipeline na iyon. Nakaayos ang bahaging ito sa paligid ng **Flow Framework**, modelong nilikha ni Mik
Kersten sa kanilang aklat na *Project to Product* noong 2018 na itinuturing ang paghahatid ng software na
value stream at binibigyan ito ng pinagsasaluhang bokabularyo: apat na uri ng flow item at limang flow
metric na nag-uugnay sa gawaing engineering sa estratehiya ng negosyo sa mga terminong talagang magagamit
ng di-teknikal na stakeholder.

Sadya ang pagpiling iyon ng pang-organisang framework. Ang mga sukatang DORA, deployment frequency, lead
time, change failure rate, at oras ng pagbangon, ay tunay na pinatunayan ng pananaliksik at nananatiling
isa sa pinakamahusay ang ebidensiyang framework sa paghahatid, pero sinusukat nila ang mekanika ng
pipeline, hindi ang dumadaloy rito. Maaaring magpakita ang team ng mahuhusay na numerong DORA habang ang
tunay nitong naihahatid na halaga ay tahimik nang lumihis tungo sa pag-uulit ng gawa o palayo sa gawaing
utang at panganib na nagpoprotekta sa kinabukasan ng sistema. Saklaw ng bahaging ito ang DORA nang buo,
pero bilang iisang pinagsamang sanggunian sa dulo (paksa 2.10), dahil ang mas apurahan at mas madalas
nawawalang tanong sa karamihan ng organisasyon ay hindi "gaano kabilis ang aming pipeline" kundi "ano
talaga ang inihahatid nito". Sinusunod pa rin ng bawat paksa sa bahaging ito ang parehong disiplina sa
Bahagi 1: ilahad ang sukatan, pangalanan kung paano ito na-ga-game, at iparis sa guardrail na nakahuhuli
sa paggi-game na iyon.

Sa malalaking team, ang mga flow metric ang nagpapaposible ng paghahambing sa mga team nang hindi
nawawala sa paningin ang halaga. Maaaring halos walang pagkakapareho sa araw-araw na gawa ang platform
team, mobile team, at data team, pero ang flow velocity at flow distribution, na pare-parehong
kinalkula, ay nagpapahintulot sa pamunuang magtanong nang patas sa tatlo: naghahatid ba ang team na ito ng
uri ng halagang talagang hinihingi ng kasalukuyang yugto nito. Umaasa ang malalaking organisasyon at
pamahalaan sa mga sukatan ng bahaging ito para bigyang-katwiran ang pamumuhunan sa platform, ihambing ang
balik ng magkakaagaw na pagsisikap sa modernisasyon, at ipakita, gamit ang ebidensiya at hindi kuwento, na
inilalaan ang kapasidad ng engineering ayon sa inaakala ng pamunuan.

## Mga paksa sa bahaging ito

- **2.1 Ang Flow Framework:** Ang pinagmulan ng framework, ang modelo nitong value stream, at kung bakit
  ito, hindi ang DORA lang, ang ginagamit ng aklat para ayusin ang mga sukatan ng paghahatid at daloy.
- **2.2 Mga flow item: feature, depekto, panganib, at utang:** Ang apat-na-uring taksonomiya ng framework,
  ang zero-sum na paglalaan ng kapasidad nito, at kung paano na-ga-game ang pag-uuri kapag inilapat nang
  paurong.
- **2.3 Flow velocity at flow distribution:** Gaano karami ang naipadala at anong uri ng halaga, na laging
  binabasa nang magkasama.
- **2.4 Flow time at flow load:** Kung paano pinatutunayan ng batas ni Little na ang sobrang-kargang value
  stream ay matematikong bumabagal, hindi lang malamang.
- **2.5 Flow efficiency at work in process:** Bakit hindi kapareho ng mabilis ang abala, at kung paano
  pinabubuti ng paglilimita sa work in process ang throughput sa paraang salungat sa intuwisyon.
- **2.6 Cycle time at ang mga bahagi nito:** Paghimay sa oras sa engineering ng pagbabago sa mga yugto para
  malaman ng team kung saan eksaktong napupunta ang oras.
- **2.7 Teorya ng pila:** Ang matematika sa ilalim ng flow load, flow time, cycle time, at work in process,
  at kung bakit sumasabog ang oras ng paghihintay sa pinagsasaluhang resource habang lumalapit sa
  hangganan ang paggamit.
- **2.8 Mga sukatan ng lean value stream:** Ang klasikong Lean na kasangkapan, lead time, process time,
  cycle time, percent complete and accurate, at takt time, na pinagmulan ng mga sukatang pang-software ng
  bahaging ito, at kung paano pagtulayin ang dalawang bokabularyo.
- **2.9 Mga sukatan ng pull request at code review:** Ang mga sukatang nasa loob ng iisang yugto ng
  pipeline ng paghahatid, at kung paano nila mababaluktot ang kalidad ng review kapag pabayang ginamit.
- **2.10 Ang framework ng mga sukatang DORA:** Ang apat na sukatang DORA nang buo, sadyang nasa dulo dahil
  sinusukat nila ang pipeline, hindi ang halagang dumadaloy rito.

## Paano nagkakaugnay ang mga paksang ito

Ipinakikilala ng paksa 2.1 ang Flow Framework nang buo; ibinibigay ng paksa 2.2 ang taksonomiya ng mga
flow item, at saklaw ng mga paksa 2.3 at 2.4 ang limang flow metric nito, velocity at distribution nang
magkasama, pagkatapos ay time at load nang magkasama, na direktang ikinakabit ang load at time sa batas ni
Little. Sinisilip ng mga paksa 2.5 hanggang 2.7 ang mekanika sa ilalim ng flow time at cycle time:
ipinaliliwanag ng flow efficiency at work in process kung bakit madalas mas mabagal ang mga yugto ng
engineering kaysa sa hitsura, hinihimay ng cycle time ang bahaging engineering sa mga yugto, at
pinopormalisa ng teorya ng pila, sa mapatutunayang matematika, kung bakit totoo ang lahat ng angkin ng mga
naunang paksa tungkol sa load, oras ng paghihintay, at paggamit. Umaatras ang paksa 2.8 para tuntunin ang
lahat sa pinagmulan sa klasikong Lean value stream mapping, ang karaniwang bokabularyo na pinaglahatan ng
mga sukatang pang-software ng bahaging ito. Saklaw ng paksa 2.9 ang iisang yugto ng pipeline na
pinakamabilis mapabuti ng karamihan ng team. Isinasara ng paksa 2.10 ang bahagi sa mga sukatang DORA nang
buo, iniharap bilang mahusay ang ebidensiya pero mas makitid na suson ng sanggunian kapag natanaw na ang
mas malawak na larawang nakaharap sa negosyo mula sa mga naunang paksa.

Direktang kumakabit ang disiplina ng guardrail ng bahaging ito sa paksa 1.2: hindi iniuulat ang flow
velocity nang walang kasamang flow distribution, at nananatiling nakapares ang mga sukatan ng bilis ng
DORA sa mga sukatan ng katatagan nito, para hindi mapaganda ng team ang numero ng bilis sa tahimik na
pagpapadala ng mas mapanganib na code o mas makitid na halo ng halaga. Hindi nagkataon ang pagpapares na
iyon sa alinmang framework; ito ang pangunahing pananaw ng bawat isa, at pinalalawak ng mga sukatan sa
pagiging maaasahan ng Bahagi 6 ang parehong kalahati ng katatagan sa mga operasyon sa production kapag
naipadala na ang code.
