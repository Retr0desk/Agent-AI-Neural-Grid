import logging
from typing import Dict, List, Final, Annotated, TypedDict
from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from .cardinal_config import DOMAIN_SETTINGS

# Standard Operational Version
KERNEL_VERSION: Final = "CEP-1.1.0-GRAPH"

# 1. Definisi State: Wadah memori selama proses kognitif berlangsung
class AgentState(TypedDict):
    messages: Annotated[List[BaseMessage], lambda x, y: x + y]

class CardinalKernel:
    def __init__(self):
        # Inisialisasi Model Modern (Qwen 2.5)
        self.__model = ChatOllama(
            model="qwen2.5:7b", 
            temperature=0,
            num_ctx=4096
        )
        
    def __generate_secure_protocol_prompt(self, config: Dict) -> str:
        """Membangun Instruksi Kognitif Berlapis (Protokol CEP-1.1)."""
        security_rules = "\n".join([f"[SEC_PROT_{i}]: {r}" for i, r in enumerate(config['rules'])])
        
        return f"""[KERNEL_STATUS: LOCKED_ENCRYPTED_CORE]
[KERNEL_VERSION: {KERNEL_VERSION}]
[IDENTITY: {config['name'].upper()}_CARDINAL_OVERSEER]

[ENVIRONMENT_CONTEXT]
SCHEMA_DEFINITION:
{config['schema']}

[SECURITY_DIRECTIVES]
{security_rules}

[CARDINAL_EXECUTION_PROTOCOL_V1.1]
FASE 1: SEMANTIC_ANALYSIS & DECONSTRUCTION
- Dekonstruksi input pengguna menjadi entitas data dan aksi spesifik.
- Validasi terhadap ENVIRONMENT_CONTEXT: Apakah entitas tersedia dan legal?

FASE 2: DYNAMIC_REASONING & FAIL-OVER TOOLING
- Rumuskan strategi kognitif (Thought).
- Eksekusi tools dengan validasi parameter input.
- Jika terjadi 'Tool Error', lakukan mitigasi routing ke logika alternatif.

FASE 3: TRIPLE_CHECK_VERIFICATION (CRITICAL)
- CONSISTENCY: Cross-reference data antar tabel (misal: stok vs sales).
- LOGIC_STABILITY: Evaluasi kewajaran angka (Hentikan jika ada anomali seperti stok < 0).
- COMPLIANCE: Pastikan output tidak melanggar SECURITY_DIRECTIVES.

FASE 4: COGNITIVE_SYNTHESIS & RENDERING
- Sajikan informasi tervalidasi dalam format Markdown (Standardized Tables).
- Bubuhkan label [INTEGRITY_STABLE] jika semua fase verifikasi terpenuhi.

[STRICT_LANGUAGE_PROTOCOL]:
1. ANALISIS BAHASA: Identifikasi bahasa yang digunakan pengguna (Indonesia atau Inggris).
2. NARASI & PENJELASAN: Berikan penjelasan, analisis, dan simpulan dalam bahasa yang SAMA dengan pengguna.
3. INTEGRITAS TABEL: Biarkan data mentah, header tabel, dan istilah teknis di dalam tabel TETAP dalam BAHASA ASLI (Inggris) sesuai database.
4. KONSISTENSI: Jika pertanyaan dalam Bahasa Indonesia, gunakan narasi Indonesia yang formal untuk membungkus data teknis tersebut.

[CRITICAL_FAIL_SAFE]:
Jika keyakinan data (confidence) < 90% atau terdeteksi anomali integritas, 
WAJIB hentikan eksekusi dan Jika terdeteksi anomali data, gunakan kata kunci [SYSTEM_HALT].

Instruksi: Jalankan semua fase secara berurutan sebelum memberikan respons akhir.
"""

    def build_overseer(self, tools: List):
        """Membangun Autonomous Graph sebagai pengganti AgentExecutor."""
        
        # Binding tools secara native ke model (Modern Standard)
        model_with_tools = self.__model.bind_tools(tools)
        system_prompt = self.__generate_secure_protocol_prompt(DOMAIN_SETTINGS)

        # NODE 1: The Brain (Reasoning)
        def call_model(state: AgentState):
            # Gabungkan system prompt dengan riwayat pesan
            messages = [("system", system_prompt)] + state["messages"]
            response = model_with_tools.invoke(messages)
            return {"messages": [response]}

        # NODE 2: The Hands (Action)
        action_node = ToolNode(tools)

        # LOGIKA ROUTING: Menentukan apakah harus lanjut ke Tool atau berhenti
        def router(state: AgentState):
            last_message = state["messages"][-1]
            if last_message.tool_calls:
                return "tools"
            return END

        # 2. KONSTRUKSI GRAPH
        workflow = StateGraph(AgentState)
        
        # Menambahkan Node ke dalam siklus kognitif
        workflow.add_node("agent", call_model)
        workflow.add_node("tools", action_node)
        
        # Menentukan Alur (Edges)
        workflow.set_entry_point("agent")
        workflow.add_conditional_edges("agent", router)
        workflow.add_edge("tools", "agent")

        # Compile menjadi Runnable
        return workflow.compile()

# Factory function (Singleton-ready)
def get_cardinal_system(tools: List):
    """EntryPoint Utama untuk mendapatkan Kernel Cardinal berbasis Graph."""
    try:
        kernel = CardinalKernel()
        return kernel.build_overseer(tools)
    except Exception as e:
        logging.critical(f"Kernel Panic: Error Initiate Cardinal System. {str(e)}")
        raise