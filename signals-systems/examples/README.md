# SignalBench與獨立數值核心

查核與實測：2026-12-01，Python3.15.2。無第三方套件、無網路、無音訊輸入設備需求。核心函式可在較舊Python運行，但實際驗證以3.15.2為準。

完整解壓下載ZIP，進入 `examples`：

```bash
python --version
python -m unittest discover -s . -p test_examples.py -v
python run_models.py --list
python run_models.py convolution
python signalbench.py --output reports/my-signalbench
```

輸出路徑必須不存在，程式不覆寫既有報告。可自行命名新路徑重跑。16個CLI入口：complex、energy、convolution、correlation、ct-convolution、circular、dft、fft、parseval、recursion、fir、frequency、aliasing、reconstruction、roc、zoh。

`signal_core.py`：複數有限序列、完整卷積與索引、相關、循環卷積、直接DFT、radix-2 FFT、單邊振幅、一般遞迴、窗法FIR、有限sinc、解析及求積CT卷積、精確ZOH與ROC範例。正向DFT不縮放，反向除以長度。FFT拒絕非二次方長度；循環卷積拒絕默默裁切輸入。

`verification/`保存當次真正執行結果：六份CSV、兩份PCM16音檔、摘要與SHA-256清單。音檔是合成數值，使用共同增益且保留FIR延遲及完整尾端，未執行ADC、麥克風、聲卡或電路量測。聆聽不是精確振幅量測；浮點數值以CSV為準。

完整定義見 [資料字典](DATA_DICTIONARY.md) 與 [驗證紀錄](VERIFICATION.md)。
