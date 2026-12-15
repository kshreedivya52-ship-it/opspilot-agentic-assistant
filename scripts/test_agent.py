
from app.agent import agent

# Send a question to the AI agent
response = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "I want a refund for order 5 because the product is defective."
        }
    ]
})

# Display the final AI response
print(response["messages"][-1].content)
