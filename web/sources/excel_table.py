# /// script
# dependencies = [
#   "openpyxl"
# ]
# ///


import openpyxl
import os
import sys
import tempfile
import json




def main():
    with tempfile.SpooledTemporaryFile() as t:
        t.write(sys.stdin.buffer.read())
        t.seek(0)
        workbook = openpyxl.load_workbook(t)

        columns = None

        for sheet_name in workbook.sheetnames:
            sheet = workbook[sheet_name]

            for i, row in enumerate(sheet.iter_rows()):
                row_values = []

                for cell in row:
                    row_values.append(cell.value)

                if columns is None:
                    columns = row_values
                    continue

                print(json.dumps(dict(zip(columns, row_values))))

            break

if __name__ == "__main__":
    main()