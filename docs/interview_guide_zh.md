# Django 作品集面試指南

## 1. 30 秒介紹

這是我大學 Django 課程作業的現代化作品集版本。我保留原本的新聞、留言板、花卉與 Cookie／Session 練習，將它整理成 Django 5.2 專案，補上權限、CSRF、表單驗證、圖片上傳、合成資料、測試與文件，並移除原始帳號及個資。

## 2. 1 分鐘介紹

專案使用 Django templates 與 SQLite。新聞功能有公開列表和 staff-only CRUD；留言板使用 ModelForm 與 CAPTCHA；花卉模型展示 ForeignKey、ManyToMany、slug 和 ImageField；登入與註冊使用 Django 內建 auth forms。整理過程特別修正 GET 刪除、未保護管理頁、硬編碼測試帳密、全域分頁狀態與未處理檔案上傳等問題。

## 3. 3 分鐘介紹

先說明原始專案是多個課程章節累積而成，不是商業產品。接著依序展示首頁、新聞讀取、staff 管理、CAPTCHA 留言、花卉關聯與上傳、Cookie／Session Lab。最後說明我如何從空白資料庫 replay migrations、用 synthetic fixture 取代私人 SQLite，並以自動化測試驗證權限和 HTTP method。

## 4. Django 是什麼

Django 是 Python Web framework，提供 URL routing、ORM、forms、templates、authentication、admin、security middleware 等整合功能，適合快速建立資料導向網站。

## 5. MTV 架構

- Model：定義資料與 ORM 關係。
- Template：負責 HTML 表現，預設自動跳脫內容。
- View：接收 request、執行查詢與驗證、回傳 response。
- URLconf：把 URL 分派給 view。

## 6. URL routing

根 URLconf 只負責組合 app routes；每個 app 有 `app_name` 和命名路由。模板使用 `{% url %}`，避免硬編碼路徑。

## 7. Views

保留 function-based views，因為流程短且適合課程展示。用 decorators 表達 `login_required`、staff predicate 與 `require_POST`。

## 8. Models

News、Board、Flower、Student 都是 Django models。Flower 同時展示 Category foreign key、Tag many-to-many、ImageField 與 Unicode slug。

## 9. Templates

共用 `base.html` 處理導覽、登入狀態與 messages；功能模板以 app 目錄分組；共用表單欄位和分頁放在 partials。

## 10. Forms

Board、News、Flower、Student 都使用 Form 或 ModelForm。註冊使用 `UserCreationForm`，可重用 Django 密碼驗證並正確雜湊密碼。

## 11. ORM

專案使用 `filter()`、`get_object_or_404()`、`select_related()`、`prefetch_related()` 與 `F()`，沒有手寫 SQL。新聞瀏覽數使用 `F()` 避免 read-modify-write 競爭。

## 12. CRUD

News 與 Flower 展示完整 CRUD。Board 聚焦公開 Create／Read；Student 是隔離的 ModelForm CRUD Lab。刪除只能 POST。

## 13. SQLite

SQLite 適合單機 Demo，設定簡單且可從 migrations 重建。正式多人部署應評估 PostgreSQL、備份、連線管理與 migration rollout。

## 14. Cookie

Lab 設定 24 小時有效的 page-count Cookie，使用 HttpOnly 與 SameSite=Lax。它只儲存整數，不存秘密或個資。

## 15. Session

投票狀態存於 server-side Session。專案不提供任意 Session key 讀寫或列舉，避免暴露登入相關內容。

## 16. Authentication

使用 Django 預設 User、LoginView、LogoutView 和 UserCreationForm。一般註冊帳號不是 staff；新聞管理需要 `is_staff=True`。

## 17. Migration

原始 migrations 不修改；模型改動建立新的 forward migrations。驗收包含從空白 SQLite 執行所有 migrations，確保不依賴舊 DB。

## 18. CSRF

CSRF middleware 開啟，所有 POST 表單都有 token。原始專案用 GET 修改／刪除的部分已改成 POST-only。

## 19. Static 與 Media

Static 是版本控制內的 CSS；Media 是使用者上傳內容，不 commit。ImageField 由 Pillow 驗證，表單另限制 2 MB。

## 20. 專案架構

`firstproj` 組合各 app；`news`、`boardapp`、`flower` 是主展示；`CookieSessionApp` 提供 auth 與 lab；`students`、`myapp` 是學習區。

## 21. 主要功能流程

- 訪客：讀新聞、讀花卉、提交 CAPTCHA 留言。
- 一般登入者：新增／編輯／刪除花卉及 Student Lab 資料。
- Staff：除了上述功能，也能管理新聞。

## 22. 我的實際貢獻

原始版本是個人課程作業。作品集階段的工作包括稽核、資料隔離、Django 5.2 升級、路由與驗證重整、核心缺陷修正、UI、fixture、測試和文件。若部分原始範例參考教材，面試時應直接說明。

## 23. 專案限制

沒有 production deployment、API、PostgreSQL、Docker、CI、物件儲存或細緻 object-level permissions。這些不是目前作品集目標。

## 24. 如果重做會怎麼改善

一開始就先定義 app boundary、命名 URL、權限矩陣、測試資料策略與環境變數；每完成一個功能就補測試，而不是累積到最後整理。

## 25. 正式部署注意事項

關閉 DEBUG、設定 Secret/Hosts/HTTPS/HSTS、安全 Cookie、production database、static/media storage、備份、監控、日誌、郵件服務、依賴掃描及最小權限。

## 26. 常見面試問題與回答

**為什麼不用 DRF？** 目前功能是 server-rendered 網站，API 不會提升核心展示價值。

**為什麼保留 FBV？** 每個流程短、權限清楚；改 CBV 只是風格變更，不是必要品質改善。

**為什麼不用原始 DB？** 其中有帳號、Email、Session、電話和歷史操作記錄；公開版必須可由合成資料重建。

**怎麼避免匿名修改資料？** 寫入 view 使用 login/staff decorators，刪除另限制 POST，測試會驗證 redirect、403/405 與資料是否仍存在。

**CAPTCHA 可以防止所有垃圾留言嗎？** 不行。它只是提高自動化成本；正式環境還需要 rate limit、內容政策、監控與可能的審核流程。

**最大的整理收穫？** 功能「存在」不等於可公開。作品集還需要可重現環境、資料治理、安全邊界、測試與誠實的限制說明。
