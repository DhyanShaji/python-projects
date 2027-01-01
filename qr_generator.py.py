#---------MY CODE---------#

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

#--------REFERENCE CODE--------#
# import qrcode

# data = input('Enter the text or URL: ').strip()
# filename = input('Enter the filename: ').strip()
# qr = qrcode.QRCode(box_size=10, border=4)
# qr.add_data(data)
# image = qr.make_image(fill_color='black', back_color='white')
# image.save(filename)
# print(f'QR code saved as {filename}')
