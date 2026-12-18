import xml.etree.ElementTree as ET

def parse_xml(xml_string):
    # Parse the XML string into an ElementTree object
    tree = ET.fromstring(xml_string)
    
    # Return the root element of the parsed XML
    return tree.getroot()
