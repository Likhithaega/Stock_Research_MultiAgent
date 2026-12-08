# Multi-Agent Stock Trading System

Two agents research a stock and then recommend buy, sell, or hold. The analyst reads live Yahoo Finance data. That report is passed to the trader before the decision.

## Setup

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

## Run

```bash
python main.py
```

The sample run looks up Tesla. Change the symbol in `main.py` to research another stock.
