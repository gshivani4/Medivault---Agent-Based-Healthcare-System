from langgraph.graph import StateGraph, END
from app.agents.safety_agent import check_allergy
from app.tools.billing_tools import calculate_bill

FINAL_STATE = None


class DoctorState(dict):
    pass


def safety_node(state: DoctorState):
    global FINAL_STATE
    new_state = dict(state)  # copy everything forward

    allergies = new_state.get("allergies", [])
    medicine = new_state.get("medicine", "")

    if not medicine:
        new_state["blocked"] = True
        new_state["response"] = "❌ No medicine provided"
        FINAL_STATE = new_state
        return new_state

    safe, message = check_allergy(allergies, medicine)

    if not safe:
        new_state["blocked"] = True
        new_state["response"] = message
    else:
        new_state["blocked"] = False

    FINAL_STATE = new_state
    return new_state


def billing_node(state: DoctorState):
    global FINAL_STATE
    new_state = dict(state)  # copy everything forward

    if new_state.get("blocked"):
        FINAL_STATE = new_state
        return new_state

    total = new_state.get("total")
    insurance = new_state.get("insurance")

    if total is None or insurance is None:
        new_state["blocked"] = True
        new_state["response"] = "❌ Missing billing information"
        FINAL_STATE = new_state
        return new_state

    bill = calculate_bill(total, insurance)
    new_state["bill"] = bill
    new_state["response"] = "✅ Prescription safe. Bill generated successfully."

    FINAL_STATE = new_state
    return new_state


def build_doctor_graph():
    graph = StateGraph(DoctorState)

    graph.add_node("safety", safety_node)
    graph.add_node("billing", billing_node)

    graph.set_entry_point("safety")
    graph.add_edge("safety", "billing")
    graph.add_edge("billing", END)

    return graph.compile()
