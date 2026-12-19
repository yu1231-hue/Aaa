
import streamlit as st

st.set_page_config(
    page_title="漢字拆解與識字教學器",
    page_icon="🈶",
    layout="wide"
)

st.title("🈶 漢字拆解與識字教學器")
st.write("協助華語教師設計漢字識字教學、字形觀察與課堂活動。")

st.divider()

with st.form("character_form"):
    st.subheader("一、基本資料")

    char = st.text_input("教學漢字", "休", max_chars=1)
    zhuyin = st.text_input("注音／拼音", "ㄒㄧㄡ")
    meaning = st.text_input("核心字義", "休息")

    level = st.selectbox(
        "學習者程度",
        ["初級", "中級", "高級"]
    )

    structure = st.selectbox(
        "字形結構",
        ["左右結構", "上下結構", "左中右結構",
         "上中下結構", "包圍結構", "獨體字", "其他／待確認"]
    )

    st.subheader("二、教師補充")

    parts = st.text_input(
        "部件或字形線索",
        "人、木"
    )

    known = st.text_input(
        "學生已學過的相關字",
        "體、信、位"
    )

    words = st.text_input(
        "常用詞語",
        "休息、退休、休假"
    )

    example = st.text_area(
        "例句",
        "下課了，我想休息一下。"
    )

    focus = st.text_area(
        "本課教學重點",
        "認識字形結構，理解字義並能運用詞語。"
    )

    submitted = st.form_submit_button(
        "產生識字教學草案",
        type="primary"
    )

if submitted:
    if not char.strip():
        st.error("請輸入一個漢字。")
    else:
        st.success("教學草案已產生！")

        st.subheader(f「{char}」識字教學草案")

        st.markdown("### 1. 學習目標")
        st.write(
            f"1. 認識漢字「{char}」的字形。"
        )
        st.write(
            f"2. 理解核心字義：{meaning}"
        )
        st.write("3. 能運用相關詞語進行表達。")

        st.markdown("### 2. 基本資料")
        st.write(f"漢字：{char}")
        st.write(f"注音／拼音：{zhuyin}")
        st.write(f"核心字義：{meaning}")
        st.write(f"學習程度：{level}")
        st.write(f"字形結構：{structure}")

        st.markdown("### 3. 字形觀察")
        st.write(f"教師提供的部件線索：{parts}")
        st.write("引導學生觀察字形、部件位置與筆畫。")
        st.write("提醒：部件提示不一定等於字源解釋。")

        st.markdown("### 4. 舊字連結")
        st.write(known)

        st.markdown("### 5. 詞語與例句")
        st.write(f"常用詞語：{words}")
        st.write(f"例句：{example}")

        st.markdown("### 6. 課堂活動")
        st.write("活動一：字形觀察，找出漢字中的不同部件。")
        st.write("活動二：字卡配對，將漢字與字義配對。")
        st.write("活動三：詞語延伸，使用新詞完成句子。")
        st.write("活動四：同儕練習，互相說明漢字的意思。")

        st.markdown("### 7. 學生練習")
        st.write(f"1. 寫出漢字「{char}」。")
        st.write(f"2. 說出「{char}」的一個相關詞語。")
        st.write("3. 使用這個詞語造句。")

        st.markdown("### 8. 形成性評量")
        st.write("□ 能辨認漢字")
        st.write("□ 能說出核心字義")
        st.write("□ 能讀出相關詞語")
        st.write("□ 能使用詞語造句")

        st.markdown("### 9. 教師教學重點")
        st.write(focus)

        st.warning(
            "本工具產生的是教學草案，不自動判定字源、"
            "部首或標準筆順。請教師核對可靠字典資料。"
        )

        report = f"""
# 「{char}」識字教學草案

## 學習目標
- 認識漢字：{char}
- 核心字義：{meaning}
- 學習程度：{level}

## 基本資料
- 注音／拼音：{zhuyin}
- 字形結構：{structure}
- 部件線索：{parts}
- 舊字連結：{known}

## 詞語與例句
- 常用詞語：{words}
- 例句：{example}

## 課堂活動
1. 字形觀察
2. 字卡配對
3. 詞語延伸
4. 同儕練習

## 學生練習
1. 寫出漢字
2. 說出相關詞語
3. 使用詞語造句

## 教師教學重點
{focus}
"""

        st.download_button(
            "下載教學草案",
            data=report,
            file_name=f"{char}_識字教學草案.md",
            mime="text/markdown"
        )

