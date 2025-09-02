from langgraph.graph import StateGraph, END
from .state import PersonalDetails
from . import nodes

def build_graph():
    graph = StateGraph(PersonalDetails)

    graph.add_node("ask_name", nodes.ask_name)
    graph.add_node("ask_age", nodes.ask_age)
    graph.add_node("ask_gender", nodes.ask_gender)
    graph.add_node("ask_email", nodes.ask_email)
    graph.add_node("ask_mobile", nodes.ask_mobile)
    graph.add_node("ask_country", nodes.ask_country)
    graph.add_node("ask_profession", nodes.ask_profession)
    graph.add_node("summary", nodes.show_summary)

    graph.set_entry_point("ask_name")
    graph.add_edge("ask_name", "ask_age")
    graph.add_edge("ask_age", "ask_gender")
    graph.add_edge("ask_gender", "ask_email")
    graph.add_edge("ask_email", "ask_mobile")
    graph.add_edge("ask_mobile", "ask_country")
    graph.add_edge("ask_country", "ask_profession")
    graph.add_edge("ask_profession", "summary")
    graph.add_edge("summary", END)   

    return graph.compile()