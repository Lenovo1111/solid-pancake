from utils.llm import call_llm
def execute(subtask):
    return call_llm(f"执行任务：{subtask}")
