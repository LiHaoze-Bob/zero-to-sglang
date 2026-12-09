# Part 0.2 在 Modal 上运行 SGLang

用一张 L4 运行 Qwen3-0.6B，从 Mac 发起实验。

## 启动服务

在 Mac 上用 `uv tool install modal` 安装 Modal CLI，首次使用时运行 `modal setup` 登录。在仓库根目录打开云端 shell：

```bash
./scripts/start-modal.sh
```

在云端查看 GPU 和 SGLang 版本：

```bash
nvidia-smi
python3 -c 'import sglang; print(sglang.__version__)'
```

启动模型。首次运行会下载权重，命令末尾的 `&` 让服务在后台运行。

```bash
python3 -m sglang.launch_server --model-path Qwen/Qwen3-0.6B \
  --host 127.0.0.1 --port 30000 --attention-backend triton \
  > /tmp/sglang.log 2>&1 &
tail -f /tmp/sglang.log
```

日志出现 `The server is fired up and ready to roll!` 后，按 Ctrl+C 退出日志查看。在同一终端检查服务，预期返回 200。

```bash
curl -sS -o /dev/null -w '%{http_code}\n' http://localhost:30000/health
```

## 发出第一个请求

在云端运行下面的命令，从返回的 JSON 中读取 `choices[0].message.content`。

```bash
curl -sS http://localhost:30000/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{"model":"Qwen/Qwen3-0.6B","messages":[{"role":"user","content":"请用一句话介绍自己。"}],"max_tokens":128,"chat_template_kwargs":{"enable_thinking":false}}' \
  | python3 -m json.tool --no-ensure-ascii
```

## Python 实验

保持云端服务运行，在 Mac 上另开终端，从仓库根目录执行：

```bash
./scripts/run-modal.sh part0/part02/streaming.py
```

把命令中的脚本路径换成下表对应的文件即可。若有多个 Modal shell，用 `./scripts/run-modal.sh --id 容器ID 脚本路径` 指定容器。

| 脚本 | 实验内容 |
| --- | --- |
| [chat.py](chat.py) | 用 OpenAI 客户端询问三个国家及其首都，读取回答正文。 |
| [random_number.py](random_number.py) | 让模型给出 1 到 30 之间的随机数，重复运行，观察它选了哪些数。 |
| [memory_test.py](memory_test.py) | 告诉模型一个暗号，再分别带上和省略聊天历史，问它刚才的暗号是什么。 |
| [token_budget.py](token_budget.py) | 让模型用中文和英文数数，把输出预算设为 5、10、50 个 token，对照生成长度和停止原因。 |
| [thinking_mode.py](thinking_mode.py) | 让模型计算一本 120 页的书需要多少个页码数字，比较开关思考模式时的答案和 token 用量。 |
| [streaming.py](streaming.py) | 逐段打印模型写的故事，分别记录看到第一段文字和收到完整回答所用的时间。 |

做完实验，在云端 shell 输入 `exit` 释放 GPU。容器运行期间会使用 Modal 额度，需要保留的记录请保存到 Mac。

[Part 0.2 中文讲义](https://datawhalechina.github.io/zero-to-sglang/ch/part0/Part0-部署你的第一个SGLang服务.html) · [Modal shell 文档](https://modal.com/docs/cli/latest/shell)
