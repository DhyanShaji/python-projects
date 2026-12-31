import qrcode

url=input("Enter a text or URL: ")
file_name=input("Enter file name to save: ")
img = qrcode.make(url)
img.save(file_name)


print(f"QR code saved as {file_name}")

