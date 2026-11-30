from langsmith import evaluate
from agent import run_agent
from local_evaluator import correctness_evaluator
from dotenv import load_dotenv

load_dotenv()

def target(inputs):
    result = run_agent(inputs)

    return {
        "answer": result["answer"]
    }


results = evaluate(
    target,
    data="customer-support-evaluation",
    evaluators=[correctness_evaluator],
    experiment_prefix="ollama-local-evaluation"
)

print(results)