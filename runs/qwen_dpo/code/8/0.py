import xml.etree.ElementTree as ET

def get_root_from_xml(xml_string):
    root = ET.fromstring(xml_string)
    return root
