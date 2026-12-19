
import streamlit as st

st.set_page_config(
    page_title="分級閱讀理解出題器",
    page_icon="📝"
)

st.title("📝 分級閱讀理解出題器")
st.write("協助華語教師設計不同程度的閱讀理解題目。")

st.divider()

level = st.selectbox(
    "學習程度",
    ["初級", "中級", "高級"]
)

reading_text = st.text_area(
    "閱讀文本",
    height=220,
    placeholder="請在這裡貼上課文或短文"
)

question_types = st.multiselect(
    "選擇題型",
    ["主旨題", "細節理解", "推論題", "詞義猜測", "排序題"],
    default=["主旨題", "細節理解", "推論題"]
)

count = st.slider(
    "題目數量",
    min_value=3,
    max_value=10,
    value=5
)

if st.button("建立出題規格", type="primary"):

    if reading_text.strip() == "":
        st.error("請先貼上閱讀文本。")

    elif len(question_types) == 0:
        st.error("請至少選擇一種題型。")

    else:
        st.subheader("閱讀理解出題規格")

        st.write("學習程度：", level)
        st.write("題目數量：", count)
        st.write("題型：", "、".join(question_types))
        st.write("文本字數：", len(reading_text))

        prompt = (
            "請根據以下文本，為"
            + level
            + "華語學習者設計"
            + str(count)
            + "題閱讀理解題。\n"
            + "題型包含："
            + "、".join(question_types)
            + "。\n"
            + "每題提供四個選項、正確答案、文本證據及簡短解析。\n"
            + "不得考查文本未提供的知識。\n"
            + "干擾選項須合理，但能由文本排除。\n\n"
            + "閱讀文本：\n"
            + reading_text
        )

        st.subheader("出題任務提示詞")
        st.code(prompt)

        st.download_button(
            label="下載出題規格",
            data=prompt,
            file_name="reading_quiz_prompt.txt",
            mime="text/plain"
        )

        st.success("出題規格建立完成！")

        st.info(
            "本工具產生的是 AI 出題提示詞，"
            "不是已經完成驗證的正式測驗。"
            "請教師確認答案是否有文本依據。"
        )
