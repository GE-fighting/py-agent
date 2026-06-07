from agent import run_agent_loop

if __name__ == "__main__":
    user_query = "帮我看看特斯拉TSLA现在的股价，顺便查询我的餐饮类别消费明细，并告诉我其中金额最高的一笔是多少元？"
    print(f"用户问题: {user_query}\n")
    final_answer = run_agent_loop(user_query)

    print("\n======= 最终答复 =======")
    print(final_answer)
