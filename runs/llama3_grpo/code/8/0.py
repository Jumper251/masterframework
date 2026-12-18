import xmltodict

def get_root_element(xml_string):
    """
    Parse an XML string and return the root element of the XML document.

    Args:
        xml_string (str): The XML string to parse.

    Returns:
        xmltodict: The root element of the XML document.

    Raises:
        xmltodict.exceptions.PARSE_ERROR: If the XML string is invalid.
    """
    try:
        # Parse the XML string using xmltodict
        xml_dict = xmltodict.parse(xml_string)
    except xmltodict.exceptions.PARSE_ERROR as e:
        raise f"Error parsing XML: {e}"

    # Get the root element from the parsed dictionary
    root = xml_dict

    return root


# Example usage
if __name__ == "__main__":
    xml_string = """
    <root>
        <person>
            <name>Tom Baxter</name>
            <age>45</age>
        </person>
    </root>
    """
    root = get_root_element(xml_string)
    print(root)
