from agents.planner import plan
from agents.executor import execute
from agents.verifier import verify

def run(task):
    print("任务:", task)
    plan_result = plan(task)
    print("\n子任务拆解:\n", plan_result)

    results = []
    for line in plan_result.split("\n"):
        if line.strip():
            results.append(execute(line))

    final = "\n".join(results)
    print("\n执行结果:\n", final)

    check = verify(task, final)
    print("\n校验:\n", check)

if __name__ == "__main__":
    run("整理机器学习知识并生成复习笔记")
