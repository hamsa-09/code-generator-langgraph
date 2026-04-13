def approval_router(state):
    if state["approved"]:
        return "generate_python"
    else:
        return "generate_pseudo"
