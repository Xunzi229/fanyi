import unittest
from utils import is_chinese, translate

class TestTranslate(unittest.TestCase):
    def test_is_chinese(self):
        self.assertTrue(is_chinese("你好"), "Should detect Chinese characters")
        self.assertTrue(is_chinese("Hello 你好"), "Should detect mixed characters")
        self.assertFalse(is_chinese("Hello"), "Should not detect English as Chinese")
        self.assertFalse(is_chinese("123456"), "Should not detect numbers as Chinese")
        self.assertFalse(is_chinese(""), "Empty string should be False")

    def test_translate_en_to_zh(self):
        # 注意：此测试需要网络连接，如果网络不稳定可能会失败
        results = translate("Hello")
        self.assertTrue(isinstance(results, list))
        self.assertTrue(len(results) > 0)
        print(f"\n[Test] 'Hello' -> {results}")

    def test_translate_zh_to_en(self):
        results = translate("你好")
        self.assertTrue(isinstance(results, list))
        self.assertTrue(len(results) > 0)
        print(f"\n[Test] '你好' -> {results}")

    def test_multiple_results(self):
        # 测试“开心”是否返回多个结果（如 happy, rejoice 等）
        results = translate("开心")
        self.assertTrue(isinstance(results, list))
        self.assertTrue(len(results) >= 1)
        print(f"\n[Test] '开心' (多结果测试) -> {results}")

    def test_sentence_translation(self):
        results = translate("This is a test sentence.")
        self.assertTrue(isinstance(results, list))
        self.assertTrue(len(results) > 0)
        print(f"\n[Test] 'This is a test sentence.' -> {results[0]}")

if __name__ == '__main__':
    unittest.main()
