import xml.etree.ElementTree as ET
from app.models.order import Order


def order_to_xml(order: Order) -> str:
    root = ET.Element("order", id=str(order.order_id))

    for product in order.products:
        product_el = ET.SubElement(root, "product")
        ET.SubElement(product_el, "id").text = str(product.id)
        ET.SubElement(product_el, "name").text = product.name
        ET.SubElement(product_el, "price").text = str(product.price)

    return ET.tostring(root, encoding="unicode")
