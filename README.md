# Weather Agent

这是一个简单的命令行天气助手：

- 输入城市名
- 获取实时天气
- 让大模型先给出一版穿搭建议
- 再做一次“反思”，输出更谨慎的最终建议

## 这个项目做了什么

项目把两个能力串了起来：

1. 用 `wttr.in` 获取天气数据
2. 用 DeepSeek 根据天气生成穿搭和带伞建议

它的亮点不是“天气查询”本身，而是多做了一步“反思”：
先生成建议，再让模型审视上一版建议是否合理，这比只返回一句话更有意思，也更像一个小型 agent 的雏形。

## 运行前准备

先准备 Python 环境，并安装依赖：

```bash
pip install -r requirements.txt
```

然后设置环境变量 `DEEPSEEK_API_KEY`。

Windows PowerShell 临时设置示例：

```powershell
$env:DEEPSEEK_API_KEY="你的密钥"
python main.py
```

## 文件说明

- `main.py`：主程序入口
- `requirements.txt`：依赖列表
- `.gitignore`：Git 忽略规则

## 后续可以继续改进

- 把天气查询、提示词、模型调用拆成独立模块
- 支持未来几小时或未来几天的建议，而不只是当前天气
- 增加异常提示，让报错更容易理解
- 补一个简单测试，方便以后重构
