from utils.llm import call_llm
def verify(task, result):
    return call_llm(f"检查任务是否完成：{task}\n结果：{result}")
