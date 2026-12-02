# ForecastBench：已知生成機制與公平比較

用原創合成資料核對資訊、估計和預測，不把真值偷放進模型。

## 固定的240期生成模型
令$t=0,\ldots,239$，專題生成
$$
y_t=30+0.12t+8\sin(2\pi t/12)+3\cos(2\pi t/12)
+2\cos(2\pi t/24)+e_t+6\mathbf1\{t\ge216\},
$$
其中$e_t=0.55e_{t-1}+u_t$，$u_t$常態SD1.2，初始狀態固定0，NumPy種子20261202。生成成分只供核對，實際模型只讀歷史value與可提前計算日曆；不宣稱第一期已由完全平穩初始分布抽出。
## 獨立執行與輸出
完整解壓程式包，先安裝鎖版清單，再執行：
```bash
python -m pip install -r requirements-lock.txt
python -m unittest discover -s . -p 'test_*.py' -v
python forecastbench.py --output reports/my-run
```
輸出目錄需不存在，避免覆寫舊研究。11種方法含基準、平滑、ARIMA、SARIMA、dynamic、Ridge和forest；另有STL、Kalman、VAR／VECM和GARCH核對。主專題不是任何真實業務、資產或政策的資料。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/70.svg" target="_blank" rel="noopener" aria-label="放大ForecastBench固定三個驗證與四個測試原點"><img src="assets/figures/70.svg" alt="240期合成資料使用120、144、168長度驗證；192、204、216、228作測試。" loading="lazy"></a><figcaption>採擴增訓練歷史；最終測試評估包含每次新原點前已觀察的結果。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「ForecastBench：已知生成機制與公平比較」：確認每個模型都在相同原點與12步長上比較。再回答：為何生成表保留真趨勢與轉折欄位，但模型不能直接使用？</p></div>

**練習：**為何生成表保留真趨勢與轉折欄位，但模型不能直接使用？

<details><summary>展開解析</summary>

它們是合成oracle，通常不是真資料可得資訊；保留能核對機制，排除能維持公平預測任務。

</details>

## 來源與實作範圍

[原作者或官方方法資料](https://otexts.com/fpp3/)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
