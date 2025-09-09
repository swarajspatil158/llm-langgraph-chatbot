
**1. Running a Streamlit app with a graph-based agent**

* You executed a Streamlit application that uses a graph as its backend.
* The app renders a chatbot interface in the browser where you can interact with an LLM (Large Language Model).
* The chatbot supports streaming responses (you see text appear progressively).

---

**2. Messages in the Graph State**

* The **graph state** maintains a sequence of messages.
* Messages can have different roles:

  * **System message** → Defines the assistant’s role and context (e.g., “You are a personal assistant…”).
  * **Human message** → The user’s input (e.g., “Write an article on product management”).
  * **AI message** → The model’s response (e.g., “The Art of Product Management: Bridging Ideas and Execution…”).
  * **Tool message** (to be introduced later) → Used when interacting with tools.

---

**3. Debugging the Graph**

* When debugging, you noticed **duplicate AI messages** in the graph state.
* Reason:

  * The AI response was being **added twice**: once when the agent node returned the response, and again when you explicitly added it to the graph messages.
* Fix:

  * Instead of returning `messages + response`, you should just **return `response`** directly.
  * This prevents duplication of AI messages in the conversation history.

---

**4. Streaming Behavior**

* The app streams the AI’s response as it’s generated, rather than waiting for the full message.
* This provides a real-time chatbot experience (words appear gradually in the UI).

---

**5. End Result**

* You successfully implemented a **single-node graph agent** with streaming support in Streamlit.
* You now understand:

  * How the **graph state** works.
  * The role of **system, human, and AI messages**.
  * Why duplicates appeared and how to fix them.
  * That more message types (like **tool messages**) will be introduced later in the course.

---
