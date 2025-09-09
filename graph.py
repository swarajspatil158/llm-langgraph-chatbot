from langgraph.graph.message import AnyMessage, add_messages
from typing import Annotated, TypedDict
from langchain_openai import AzureChatOpenAI
from langgraph.graph import START, StateGraph,END
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.runnables.graph import CurveStyle, MermaidDrawMethod, NodeStyles
from IPython.display import Image, display


class GraphsState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]

def agent(state: GraphsState):
    messages = state["messages"]
    
    llm = AzureChatOpenAI(
    azure_deployment="gpt-4o-mini", 
    api_version="2024-12-01-preview", 
    temperature=0.0,
    streaming=True,
    max_tokens=None,
    timeout=None,
    max_retries=2
    )
    
    response = llm.invoke(messages)
    return response
    # return {"messages": [response]}

graph = StateGraph(GraphsState)
graph.add_node("agent", agent)
graph.add_edge(START, "agent")
graph.add_edge("agent",END)
memory = MemorySaver()
graph_runnable = graph.compile(checkpointer=memory)

def main():
    graph_obj = graph_runnable.get_graph()
    #graph_obj.draw_mermaid_png(  draw_method=MermaidDrawMethod.API)
   
    graph_obj.draw_png(output_file_path="./test.png")
            
        
    
if __name__ == "__main__":
    main()
    
