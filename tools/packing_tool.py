def get_packing_items(temp):

    items = []

    if temp < 20:
        items.append("Jacket")

    if temp > 25:
        items.append("Cap")

    items.append("Water Bottle")
    items.append("Comfortable Shoes")

    return items