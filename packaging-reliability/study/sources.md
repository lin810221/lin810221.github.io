# 來源、日期與取得範圍

查核2026-12-01；出版、正式修訂、公告、查核與實測分開。圖文原創整理，未複製廠商剖面或標準條文。

| 來源 | 用途與版本界線 |
| --- | --- |
| [TI熱指標SPRA953D](https://www.ti.com/lit/an/spra953d/spra953d.pdf) | 2024年3月修訂；熱阻、Psi與測試邊界，沒有稱2026新版。 |
| [TI可靠度試驗](https://www.ti.com/en-us/quality-reliability/reliability/testing) | 公開方法及機制說明；不是我們已取得或執行完整JEDEC條文。 |
| [TI品質與封裝FAQ](https://www.ti.com/en-us/quality-reliability/faqs) | MSL、處置、ESD和可靠度分工；各產品以正式資料為準。 |
| [Amkor凸塊服務](https://amkor.com/services/wafer-bumping/) | 凸塊、裸晶測試及組裝的角色。 |
| [Amkor SWIFT](https://amkor.com/technology/swift/) | Fan-out平台原理與公開結構；未重製圖片。 |
| [Intel封裝平台](https://www.intel.com/content/www/us/en/foundry/packaging.html) | EMIB／Foveros平台，現有和規劃分開，不把2027目標改寫成已量產。 |
| [TSMC 3DFabric](https://3dfabric.tsmc.com/english/dedicatedFoundry/technology/3DFabric.htm) | SoIC／CoWoS／InFO家族及多晶粒整合。 |
| [UCIe 4.0官方公告](https://www.uciexpress.org/_files/ugd/0c1418_970201e6ba294a0fa690ae864082fc46.pdf) | 2026-11-12正式發布公告；未取得全文逐條驗證或執行合規測試。 |
| [UCIe版本介紹](https://www.uciexpress.org/specifications) | 公開頁仍並列1.0至3.0等介紹，與首頁及4.0公告更新程度不同，版本以正式公告交叉確認。 |
| [Teradyne測試cell](https://www.teradyne.com/test-cell-solutions/) | ATE、prober、handler和封裝／晶圓測試分工。 |
| [NIST指數壽命](https://www.itl.nist.gov/div898/handbook/apr/section1/apr161.htm) | 恆定危險率的條件和公式。 |
| [NIST Weibull](https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm) | 分布、形狀、尺度、平均與限制。 |
| [NIST Kaplan–Meier](https://www.itl.nist.gov/div898/handbook/apr/section2/apr215.htm) | 設限、風險集及非參數存活分析。 |
| [NIST概似與設限](https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm) | 觀察型態對應不同概似項，小樣本限制。 |
| [NIST可靠度手冊](https://www.itl.nist.gov/div898/handbook/apr/apr.htm) | 試驗設計、加速、模型與外推框架；保留經典原理性質。 |
| [Python穩定發布](https://www.python.org/downloads/source/) | 當日最新穩定3.15.2，2026-10-25發布，已在隔離環境實測。 |

## 正式規範的取得限制

[JEDEC](https://www.jedec.org/)與[AEC文件入口](https://www.aecouncil.com/AECDocuments.html)是正式來源。部分標準全文需依官方取得，AEC入口與Q100官方PDF本次連線逾時；因此本課只介紹已由公開一手說明支持的家族與目的，不宣稱最新修訂逐條核對，也不重製第三方轉載全文。實際資格須取得現行正式文件、確認適用範圍、版本、偏離、樣本和合約。

## 本課實驗的來源

PackageBench的熱參數、壽命分位與測試真值全為原創教學假設。程式實際計算，來源與輸出雜湊可查；不引用廠商產品數據作為未經授權的實測資料，也不宣稱製造、實機或資格驗證。
