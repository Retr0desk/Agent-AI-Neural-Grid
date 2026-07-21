import sqlite3
import pandas as pd
import os
from langchain.tools import tool
from typing import Optional

base_dir = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(base_dir, "grid_infrastructure.db")

@tool
def get_grid_telemetry(node_id: Optional[str] = None) -> str:
    """
    Mengambil data telemetri real-time dari sensor infrastruktur.
    Digunakan untuk memantau load (MW), frekuensi (Hz), dan kapasitas node.
    """
    try:
        conn = sqlite3.connect(db_path)
        # Query yang lebih kompleks untuk mendukung Fase 3 (Triple Check)
        query = """
            SELECT n.node_id, n.location, n.status, n.max_capacity_mw, 
                   f.current_load_mw, f.frequency_hz
            FROM grid_nodes n
            LEFT JOIN power_flow f ON n.node_id = f.source_node
        """
        
        if node_id:
            query += " WHERE n.node_id = ?"
            df = pd.read_sql_query(query, conn, params=(node_id.upper(),))
        else:
            df = pd.read_sql_query(query, conn)
        
        conn.close()

        if df.empty:
            return f"[SYSTEM_HALT: NODE_NOT_FOUND] Node {node_id} tidak terdaftar."

        # LOGIKA FAIL-SAFE INTERNAL: Cek Overload secara matematis
        report = []
        for _, row in df.iterrows():
            usage_pct = (row['current_load_mw'] / row['max_capacity_mw']) * 100 if row['max_capacity_mw'] else 0
            alert = " [CRITICAL_OVERLOAD]" if usage_pct > 95 else ""
            freq_alert = " [FREQ_ANOMALY]" if not (49.5 <= row['frequency_hz'] <= 50.5) else ""
            
            report.append(f"Node: {row['node_id']} | Load: {usage_pct:.1f}%{alert} | Freq: {row['frequency_hz']}Hz{freq_alert}")

        return f"TELEMETRY_REPORT_ACQUIRED:\n{df.to_markdown(index=False)}\n\nSENTINEL_ANALYSIS:\n" + "\n".join(report)

    except Exception as e:
        return f"[SYSTEM_HALT: SENSOR_FAILURE] Detail: {str(e)}"

@tool
def audit_security_logs(node_id: str) -> str:
    """
    Audit log keamanan siber pada node tertentu. 
    Wajib digunakan jika telemetri menunjukkan anomali atau status WARNING.
    """
    try:
        conn = sqlite3.connect(db_path)
        query = "SELECT * FROM security_logs WHERE node_id = ? ORDER BY threat_level DESC"
        df = pd.read_sql_query(query, conn, params=(node_id.upper(),))
        conn.close()

        if df.empty:
            return f"SECURITY_CLEAN: Tidak ada jejak intrusi pada {node_id}."
        
        # FAIL-SAFE: Jika ada threat level 5, paksa AI untuk halt
        max_threat = df['threat_level'].max()
        halt_signal = "\n[CRITICAL_FAIL_SAFE: HIGH_THREAT_DETECTED]" if max_threat >= 5 else ""
        
        return f"AUDIT_LOG_ACQUIRED:\n{df.to_markdown(index=False)}{halt_signal}"
    except Exception as e:
        return f"[SYSTEM_HALT: AUDIT_FAILURE] Detail: {str(e)}"

@tool
def execute_load_reroute(source_node: str, target_node: str, load_mw: float) -> str:
    """
    Emergency Reroute: Memindahkan beban dari node kritis ke cadangan.
    Hanya dijalankan setelah validasi telemetri mengonfirmasi status WARNING/CRITICAL.
    """
    # Validasi input sederhana (Fail-safe di level parameter)
    if load_mw <= 0:
        return "[EXECUTION_REJECTED]: Volume beban tidak valid."

    return f"""
    [EMERGENCY_ACTION_SUCCESS]
    --------------------------
    PROTOKOL: Reroute Alpha-1
    ASAL: {source_node}
    TUJUAN: {target_node}
    BEBAN: {load_mw} MW
    STATUS: Integritas Grid kembali stabil.
    """

tools_list = [get_grid_telemetry, audit_security_logs, execute_load_reroute]