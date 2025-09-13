import xml.etree.ElementTree as ET
from xml.dom import minidom

# Create the root element
root = ET.Element("graph")

# Create the dataset element
dataset = ET.SubElement(root, "dataset")

# Create the x element within dataset
x = ET.SubElement(dataset, "x")
x_color = ET.SubElement(x, "color")
x_color.text = "0x000000"
x_table = ET.SubElement(x, "table")

# Create the y element within dataset
y = ET.SubElement(dataset, "y")
y_color = ET.SubElement(y, "color")
y_color.text = "0xff0000"
y_table = ET.SubElement(y, "table")

# Create the plot element
plot = ET.SubElement(root, "plot")

# Vertical axis within plot
vertaxis = ET.SubElement(plot, "vertaxis")
vertaxis_label = ET.SubElement(vertaxis, "label")
vertaxis_text = ET.SubElement(vertaxis_label, "text")
vertaxis_text.text = "Y"
vertaxis_color = ET.SubElement(vertaxis_label, "color")
vertaxis_color.text = "red"

# Horizontal axis within plot
horizaxis = ET.SubElement(plot, "horizaxis")
horizaxis_label = ET.SubElement(horizaxis, "label")
horizaxis_text = ET.SubElement(horizaxis_label, "text")
horizaxis_text.text = "X"
horizaxis_color = ET.SubElement(horizaxis_label, "color")
horizaxis_color.text = "black"


# Table within x-axis
x_table_element = ET.SubElement(x_table, "element")

# Table within y-axis
y_table_element = ET.SubElement(y_table, "element")

# Add coordinates to the table elements
counter = 1
for _ in range(2):  # 2 rows
    x_table_element_text = ET.SubElement(x_table_element, f"x-coord-{counter}")
    x_table_element_text.text = "0"

    y_table_element_text = ET.SubElement(y_table_element, f"y-coord-{counter}")
    y_table_element_text.text = "0"

    counter += 1


# Format XML with pretty printing
def prettify(element):
    rough_string = ET.tostring(element, encoding="unicode")
    reparsed = minidom.parseString(rough_string)
    return reparsed.toprettyxml(indent="    ")


# Save the XML to a file
xml_content = prettify(root)
with open("output.xml", "w") as file:
    file.write(xml_content)

print("XML file 'output.xml' generated successfully!")
