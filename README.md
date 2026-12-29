# 原創虛構載具 3D 圖鑑（92 台）

單檔離線 3D 互動圖鑑，全部為**原創虛構設定**（虛構品牌／型號／規格，非真實車廠）。

## 使用
- 線上：<https://sulapon.github.io/vehicle-3d-showcase/>
- 離線：下載整個 repo，雙擊 `index.html`

入口頁 `index.html` 提供分類（水上／空中與太空／軌道／工程機械／農林與雪地／一般與服務車輛）與搜尋（類型或型號），點卡片才載入該台 HTML（每台約 0.8 MB）。

## 內容
- 92 台載具，每台一個 `vehicles/*.html`，Three.js、程式、幾何、貼圖全內嵌
- 每台皆經離線 Chrome 實測：0 頁面錯誤、0 外部請求
- 生成：workbuddy-ai/deepseek-v4.1-flash 子代理並行生成，父層統一驗收
