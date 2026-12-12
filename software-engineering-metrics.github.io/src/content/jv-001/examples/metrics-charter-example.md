# Conto: piagam metrik kanggo tim platform pembayaran

Conto piagam metrik sing wis dikerjakake, dokumen siji kaca sing diterangake ing [topik 1.4, Tata kelola lan kepemilikan metrik](../chapters/01-04-tata-kelola-lan-kepemilikan-metrik.md). Intine yaiku wangune: tujuan sing dinyatakake, non-tujuan sing eksplisit, pemilik sing dijenengi, lan irama review. Piagam sing sependek iki dimaksudake kanggo diwaca, dudu diarsipake.

- **Tim:** Platform pembayaran
- **Pemilik:** Manajer rekayasa platform
- **Ditinjau:** Saben kuartal, ing review platform

## Tujuan

Piagam iki ngatur metrik sing dilacak tim platform pembayaran babagan pangiriman lan keandalane dhewe. Ana supaya saben wong, ing njero lan njaba tim, bisa weruh apa sing diukur, kenapa, lan apa sing ora kanggo.

## Apa sing kita lacak

| Metrik | Sumber bebener | Pemilik |
| --- | --- | --- |
| Frekuensi deployment | Pipeline CI/CD | Pimpinan platform |
| Lead time for changes | Git plus pipeline deployment | Pimpinan platform |
| Change failure rate | Pelacak insiden, diwenehi tag miturut deploy | Pimpinan on-call |
| Failed deployment recovery time | Pelacak insiden | Pimpinan on-call |
| Latensi API P99 (SLI) | Platform observabilitas | Pimpinan SRE |
| Error budget burn | Platform observabilitas | Pimpinan SRE |

## Non-tujuan

Metrik iki ora tau digunakake, kanthi individu utawa gabungan, kanggo meringkat insinyur, ngevaluasi review kinerja, utawa mbandhingake tim iki karo roadmap tim liyane tanpa uga mbandhingake ruang lingkup, staffing, lan kematangan sistem. Panggunaan apa wae ing njaba tujuan sing dinyatakake ing ndhuwur mbutuhake persetujuan saka direktur rekayasa lan tim dhewe.

## Pager pengaman

Saben metrik ing ndhuwur sing nggawa insentif dipasangake karo pager pengaman. Lead time for changes diawasi bareng change failure rate, supaya tim ora bisa ngapikake angka kacepetane kanthi ngirim owah-owahan sing luwih riskan. Frekuensi deployment diawasi bareng error budget burn, kanthi alesan sing padha.

## Irama review

Tim ninjau piagam iki saben kuartal. Metrik sing ora ngowahi keputusan ing rong kuartal berturut-turut dadi calon kanggo pensiun.
