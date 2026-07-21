[README.md](https://github.com/user-attachments/files/30210498/README.md)
# Neural Grid Sentinel 🛡️🤖

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Framework: LangGraph](https://img.shields.io/badge/Framework-LangGraph-orange.svg)](https://github.com/langchain-ai/langgraph)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

**Neural Grid Sentinel** adalah kerangka kerja (*framework*) AI Agent berkinerja tinggi yang dibangun di atas **LangGraph** dan **LangChain**. Mengusung arsitektur kognitif **Cardinal Kernel**, sistem ini memfasilitasi siklus *Reason-Act-Observe* (ReACT) yang dinamis, terstruktur, serta tahan terhadap *error* melalui pengelolaan *state machine* berbasis Graph.

---

## 📌 Fitur Utama

- **Graph-Based Cognitive Engine**: Memanfaatkan `StateGraph` dari LangGraph untuk mengelola siklus kognitif AI secara terstruktur dan transparan.
- **Dynamic Conditional Routing**: Mekanisme `router` pintar yang mengevaluasi status kognitif agent untuk menentukan pemanggilan *tools* atau penyelesaian tugas (`END`).
- **Cardinal Kernel Orchestrator**: Modul *core* modular (`CardinalKernel` & `get_cardinal_system`) yang terisolasi dan mudah diintegrasikan.
- **Robust Error Handling & Panic Recovery**: Penanganan eror tingkat kritis (*Kernel Panic logging*) untuk menjaga keandalan agent saat terjadi *failure* pada runtime.
- **Modular Architecture**: Pemisahan yang jelas antara konfigurasi, kernel utama, definisi *tools*, data pendukung, serta titik masuk eksekusi (*launcher*).

---

## 🏗️ Struktur Proyek

```text
Neural Grid Sentinel/
├── cardinal_framework/
│   ├── __init__.py          # Inisialisasi paket cardinal framework
│   ├── cardinal_config.py   # Konfigurasi model, environment, dan prompt
│   └── cardinal_core.py     # Logika utama CardinalKernel & StateGraph
├── tools_agent.py           # Definisi kustom tools/fungsi agent
├── dummy_data.py            # Data simulasi/testing untuk agent
├── launcher.py              # Entry point utama untuk menjalankan agent
├── .env.example             # Contoh file variabel lingkungan (API Keys)
├── .gitignore               # Konfigurasi file yang diabaikan oleh Git
├── requirements.txt         # Daftar pustaka dependency Python
└── README.md                # Dokumentasi utama proyek
```

---

## 🔄 Alur Kerja Sistem (Cognitive Workflow)

```text
               +-------------------+
               |    [ Start ]      |
               +-------------------+
                         │
                         ▼
               +-------------------+
               |   Node: agent     | ◄──────────┐
               +-------------------+            │
                         │                      │
                 (Conditional Edge)             │
                     [ router ]                 │
                    /          \                │
          Need Tools            Task Completed  │
          /                        \            │
         ▼                          ▼           │
+-------------------+            +---------+    │
|    Node: tools    |            | [ END ] |    │
+-------------------+            +---------+    │
         │                                      │
         └──────────────────────────────────────┘
```

1. **Agent State Evaluation (`agent`)**: Model menganalisis masukan pengguna atau status saat ini, lalu menentukan langkah berikutnya.
2. **Conditional Routing (`router`)**: Jika agent memutuskan butuh pemanggilan eksternal (*tool call*), alur diarahkan ke node `tools`. Jika tugas selesai, alur berakhir (`END`).
3. **Tool Execution (`tools`)**: Mengoperasikan fungsi/tools terkait, mengumpulkan hasil, dan mengembalikan hasilnya ke siklus kognitif `agent`.

---

## ⚙️ Panduan Instalasi & Penggunaan

### 1. Prasyarat
- Python 3.10 atau versi yang lebih baru.
- Virtual Environment (`venv` direkomendasikan).

### 2. Kloning Repositori & Persiapan
```bash
# Kloning repositori
git clone https://github.com/USERNAME/neural-grid-sentinel.git
cd neural-grid-sentinel

# Buat dan aktifkan virtual environment
python -m venv venv
# Linux/macOS:
source venv/bin/activate
# Windows:
venv\Scripts\activate
```

### 3. Instalasi Dependency
```bash
pip install -r requirements.txt
```

### 4. Konfigurasi Environment Variables
Isi API Key yang diperlukan pada file `cardinal_core`:
```ini
OPENAI_API_KEY=your_openai_api_key_here
# atau
GOOGLE_API_KEY=your_gemini_api_key_here
```

### 5. Menjalankan Agent
Eksekusi agent menggunakan skrip `launcher.py`:

```bash
python launcher.py
```

---

## 💻 Contoh Kode Integrasi (`cardinal_core.py`)

```python
from cardinal_framework.cardinal_core import get_cardinal_system
from tools_agent import custom_tools

# Inisialisasi runnable graph agent melalui Singleton Factory
agent_app = get_cardinal_system(tools=custom_tools)

# Jalankan prompt
inputs = {"messages": [("user", "Analisis data terbaru dan jalankan pemrosesan tools.")]}
for event in agent_app.stream(inputs):
    print(event)
```

---

## 🛡️ Lisensi & Kontribusi

Proyek ini dilisensikan di bawah [MIT License](LICENSE). Kontribusi, masukan, dan *pull request* sangat disambut baik!
