import requests
import os
from newsapi import NewsApiClient
from twilio.rest import Client

# Set your API keys as environment variables:
# export TWILIO_ACCOUNT_SID="your_twilio_account_sid"
# export TWILIO_AUTH_TOKEN="your_twilio_auth_token"
# export ALPHA_VANTAGE_API_KEY="your_alpha_vantage_api_key"
# export NEWS_API_KEY="your_news_api_key"

# twilio:
account_sid = os.environ.get("TWILIO_ACCOUNT_SID")
auth_token = os.environ.get("TWILIO_AUTH_TOKEN")

# Stock website:
stock_api_key = os.environ.get("ALPHA_VANTAGE_API_KEY")
STOCK_ENDPOINT = "https://www.alphavantage.co/query"
STOCK = "TSLA"


# News Website
news_api_key = os.environ.get("NEWS_API_KEY")
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"
COMPANY_NAME = "Tesla Inc"


## STEP 1: Use https://newsapi.org/docs/endpoints/everything
# When STOCK price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").
#HINT 1: Get the closing price for yesterday and the day before yesterday. Find the positive difference between the two prices. e.g. 40 - 20 = -20, but the positive difference is 20.
#HINT 2: Work out the value of 5% of yerstday's closing stock price.

# stock_parameters = {
#     "function": "TIME_SERIES_DAILY",
#     "symbol": STOCK,
#     "apikey": stock_api_key,
# }
#
# response = requests.get(url=STOCK_ENDPOINT, params=stock_parameters)
# response.raise_for_status()
# stock_data = response.json()
# print(stock_data)
#
#
yesterday_date = '2025-03-07'
before_yesterday_date = '2025-03-06'
# friday_closed_price = float((stock_data['Time Series (Daily)'][yesterday_date]['4. close']))
# thursday_closed_price = float((stock_data['Time Series (Daily)'][before_yesterday_date]['4. close']))
#
# print(friday_closed_price)
# print(thursday_closed_price)
#
# difference = abs(friday_closed_price - thursday_closed_price)
# threshold = float(friday_closed_price) * 5/100
# print(threshold)
# print(difference)
#
# if difference > threshold:
#     print("Get News")



## STEP 2: Use https://newsapi.org/docs/endpoints/everything
# Instead of printing ("Get News"), actually fetch the first 3 articles for the COMPANY_NAME.
#HINT 1: Think about using the Python Slice Operator

# Init
newsapi = NewsApiClient(api_key=news_api_key)

# /v2/top-headlines
top_headlines = newsapi.get_top_headlines()

# /v2/everything
all_articles = newsapi.get_everything(q=COMPANY_NAME,
                                      from_param=before_yesterday_date,
                                      to=yesterday_date,
                                      language='en',
                                      page=1)
articles = all_articles['articles']
print(articles)


## STEP 3: Use twilio.com/docs/sms/quickstart/python
# Send a separate message with each article's title and description to your phone number.
#HINT 1: Consider using a List Comprehension.

titles_descriptions = [(article['title'], article['description']) for article in articles]
# for article in titles_descriptions:
#     print(article[0], article[1])

client = Client(account_sid, auth_token)

message = client.messages.create(
    from_='whatsapp:+14155238886',
    body=f"TSLA: 🔺2%\n"
         f"Headline: {titles_descriptions[0][0]}\n"
         f"Brief: {titles_descriptions[0][1]}",
    to='whatsapp:+34692677754'
    )
print(message.status)



#Optional: Format the SMS message like this:
"""
TSLA: 🔺2%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
or
"TSLA: 🔻5%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
"""

