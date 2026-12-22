"""01 WORLD 変換ロジックモジュール。

日本語・英語・絵文字などのUTF-8文字列、2進数、16進数の相互変換を提供します。
"""

import re


def _clean_hex(value: str) -> str:
    """16進数文字列を検証し、空白および各トークンの 0x/0X プレフィックスを除去する。"""
    tokens = value.split()
    if not tokens:
        return ""

    cleaned_tokens: list[str] = []
    for token in tokens:
        if token.startswith(("0x", "0X")):
            token = token[2:]
        if not token or not re.fullmatch(r"[0-9a-fA-F]+", token):
            raise ValueError("16進数は0〜9、A〜Fで入力してください。")
        cleaned_tokens.append(token)

    return "".join(cleaned_tokens)


def text_to_binary(text: str) -> str:
    """文字列をUTF-8バイト列の8桁2進数表現（スペース区切り）に変換する。"""
    return " ".join(f"{b:08b}" for b in text.encode("utf-8"))


def binary_to_text(value: str) -> str:
    """8桁単位の2進数表現をUTF-8文字列に復元する。"""
    bits = re.sub(r"\s+", "", value)
    if not bits:
        return ""
    if re.search(r"[^01]", bits):
        raise ValueError("0と1、空白、改行だけを入力してください。")
    if len(bits) % 8:
        raise ValueError("文字に戻すには、8桁ずつのデータが必要です。")
    try:
        return bytes(int(bits[i : i + 8], 2) for i in range(0, len(bits), 8)).decode("utf-8")
    except UnicodeDecodeError:
        raise ValueError("このデータはUTF-8の文字として読み取れません。") from None


def text_to_hex(text: str) -> str:
    """文字列をUTF-8バイト列の2桁16進数表現（スペース区切り・大文字）に変換する。"""
    return " ".join(f"{b:02X}" for b in text.encode("utf-8"))


def hex_to_text(value: str) -> str:
    """2桁単位（1バイト単位）の16進数表現をUTF-8文字列に復元する。"""
    cleaned = _clean_hex(value)
    if not cleaned:
        return ""
    if len(cleaned) % 2:
        raise ValueError("文字に戻すには、2桁ずつ（1バイト単位）の16進数が必要です。")
    try:
        return bytes.fromhex(cleaned).decode("utf-8")
    except UnicodeDecodeError:
        raise ValueError("このデータはUTF-8の文字として読み取れません。") from None


def hex_to_binary(value: str) -> str:
    """16進数を1桁=4ビットの2進数表現（スペース区切り）に変換する。"""
    cleaned = _clean_hex(value)
    if not cleaned:
        return ""
    return " ".join(f"{int(c, 16):04b}" for c in cleaned)


def binary_to_hex(value: str) -> str:
    """2進数を4ビット単位で16進数表現（スペース区切り・大文字）に変換する。"""
    cleaned = re.sub(r"\s+", "", value)
    if not cleaned:
        return ""
    if re.search(r"[^01]", cleaned):
        raise ValueError("0と1、空白、改行だけを入力してください。")
    cleaned = cleaned.zfill((len(cleaned) + 3) // 4 * 4)
    return " ".join(f"{int(cleaned[i : i + 4], 2):X}" for i in range(0, len(cleaned), 4))
