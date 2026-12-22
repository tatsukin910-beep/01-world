"""01 WORLD 変換ロジックの自動テスト。"""

import unittest

from converter import (
    binary_to_hex,
    binary_to_text,
    hex_to_binary,
    hex_to_text,
    text_to_binary,
    text_to_hex,
)


class TestConverter(unittest.TestCase):
    def test_text_binary_roundtrip(self) -> None:
        samples = [
            "",
            "Hello, World!",
            "01 WORLD\nLine 2\tTab",
            "こんにちは世界！カタカナ・漢字",
            "🔢🚀🇯🇵👨‍👩‍👧‍👦",
            "01 WORLD こんにちは 🔢 English & 日本語",
        ]
        for text in samples:
            with self.subTest(text=text):
                binary = text_to_binary(text)
                self.assertEqual(binary_to_text(binary), text)

    def test_text_hex_roundtrip(self) -> None:
        samples = [
            "",
            "Hi",
            "Hello, World!",
            "こんにちは世界！",
            "🔢🚀🇯🇵👨‍👩‍👧‍👦",
            "01 WORLD こんにちは 🔢",
        ]
        for text in samples:
            with self.subTest(text=text):
                hex_str = text_to_hex(text)
                self.assertEqual(hex_to_text(hex_str), text)

    def test_known_values(self) -> None:
        self.assertEqual(text_to_binary("Hi"), "01001000 01101001")
        self.assertEqual(binary_to_text("01001000 01101001"), "Hi")
        self.assertEqual(text_to_hex("Hi"), "48 69")
        self.assertEqual(hex_to_text("48 69"), "Hi")
        self.assertEqual(hex_to_text("0x48 0x69"), "Hi")
        self.assertEqual(hex_to_binary("DA"), "1101 1010")
        self.assertEqual(hex_to_binary("0xDA"), "1101 1010")
        self.assertEqual(hex_to_binary("0xDA 0Xff"), "1101 1010 1111 1111")
        self.assertEqual(binary_to_hex("1101 1010"), "D A")
        self.assertEqual(binary_to_hex("101"), "5")

    def test_cross_conversion_text_binary_hex_text(self) -> None:
        """文字 → 2進数 → 16進数 → 文字、および 文字 → 16進数 → 2進数 → 文字 の相互変換。"""
        samples = ["Hello", "こんにちは", "🔢 01 WORLD 日本語"]
        for text in samples:
            with self.subTest(text=text):
                b = text_to_binary(text)
                h = binary_to_hex(b)
                self.assertEqual(hex_to_text(h), text)

                h2 = text_to_hex(text)
                b2 = hex_to_binary(h2)
                self.assertEqual(binary_to_text(b2), text)

    def test_hex_binary_roundtrip(self) -> None:
        self.assertEqual(hex_to_binary(binary_to_hex("1101 1010 0011 1111")), "1101 1010 0011 1111")
        self.assertEqual(binary_to_hex(hex_to_binary("0123456789ABCDEF")), "0 1 2 3 4 5 6 7 8 9 A B C D E F")

    def test_whitespace_only_inputs(self) -> None:
        self.assertEqual(binary_to_text("   \n\t "), "")
        self.assertEqual(hex_to_text("   \n\t "), "")
        self.assertEqual(hex_to_binary("   \n\t "), "")
        self.assertEqual(binary_to_hex("   \n\t "), "")

    def test_invalid_inputs_raise_value_error(self) -> None:
        with self.assertRaises(ValueError):
            binary_to_text("0102")
        with self.assertRaises(ValueError):
            binary_to_text("0101")
        with self.assertRaises(ValueError):
            binary_to_text("11111111")  # 不正なUTF-8バイト
        with self.assertRaises(ValueError):
            hex_to_text("4")  # 奇数桁
        with self.assertRaises(ValueError):
            hex_to_text("FF")  # 不正なUTF-8バイト
        with self.assertRaises(ValueError):
            hex_to_text("0x")
        with self.assertRaises(ValueError):
            hex_to_binary("0x")
        with self.assertRaises(ValueError):
            hex_to_binary("0xDA 0x")
        with self.assertRaises(ValueError):
            hex_to_binary("GG")
        with self.assertRaises(ValueError):
            binary_to_hex("0123")


if __name__ == "__main__":
    unittest.main()
