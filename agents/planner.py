from utils.llm import call_llm
def plan(task):
    return call_llm(f"任务拆解：{task}")
