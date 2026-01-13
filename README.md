# Stock Price Monitor & News Tracker

Monitors stock price changes and automatically fetches relevant news articles when significant price movements are detected.

## Features

- **Stock Price Tracking**: Real-time stock price monitoring via Alpha Vantage API
- **Price Change Detection**: Alerts when stock price changes by 5% or more
- **News Integration**: Fetches news articles about the company when price changes
- **SMS Notifications**: Sends alerts via Twilio SMS
- **Easy Configuration**: Simple setup for any stock symbol

## How to Use

1. **Get API Keys**:
   - Alpha Vantage: <https://www.alphavantage.co/>
   - NewsAPI: <https://newsapi.org/>
   - Twilio: <https://www.twilio.com/>

2. **Update configuration** in `main.py`:

   ```python
   STOCK = "TSLA"  # Change to any stock symbol
   COMPANY_NAME = "Tesla Inc"
   ```

3. **Add API keys** to `main.py`

4. **Run the script**: `python main.py`

## File Structure

```
day36_stocks/
├── main.py              # Main application
└── solution.py          # Alternative solution
```

## Requirements

- Python 3.x
- requests
- newsapi-python (or similar)
- twilio

## Installation

```bash
pip install requests newsapi twilio
```

## APIs Used

### Alpha Vantage

- **Endpoint**: <https://www.alphavantage.co/query>
- **Function**: TIME_SERIES_DAILY
- **Data**: Daily stock prices
- **Rate Limit**: 5 requests/minute (free tier)

### NewsAPI

- **Endpoint**: <https://newsapi.org/v2/everything>
- **Search**: Company-specific news articles
- **Limit**: 100 requests/day (free tier)

### Twilio

- **SMS**: Price alerts via text message
- **Format**: Stock symbol, % change, news headline

## How It Works

1. Fetches stock data for yesterday and day before yesterday
2. Calculates percentage change between the two days
3. If change ≥ 5%:
   - Fetches latest news about the company
   - Sends SMS alert with top headline
   - Includes: stock symbol, % change, news title
4. If change < 5%:
   - No notification sent

## Alert Format

```
Example SMS:
TSLA: 🔺 5.2%
Headline: Tesla announces new factory expansion
```

Or:

```
TSLA: 🔻 -5.5%
Headline: Tesla faces supply chain challenges
```

## Configuration

Edit `main.py` to customize:

- Stock symbol (STOCK variable)
- Company name (COMPANY_NAME)
- Price change threshold (currently 5%)
- Number of news articles to fetch
- SMS message format

## Security

⚠️ **Important**: Never commit API keys!

- Use environment variables for sensitive data
- Use `.env` file with python-dotenv
- Keep credentials out of version control

## Stock Symbols

Popular stocks:

- AAPL: Apple
- GOOGL: Google
- MSFT: Microsoft
- AMZN: Amazon
- TSLA: Tesla
- META: Meta/Facebook
- NVDA: NVIDIA

## Troubleshooting

**Rate limit errors?**

- Alpha Vantage free tier: 5 requests/minute
- Add delays between requests using `time.sleep()`

**No news found?**

- Check company name spelling
- Try alternative company names
- Some smaller companies have limited news coverage

## Notes

- Alpha Vantage data updates during market hours
- NewsAPI provides articles from 30+ sources
- SMS costs depend on Twilio plan
- Consider running on a schedule (market hours only)

Happy investing! 📈📉
