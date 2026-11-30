
from langsmith import Client
from dotenv import load_dotenv

load_dotenv()

client = Client()

dataset_name = "customer-support-evaluation"

# Create dataset
dataset = client.create_dataset(
    dataset_name=dataset_name,
    description="Evaluation dataset for LangGraph support agent"
)

examples = [
    {
        "inputs": {
            "question": "What is the refund policy?"
        },
        "outputs": {
            "expected": "Customers can request a refund within 30 days of purchase."
        }
    },
    {
        "inputs": {
            "question": "How long does shipping take?"
        },
        "outputs": {
            "expected": "Standard shipping takes 3-5 business days."
        }
    },
    {
        "inputs": {
            "question": "Is customer support available?"
        },
        "outputs": {
            "expected": "Customer support is available 24/7."
        }
    },
    {
        "inputs": {
            "question": "What is your office address?"
        },
        "outputs": {
            "expected": "The agent should state that it does not know."
        }
    }
]

client.create_examples(
    dataset_id=dataset.id,
    examples=examples
)

print("Dataset created successfully!")
