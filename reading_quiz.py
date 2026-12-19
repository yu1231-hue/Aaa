
import streamlit as st

st.set_page_config(
    page_title="分級閱讀理解出題器",
    page_icon="📝",
    layout="wide"
)

st.title("📝 分級閱讀理解出題器")
st.write("協助華語教師依照學習程度設計閱讀理解題目與評量。")

st.divider()

with st.form("reading_form"):
    st.subheader("一、閱讀資料")

    level = st.selectbox(
        "學習程度",
        ["初級", "中級", "高級"]
    )

    text = st.text_area(
        "閱讀文本",
        height=220,
        placeholder="請貼上課文或自編短文……"
    )

    topic = st.text_input("文本主題", "日常生活")

    st.subheader("二、出題設定")

    types = st.multiselect(
        "選擇題型",
        ["主旨題", "細節理解", "推論題", "詞義猜測", "排序題"],
        default=["主旨題", "細節理解", "推論題"]
    )

    count = st.slider("題目數量", 3, 10, 5)

    options = st.selectbox(
        "每題選項數",
        [3, 4]
    )

    focus = st.text_input(
        "特別考查重點",
        "理解文章內容與找出文本證據"
    )

    submitted = st.form_submit_button(
        "建立閱讀理解出題規格",
        type="primary"
    )

if submitted:
    if not text.strip():
        st.error("請先貼上閱讀文本。")

    elif not types:
        st.error("請至少選擇一種題型。")

    else:
        st.success("出題規格建立完成！")

        st.subheader("閱讀文本分析")

        st.write(f"**學習程度：** {level}")
        st.write(f"**文本主題：** {topic}")
        st.write(f"**文本字數：** {len(text)}")
        st.write(f"**題目數量：** {count}")
        st.write(f"**題型：** {'、'.join(types)}")

        st.divider()

        st.subheader("出題任務提示詞")

        prompt = f"""
你是一位專業的華語教師與閱讀測驗設計者。

請根據以下閱讀文本，為{level}華語學習者設計{count}題閱讀理解題。

【文本主題】
{topic}

【題型】
{'、'.join(types)}

【每題選項數】
{options}個選項

【特別考查重點】
{focus}

【出題要求】
1. 題目必須符合學習者程度。
2. 每題提供選項及正確答案。
3. 每題提供文本證據。
4. 每題附上簡短解析。
5. 干擾選項須合理，但能根據文本排除。
6. 不可考查文本沒有提供的事實。
7. 不可出現兩個都合理的正確答案。
8. 題目語言應符合華語學習者程度。

【閱讀文本】
{text}
"""

        st.code(prompt, language="text")

        st.subheader("教師檢核表")
        st.write("□ 題目符合學習者程度")
        st.write("□ 答案有明確文本依據")
        st.write("□ 干擾選項合理")
        st.write("□ 題目沒有歧義")
        st.write("□ 題型符合教學目標")

        st.download_button(
            "下載出題規格",
            data=prompt,
            file_name="閱讀理解出題規格.txt",
            mime="text/plain"
        )

        st.info(
            "本工具產生的是出題提示詞，不會自動完成題目或驗證答案。"
            "請教師檢查題目與文本證據是否一致。"
        )

