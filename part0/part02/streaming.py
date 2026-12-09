from time import perf_counter

from openai import OpenAI

client = OpenAI(base_url="http://127.0.0.1:30000/v1", api_key="None")
start = perf_counter()
stream = client.chat.completions.create(
    model="Qwen/Qwen3-0.6B",
    messages=[{"role": "user", "content": "写一个三句话的科幻故事。"}],
    stream=True,
    max_tokens=256,
    extra_body={"chat_template_kwargs": {"enable_thinking": False}},
)
first_text = None
for chunk in stream:
    text = chunk.choices[0].delta.content if chunk.choices else None
    if text:
        if first_text is None:
            first_text = perf_counter() - start
        print(text, end="", flush=True)

elapsed = perf_counter() - start
print()
if first_text is not None:
    print(f"等到第一段文字：{first_text:.3f} 秒")
print(f"等到响应结束：{elapsed:.3f} 秒")
