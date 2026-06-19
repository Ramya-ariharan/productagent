from langchain.tools import tool
from products import products,users,user_orders


@tool
def search_products(max_price: int):
    """
    Return products below the given price.
    """

    return [
        p
        for p in products
        if p["price"] <= max_price
    ]

@tool
def get_user_details(user_id: int):
    """
    Get user details by user id.
    """

    for user in users:
        if user["id"] == user_id:
            return user

    return {"error": "User not found"}




@tool
def get_orders_details(user_id:int, order_id:int):
    """
    Get user details by user id with order id.

    """
    for ordr in user_orders:
        if ordr["order_id"]==order_id:
            return ordr
    return {
        "error":"user not found"
    }
