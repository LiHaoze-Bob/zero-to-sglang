import openai

client = openai.Client(
    base_url="http://127.0.0.1:30000/v1",
    api_key="None",
)

def ask(messages):
    response = client.chat.completions.create(
        model="Qwen/Qwen3-0.6B",
        messages=messages,
        temperature=0,
        max_tokens=80,
        extra_body={"chat_template_kwargs": {"enable_thinking": False}},
    )
    return response.choices[0].message.content

intro = {"role": "user", "content": "今天的暗号是蓝色土豆47。请回复：收到。"}
question = {"role": "user", "content": "刚才的暗号是什么？"}

reply = ask([intro])
print("第一轮：", reply)

print("A：", ask([question]))
print("B：", ask([intro, {"role": "assistant", "content": reply}, question]))