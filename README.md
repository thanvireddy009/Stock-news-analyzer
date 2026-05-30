#Stock news Analyzer
A Flask-based web app that pulls live news headlines for any company and runs them through the Anthropic Claude API to generate a market sentiment breakdown.

#Why I built this
I wanted to understand how AI can be applied to real financial data. The goal was to combine news aggregation, prompt engineering, and LLM APIs to simulate how analysts actually process market information.

It also helped me strengthen my skills in:
- API integration (NewsAPI + Anthropic Claude)
- Backend development with Flask
- Prompt engineering for structured JSON outputs

#Features
- Live news fetching for any company or ticker (via NewsAPI)
- AI-generated sentiment score (-100 to +100)
- Bullish / Bearish / Neutral market outlook
- Risk and opportunity breakdown powered by Claude
- Clean dark UI with clickable headlines and source attribution


#Tech Stack
- Python
- Flask
- Anthropic Claude API
- NewsAPI
- HTML / CSS / JavaScript

#How to run
1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Create a `.env` file with API keys:
   
```
ANTHROPIC_API_KEY= Anthropic API key
NEWS_API_KEY=News API key
```
4. Run the app: `python app.py`
5. Open `http://127.0.0.1:5000` in your browser


#Output
Analysis dashboard showing:
<img width="1145" height="517" alt="Screenshot 2026-05-30 at 7 55 22 PM" src="https://github.com/user-attachments/assets/4cce6ae3-6b1d-40f4-95d4-43a072b71da8" />
<img width="992" height="425" alt="Screenshot 2026-05-30 at 7 56 14 PM" src="https://github.com/user-attachments/assets/772f2d63-52a7-40da-9f30-40aa856eac02" />
<img width="1165" height="744" alt="Screenshot 2026-05-30 at 7 56 29 PM" src="https://github.com/user-attachments/assets/4a98300a-a03c-435a-ad35-d6e8ecdbb5ae" />


#What I learned
- How to build a full-stack Python web app with Flask
- How to integrate and prompt LLM APIs for structured outputs
- Basics of financial sentiment analysis
- Connecting multiple external APIs in one pipeline


#Future improvements
- Add historical sentiment tracking over time
- Include stock price data alongside news analysis
- Add support for comparing multiple companies side by side
- Integrate a live NSE/BSE data feed for Indian stocks
- Deploy to the web using Render or Railway

#Project Impact
This project demonstrates my ability to:
- Work with real-world news and financial data
- Build AI-powered applications using LLM APIs
- Apply prompt engineering to extract structured insights
- Translate raw market information into actionable analysis.
