from typing import TypedDict, Annotated
from langgraph.graph import StateGraph
from langgraph.graph.message import add_messages
from langgraph.graph import END, START  # ✅ Correct constants

# Define the state schema
class State(TypedDict):
    messages: Annotated[list[str], add_messages]

# Node: chatbot
def chatbot(state: State) -> State:
    print("Inside chatbot:", state)
    return {"messages": state["messages"] + ["Hello from chatbot!"]}

# Node: sample node
def samplenode(state: State) -> State:
    print("Inside samplenode:", state)
    return {"messages": state["messages"] + ["Sample node says hi."]}

# Build the graph
builder = StateGraph(State)
builder.add_node("chatbot", chatbot)
builder.add_node("samplenode", samplenode)

builder.set_entry_point(START)
builder.add_edge(START, "chatbot")
builder.add_edge("chatbot", "samplenode")
builder.add_edge("samplenode", END)

# Compile
graph = builder
