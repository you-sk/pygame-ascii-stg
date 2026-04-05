# pygame-ascii-stg

ASCII文字だけで構成された横スクロールシューティングゲーム。

```
 /-=>          <##
 |##>  ====    <OO
 |##>  ====    <##
 \-=>
```

## 必要環境

- Python 3.10+
- Pygame 2.6+

## セットアップ

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pygame==2.6.1
```

## 実行

```bash
python3 main.py
```

## 操作方法

| キー | アクション |
|------|-----------|
| 矢印キー / WASD | 8方向移動 |
| (自動) | 射撃 |
| R | リスタート（ゲームオーバー時） |
| ESC | 終了 |

## 画面仕様

- グリッド: 120列 × 40行
- セルサイズ: 16×16px
- ウィンドウ: 1920×640px

## License

[MIT](LICENSE)
