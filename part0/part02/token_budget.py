from openai import OpenAI

client = OpenAI(base_url="http://127.0.0.1:30000/v1", api_key="None")

for prompt in ["从一数到二十，用中文数字，逗号分隔。", "Count from one to twenty in English words, separated by commas."]:
    print(prompt)
    for budget in (5, 10, 50):
        response = client.chat.completions.create(
            model="Qwen/Qwen3-0.6B",
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
            max_tokens=budget,
            extra_body={"chat_template_kwargs": {"enable_thinking": False}},
        )
        choice = response.choices[0]
        print(f"预算 {budget}，生成 {response.usage.completion_tokens} tokens，结束原因 {choice.finish_reason}")
        print(repr(choice.message.content))
