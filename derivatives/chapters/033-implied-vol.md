# 隱含波動率與二分搜尋

先驗證價格範圍，再反解模型參數。

## 先理解這個問題

隱含波動率是讓指定定價模型匹配一個市場價格的參數，不是直接觀察到的未來波動。對正常內部的歐式BSM價格，價格隨波動遞增，因此可在有包住目標的區間反覆二分。若條款或報價不符，數值搜尋再努力也不會得到合理答案。

## 定義、單位與條件

$$
V_{\mathrm{BSM}}(\widehat\sigma)=V_{\mathrm{quote}},\quad f(\sigma)=V_{\mathrm{BSM}}(\sigma)-V_{\mathrm{quote}},\quad f(a)f(b)\le0
$$

$T>0$ 且契約是相容歐式，$a,b\ge0$ 為搜尋端點；本工具限制波動0至3。報價須在理論界限內，等於確定性下界可回傳零，超出搜尋上限則標示沒有本工具範圍內的解。

## 手算與情境判讀

用基準輸入但波動25%產生價格，再反解應得到0.25。若輸入價格100等於買權上界，不應宣稱有某個普通有限IV；若到期則付款不再識別波動。

## 使用邊界與檢查

「沒有解」要區分錯價、到期不識別與搜尋範圍不足。不能把三者全部稱套利，也不能用前一天波動靜默補入，否則使用者看不到資料或模型問題。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/25.svg" target="_blank" rel="noopener"><img src="assets/figures/25.svg" alt="價格反解IV：單調但有範圍；現價履約100、一年3%、無收益；到期無唯一IV，超範圍不硬補。" loading="lazy"></a><figcaption>現價履約100、一年3%、無收益；到期無唯一IV，超範圍不硬補。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「價格反解IV：單調但有範圍」：先查目標價格有沒有被區間包住。 再回答本單元問題：有效價格但IV超過工具300%上限，是否一定套利？</p></div>

**練習：**有效價格但IV超過工具300%上限，是否一定套利？

<details><summary>展開解析</summary>

不是。可能只是超出本工具支援的搜尋範圍；需明示限制，不能將未找到解等同價格違反界限。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py iv`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
