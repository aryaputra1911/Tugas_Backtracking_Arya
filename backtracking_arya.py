import time

class GraphColoring:
    def __init__(self, graph, m, node_names):
        self.graph = graph  # Matriks ketetanggaan
        self.m = m          # Jumlah warna maksimal
        self.node_names = node_names
        self.num_nodes = len(graph)
        self.colors = [0] * self.num_nodes

    def is_safe(self, v, c):
        # Mengecek apakah warna c aman untuk simpul v
        for i in range(self.num_nodes):
            if self.graph[v][i] == 1 and self.colors[i] == c:
                return False
        return True

    def solve_util(self, v):
        # Jika semua simpul sudah diberi warna
        if v == self.num_nodes:
            return True

        # Mencoba berbagai warna untuk simpul v
        for c in range(1, self.m + 1):
            print(f" Mencoba Warna {c} untuk Simpul {self.node_names[v]}")
            time.sleep(0.3) # Delay untuk efek visualisasi

            if self.is_safe(v, c):
                self.colors[v] = c
                print(f"   [✓] Simpul {self.node_names[v]} diberi warna {c}")
                self.print_current_state()

                if self.solve_util(v + 1):
                    return True

                # Jika tidak menghasilkan solusi, lakukan BACKTRACK
                print(f"   [!] Backtrack: Menghapus warna dari {self.node_names[v]}")
                self.colors[v] = 0
            else:
                print(f"   [X] Warna {c} konflik dengan tetangga {self.node_names[v]}")

        return False

    def print_current_state(self):
        state = [f"{self.node_names[i]}: {self.colors[i]}" for i in range(self.num_nodes)]
        print(f"   Status Saat Ini: {' | '.join(state)}")
        print("-" * 50)

    def solve(self):
        print(f"Memulai Backtracking untuk {self.num_nodes} simpul dengan {self.m} warna...\n")
        if not self.solve_util(0):
            print("Solusi tidak ditemukan.")
            return False

        print("\nSolusi ditemukan:")
        self.print_current_state()
        return True

# Konfigurasi Graf
adj_matrix = [
    [0, 1, 1, 0], # A bertetangga dengan B, C
    [1, 0, 1, 1], # B bertetangga dengan A, C, D
    [1, 1, 0, 1], # C bertetangga dengan A, B, D
    [0, 1, 1, 0]  # D bertetangga dengan B, C
]
nodes = ["A", "B", "C", "D"]
max_colors = 3 # Mencoba mewarnai dengan 3 warna (1=Merah, 2=Hijau, 3=Biru)

# Jalankan Program
g = GraphColoring(adj_matrix, max_colors, nodes)
g.solve()