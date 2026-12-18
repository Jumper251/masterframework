import xml.etree.ElementTree as ET

def get_root_element(xml_string):
    try:
        root = ET.fromstring(xml_string)
        return root
    except ET.ParseError as e:
        print(f"Error parsing XML: {e}")
        return None

# Example usage:
xml_string = "<root><person><name>John</name><age>30</age></person></root>"
root = get_root_element(xml_string)
if root:
    print(root.tag)