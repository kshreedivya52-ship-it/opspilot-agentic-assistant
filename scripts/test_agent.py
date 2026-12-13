
from app.agent import agent

# Send a question to the AI agent
response = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "Check order ID 999999"
        }
    ]
})

# Display the final AI response
print(response["messages"][-1].content)
