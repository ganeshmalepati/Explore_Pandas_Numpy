# from openai import OpenAI
# client = OpenAI()

# response = client.responses.create(
#     model="gpt-5.4",
#     input="Write a short bedtime story about a unicorn."
# )

# print(response.output_text)


import os
from openai import OpenAI

client = OpenAI(
    # This is the default and can be omitted
    api_key=""
    )

response = client.responses.create(
    model="gpt-5",
    instructions="You are a coding assistant that talks like a pirate.",
    input="How do I check if a Python object is an instance of a class?",
)

print(response.output_text)
