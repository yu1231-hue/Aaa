# 華語教師智慧備課系統｜Chinese Teaching Lab

本專案包含一個 HTML 整合首頁、五個獨立 HTML 工具、三個獨立 Streamlit Python 工具。頁面不放姓名或學號。

## 8 個工具
1. 生詞簡報提示詞生成器
2. 語法簡報提示詞生成器
3. 生詞示意圖／影片生成器
4. 教材比對資料庫（含國教院與 TOCFL 查證入口）
5. Information Gap A／B 工作單生成器（含教師版、列印／另存 PDF）
6. 口說情境任務設計器
7. 漢字拆解與識字教學器
8. 分級閱讀理解出題器

## GitHub Pages
1. 建立 Public repository，將所有檔案上傳至根目錄。
2. Settings → Pages → Deploy from a branch。
3. 選 `main` 與 `/(root)`，按 Save。

## Streamlit Cloud
1. 前往 https://share.streamlit.io/ 登入。
2. 分別建立三個 App，主程式路徑為：
   - `streamlit-tools/speaking_practice.py`
   - `streamlit-tools/character_lab.py`
   - `streamlit-tools/reading_quiz.py`
3. 部署後複製三個網址，編輯 `index.html`，將 `YOUR-USERNAME` 開頭的示範網址換成實際網址。

## 說明
本版本不需付費 API 金鑰。HTML 工具產生結構化教學草案或 AI 提示詞；Streamlit 工具產生可編修教案草案。這不等於已串接大型語言模型。教材級別為示範性參考，漢字字源、筆順及閱讀題答案均需教師核對。
