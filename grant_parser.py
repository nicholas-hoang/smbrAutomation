import pandas as pd
from pypdf import PdfReader
import xml.etree.ElementTree as ET

tree = ET.parse('summary statement revision A2.xml')

root = tree.getroot()

print(root)