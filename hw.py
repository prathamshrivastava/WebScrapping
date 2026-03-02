#This app scrap data from booking.com



"""

give the url, filename
greetings
start scrapping
hotel_name,
price,
location,
rating,
reviews,
link
save the file

"""

#dependencies
import requests
import lxml
from bs4 import BeautifulSoup
import csv


url_text = "https://www.amazon.in/Noise-Wireless-Over-Ear-Headphones-Immersive/dp/B0F8HJNYSS/ref=sr_1_1_sspa?crid=2UXEVN7U1O22B&dib=eyJ2IjoiMSJ9.y08pMqaeTlUXGU64oyMGl_0cLyy9Bl3-Ybeu9H3vmYIU3lc_J-j3tfFbBG98nFPbjoVw3eqsXqhbWFtjNoeKsGKOecRTzJdsQlymS-ugy9Qg8qKflOLhO0UoP_JAe4umqoPWWTLSuqeoqYZAaJ3YL66_lMgm_iOXzEm1tmpUxHNUGHT1PWsYiitdzLOLW3DQ4mXXnbm_RGS4_YPz2irV0ULBSKrhNnUzTCl05Nz2SDc.FHktYK4rRP53bbsiB0RA53qbfgrH5kdOMABlI12_cgs&dib_tag=se&keywords=apple%2Bairpods%2Bpro%2Bmax&nsdOptOutParam=true&qid=1772477070&sprefix=apple%2Bairpode%2Bpro%2Bma%2Caps%2C260&sr=8-1-spons&aref=C13zMyX6Yo&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY&th=1"

header = {'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36'}

response = requests.get(url_text, headers=header)

if response.status_code == 200:
    print("Connection Succesful")
    html_content = response.text

    #creating soup
    soup = BeautifulSoup(html_content, 'lxml')

    #print(soup.prettify())

    product_title = soup.find("span", id="productTitle").text.strip()
    product_price = soup.find("span", class_="a-price-whole").text.strip()
    product_rating = soup.find("span", class_="a-size-small a-color-base").text.strip()
    product_brand = soup.find("span", class_="a-size-base po-break-word").text.strip()
    product_review = soup.find("div", class_="a-expander-content reviewText review-text-content a-expander-partial-collapse-content").text.strip()
    print(product_title)
    print(product_price)
    print(product_rating)
    print(product_brand)
    print(product_review)

else:
    print("Unable to connect")


with open("amazon_airpods_pro_max.csv", mode = "w", newline = '') as file:
    writer = csv.writer(file)
    writer.writerow(["product_title", "product_price", "product_rating", "product_brand", "product_review"])

    writer.writerow([product_title, product_price, product_rating, product_brand, product_review])

print("data saved")