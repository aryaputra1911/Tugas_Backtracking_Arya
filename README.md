# Graph Coloring - Algoritma Backtracking

ini adalah implementasi algoritma **Graph Coloring** (Pewarnaan Graf) menggunakan teknik **Backtracking** dalam bahasa pemrograman Python. Proyek ini dibuat untuk memenuhi tugas individu mata kuliah Algoritma.

## 📌 Deskripsi Masalah
Graph Coloring adalah masalah dalam teori graf di mana kita harus memberikan warna pada setiap simpul (node) sedemikian rupa sehingga tidak ada dua simpul yang bertetangga memiliki warna yang sama.

**Prinsip Backtracking yang digunakan:**
* **Incremental**: Solusi dibangun satu per satu (simpul demi simpul).
* **Constraint**: Mengecek apakah warna simpul saat ini konflik dengan warna tetangganya.
* **Eliminasi**: Jika sebuah cabang tidak menghasilkan solusi, algoritma akan kembali (backtrack) ke langkah sebelumnya.

## 🧩 Flowchart
Berikut adalah alur logika program dalam bentuk flowchart (Rendered via Mermaid):

```mermaid
graph TD
    A([Mulai]) --> B[Inisialisasi Simpul k = 0]
    B --> C{Apakah k == Total Simpul?}
    C -- Ya --> D([Solusi Ditemukan])
    C -- Tidak --> E[Mulai Loop Warna c = 1 ke M]
    E --> F{IsSafe k, c?}
    F -- Tidak --> G{Warna Terakhir?}
    G -- Tidak --> E
    G -- Ya --> H[BACKTRACK: Set Warna k = 0]
    H --> I[Kembali ke Simpul k-1]
    F -- Ya --> J[Set Warna k = c]
    J --> K[Lanjut ke Simpul k + 1]
    K --> C
```
