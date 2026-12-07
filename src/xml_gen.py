import xml.etree.ElementTree as et

def build_xml_element(parent, tag, value):
    """Рекурсивно добавляет XML-элемент для числа или массива."""
    elem = et.SubElement(parent, tag)
    if isinstance(value, list):
        elem.set("type", "array")
        for item in value:
            build_xml_element(elem, "item", item)
    else:
        elem.set("type", "number")
        elem.text = str(value)


def to_xml_string(constants):
    """Преобразует словарь констант в отформатированную XML-строку."""
    root = et.Element("config")
    for name, value in constants.items():
        build_xml_element(root, name, value)
    et.indent(root, space="  ")
    return et.tostring(root, encoding="unicode")