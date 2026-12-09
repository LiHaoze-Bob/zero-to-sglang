from openai import OpenAI

client = OpenAI(base_url="http://127.0.0.1:30000/v1", api_key="None")
question = "一本书从第1页编到第120页，写下所有页码一共用了多少个数字？"

for thinking in (False, True):
    response = client.chat.completions.create(
        model="Qwen/Qwen3-0.6B",
        messages=[{"role": "user", "content": question}],
        temperature=0.6,
        max_tokens=2048,
        extra_body={"chat_template_kwargs": {"enable_thinking": thinking}},
    )
    choice = response.choices[0]
    print(f"思考模式 {thinking}，生成 {response.usage.completion_tokens} tokens，结束原因 {choice.finish_reason}")
    print(choice.message.content)
