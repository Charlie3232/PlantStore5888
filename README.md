# 阿姨的花市

小樣兒園藝的第一人稱 3D 花市小遊戲。用手機瀏覽器就能玩，不用安裝。

**玩：** https://charlie3232.github.io/PlantStore5888/
**官網：** https://yourgarden5888.com

## 檔案

| 檔案 | 內容 |
| --- | --- |
| `index.html` | 遊戲本體，直接改這個檔案，沒有打包步驟 |
| `lines.js` | 台詞 |
| `catalog.js` | 植物名稱、尺寸、價格、適合環境 |
| `photo.js` `art.js` `girl.js` | 植物照片、牆上的畫、手機裡的圖 |
| `cover.js` | 進場畫面的鐵捲門和字型 |
| `people.json` `room.json` `motion.json` | 人物、場景、動作 |
| `og.jpg` | 分享連結時的預覽圖 |
| `vendor/` | three.js 0.160.0 |
| `tools/` | 產生陽台外新竹街景的 Blender 腳本（參考用） |

## 在自己電腦上開

不能直接點兩下 `index.html`，要開一個本機伺服器：

```
python3 -m http.server 8000
```

再打開 http://localhost:8000

## 注意

- 價格和尺寸是固定的一份，改官網價格時 `catalog.js` 要一起改。
- 進場畫面的手寫字型只包含目前用到的字，改文字時要重新產生字型。
- 這個專案是公開的，不要放密碼、金鑰或客戶資料。

## 授權

- 人物與動作：Microsoft Rocketbox Avatar Library，MIT
- 3D 引擎：three.js，MIT
- 手寫字型：YG Hand，由辰宇落雁體 2.0 縮減字元並改名，SIL OFL 1.1

全文在 `licenses/`。植物照片、畫作、店名和台詞屬於小樣兒園藝，請勿另作他用。

街景裡的店名只是向新竹致敬，與各店家沒有合作關係。
