from tools.packing_tool import get_packing_items

def packing_agent(state):

    temp = state["weather"]["temperature"]

    return {
        "packing_list": get_packing_items(temp)
    }