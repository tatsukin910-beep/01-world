import streamlit as st

from converter import (
    binary_to_hex,
    binary_to_text,
    hex_to_binary,
    hex_to_text,
    text_to_binary,
    text_to_hex,
)

MODES = [
    "文字 → 2進数",
    "2進数 → 文字",
    "文字 → 16進数",
    "16進数 → 文字",
    "16進数 → 2進数",
    "2進数 → 16進数",
]

CONVERTERS = {
    "文字 → 2進数": text_to_binary,
    "2進数 → 文字": binary_to_text,
    "文字 → 16進数": text_to_hex,
    "16進数 → 文字": hex_to_text,
    "16進数 → 2進数": hex_to_binary,
    "2進数 → 16進数": binary_to_hex,
}

EXAMPLES = {
    "文字 → 2進数": "こんにちは",
    "2進数 → 文字": "01001000 01101001",
    "文字 → 16進数": "こんにちは",
    "16進数 → 文字": "48 69",
    "16進数 → 2進数": "DA",
    "2進数 → 16進数": "1101 1010",
}


def main() -> None:
    st.set_page_config(page_title="01 WORLD", page_icon="🔢", layout="centered")
    st.title("01 WORLD")
    st.caption("人間の文字と機械の 0・1・16進数 を行き来するアプリ（v1.1）")

    mode = st.radio("変換モード", MODES, horizontal=False)
    value = st.text_area(
        "入力",
        value=EXAMPLES[mode],
        height=130,
        max_chars=10000,
        key=f"input_{mode}",
    )

    try:
        result = CONVERTERS[mode](value)
        result_key = f"result_{mode}"
        st.session_state[result_key] = result
        st.text_area("変換結果", height=180, key=result_key, disabled=True)
        st.download_button(
            "結果をテキストで保存",
            result,
            file_name="01-world-result.txt",
            mime="text/plain",
            disabled=not bool(result),
        )
        if mode == "文字 → 2進数":
            st.caption(f"UTF-8で {len(value.encode('utf-8'))} バイト。1バイト = 8ビットです。")
        elif mode == "文字 → 16進数":
            st.caption(f"UTF-8で {len(value.encode('utf-8'))} バイト。1バイト = 16進数2桁です。")
    except ValueError as exc:
        st.error(str(exc))

    with st.expander("仕組みを知る"):
        st.write(
            "文字はUTF-8という決まりでバイトに変換します。"
            "各バイトを8桁の2進数、または2桁の16進数で表示します。"
            "16進数の1桁は2進数の4桁に対応します。"
        )
        st.write(
            "このアプリは入力を外部へ送信・保存する独自の処理を行いません。"
            "ただし公開Webサービスの運用者によるログなどは別です。"
        )


if __name__ == "__main__":
    main()
