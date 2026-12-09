import openai

client = openai.Client(
    base_url="http://127.0.0.1:30000/v1",
    api_key="None",
)

response = client.chat.completions.create(
    model="Qwen/Qwen3-0.6B",
    messages=[
        {"role": "user", "content": "给我一个1-30的随机数"}
    ],
    max_tokens=512,
)

print(response.choices[0].message.content)