from langchain_core.messages import AIMessage

from graph import graph_runnable


async def invoke_v_graph(st_messages, st_placeholder, configurable):
   
    st_input= {"messages": st_messages}
  
   
    container = st_placeholder  
  
    token_placeholder = container.empty()  
    final_text = ""  

    # Stream events from the graph_runnable asynchronously
    async for event in graph_runnable.astream_events(st_input, version="v2", config=configurable):
        kind = event["event"]  # Determine the type of event received
       
        if kind == "on_chat_model_stream":
            # The event corresponding to a stream of new content (tokens or chunks of text)
            addition = event["data"]["chunk"].content  
            final_text += addition  # Append the new content to the accumulated text
            if addition:
                token_placeholder.write(final_text,unsafe_allow_html=True)  # Update the st placeholder with the progressive response
        

        
   
    return final_text  
    # Return the final aggregated message after all events have been processed
   