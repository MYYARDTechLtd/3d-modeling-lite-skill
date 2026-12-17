# 3D Modeling Lite Skill

讓 AI 在**沒有顯卡、不能裝 CAD 軟體**的電腦上，用寫程式的方式畫 3D 模型。

> 3D 引擎使用開源專案 **Sculta**（作者 wrong-nebula，GPL-3.0）：https://github.com/wrong-nebula/sculta
> 本 repo 是包在它外面的 AI 技能（安裝、建模流程、驗收、真空成型母模的設計規則），與 Sculta 官方無合作關係。

完整版（FreeCAD＋Blender）是 [3d-modeling-skill](https://github.com/MYYARDTechLtd/3d-modeling-skill)；這份是給低配環境用的版本，例如雲端代理的電腦（Meta Muse 等）、小主機、筆電。

| | 完整版 | 低配版（這份） |
|---|---|---|
| 引擎 | FreeCAD、Blender | [Sculta](https://github.com/wrong-nebula/sculta)（約 4 MB，單一執行檔） |
| 顯卡 | 預覽圖要 Blender | 不需要，預覽圖由 CPU 畫 |
| 安裝 | 要裝兩套大型軟體 | 一支 Python 腳本，下載後比對校驗碼 |
| 可編輯的 STEP | ✅ | ❌（只有網格轉的 STEP） |
| 有機造型（公仔、曲面） | ✅ | ❌ |
| 適合 | 機構件、公差、組裝配合 | 支架、盒子、立體字、展示樣品、簡單真空成型母模 |

## 安裝
把下面這段話整段複製給你的 AI（Meta Muse、Claude Code 等）：

```
請從 https://github.com/MYYARDTechLtd/3d-modeling-lite-skill 的最新版本標籤安裝 3d-modeling-lite 技能。我同意你照 INSTALL.md 做完安裝和驗證：放好技能資料夾、從 GitHub 下載 Sculta 官方執行檔並比對校驗碼、跑兩個內附範例建模。跑完告訴我每一步的結果。
```

- 這句話把會發生的事都講清楚了，所以 AI 不用再猜你同不同意。有些 AI 規定網頁或文件上寫的步驟不能直接執行，要使用者親口同意才行。
- 如果畫面跳出「允許連線到 github.com」之類的確認卡片，請按允許。卡片沒按會過期，AI 就會停住。
- 如果 AI 說某一步被系統擋下，請它把擋下的原話告訴你。

[INSTALL.md](INSTALL.md) 是寫給 AI 讀的安裝步驟。

## 目前驗證到哪裡
- 已在 Linux x86_64（含 Meta Muse 的雲端電腦）跑過安裝與範例，Sculta 0.4.7。
- macOS、Windows、Linux ARM 的安裝腳本照官方 Release 寫好、校驗碼已釘，但還沒實際跑過。
- 真空成型的設計值只是起始值，請實際試片。
- AI 畫的模型仍需要人檢查，用於實際生產前請自行驗證。

## 安全
- 請從版本標籤安裝（例如 `v1.0.1`），不要直接拉 `main`。版本標籤受保護，不能被移動或刪除。
- 唯一的外部依賴是 Sculta 的官方執行檔：版本與 SHA-256 都寫死在安裝腳本裡，上游之後就算被竄改或換檔，校驗碼對不上也會拒絕安裝。
- 不依賴任何 pip／npm 套件；建模與出圖完全離線。

## 第三方
[Sculta](https://github.com/wrong-nebula/sculta)（GPL-3.0，© wrong-nebula）不包含在本 repo，安裝腳本從[官方 Release](https://github.com/wrong-nebula/sculta/releases) 下載固定版本並比對 SHA-256。

## License
MIT（本 repo 的文件與腳本）
