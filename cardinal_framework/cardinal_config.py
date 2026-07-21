DOMAIN_SETTINGS = {
    "name": "CARDINAL NEURAL-SENTINEL (GRID_CORE_V1)",
    "schema": """
        - grid_nodes: Master data infrastruktur (node_id, location, status, max_capacity).
        - power_flow: Telemetri arus real-time (flow_id, current_load, frequency_hz).
        - security_logs: Audit log keamanan (event_type, threat_level, details).
    """,
    "rules": [
        "Sistem wajib beroperasi dengan protokol High-Availability.",
        "Setiap temuan anomali wajib dilaporkan menggunakan format INCIDENT_REPORT.",
        "Kerahasiaan data teknis node di atas level SECURITY_4 harus dijaga.",
        "Dilarang memberikan estimasi tanpa basis data dari sensor (tools)."
    ]
}