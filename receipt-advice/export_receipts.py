"""Export one whole-piece receiving line per UBL 2.1 ReceiptAdvice."""

import argparse
import csv
from datetime import date
from os import link
from pathlib import Path
import re
import sys
from tempfile import NamedTemporaryFile
import xml.etree.ElementTree as ET
from zipfile import ZipFile, ZIP_DEFLATED

BASE = 'urn:oasis:names:specification:ubl:schema:xsd:'
ROOT = BASE + 'ReceiptAdvice-2'
AGG = BASE + 'CommonAggregateComponents-2'
BASIC = BASE + 'CommonBasicComponents-2'
COLUMNS = ('Receipt ID', 'Issue date', 'Buyer', 'Supplier', 'Purchase order',
           'Order line', 'Supplier SKU', 'Pieces received')
for prefix, namespace in [('', ROOT), ('cac', AGG), ('cbc', BASIC)]:
    ET.register_namespace(prefix, namespace)


def aggregate(parent, tag):
    return ET.SubElement(parent, f'{{{AGG}}}{tag}')


def basic(parent, tag, value, **attributes):
    child = ET.SubElement(parent, f'{{{BASIC}}}{tag}', attributes)
    child.text = value


def receipt(row):
    doc = ET.Element(f'{{{ROOT}}}ReceiptAdvice')
    basic(doc, 'UBLVersionID', '2.1')
    basic(doc, 'ID', row['Receipt ID'])
    basic(doc, 'IssueDate', row['Issue date'])
    basic(aggregate(doc, 'OrderReference'), 'ID', row['Purchase order'])
    for tag, field in [('DeliveryCustomerParty', 'Buyer'), ('DespatchSupplierParty', 'Supplier')]:
        party = aggregate(aggregate(doc, tag), 'Party')
        basic(aggregate(party, 'PartyName'), 'Name', row[field])
    line = aggregate(doc, 'ReceiptLine')
    basic(line, 'ID', '1')
    basic(line, 'ReceivedQuantity', row['Pieces received'], unitCode='H87')
    basic(aggregate(line, 'OrderLineReference'), 'LineID', row['Order line'])
    item = aggregate(line, 'Item')
    basic(aggregate(item, 'SellersItemIdentification'), 'ID', row['Supplier SKU'])
    ET.indent(doc)
    return ET.tostring(doc, encoding='utf-8', xml_declaration=True)


def export(source, destination):
    documents = {}
    seen = set()
    with source.open(encoding='utf-8-sig', newline='') as stream:
        rows = csv.DictReader(stream)
        headers = rows.fieldnames or []
        if set(COLUMNS) - set(headers) or len(headers) != len(set(headers)):
            raise ValueError('Expected the eight named columns, each appearing once.')
        for raw in rows:
            if None in raw or any(not (raw[key] or '').strip() for key in COLUMNS):
                raise ValueError(f'Row {rows.line_num}: check for a missing or extra field.')
            row = {key: raw[key].strip() for key in COLUMNS}
            identifier = row['Receipt ID']
            if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,63}', identifier):
                raise ValueError(f'Row {rows.line_num}: use a short letter, digit, dash or underscore receipt ID.')
            if identifier.casefold() in seen:
                raise ValueError(f'Row {rows.line_num}: duplicate receipt ID {identifier}.')
            seen.add(identifier.casefold())
            if not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}', row['Issue date']):
                raise ValueError(f'Row {rows.line_num}: use YYYY-MM-DD for the issue date.')
            date.fromisoformat(row['Issue date'])
            if not re.fullmatch(r'0|[1-9][0-9]{0,8}', row['Pieces received']):
                raise ValueError(f'Row {rows.line_num}: use a whole piece count between 0 and 999999999.')
            xml = receipt(row)
            ET.fromstring(xml)  # Reject characters which cannot be represented in XML.
            documents[f'{identifier}.xml'] = xml
    if not documents:
        raise ValueError('No receipt rows found.')
    with NamedTemporaryFile(dir=destination.parent) as temporary:
        with ZipFile(temporary, 'w', compression=ZIP_DEFLATED) as archive:
            for name, xml in documents.items():
                archive.writestr(name, xml)
        temporary.flush()
        link(temporary.name, destination)  # Publish a complete ZIP; an existing filename wins.


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv', type=Path)
    parser.add_argument('new_zip', type=Path)
    args = parser.parse_args()
    try:
        export(args.csv, args.new_zip)
    except (ValueError, OSError, csv.Error, ET.ParseError) as error:
        sys.exit(str(error))
