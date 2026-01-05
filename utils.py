import re
import urllib.parse
import urllib.request
import json

def is_chinese(text):
    """
    判断文本是否包含中文字符
    """
    if not text:
        return False
    return bool(re.search(r'[\u4e00-\u9fff]', text))

def translate(text, target_lang=None):
    """
    获取多个翻译结果：
    非中文 -> 中文 (zh-CN)
    中文 -> 英文 (en)
    返回结果列表 [主要翻译, 备选1, 备选2, ...]
    """
    if not text:
        return []

    if not target_lang:
        target_lang = 'en' if is_chinese(text) else 'zh-CN'

    # 添加 dt=t (主要翻译), dt=at (备选翻译), dt=bd (词典/同义词)
    url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=auto&tl={target_lang}&dt=t&dt=at&dt=bd&q={urllib.parse.quote(text)}"

    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            res_content = response.read().decode('utf-8')
            data = json.loads(res_content)

            results = []

            # 1. 提取主要翻译 (dt=t) - 通常在 data[0]
            if data and isinstance(data[0], list):
                main_parts = []
                for part in data[0]:
                    if isinstance(part, list) and len(part) > 0 and part[0]:
                        main_parts.append(str(part[0]))
                main_translation = "".join(main_parts)
                if main_translation:
                    results.append(main_translation)

            # 2. 提取备选翻译 (dt=at) - 通常在 data[5]
            if len(data) > 5 and isinstance(data[5], list):
                for alternative_group in data[5]:
                    if isinstance(alternative_group, list) and len(alternative_group) > 1 and isinstance(alternative_group[1], list):
                        for alt in alternative_group[1]:
                            if isinstance(alt, str) and alt and alt not in results:
                                results.append(alt)

            # 3. 提取词典结果 (dt=bd) - 通常在 data[1]
            if len(data) > 1 and isinstance(data[1], list):
                for pos_group in data[1]:
                    if isinstance(pos_group, list) and len(pos_group) > 1 and isinstance(pos_group[1], list):
                        for word in pos_group[1]:
                            if isinstance(word, str) and word and word not in results:
                                results.append(word)

            return results if results else ["未找到翻译结果"]
    except Exception as e:
        return [f"翻译错误: {str(e)}"]
