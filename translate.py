#!/usr/bin/env python3
import sys
import json
from utils import translate, is_chinese

def main():
    # 获取用户输入的查询词
    if len(sys.argv) < 2:
        query = ""
    else:
        query = " ".join(sys.argv[1:]).strip()

    if not query:
        # 如果没有输入，显示提示信息
        print(json.dumps({
            "items": [{
                "title": "请输入要翻译的文本",
                "subtitle": "非中文 -> 中文 | 中文 -> 英文",
                "valid": False
            }]
        }))
        return

    # 执行翻译
    results = translate(query)

    # 构造 Alfred Script Filter 所需的 JSON 输出
    items = []

    # 遍历翻译结果并添加到 items 列表中
    for idx, res in enumerate(results):
        is_main = (idx == 0)

        # 确定朗读的语言
        # 如果是中文，用 Tingting (zh-CN)；如果是英文，用 Samantha (en-US)
        voice = "Tingting" if is_chinese(res) else "Samantha"
        say_cmd = f"say -v {voice} {res}"

        items.append({
            "title": res,
            "subtitle": f"{'主要翻译' if is_main else '备选翻译'} (回车复制并粘贴，Shift 发音)",
            "arg": res,
            "quicklookurl": f"https://dict.youdao.com/search?q={res}", # 预览功能
            "mods": {
                "cmd": {
                    "arg": query,
                    "subtitle": f"复制原文: {query}"
                },
                "shift": {
                    "valid": True,
                    "arg": res,
                    "subtitle": f"发音: {res}",
                    "variables": {
                        "action": "speak",
                        "voice": voice
                    }
                }
            },
            "text": {
                "copy": res,
                "largetype": res
            }
        })

    # 原文内容也支持发音
    orig_voice = "Tingting" if is_chinese(query) else "Samantha"
    items.append({
        "title": query,
        "subtitle": f"原文 ({'中文' if is_chinese(query) else '非中文'}) (Shift 发音)",
        "arg": query,
        "mods": {
            "shift": {
                "valid": True,
                "arg": query,
                "subtitle": f"发音: {query}",
                "variables": {
                    "action": "speak",
                    "voice": orig_voice
                }
            }
        },
        "text": {
            "copy": query,
            "largetype": query
        }
    })

    output = json.dumps({"items": items}, ensure_ascii=False)
    sys.stdout.write(output)

if __name__ == "__main__":
    main()
