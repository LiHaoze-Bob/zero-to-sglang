import openai

client = openai.Client(
    base_url="http://127.0.0.1:30000/v1",
    api_key="None",
)

response = client.chat.completions.create(
    model="Qwen/Qwen3-0.6B",
    messages=[
        {"role": "user", "content": "List 3 countries and their capitals."}
    ],
    max_tokens=512,
)

print(response.choices[0].message.content)