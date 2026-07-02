import os
import sys

import requests


DEEPSEEK_API_URL = "https://api.deepseek.com/v1/chat/completions"
WEATHER_API_URL = "https://wttr.in/{location}?format=j1&lang=zh"


def call_deepseek(user_message, system_message=None):
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        raise RuntimeError("缺少 DEEPSEEK_API_KEY 环境变量。")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    messages = []
    if system_message:
        messages.append({"role": "system", "content": system_message})
    messages.append({"role": "user", "content": user_message})

    body = {"model": "deepseek-chat", "messages": messages}
    response = requests.post(DEEPSEEK_API_URL, json=body, headers=headers, timeout=30)
    response.raise_for_status()

    data = response.json()
    return data["choices"][0]["message"]["content"]


def get_weather(location):
    try:
        response = requests.get(WEATHER_API_URL.format(location=location), timeout=15)
        response.raise_for_status()
        data = response.json()
        current = data["current_condition"][0]
        temp = int(current["temp_C"])
        rain = float(current["precipMM"])
        humidity = int(current["humidity"])
        condition = current["weatherDesc"][0]["value"]
        return temp, rain, humidity, condition
    except (KeyError, IndexError, ValueError, requests.RequestException):
        return None


def main():
    city = input("你在哪个城市？").strip()
    if not city:
        print("请输入城市名称。")
        sys.exit(1)

    weather = get_weather(city)
    if not weather:
        print("获取天气失败，请检查城市名称或网络情况。")
        sys.exit(1)

    temp, rain, humidity, condition = weather
    print(f"\n{city}天气: {condition}, {temp}°C, 湿度{humidity}%, 降雨{rain}mm")

    prompt_v1 = (
        f"当前{city}天气：{condition}，温度{temp}°C，降雨量{rain}mm，湿度{humidity}%。"
        "请根据天气情况给出穿搭建议和是否需要带伞。用中文简短回答，不超过两句话。"
    )
    v1 = call_deepseek(prompt_v1)
    print(f"\n【V1】{v1}")

    reflection_system = (
        "你是一个严格的天气穿搭审核员。请批判性地审视建议是否合理，"
        "考虑温度与穿搭是否匹配、湿度高是否闷热、是否遗漏带伞提示、"
        "早晚温差等因素。"
        "输出格式：先写「反思过程」逐一分析各项的合理性，"
        "最后用「最终建议：」开头单独一行给出最终穿搭建议。"
    )
    reflection_prompt = (
        f"天气数据：{condition}，{temp}°C，湿度{humidity}%，降雨{rain}mm\n"
        f"初次建议：\"{v1}\"\n\n"
        "请审核这个建议。"
    )

    print("\n思考中，正在反思...")
    try:
        v2 = call_deepseek(reflection_prompt, reflection_system)
    except (RuntimeError, KeyError, IndexError, requests.RequestException):
        v2 = v1

    print(f"【V2·反思后】\n{v2}")


if __name__ == "__main__":
    main()
