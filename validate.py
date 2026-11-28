import re
from pathlib import Path

from lxml import etree


root = Path(__file__).resolve().parent
xml_path = root / "timetable.xml"
dtd_path = root / "timetable.dtd"

try:
    document = etree.parse(str(xml_path), parser=etree.XMLParser(resolve_entities=False, no_network=True))
except etree.XMLSyntaxError as error:
    raise SystemExit(f"XML некорректен: {error}") from error

print("XML well-formed: да")

with dtd_path.open("rb") as source:
    dtd = etree.DTD(source)

if not dtd.validate(document):
    raise SystemExit(f"DTD valid: нет\n{dtd.error_log.filter_from_errors()}")

print("DTD valid: да")

for lesson in document.findall("./lessons/lesson"):
    number = lesson.get("no", "")
    if re.fullmatch(r"[0-9]+", number) is None:
        raise SystemExit(f"Атрибут no не является числом: {number!r}")

print("Атрибуты no содержат только цифры: да")
