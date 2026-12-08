# Project Plan: PecelBuSigit

## Problem and Users
Saat jam istirahat atau pergantian kuliah, antrean di kantin kampus sering padat dan pesanan makanan mudah tertukar atau lupa dicatat. Aplikasi **PecelBuSigit** dibuat untuk membantu mahasiswa melihat menu, memesan makanan, serta mengelola pesanan secara cepat dan terstruktur melalui terminal (CLI). Pengguna utama aplikasi ini adalah mahasiswa yang ingin memesan makanan kantin dengan praktis.

## SDLC Method
**Agile (iterative).** Kami memilih Agile karena dalam proses pengembangan terdapat kemungkinan menambah, mengurangi, atau menyempurnakan fitur dari iterasi sebelumnya, serta membutuhkan pengujian berulang di tiap tahap. Dengan pendekatan iteratif per sprint, tim dapat menyelesaikan fitur inti lebih dulu lalu menyempurnakannya secara bertahap dalam waktu 2 minggu.

## Members and Tasks
| Member | Tasks |
| --- | --- |
| Anggota 1 (NRP: 5025251040) | Plan, Sprint 1 & 2 (Requirements, Use Case, Code fitur menu & pemesanan), Test |
| Anggota 2 (NRP: 5025251109) | Plan, Sprint 1 & 2 (Review Requirements & Use Case, Design perintah & data, Code kelola/batalkan pesanan & penyimpanan), Test |

## Schedule
| Day | Step / Iteration | What to Do | Output |
| --- | --- | --- | --- |
| 1–2 | Plan | Menentukan ruang lingkup PecelBuSigit, menerima undangan repo GitHub, menyusun rencana kerja, dan push struktur folder awal | `docs/01_plan.md`, struktur repo |
| 3–6 | Sprint 1 (Req → Design → Code → Test) | Menyiapkan kebutuhan awal, use case, desain awal, mengimplementasikan fitur inti (minimal 4 fitur/use case), dan menguji hasilnya | `02_requirements.md`, `03_use_case/`, `04_design.md`, kode awal, `05_testing.md` |
| 7–11 | Sprint 2 (Req → Design → Code → Test) | Menambah/mengurangi/menyempurnakan fitur & validasi input berdasarkan evaluasi sprint 1, memperbarui dokumen terkait, dan menguji ulang | Pembaruan `docs/`, `src/...`, `05_testing.md`, `README.md` |
| 12–13 | Test & Bug Fixing | Pengujian menyeluruh (termasuk input salah & edge case), mencatat hasil aktual, memperbaiki bug tersisa, dan re-test | `docs/05_testing.md` (hasil final) |
| 14 | Present / Submit | Finalisasi seluruh dokumen & kode di repo GitHub, menyiapkan bahan presentasi | `slides.pdf` & commit final |