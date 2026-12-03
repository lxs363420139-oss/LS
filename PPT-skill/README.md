# 製造業PPT / PPT-skill

這是一套可版本管理、供 Codex 在專案中調用的 **製造業PPT Skill**，中文名稱「製造業PPT」，技能識別名 `manufacturing-ppt`，版本 **1.0.0**。

## 特色
- 製造業董事長匯報、8A 技轉、設備改善、DMAIC、數據分析、讀書分享與原稿簡化
- 16:9、商務藍白預設／企業紅藍可選
- 金字塔邏輯、結論先行、每頁一個論點、原始數據精確保留
- 預設交付可編輯 PPTX，支援獨立 PNG、ZIP、備註講稿
- 逐頁渲染＋圖文自檢，禁止虛構數據與誤報已完成

## 調用
在可讀取此 repo 的 Codex 工作區中：
> 使用 `$manufacturing-ppt`，把附件整理成兩頁董事長匯報，16:9商務藍白、結論先行、保留原始數據，每頁備註講稿並逐頁校對。

或：
> 使用「製造業PPT」技能，保持原有11頁佈局，精簡文字、轉為藍白商務風格，輸出可編輯 PPTX 與11張獨立 PNG 的ZIP。

## 安裝與載入
此倉庫設有 `.agents/skills/manufacturing-ppt/SKILL.md`，供支援 repository-scoped skills 的 Codex 工作區發現；主規範與參考文件位於 `PPT-skill/`。

1. 將此倉庫 clone／開啟為 Codex 工作區，或把 `.agents/skills/manufacturing-ppt` 及 `PPT-skill` 複製到你的專案。
2. 確保 Codex 可讀到兩個資料夾；不同 Codex 版本或啟動目錄可能需要重啟／重新掃描技能。
3. 使用 `$manufacturing-ppt` 或明示「讀取 PPT-skill/SKILL.md 按其規範執行」。

**注意**：儲存在 GitHub 是版本保存，不代表所有新的 ChatGPT 聊天都會自動安裝或自動讀取；可在新對話提供此 repo 連結並要求先讀 `PPT-skill/SKILL.md`。

## 結構
```text
PPT-skill/
├── SKILL.md
├── README.md
├── CHANGELOG.md
└── references/
    ├── design-standard.md
    ├── layout-patterns.md
    ├── content-logic.md
    └── quality-checklist.md

.agents/skills/manufacturing-ppt/SKILL.md
```

## 安全與維護
不把任何企業內部投影片、原始資料、客訴或伺服器資料放進 GitHub，除非使用者明確要求；本倉庫只放通用規則及無敏感資訊的描述示例。維護時更新 `PPT-skill/SKILL.md`、相關 references 與版本紀錄。
