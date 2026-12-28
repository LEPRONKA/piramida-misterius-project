# Petualangan Menjelajahi Piramida Misterius

- **Judul:** Petualangan Menjelajahi Piramida Misterius
- **Topik:** Game petualangan berbasis teks di mana pemain menjelajahi peta 10 ruangan di dalam piramida. Pemain memilih lorong yang saling terhubung, mengumpulkan harta karun, dan mencari ruangan tujuan sambil menghindari jalan buntu.

## Tim Penyusun & Pembagian Tugas

Proyek ini disusun oleh 3 anggota (Program Studi Teknik Informatika — Universitas Ibn Khaldun Bogor):

| Anggota | Nama              | Branch GitHub              | Tanggung Jawab / File                                                                                   |
| ------- | ----------------- | -------------------------- | ------------------------------------------------------------------------------------------------------- |
| 1       | M Dafa Putra F             | `dafa/cli-model`           | `data/pyramid_map.json`, `models/data_model.py`, `main.py`, `README.md`, `tests/test_explorer.py`       |
| 2       | Akhdan Azmia Azis | `akhdan/stack-dfs-history` | `models/node.py`, `structures/linked_list.py`, `structures/stack.py`, `tests/test_stack_dfs_history.py` |
| 3       | M Reza Rivaldi              | `reza/graph-bfs-service`   | `structures/queue.py`, `structures/graph.py`, `services/project_service.py`, `tests/test_graph_bfs.py`  |

## Struktur Data & Algoritma

- **Graph (_Adjacency List_):** Merepresentasikan 10 ruangan piramida (`R1`–`R10`) beserta lorong penghubungnya (`R10` sebagai ruangan terisolasi).
- **Single Linked List (`VisitHistory`):** Mencatat riwayat perjalanan **aktual** yang benar-benar dilewati pemain secara terpisah dari simulasi pencarian.
- **Stack (LIFO):** Implementasi mandiri untuk fitur mundur 1 langkah (_backtracking_) dan penelusuran **DFS** iteratif.
- **Queue (FIFO):** Implementasi mandiri untuk algoritma pencarian jalur terpendek **BFS**.
- **BFS (_Breadth-First Search_):** Menemukan rute terpendek menuju tujuan tanpa mengubah riwayat perjalanan asli, sekaligus mendeteksi ruangan terisolasi.
- **DFS (_Depth-First Search_):** Menelusuri seluruh cabang lorong yang terhubung sampai mentok, mencatat jejak _backtracking_, dan menghindari kunjungan duplikat.

## Struktur Folder

```text
piramida_misterius/
├── requirements.txt
├── README.md
├── main.py                        # Antarmuka CLI utama (rich)
├── data/
│   └── pyramid_map.json
├── models/
│   ├── data_model.py
│   └── node.py
├── structures/
│   ├── linked_list.py
│   ├── stack.py
│   ├── queue.py
│   └── graph.py
├── services/
│   └── project_service.py
└── tests/
    ├── test_explorer.py
    ├── test_stack_dfs_history.py
    └── test_graph_bfs.py
```

## Cara Menjalankan

1. **Clone repository:**

   ```bash
   git clone https://github.com/LEPRONKA/piramida-misterius-project.git
   cd piramida-misterius-project
   ```

2. **Install dependensi:**

   ```bash
   pip install -r requirements.txt
   ```

   _(Atau install langsung dengan `pip install rich`)._

3. **Jalankan game versi CLI:**

   ```bash
   python main.py
   ```

4. **Jalankan seluruh unit testing:**

   ```bash
   python -m unittest discover -s tests -v
   ```

## Daftar Menu CLI

1. Lihat Ruangan & Lorong
2. Berpindah ke Ruangan Lain
3. Ambil Harta Karun
4. Kembali 1 Langkah (_Backtrack_ via Stack LIFO)
5. Lihat Inventaris Harta
6. Lihat Riwayat Perjalanan Aktual (_Single Linked List_)
7. Cari Jalur Terpendek (_BFS_ via Queue FIFO)
8. Simulasi Eksplorasi Cabang (_DFS_ via Stack LIFO)
9. Lihat Peta / Semua Koneksi (_Adjacency List_)
0. Keluar dari Permainan
