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

- 價格、尺寸、現貨／預購、上下架：打開遊戲時自動讀官網的 `plants.json`，不用改這裡。
- `catalog.js` 是備用的一份（官網讀不到時才用），也存了每種植物的 3D 外型。
- 官網上的新品會自動出現，外型先借名字最像的植物；想要專屬外型再到 `catalog.js` 加。
- 驚喜包目前不會出現在遊戲裡。
- 進場畫面的手寫字型只包含目前用到的字，改文字時要重新產生字型。
- 這個專案是公開的，不要放密碼、金鑰或客戶資料。

## 聲音

目前全部用手機內建語音。之後要放配音：把 mp3 放進 `voice/`（檔名是台詞編號，`index.json` 是編號和台詞的對照），再把 `index.html` 的 `VOICE_ON` 改成 `true`。

## 授權

- 人物與動作：Microsoft Rocketbox Avatar Library，MIT
- 3D 引擎：three.js，MIT
- 手寫字型：YG Hand，由辰宇落雁體 2.0 縮減字元並改名，SIL OFL 1.1

全文在 `licenses/`。植物照片、畫作、店名和台詞屬於小樣兒園藝，請勿另作他用。

街景裡的店名只是向新竹致敬，與各店家沒有合作關係。

## 配音

`voice/` 裡是全部角色的配音，`voice/index.json` 是「台詞 → 檔案編號」對照表。
由真人授權錄音後，用 BreezyVoice（Apache-2.0）模仿音色生成，部分台詞是原音。
改了 `lines.js` 的台詞但沒重做配音時，那一句會自動改用手機內建語音。
