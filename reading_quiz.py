import streamlit as st
st.set_page_config(page_title="分級閱讀理解出題器", page_icon="📝")
st.title("📝 分級閱讀理解出題器")
st.write("貼上閱讀文本，設定程度與題型，產生教師可編修的題目草案。")
level=st.selectbox("學習程度",["初級","中級","高級"])
text=st.text_area("閱讀文本",height=220,placeholder="請貼上課文或自編短文……")
types=st.multiselect("題型",["主旨題","細節理解","推論題","詞義猜測","排序題"],default=["主旨題","細節理解","推論題"])
count=st.slider("題目數量",3,10,5)
if st.button("建立出題規格",type="primary"):
    if not text.strip():
        st.error("請先貼上閱讀文本。")
    else:
        st.subheader("閱讀理解出題規格")
        st.markdown(f"**程度：** {level}　**題數：** {count}")
        st.markdown(f"**題型：** {'、'.join(types)}")
        st.markdown("**文本字數（含標點粗估）：** "+str(len(text)))
        st.markdown("**出題任務提示詞**")
        st.code(f"請根據以下文本，為{level}華語學習者設計{count}題閱讀理解題。題型包含：{'、'.join(types)}。每題提供四個選項、正確答案、文本證據及簡短解析。不得考查文本未提供且非合理推論的知識；干擾選項須合理但可由文本排除。\n\n文本：\n{text}",language="text")
        st.info("此工具產生的是可交給生成式 AI 或教師使用的出題規格，不會宣稱已完成事實驗證。請教師核對答案是否有文本依據。")
