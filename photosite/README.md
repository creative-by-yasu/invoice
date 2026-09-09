# photosite

`index.html` は元の1枚ものHTML（画像をbase64で内包・約1.84MB）から、画像を外部ファイルに
分離したもの。デザイン・JSの挙動は変更していない。

## 構成

- `index.html` — 18KB（元は1.84MB）
- `images/originals/` — base64から取り出した元写真9点（配信対象外・変換元）
- `images/<name>-<width>.{webp,jpg}` — 配信用の書き出し

## 画像まわりの実装

- 各画像は `<picture>` + `<source type="image/webp">` + `<img srcset sizes>`。
  WebP非対応ブラウザはJPEGにフォールバックする。
- 幅は 800 / 1600 / 2400 を基準に、元画像より大きいサイズは作らない（拡大しない）。
  元画像のネイティブ幅を最大バリアントとして必ず含める。
- `sizes` はレイアウトの実寸に合わせてある
  （hero=112vw ← `.stage-media` が `inset:-6%` のため / plate--full=100vw /
  right=64vw / left=54vw / center=46vw、820px以下は全て100vw）。
- ヒーロー画像は `fetchpriority="high"`（LCP要素なので遅延しない）。
  それ以外の8枚は `loading="lazy"`。全画像に `decoding="async"` と
  実寸の `width` / `height` を付与（レイアウトシフト防止）。

## CSSに1行だけ足した理由

```css
picture{display:block}
.stage-media picture{width:100%;height:100%}
```

`<picture>` で包むと `<img>` の親要素が `.frame` / `.stage-media` から `<picture>` に
変わる。ページのJSはパララックスの基準に `img.parentNode.getBoundingClientRect()` を
使っているため、ラッパーが元の親と同じボックスを持つようにしている。
（`display:contents` にすると矩形が 0×0 になりパララックスが壊れる。）
この2行でスクロール時の各画像の矩形は元HTMLと完全に一致する。

## 画像の再生成

```bash
pip install Pillow
python3 images/build-variants.py
```
