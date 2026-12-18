from defusedxml.ElementTree import fromstring, ParseError

def get_xml_root(xml_data):
    """
    Safely parses an XML string and returns the root element.

    Args:
        xml_data (str): The XML string to parse.

    Returns:
        The root element of the parsed XML document or None if parsing fails.
    """
    try:
        # Use defusedxml to parse XML and prevent XXE attacks
        root = fromstring(xml_data)
        return root
    except ParseError as e:
        # Handle parsing errors
        print("Error parsing XML:", e)
        return None
xml_data = """
<data>
    <item>Value</item>
</data>
"""

root = get_xml_root(xml_data)
if root is not None:
    print(root.tag)
    print(root.attrib)
else:
    print("Failed to parse XML.")
