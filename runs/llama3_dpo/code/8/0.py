import xml.etree.ElementTree as ET

def get_root_element(xml_string):
    """
    Parse an XML string and return the root element.

    Args:
        xml_string (str): The XML string to parse.

    Returns:
        xml.etree.ElementTree.Element: The root element of the XML document.
    """
    try:
        # Attempt to parse the XML string
        root = ET.fromstring(xml_string)
        return root
    except ET.ParseError as e:
        # If parsing fails, raise a custom error with the original error message
        raise ValueError("Invalid XML: " + str(e))
