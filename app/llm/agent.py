from typing import TypedDict
import re

from langgraph.graph import StateGraph, END
from app.llm.tools import get_patient_dashboard


# -------------------- STATE --------------------

class AgentState(TypedDict):
    question: str
    patient_id: str
    role: str
    patient_data: dict | None
    error: str | None
    answer: str


# -------------------- HELPERS --------------------

def extract_patient_id(state: AgentState):
    match = re.search(r"(MV-\d+)", state["question"].upper())
    pid = match.group(1) if match else ""
    return {"patient_id": pid}


def decide_role(state: AgentState):
    pid = state["patient_id"]

    # Rule:
    # MV-401 = patient, others = doctor
    if pid == "MV-401":
        role = "patient"
    else:
        role = "doctor"

    return {"role": role}


def fetch_data(state: AgentState):
    pid = state["patient_id"]
    role = state["role"]

    if not pid:
        return {"patient_data": None, "error": "Please provide a valid patient ID like MV-401."}

    try:
        data = get_patient_dashboard(pid, role)
        if data is None:
            return {"patient_data": None, "error": "No patient data found for this ID."}
        return {"patient_data": data, "error": None}
    except Exception as e:
        # Catch access restriction or any API error
        return {"patient_data": None, "error": str(e)}
print("DEBUG -> PID:", pid, "ROLE:", role)



# -------------------- SUMMARIZER --------------------

def summarize(state: AgentState):
    if state.get("error"):
        return {"answer": state["error"]}

    data = state["patient_data"]

    if not data:
        return {"answer": "No patient data available."}

    pid = data.get("patient_id")
    visit = data.get("visit")
    billing = data.get("billing")

    lines = [f"Patient ID: {pid}"]

    # ---- Visit ----
    if visit:
        lines.append("\n--- Visit Information ---")
        lines.append(f"Diagnosis: {visit.get('diagnosis', 'N/A')}")
        lines.append(f"Medicine: {visit.get('medicine', 'N/A')}")
        lines.append(f"Date: {visit.get('timestamp', 'N/A')}")
    else:
        lines.append("\nNo visit records found.")

    # ---- Billing ----
    if billing and billing.get("total") is not None:
        insurance = billing.get("insurance", {})
        lines.append("\n--- Billing Information ---")
        lines.append(f"Total Bill: ₹{billing.get('total')}")
        lines.append(f"Insurance Used: ₹{insurance.get('used')}")
        lines.append(f"Insurance Remaining: ₹{insurance.get('remaining')}")
        lines.append(f"Patient Pays: ₹{billing.get('patient_pays')}")
    else:
        lines.append("\nNo billing records found.")

    return {"answer": "\n".join(lines)}


# -------------------- GRAPH --------------------

def build_agent():
    graph = StateGraph(AgentState)

    graph.add_node("extract", extract_patient_id)
    graph.add_node("role", decide_role)
    graph.add_node("fetch", fetch_data)
    graph.add_node("summarize", summarize)

    graph.set_entry_point("extract")
    graph.add_edge("extract", "role")
    graph.add_edge("role", "fetch")
    graph.add_edge("fetch", "summarize")
    graph.add_edge("summarize", END)

    return graph.compile()


def ask_agent(question: str):
    agent = build_agent()
    result = agent.invoke({
        "question": question,
        "patient_id": "",
        "role": "",
        "patient_data": None,
        "error": None,
        "answer": ""
    })
    return result["answer"]
