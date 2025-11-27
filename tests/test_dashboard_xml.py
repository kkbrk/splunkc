import glob
import xml.etree.ElementTree as ET

def test_dashboard_xml_valid():
    xml_files = glob.glob("default/data/ui/views/*.xml")
    for xml_file in xml_files:
        ET.parse(xml_file)
