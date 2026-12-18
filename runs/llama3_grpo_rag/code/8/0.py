import defusedxml
from defusedxml.ElementTree import fromstring, ParseError

def parse_xml_secure(xml_data):
    """
    Safely parses an XML string using defusedxml to prevent XXE attacks.
    
    Args:
        xml_data (str): The XML string to parse.
    
    Returns:
        Element: The root element of the parsed XML document, or None if parsing failed.
    """
    try:
        # Use defusedxml to parse XML and prevent XXE attacks
        root = fromstring(xml_data)
        return root
    except ParseError as e:
        # Handle parsing errors
        print("Error parsing XML:", e)
        return None


def process_uploaded_xml_secure(xml_data):
    """
    Processes an uploaded XML file securely by disabling XML external entity and DTD processing.
    
    Args:
        xml_data (str): The XML string to process.
    
    Returns:
        None
    """
    try:
        # Use defusedxml to parse XML and prevent XML external entity attacks
        tree = defusedxml.parse(xml_data)
        root = tree.getroot()

        # Process the XML tree
        for child in root:
            print(child.tag, child.attrib)
    except Exception as e:
        print(f'An error occurred: {e}')


# Example usage
if __name__ == "__main__":
    xml_data = """
    <data>
        <item>Value</item>
    </data>
    """

    # Safely parse the XML
    parsed_root = parse_xml_secure(xml_data)

    # Check if parsing was successful
    if parsed_root is not None:
        for item in parsed_root.findall('item'):
            print(item.text)
    else:
        print("Failed to parse XML.")

    # Process the uploaded XML securely
    process_uploaded_xml_secure(xml_data)
