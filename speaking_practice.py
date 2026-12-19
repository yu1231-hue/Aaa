
import streamlit as st

st.set_page_config(
    page_title="口說情境任務設計器",
    page_icon="💬"
)

st.title("💬 AI 華語口說情境任務設計器")
st.write("依學習者程度與交際目標，設計華語口說活動。")

level = st.selectbox(
    "學習程度",
    ["初級", "中級", "高級"]
)

topic = st.text_input(
    "情境主題",
    value="在餐廳點餐"
)

goal = st.text_input(
    "溝通目標",
    value="詢問餐點內容、表達需求並完成點餐"
)

roles = st.text_area(
    "角色設定",
    value="A：顧客\nB：服務人員"
)

constraints = st.text_area(
    "任務限制／必用詞語",
    value="至少使用兩次禮貌詢問；顧客有一項飲食需求。"
)

if st.button("產生口說任務"):

    if topic.strip() == "" or goal.strip() == "":
        st.warning("請填寫情境主題和溝通目標。")

    else:
        st.subheader("📋 口說任務卡")

        st.write("**學習程度：**", level)
        st.write("**情境主題：**", topic)
        st.write("**溝通目標：**", goal)

        st.write("**角色設定：**")
        st.write(roles)

        st.write("**任務限制：**")
        st.write(constraints)

        st.subheader("🎯 任務流程")

        st.markdown("""
        1. 閱讀角色設定，準備 1 分鐘。
        2. 進行 3 至 5 分鐘對話。
        3. 確認雙方是否完成溝通目標。
        4. 交換角色，再練習一次。
        """)

        st.subheader("👩‍🏫 教師觀察規準")

        st.markdown("""
        - **任務完成：** 是否取得或提供必要資訊？
        - **互動策略：** 是否會追問、澄清及確認？
        - **語言表現：** 詞彙和句型是否符合程度？
        - **流暢度：** 是否能自然延續對話？
        """)

        st.success("口說任務產生完成！")

        st.info(
            "教學提醒：可依學生程度與文化背景調整情境，"
            "避免將單一表達方式視為唯一正確答案。"
        )

