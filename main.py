from app.graph_builder import build_graph

if __name__ == "__main__":
    graph = build_graph()

    initial_state = {
        "requirement": "Write a function to add two numbers",
        "pseudo_code": None,
        "approved": None,
        "python_code": None
    }

    result = graph.invoke(initial_state)

    print("\nFinal State:")
    print(result)
