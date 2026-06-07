from langchain_core.tools import tool
from typing import List, Dict, Any

@tool
def queryMaxExpenseRecord(records:  List[Dict[str, Any]]) -> str:
    """从给定的消费记录列表中，找出金额最高的一笔记录并返回。
    Args:
        records: 消费记录列表，每条记录必须是一个包含 'amount'（数字）的字典。
    """
    if not records:
        return "没有提供任何的消费记录，无法计算。"
    try:
        max_record = max(records, key=lambda x: x.get("amount", 0))
        return f'对比完成， 金额最高的一笔记录为：{max_record}'
    except Exception as e:
        return f'计算出错， {str(e)}'