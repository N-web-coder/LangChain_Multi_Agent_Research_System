
from src.agents.agents import ( built_search_agent, built_reader_agent, writer_chain, critic_prompt)

from typing import Dict, Any


def research_pipeline(topic: str) -> Dict[str, Any]:

    state = {}

    # Step 1 - Search agent working

    print("\n" + "=" * 50)
    print("Step 1 - Search agent is working...")
    print("=" * 50)

    search_agent = built_search_agent()

    search_result = search_agent.invoke({
        "messages": [
            ("user", f"Find recent, reliable and detailed information about: {topic}")
        ]
    })

    state["search_result"] = search_result["messages"][-1].content

    print("\nSearch Result:")
    print(state["search_result"])

    # Step 2 - Reader agent

    print("\n" + "=" * 50)
    print("Step 2 - Reader agent is scraping top resources...")
    print("=" * 50)

    reader_agent = built_reader_agent()

    reader_result = reader_agent.invoke({
        "messages": [
            (
                "user",
                f"Based on the following search results about '{topic}', "
                f"pick the most relevant URL and scrape it for deeper content.\n\n"
                f"Search Results:\n{state['search_result'][:800]}"
            )
        ]
    })

    state["scraped_content"] = reader_result["messages"][-1].content

    print("\nScraped Content:\n")
    print(state["scraped_content"])

    # Step 3 - writer chain
    
    print("\n" + "=" * 50)
    print("Step 3 - Writer chain is generating the final report...")
    print("=" * 50)

    research_combined = (
        f"Search Results: \n {state['search_result']}\n\n"
        f"Detailed Scraped Content: \n {state['scraped_content']}"
    )

    state["final_report"] = writer_chain.invoke({
        "topic": topic,
        "research": research_combined
    })

    print("\nFinal Research Report:\n", state["final_report"])

    # Step 4 - critic report
    
    print("\n" + "=" * 50)
    print("Step 4 - Critic agent is reviewing the final report...")
    print("=" * 50)

    state["feedback"] = critic_prompt.invoke({
        "report": state["final_report"],
    })

    print("\nCritic Feedback:\n", state["feedback"])

    return state
