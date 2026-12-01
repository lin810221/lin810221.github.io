# 原始來源、版本與查核

查核日2026-12-01。文獻年份、線上修訂、開發稿和軟體環境分開記錄。本課文字、圖解、題目和程式為原創，不重製外部教材全文或圖片。

- [Hernán與Robins：Causal Inference: What If作者頁](https://miguelhernan.org/whatifbook)：作者提供2020引用；當日最新連結檔名為[19aug26](https://miguelhernan.org/s/hernanrobins_WhatIf_19aug26.pdf)。由作者頁確認目前連結，不將檔名修訂直接宣稱為新正式出版版次。
- [Pearl：Causal inference in statistics: An overview](https://ftp.cs.ucla.edu/pub/stat_ser/r350.pdf)，2009：SCM、DAG、識別與do-calculus的原作者綜述。
- [Cunningham：The Mixtape第一版作者網站](https://mixtape-1ed.netlify.app/)；[目前Remix網站](https://mixtape.scunning.com/)明列第二版work-in-progress，與第一版及正式論文分開參照。
- [Bang與Robins，2005](https://doi.org/10.1111/j.1541-0420.2005.00377.x)：Doubly Robust Estimation in Missing Data and Causal Inference Models。
- [Chernozhukov等，2018](https://doi.org/10.1111/ectj.12097)：Double/debiased machine learning for treatment and structural parameters；[作者預印本](https://arxiv.org/abs/1608.00060)的修訂年份另看版本紀錄。
- [Callaway與Sant’Anna](https://arxiv.org/abs/1803.09015)：預印本2018、目前列2020修訂，正式Journal of Econometrics論文2021；群組時間ATT、交錯DiD與彙總。
- [Sun與Abraham](https://arxiv.org/abs/1804.05785)：預印本2018、列2020修訂，正式論文2021；交錯異質事件研究的污染問題。
- [RD原作者軟體與研究索引](https://rdpackages.github.io/)：Cattaneo、Idrobo、Titiunik等的局部估計、帶寬與robust bias-corrected推論。本文小型QR點估計不等同完整rdrobust。
- [Angrist、Imbens與Rubin，1996](https://doi.org/10.1080/01621459.1996.10476902)：Identification of Causal Effects Using Instrumental Variables；[NBER原工作稿索引](https://www.nber.org/papers/t0136)為1993，保留版本差異。
- [Abadie、Diamond與Hainmueller原工作稿](https://www.nber.org/papers/w12831)，2007，正式合成控制文章2010；本課使用固定權重概念圖，不冒稱其最佳化與推論已執行。
- [Hernán與Robins，2016目標試驗框架](https://pmc.ncbi.nlm.nih.gov/articles/PMC4832051/)與[時間零偏差論文](https://pmc.ncbi.nlm.nih.gov/articles/PMC5124536/)：明確比較策略、資格、分派與追蹤。
- [VanderWeele，2016中介方法綜述](https://www.annualreviews.org/content/journals/10.1146/annurev-publhealth-032315-021402)：定義、交互作用與識別條件。
- [Hudgens與Halloran，2008](https://pmc.ncbi.nlm.nih.gov/articles/PMC2600548/)：干擾下配置策略與不同效果。
- [Cinelli與Hazlett，2020](https://carloscinelli.com/files/Cinelli%20and%20Hazlett%20-%20Making%20Sense%20of%20Sensitivity.pdf)：遺漏變數偏差與敏感度尺度。
- [VanderWeele與Ding，2017](https://doi.org/10.7326/M16-2607)：E-value；[Ding與VanderWeele偏差界作者稿](https://arxiv.org/abs/1507.03984)另列其方法來源。
- [Python正式版索引](https://www.python.org/downloads/source/)與[3.15.2發布頁](https://www.python.org/downloads/release/python-3152/)：當日正式穩定版及本課實測環境。

正式全文若需機構權限，以原作者公開稿、正式摘要與書目為核對；不宣稱每個付費全文都已取得。公開可讀不等於可再散布，下載包只含本課原創材料。

CausalBench實際產出10CSV、摘要和雜湊，80個核心測試、18個CLI；四折模型僅用可觀察資訊。未執行真實政策、完整TMLE、causal forest、RBC RD或弱IV正式區間。各方法需要的識別條件在對應單元明列。
