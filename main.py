from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_google_genai import ChatGoogleGenerativeAI
from config import WINDSURF_API_KEY

# Define LLM client
llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash-exp",
    api_key=WINDSURF_API_KEY,
    system_instruction="""You are an expert technical writer. Always give clear,
    concise, and straight-to-the-point answers."""
)

# Define the graph state
class State(TypedDict):
    text: str
    topics: str
    titles: str

# Define nodes
def extract_topics(state: State) -> State:
    """Extract key topics from input text."""
    prompt = f"Extract 1-3 key topics from the following text:\n\n{state['text']}"
    resp = llm.invoke(prompt)
    state["topics"] = resp.content.strip()
    print(f"\n📝 Topics Extracted:\n{state['topics']}\n")
    return state


def generate_titles(state: State) -> State:
    """Generate blog titles for extracted topics."""
    prompt = f"Generate two catchy blog titles for each one of these topics:\n\n{state['topics']}"
    resp = llm.invoke(prompt)
    state["titles"] = resp.content.strip()
    print(f"\n✨ Generated Titles:\n{state['titles']}\n")
    return state


# Build the graph
def create_workflow():
    """Create and compile the LangGraph workflow."""
    workflow = StateGraph(State)

    # Add nodes
    workflow.add_node("extract_topics", extract_topics)
    workflow.add_node("generate_titles", generate_titles)

    # Define the node connections
    workflow.set_entry_point("extract_topics")
    workflow.add_edge("extract_topics", "generate_titles")
    workflow.add_edge("generate_titles", END)

    # Compile runnable graph
    return workflow.compile()


def main():
    """Main execution function."""
    print("🚀 LangGraph Blog Title Generator\n")
    print("=" * 60)

    input_text = (
        "LangGraph introduces a graph-based paradigm for building LLM-powered agents. "
        "It allows developers to create modular, debuggable, and reliable agent workflows "
        "using nodes, edges, and state passing."
    )

    print(f"\n📖 Input Text:\n{input_text}\n")
    print("=" * 60)

    # Create and run workflow
    graph = create_workflow()
    result = graph.invoke({"text": input_text})

    print("\n" + "=" * 60)
    print("✅ Processing Complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
