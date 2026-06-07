from langchain_core.tools import tool

# 模拟账单数据库

MOCK_EXPENSE_DATA = [
    {"date": "2026-05-10", "category": "餐饮", "amount": 150, "merchant": "海底捞"},
    {"date": "2026-05-15", "category": "餐饮", "amount": 800, "merchant": "高端日料"},
    {"date": "2026-05-20", "category": "娱乐", "amount": 300, "merchant": "电影院"},
    {"date": "2026-05-25", "category": "餐饮", "amount": 450, "merchant": "朋友聚餐"},
    {"date": "2026-05-28", "category": "交通", "amount": 120, "merchant": "加油站"},
]


@tool
def query_user_expense(catetory: str) -> str:
    """查询指定类别（餐饮、娱乐、交通）的用户消费明细"""
    records = [exp for exp in MOCK_EXPENSE_DATA if exp["category"] == catetory]
    if not records:
        return f"没有找到类别为 {catetory}的消费记录"
    total = sum(exp["amount"] for exp in records)
    details = "; ".join(
        [
            f"{exp['date']} 在 {exp['merchant']} 消费 {exp['amount']}元"
            for exp in records
        ]
    )
    return f"用户在 [{catetory}] 类别共消费 {total}元。明细如下：{details}"


@tool
def get_stock_price(ticker: str) -> str:
    """查询指定股票的股价"""
    mock_price = {"AAPL": 185.5, "TSLA": 175.2, "GOOG": 172.8}
    code = ticker.upper()
    price = mock_price.get(code)
    if price is not None:
        return f"股票代码 {code} 的当前价格为 {price} USD。"
    return f"未找到股票代码为 {code} 的价格信息。"
