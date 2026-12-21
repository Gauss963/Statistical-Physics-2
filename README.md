# Statistical Physics, Part 2

E. M. Lifshitz 與 L. P. Pitaevskiĭ，《Theory of the Condensed State》，Course of Theoretical Physics 第 9 卷。依本目錄的 Statistical-Physics-2.pdf 重排，含出版資料、序言、符號表、九章 91 節及索引，共 316 頁。

## 閱讀與對照

- [全書](main.pdf) 第一頁是提供的 TikZ 封面，第二頁留白。正文從 PDF 第 13 頁起算第 1 頁。目錄使用新版頁碼，索引保留原頁碼，點數字可跳至對應的正文位置。
- 在本機開啟 [逐頁對照](compare.html)，輸入原稿掃描序號、查式號或選擇節與圖。左右方向鍵翻原稿，右欄 ‹ › 可獨立翻新版。試看 [式 (90.4)](compare.html#389/310) 和 [圖 18](compare.html#355/283)。
- [校對紀錄](PROOFREADING.md) 列出核對與修訂的細節、原版疑點和插圖處理方式。proof/ 下的 TSV 檔以 UTF-8 和定位字元分欄，pdf 欄從封面算起。

## 重編

在 main.tex 所在目錄執行下列命令。測試版本為 Tectonic 0.17.0，首次編譯可能需要下載套件和字型。

    tectonic main.tex

若只編第 3 章，以下命令會保留章、節及圖號並輸出 build/part-3.pdf。末尾數字可換成 1 到 9。

    python3 tools/chapter.py 3

使用裝有 PyMuPDF 的 Python 可驗證本版的頁碼、式號、圖檔及索引連結。內容或版面異動可能使對照表失效。

    python3 tools/verify.py

## 原始碼

- main.tex 設定版面、記號和檔案順序，透過 \include{cover} 使用 cover.tex。出版資料、序言及符號表分別為 publication.tex、preface.tex 和 notation.tex。目錄由 LaTeX 產生。
- chapter1.tex 至 chapter9.tex 為各章正文。搜尋「% Source PDF 389」可定位原稿第 389 張。index.tex 為雙欄索引。
- figures/ 包含 fig001.tex 至 fig018.tex、63 份圖解和兩幅出版圖記。diagram-styles.tex 共用線型、顏色和圖元，\qedgraph 使用 \input 載入數學式內的圖檔。
- statistical-physics-2-latex.zip 包含原始碼、工具、對照表、網頁及說明。重編全書不依賴原稿、頁面圖片或暫存檔。壓縮檔不含 PDF 或 PNG。若在解壓後的目錄使用對照網頁，請放入原稿 Statistical-Physics-2.pdf，編譯全書後執行下列命令重建對照圖。此命令會覆寫 proof/old 和 proof/new 的同名圖片。

    python3 tools/render.py
