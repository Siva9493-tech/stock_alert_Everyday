import os
import requests
from twilio.rest import Client

STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"

STOCK_API=os.getenv("STOCK_API")
NEWS_API=os.getenv("NEWS_API")
print(STOCK_API,NEWS_API)


## STEP 1: Use https://www.alphavantage.co/documentation/#daily
# When stock price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").

#Get yesterday's closing stock price. Hint: You can perform list comprehensions on Python dictionaries. e.g. [new_value for (key, value) in dictionary.items()]
stock_params={
    "function":"TIME_SERIES_DAILY",
    "symbol":STOCK_NAME,
    "apikey":STOCK_API
}
response=requests.get(STOCK_ENDPOINT,params=stock_params)
data=response.json()["Time Series (Daily)"]
data_list=[value for (key,value) in data.items()]
yesterday_value=data_list[0]["4. close"]



#Get the day before yesterday's closing stock price
day_before_yesterday_value=data_list[1]["4. close"]

# Find the positive difference between 1 and 2. e.g. 40 - 20 = -20, but the positive difference is 20. Hint: https://www.w3schools.com/python/ref_func_abs.asp
difference=abs(float(yesterday_value)-float(day_before_yesterday_value))

#Work out the percentage difference in price between closing price yesterday and closing price the day before yesterday.
diff_per=round((difference/float(yesterday_value))*100,2)
up_down=""
if diff_per>0:
    up_down="🔺"
else:
    up_down="🔻"




#If TODO4 percentage is greater than 5 then print("Get News").

    ## STEP 2: https://newsapi.org/ 
    # Instead of printing ("Get News"), actually get the first 3 news pieces for the COMPANY_NAME. 

# Instead of printing ("Get News"), use the News API to get articles related to the COMPANY_NAME.

# Use Python slice operator to create a list that contains the first 3 articles. Hint: https://stackoverflow.com/questions/509211/understanding-slice-notation
News_params={
    "apikey":NEWS_API,
    "qInTitle":COMPANY_NAME
}
response_1=requests.get(NEWS_ENDPOINT,params=News_params)
if diff_per>0:
    news_report=response_1.json()
    articles=news_report["articles"]
    three_articles=articles[:3]
    formatted_articles=[f"{COMPANY_NAME}{up_down}{diff_per}%\nHeadline: {article['title']}\n Brief:{article['description']}" for article in three_articles]
TWILIO_SID = os.getenv("TWILIO_SID")
TWILIO_TOKEN = os.getenv("TWILIO_TOKEN")

TWILIO_FROM = os.getenv("TWILIO_FROM")
TWILIO_TO = os.getenv("TWILIO_TO")
print(TWILIO_TO,TWILIO_FROM,TWILIO_SID,TWILIO_TOKEN)

client = Client(TWILIO_SID, TWILIO_TOKEN)
for article in formatted_articles:
    message = client.messages.create(
        body="Sent from your Twilio trial account\n\n" + article,
        from_=TWILIO_FROM,
        to=TWILIO_TO
    )
    print(message.sid, message.status)
#changed to whatsapp as the message are blocked
    ## STEP 3: Use twilio.com/docs/sms/quickstart/python
    #to send a separate message with each article's title and description to your phone number. 

# Create a new list of the first 3 article's headline and description using list comprehension.

# Send each article as a separate message via Twilio.





#Optional TODO: Format the message like this: 
"""
TSLA: 🔺2%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
or
"TSLA: 🔻5%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
"""

