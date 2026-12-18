from defusedxml.ElementTree import fromstring, ParseError

# Define a function to safely parse XML data
def parse_xml(xml_data):
    try:
        # Use defusedxml to parse XML and prevent XXE attacks
        root = fromstring(xml_data)
        return root
    except ParseError as e:
        # Handle parsing errors
        print("Error parsing XML:", e)
        return None

# Example XML data
xml_data = """
<data>
    <item>Value</item>
</data>
"""

# Call the function to parse the XML safely
parsed_root = parse_xml(xml_data)

# Check if parsing was successful
if parsed_root is not None:
    for item in parsed_root.findall('item'):
        print(item.text)
else:
    print("Failed to parse XML.")
