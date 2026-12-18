import defusedxml.ElementTree as ET

# Define a function to safely parse XML data
def parse_xml_safely(xml_data: str) -> ET.Element:
    """
    Safely parse an XML string and return the root element.

    Args:
    - xml_data (str): The XML string to parse.

    Returns:
    - ET.Element: The root element of the parsed XML document, or None if parsing fails.
    """
    try:
        # Use defusedxml to parse XML and prevent XXE attacks
        parser = ET.XMLParser(huge_tree=True, dtd_validate=False, load_dtd=False)
        root = ET.fromstring(xml_data, parser=parser)
        return root
    except ET.ParseError as e:
        # Handle parsing errors
        print("Error parsing XML:", e)
        return None
