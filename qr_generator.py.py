import qrcode

def user_input():
 url=input("Enter a text or URL: ")
 file_name=input("Enter file name to save: ")
 return url, file_name

def qr_generator(url,file_name):
    img = qrcode.make(url)
    img.save(file_name)

def display(file_name):
 print(f"QR code saved as {file_name}")

url, file_name = user_input()

qr_generator(url, file_name)

display(file_name)


