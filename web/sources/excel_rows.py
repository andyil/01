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
            sheet = workbook[sheet_name]
            print(sheet)
            print(dir(sheet))

            # Iterate through each row in the sheet
            for row in sheet.iter_rows():
                # Initialize an empty list to hold the values for the current row
                row_values = []

                # Iterate through each cell in the row
                for cell in row:
                    # Append the cell's value to the list
                    row_values.append(cell.value)

                # Print the row's values
                print(json.dumps(row_values))

if __name__ == "__main__":
    main()