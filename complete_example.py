from pydantic import BaseModel, Field
from typing import Literal, List
from pprint import pprint
import json
import os
from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")


class EmailClassification(BaseModel):
    category: Literal["work", "personal", "spam", "urgent"]

    priority: Literal["low", "medium", "high"]

    summary: str = Field(min_length=10, max_length=200)

    requires_action: bool

    action_items: List[str]


response = client.chat.completions.create(
    model="granite4.1:3b",
    messages=[
        {
            "role": "system",
            "content": "Classify emails. Only answer for professional and work related emails.",
        },
        {
            "role": "user",
            "content": """
            Hiiiiii,
            I've been thinking about you for a long time and want to have a drink with you or maybe invite you for a dinner.
            Contact me plz 😁😁😁
            """,
        },
    ],
    response_format={
        "type": "json_schema",
        "json_schema": {
            "name": "email_schema",
            "schema": EmailClassification.model_json_schema(),
            "strict": True,
        },
    },
)

result = response.choices[0].message.content

if not os.path.exists("emails"):
    os.mkdir("emails")


with open("emails/email_class_5.json", "w+") as f:
    f.writelines(result)

print(result)
