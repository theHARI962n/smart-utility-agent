# 🧠 Smart Utility Agent

A structured function-calling multi-tool AI agent built using **LangChain + Groq (LLaMA 3.1)** that can:

- 🧮 Perform mathematical calculations
- 🌤 Fetch real-time weather data
- 💱 Convert currencies using live exchange rates

This project demonstrates how to build a modern tool-calling AI agent using structured function execution instead of free-form ReAct prompting.

---

## 🚀 Tech Stack

- Python
- LangChain
- Groq (LLaMA 3.1 model)
- OpenWeatherMap API
- ExchangeRate API
- dotenv

---

## 🏗 Project Structure
```
smart-agent/
│
├── main.py
├── agent.py
├── tools/
│   ├── calculator.py
│   ├── weather.py
│   ├── currency_tool.py
│
├── .env
├── requirements.txt
└── README.md

```

### Environment variables
```
GROQ_API_KEY=your_groq_api_key
WEATHER_API_KEY=your_openweather_api_key
EXCHANGE_API_KEY=your_exchange_rate_api_key
```

### Output:
![Agent Output](images/Screenshot%202026-02-28%20at%207.43.45 AM.png)