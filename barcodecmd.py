import sys
from cacbarcode import PDF417Barcode, Code39Barcode

def main():
    print("Welcome to the Barcode Reader!")
    print("Please select the barcode type:")
    print("1. PDF417Barcode")
    print("2. Code39Barcode")
    choice = input("Enter the number corresponding to your choice: ")

    if choice not in ['1', '2']:
        print("Invalid choice. Exiting.")
        sys.exit(1)

    barcode_data = input("Enter the barcode data string: ")

    try:
        barcode = PDF417Barcode(barcode_data)
        # if this was the wrong type, an exception will be thrown
        # otherwise, this was the correct type, so set the edipi
        edipi = barcode.edipi
    except:
        # Try the other barcode type
        try:
            barcode = Code39Barcode(barcode_data)
            edipi = barcode.edipi
        except Exception as e:
            # Neither barcode was correct
            print("Neither barcode worked! Error:", e)
            sys.exit(1)
    
    print(barcode)

if __name__ == "__main__":
    main()