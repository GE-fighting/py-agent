from .calculator import queryMaxExpenseRecord
from .finance import query_user_expense, get_stock_price

tools = [query_user_expense, queryMaxExpenseRecord, get_stock_price]

tool_map = {tool.name: tool for tool in tools}
