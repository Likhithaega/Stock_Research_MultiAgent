from crewai import Task
from agents.trader_agent import trader_agent

trade_decision=Task(
    description=(
        "use live market data and stock performance indicators for {stock} to make a strategic trading decision."
        "Assess key factors such as current price, daily change percentage, volume trends "
        "Based on your analysis, recommend whether to **Buy**, **Sell** or **Hold** the stock"
    ),
    expected_output=(
        "A clear and confident trading recommendation(Buy/Sell/Hold), Supported by:\n"
        "-Current stock price and daily change\n"
        "-Daily price change and percentage\n"
        "-volume and market activity observations\n"
        "-Justification for the trading action based on technical signals or risk-reward outlook"
    ),
    agent=trader_agent
)