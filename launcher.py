import streamlit as st
import logging
from cardinal_framework.cardinal_core import KERNEL_VERSION, get_cardinal_system
from tools_agent import tools_list
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage

# --- CONFIGURATION UI ---
st.set_page_config(
    page_title="Neural Grid Sentinel", 
    page_icon="⚡", 
    layout="wide"
)

# Custom CSS untuk tampilan Industrial & Emergency Alert
st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    .stStatus { border-left: 4px solid #ff4b4b; }
    .emergency-alert {
        padding: 20px;
        background-color: #450a0a;
        color: #f87171;
        border: 2px solid #ef4444;
        border-radius: 10px;
        font-weight: bold;
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🛡️ CARDINAL: NEURAL-SENTINEL")
st.caption("Critical Infrastructure Integrity & Power Grid Oversight System")
st.divider()

# --- SIDEBAR: SYSTEM METRICS ---
with st.sidebar:
    st.header("Sistem Protokol")
    st.success("Kernel: " + str(KERNEL_VERSION))
    
    if st.button("Clear Command Logs"):
        st.session_state.messages = []
        st.rerun()

# --- INITIALIZATION ---
if "agent" not in st.session_state:
    with st.spinner("Initializing Secure Kernel..."):
        # Kernel sekarang mengembalikan compiled LangGraph
        st.session_state.agent = get_cardinal_system(tools_list)

if "messages" not in st.session_state:
    st.session_state.messages = []

# --- CHAT HISTORY ---
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- INTERACTION HANDLER ---
if prompt := st.chat_input("Input Command (e.g., 'Audit Substation A')..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        status_placeholder = st.status("🔍 Menganalisis State Jaringan...", expanded=True)
        response_placeholder = st.empty()
        full_response = ""
        is_emergency = False

        try:
            # LangGraph menggunakan format input {"messages": [...]}
            inputs = {"messages": [HumanMessage(content=prompt)],
                      "retry_count": 0
            }  # type: ignore
            
            # Memulai stream kognitif berbasis Graph
            for chunk in st.session_state.agent.stream(inputs, stream_mode="values"): # type: ignore
                if not chunk.get("messages"):
                    continue
                
                # Di dalam loop: for chunk in st.session_state.agent.stream(...):
                if "retry_count" in chunk and chunk["retry_count"] > 0:
                    status_placeholder.warning(f"**Self-Correction:** Percobaan ke-{chunk['retry_count']}...")
                
                latest_msg = chunk["messages"][-1]

                # 1. Tampilkan Thought & Tool Calls (Fase 2)
                if isinstance(latest_msg, AIMessage) and latest_msg.tool_calls:
                    for tool_call in latest_msg.tool_calls:
                        status_placeholder.write(f"🛰️ **Node Action:** Mengakses `{tool_call['name']}`")
                        status_placeholder.write(f"⚙️ **Telemetri:** `{tool_call['args']}`")
                
                # 2. Tampilkan Hasil Sensor (Observation)
                elif isinstance(latest_msg, ToolMessage):
                    status_placeholder.write("✅ **Observation Diterima.** Memproses verifikasi Fase 3...")

                # 3. Jawaban Akhir & Fail-Safe Check
                elif isinstance(latest_msg, AIMessage) and latest_msg.content:
                    full_response = latest_msg.content
                    
                    # Cek Sinyal Fail-safe
                    if "[SYSTEM_HALT]" in full_response:
                        is_emergency = True
                        response_placeholder.markdown(f"""
                        <div class="emergency-alert">
                            ⚠️ PROTOKOL FAIL-SAFE AKTIF <br>
                            {full_response}
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        response_placeholder.markdown(full_response)

            # Penutupan status berdasarkan kondisi
            if is_emergency:
                status_placeholder.update(label="❌ SYSTEM HALTED", state="error", expanded=False)
            else:
                status_placeholder.update(label="✅ Analisis Integritas Selesai", state="complete", expanded=False)
            
        except Exception as e:
            status_placeholder.update(label="❌ Kernel Panic", state="error")
            st.error(f"Sistem mendeteksi kegagalan eksekusi: {str(e)}")
            logging.error(f"Critical Error: {e}")

        if full_response:
            st.session_state.messages.append({"role": "assistant", "content": full_response})