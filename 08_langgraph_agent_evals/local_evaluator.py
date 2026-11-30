
from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field


# Local judge model
judge = ChatOllama(
    model="llama3.2",
    temperature=0
)


class EvaluationResult(BaseModel):
    score: bool = Field(
        description="Whether the answer is correct"
    )
    reasoning: str = Field(
        description="Explanation of the evaluation"
    )


structured_judge = judge.with_structured_output(
    EvaluationResult
)



def correctness_evaluator(inputs, outputs, reference_outputs):

    question = inputs["question"]
    actual_answer = outputs["answer"]
    expected_answer = reference_outputs["expected"]

    prompt = f"""
    You are an expert AI evaluator.

    Evaluate the correctness of an AI agent response.

    Question:
    {question}

    Expected answer:
    {expected_answer}

    Actual answer:
    {actual_answer}

    Instructions:
    - Compare meaning, not exact wording.
    - Accept semantically equivalent answers.
    - Reject factually incorrect answers.
    - Return a score and explain your reasoning.
    """

    result = structured_judge.invoke(prompt)

    return {
        "key": "correctness",
        "score": 1 if result.score else 0,
        "comment": result.reasoning
    }


# Test evaluator independently
if __name__ == "__main__":

    result = correctness_evaluator(
        inputs={
            "question": "What is the refund policy?"
        },
        outputs={
            "answer": "Customers can request a refund within 30 days."
        },
        reference_outputs={
            "expected": "Refunds are allowed within 30 days of purchase."
        }
    )

    print(result)
