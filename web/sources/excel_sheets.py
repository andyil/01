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

        # Iterate through each sheet in the workbook
        for sheet_name in workbook.sheetnames:
            print(json.dumps({'sheet': sheet_name}))



if __name__ == "__main__":
    function = sys.argv[1]
    globals()[function]()