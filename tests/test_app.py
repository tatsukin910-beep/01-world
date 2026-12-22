"""01 WORLD Streamlit UI の自動テスト。"""

import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest

APP_PATH = str(Path(__file__).resolve().parent.parent / "app.py")


class TestStreamlitApp(unittest.TestCase):
    def test_initial_render_and_dynamic_update(self) -> None:
        """入力を変更したときに変換結果が即座に更新されることを確認する。"""
        at = AppTest.from_file(APP_PATH).run()
        self.assertFalse(at.exception)

        # 初期状態（文字 → 2進数: こんにちは）
        self.assertEqual(at.text_area[0].value, "こんにちは")
        initial_result = at.text_area[1].value
        self.assertTrue(initial_result.startswith("11100011"))

        # 入力を英語＋絵文字へ変更 → 変換結果が更新されること
        at.text_area[0].set_value("Hi 🔢").run()
        self.assertFalse(at.exception)
        self.assertNotEqual(at.text_area[1].value, initial_result)
        self.assertEqual(
            at.text_area[1].value,
            "01001000 01101001 00100000 11110000 10011111 10010100 10100010",
        )

    def test_all_six_modes_work(self) -> None:
        """全6モードの切替と入力変更後の変換結果更新を確認する。"""
        at = AppTest.from_file(APP_PATH).run()
        self.assertEqual(len(at.radio[0].options), 6)

        cases = [
            ("文字 → 2進数", "Hi", "01001000 01101001"),
            ("2進数 → 文字", "01001000 01101001", "Hi"),
            ("文字 → 16進数", "Hi", "48 69"),
            ("16進数 → 文字", "0x48 0x69", "Hi"),
            ("16進数 → 2進数", "0xDA 0xFF", "1101 1010 1111 1111"),
            ("2進数 → 16進数", "1101 1010", "D A"),
        ]

        for mode, sample_input, expected_output in cases:
            with self.subTest(mode=mode):
                at.radio[0].set_value(mode).run()
                self.assertFalse(at.exception)
                at.text_area[0].set_value(sample_input).run()
                self.assertFalse(at.exception)
                self.assertEqual(at.text_area[1].value, expected_output)

    def test_error_display_on_invalid_input(self) -> None:
        """不正な入力でエラーメッセージが表示され、アプリがクラッシュしないことを確認する。"""
        at = AppTest.from_file(APP_PATH).run()
        at.radio[0].set_value("2進数 → 文字").run()
        at.text_area[0].set_value("12345").run()
        self.assertFalse(at.exception)
        self.assertEqual(len(at.error), 1)


if __name__ == "__main__":
    unittest.main()
