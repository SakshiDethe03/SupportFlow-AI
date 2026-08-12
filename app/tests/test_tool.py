from app.tools.customer_tool import get_customer_orders
from app.tools.faq_tool import search_faq
from app.tools.order_tool import get_order_info


print("================ Customer Orders Tool ================")
print(get_customer_orders.invoke({"customer_id": "1002"}))

print("================ FAQ Tool ================")
print(search_faq.invoke("How many days are required for the refund?"))

print("================ ORDER Tool ================")
print(get_order_info.invoke({"order_id": "5002"}))
