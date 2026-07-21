import sqlite3
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(base_dir, "grid_infrastructure.db")

def create_mega_grid_data():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Tabel 1: Master Infrastruktur (Nodes)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS grid_nodes (
            node_id TEXT PRIMARY KEY,
            location TEXT,
            status TEXT,
            max_capacity_mw REAL,
            security_clearance TEXT
        )
    ''')

    # Tabel 2: Telemetri Arus Dinamis (Power Flow)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS power_flow (
            flow_id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_node TEXT,
            target_node TEXT,
            current_load_mw REAL,
            frequency_hz REAL,
            voltage_kv REAL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # Tabel 3: Audit Log Keamanan (Security Logs)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS security_logs (
            log_id INTEGER PRIMARY KEY AUTOINCREMENT,
            node_id TEXT,
            event_type TEXT,
            threat_level INTEGER,
            operator_id TEXT,
            details TEXT
        )
    ''')

    # --- INSERT DUMMY DATA ---

    # Nodes: Identitas Infrastruktur
    nodes = [
        ('CENTRAL_GRID_01', 'Sector Alpha (Pusat)', 'OPERATIONAL', 1000.0, 'LEVEL_5'),
        ('SUBSTATION_A', 'Industrial Zone (Utara)', 'WARNING', 500.0, 'LEVEL_3'),
        ('SUBSTATION_B', 'Residential Zone (Selatan)', 'OPERATIONAL', 300.0, 'LEVEL_2'),
        ('RESERVE_GEN_X', 'Deep Bunker (Barat)', 'STANDBY', 250.0, 'LEVEL_5')
    ]

    # Power Flow: Data Sensor (Ada Anomali di Substation A)
    flows = [
        ('CENTRAL_GRID_01', 'SUBSTATION_A', 485.5, 49.1, 148.2),  # Anomali: Load tinggi, Frekuensi Drop (Normal 50Hz)
        ('CENTRAL_GRID_01', 'SUBSTATION_B', 120.0, 50.0, 150.0),
        ('CENTRAL_GRID_01', 'RESERVE_GEN_X', 0.0, 0.0, 150.0)
    ]

    # Security Logs: Jejak Serangan atau Masalah Teknis
    logs = [
        ('SUBSTATION_A', 'UNAUTHORIZED_SQL_INJECTION', 5, 'ADMIN_01', 'Detected attempt to bypass relay control at 02:00 AM'),
        ('SUBSTATION_A', 'FREQUENCY_INSTABILITY', 4, 'SYSTEM', 'Grid frequency dropped below 49.5Hz threshold'),
        ('CENTRAL_GRID_01', 'ROUTINE_PATCH', 1, 'TECH_99', 'System kernel updated to CEP-1.1.0')
    ]

    cursor.executemany('INSERT OR REPLACE INTO grid_nodes VALUES (?,?,?,?,?)', nodes)
    cursor.executemany('INSERT OR REPLACE INTO power_flow (source_node, target_node, current_load_mw, frequency_hz, voltage_kv) VALUES (?,?,?,?,?)', flows)
    cursor.executemany('INSERT OR REPLACE INTO security_logs (node_id, event_type, threat_level, operator_id, details) VALUES (?,?,?,?,?)', logs)

    conn.commit()
    conn.close()
    print("✅ Database 'Neural Grid Sentinel' berhasil diinisialisasi dengan skenario anomali.")

if __name__ == "__main__":
    create_mega_grid_data()