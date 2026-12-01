# SignalBench資料字典

全部為原創、確定性合成數據。浮點CSV保留數值精度；PCM16僅供聆聽，不取代微小阻帶數值。CSV以UTF-8及標準逗號分隔，第一列是欄名。

| 檔案 | 列數 | 欄位、單位與定義 |
| --- | --- | --- |
| waveforms.csv | 4160 | sample為非負索引；time_s為秒；input_zero_padded為原4096點輸入加尾端零；full_fir_output為完整線性卷積 |
| spectrum.csv | 1025 | frequency_hz為0至4096Hz、每格4Hz；input_amplitude、output_amplitude為2048點相干內部區塊的實數單邊振幅，DC及Nyquist不加倍 |
| aliasing.csv | 64 | sample為索引；source_hz為700；sample_rate_hz為1000；sample_700、sample_minus_300為兩個零相位餘弦樣本 |
| ct_convergence.csv | 5 | panels為每個重疊區間的梯形面板數；max_error_over_0_to_5s為51個評估時間的最大絕對誤差 |
| window.csv | 513 | frequency_hz為128點記錄補到1024點後的單邊格點；rect_amplitude_scale與hann_coherent_gain_corrected_scale依各自原窗總和校正，未增加原記錄時間 |
| rc_response.csv | 101 | sample為索引、time_s為秒；exact_zoh_state與analytic_step比較精確ZOH及解析單位階躍；含區間起點狀態，非物理量測 |

實際欄名以各CSV首列為準。`input.wav`：4096框；`filtered.wav`：4160框；兩者8192Hz、單聲道、未壓縮16位有號PCM。共用縮放，無剪裁，輸出保留32樣本群延遲與64點延長支撐。未各自峰值正規化。

`summary.json`明列輸入、誤差、頻點增益、收斂與來源雜湊。`manifest.json`映射9個輸出檔名到SHA-256，清單本身不自我雜湊。
