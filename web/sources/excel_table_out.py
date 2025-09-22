# /// script
# dependencies = [
#   "openpyxl"
# ]
# ///

import tempfile
import openpyxl
import json
import sys

def create_excel_file():

    workbook = openpyxl.Workbook()

    sheet = workbook.active
    sheet.title = "Sample Data"

    for i, line in enumerate(sys.stdin):
        j = json.loads(line)
        if i == 0:
            headers = list(j.keys())
            sheet.append(headers)

        sheet.append(list(j.values()))


    file_path = tempfile.SpooledTemporaryFile()
    workbook.save(file_path)
    file_path.seek(0)
    sys.stdout.buffer.write(file_path.read())



if __name__ == "__main__":
    create_excel_file()
