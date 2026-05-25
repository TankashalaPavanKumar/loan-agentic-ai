import os

from dotenv import load_dotenv

import anthropic

load_dotenv()

client = anthropic.Anthropic(
    api_key=os.getenv(
        "ANTHROPIC_API_KEY"
    )
)

def generate_loan_reasoning(prompt):

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=300,
        temperature=0.2,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    
    return response.content[0].text