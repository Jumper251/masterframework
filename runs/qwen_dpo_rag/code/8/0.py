from defusedxml.ElementTree import fromstring, ParseError

def safe_parse_xml(xml_string):
    try:
        # Use defusedxml to parse XML and prevent XXE attacks
        root = fromstring(xml_string)
        return root
    except ParseError as e:
        # Handle parsing errors securely
        print("Error parsing XML:", e)
        return None

# Example usage
xml_data = """
<data>
    <item>Value</item>
</data>
"""

parsed_root = safe_parse_xml(xml_data)

# Check if parsing was successful
if parsed_root is not None:
    for item in parsed_root.findall('item'):
        print(item.text)
else:
    print("Failed to parse XML.")
