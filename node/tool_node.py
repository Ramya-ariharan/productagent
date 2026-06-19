from langgraph.prebuilt import ToolNode

from tools import (
    search_products,
    get_orders_details,
    get_user_details
)

tool_node = ToolNode(
    [
        search_products,
        get_orders_details,
        get_user_details
    ]
)