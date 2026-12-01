"""Package one delivery's embedded receipt attachments from the receiving workbook."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import zipfile


def create_packet(workbook, delivery, output):
    # The connection sees one snapshot and cannot alter the trainer's workbook.
    with sqlite3.connect(workbook.resolve().as_uri() + "?mode=ro", uri=True) as db:
        db.execute("BEGIN")
        rows = db.execute(
            'SELECT id, Line, Receipt FROM Receiving WHERE Delivery = ? ORDER BY id', (delivery,)
        ).fetchall()
        if not rows:
            raise ValueError(f"No rows have delivery ID {delivery!r}.")
        # Exclusive creation preserves a previous packet, including on a failed retry.
        with output.open("xb") as destination:
            try:
                with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED) as archive:
                    manifest = []
                    for row_id, line, receipt in rows:
                        attachments = json.loads(receipt or "[]")
                        if not isinstance(attachments, list) or not attachments:
                            raise ValueError(f"Row {row_id} has no receipt attachments.")
                        for ordinal, attachment_id in enumerate(attachments, 1):
                            found = db.execute(
                                "SELECT a.fileName, f.id, length(f.data) FROM _grist_Attachments a "
                                "JOIN _gristsys_Files f ON f.ident = a.fileIdent WHERE a.id = ?",
                                (attachment_id,),
                            ).fetchone()
                            if found is None or found[2] is None:
                                raise ValueError(f"Row {row_id} requires attachment {attachment_id} embedded in the downloaded workbook.")
                            name, blob_id, size = found
                            # Archive member paths stay portable. The manifest retains the original name verbatim.
                            safe_name = re.sub(r'[^A-Za-z0-9_. -]', '_', name).strip(' .') or 'attachment'
                            if re.fullmatch(r'CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9]', safe_name.split('.')[0], re.IGNORECASE):
                                safe_name = '_' + safe_name
                            member = f"rows/{row_id}/{ordinal}/{safe_name[:120].rstrip(' .')}"
                            digest = hashlib.sha256()
                            with db.blobopen("_gristsys_Files", "data", blob_id, readonly=True) as data, archive.open(member, 'w', force_zip64=True) as dest:
                                while chunk := data.read(64 * 1024):
                                    digest.update(chunk)
                                    dest.write(chunk)
                            manifest.append(dict(row_id=row_id, line=line, attachment_id=attachment_id,
                                                 original_name=name, path=member, bytes=size, sha256=digest.hexdigest()))
                    archive.writestr("manifest.json", json.dumps(
                        {"delivery": delivery, "files": manifest}, ensure_ascii=False, indent=2
                    ) + "\n")
            except BaseException:
                destination.close()
                output.unlink(missing_ok=True)
                raise
    return len(rows), len(manifest)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    parser.add_argument("delivery", help="exact value from the Delivery column")
    parser.add_argument("output", type=Path, help="a new ZIP file")
    args = parser.parse_args()
    try:
        rows, files = create_packet(args.workbook, args.delivery, args.output)
    except (ValueError, OSError, sqlite3.Error) as exc:
        parser.exit(1, f"Packet not written: {exc}\n")
    print(f"{args.delivery}: {rows} rows, {files} attachments → {args.output}")
