# ARIMA預測區間與參數不確定性

點預測可以平坦，未來觀測的分布仍可能隨步長擴大。

## 從創新反應得到變異
若模型在相應條件下有創新反應係數$\psi_j$，且未來創新獨立、變異$\sigma^2$，已知參數的$h$步誤差變異可寫為
$$
V_h=\sigma^2\sum_{j=0}^{h-1}\psi_j^2.
$$
常態創新下可用$\hat y_{T+h\mid T}\pm z_{1-\alpha/2}\sqrt{V_h}$作條件區間。隨機漫步$\psi_j=1$，變異是$h\sigma^2$；穩定AR1則可趨近有限極限。
## 軟體輸出涵蓋哪一層
SARIMAX的`get_forecast`會依擬合狀態模型產生預測與`conf_int`；需核對名目水準、結果尺度和是否條件於固定未來exog。它通常不是對未知參數、未來外生誤差與結構轉折的完整整合。
對數回轉後均值與中位數也不相同；非線性、厚尾或參數不穩時，可考慮相應模擬與校準。區間名稱不代表保證真實覆蓋，應在保留原點按步長和區段驗證。本課保留轉折期的漏覆蓋，不把失敗點從報表拿掉。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/37.svg" target="_blank" rel="noopener" aria-label="放大隨機漫步水準預測平坦，區間仍會變寬"><img src="assets/figures/37.svg" alt="已知創新SD1，均值固定最後值，90%半寬隨平方根h增加。" loading="lazy"></a><figcaption>常態創新和已知參數下的解析區間；不能直接外推到任意ARIMA。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「ARIMA預測區間與參數不確定性」：避免把水平的點預測誤讀成確定不變。再回答：隨機漫步的點預測是最後值，為何h12區間通常比h1寬？</p></div>

**練習：**隨機漫步的點預測是最後值，為何h12區間通常比h1寬？

<details><summary>展開解析</summary>

未來創新會累積，已知變異模型下12步誤差變異為12倍創新變異，並不是結果確定維持最後值。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py arima`。核心閱讀不需程式；標準函式庫入口與需要安裝鎖版套件的入口，見程式包說明。

## 來源與實作範圍

[原作者或官方方法資料](https://www.statsmodels.org/stable/examples/notebooks/generated/statespace_forecasting.html)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
