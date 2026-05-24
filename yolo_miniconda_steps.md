# MinicondaでYOLO教材を実行する手順

## 目的

この手順書では、Minicondaを使ってYOLO用のPython環境を作成し、READMEに記載されている以下の流れを実行します。

1. YOLOモデルの学習
2. テスト画像への推論
3. 評価指標の確認
4. 成功例・失敗例の整理

対象クラスは以下の3種類です。

- `circle`
- `square`
- `triangle`

---

## 0. 前提条件

以下がインストールされていることを確認してください。

- Miniconda または Anaconda
- Pythonを実行できる環境
- YOLO教材フォルダ `yolo_4h_lab_ready`

フォルダ構成は以下のようになっている想定です。

```text
yolo_4h_lab_ready/
├── data/
│   ├── images/
│   │   ├── train/
│   │   ├── val/
│   │   └── test/
│   ├── labels/
│   │   ├── train/
│   │   ├── val/
│   │   └── test/
│   └── dataset.yaml
├── train.py
├── infer.py
├── evaluate.py
├── requirements.txt
└── README.md
```

---

## 1. プロジェクトフォルダに移動する

ターミナルまたはAnaconda Promptを開き、YOLO教材のフォルダに移動します。

```bash
cd yolo_4h_lab_ready
```

現在の場所を確認したい場合は、以下を実行します。

```bash
pwd
```

WindowsのPowerShellでは、以下でも確認できます。

```powershell
Get-Location
```

---

## 2. conda環境を作成する

YOLO用の環境として `yolo-lab` を作成します。

```bash
conda create -n yolo-lab python=3.10 -y
```

環境を有効化します。

```bash
conda activate yolo-lab
```

有効化できると、ターミナルの左側に以下のように表示されます。

```text
(yolo-lab)
```

---

## 3. 必要なライブラリをインストールする

READMEに用意されている `requirements.txt` を使って、必要なライブラリをインストールします。

```bash
pip install -r requirements.txt
```

conda環境の中でも `pip install` を使って問題ありません。

---

## 4. YOLOが動くか確認する

以下のコマンドで、YOLOが正しく使えるか確認します。

```bash
yolo checks
```

エラーが出なければ準備完了です。

---

## 5. YOLOモデルを学習する

以下を実行して学習を開始します。

```bash
python train.py
```

学習が完了すると、以下のような重みファイルが作成されます。

```text
runs/shape_detector/weights/best.pt
```

この `best.pt` が学習済みモデルです。

PCの処理が重い場合は、`train.py` の中にある `epochs` の値を小さくします。

例：

```python
epochs=20
```

を以下のように変更します。

```python
epochs=10
```

---

## 6. 推論を実行する

学習済みモデルを使って、テスト画像に対して推論を行います。

```bash
python infer.py
```

推論結果の画像は、以下のフォルダに保存されます。

```text
runs/predictions/
```

このフォルダの中から、正しく検出できている画像を3枚選びます。

---

## 7. 評価を実行する

以下を実行して、モデルの性能を評価します。

```bash
python evaluate.py
```

評価結果として、以下の値を記録します。

- Precision
- Recall
- mAP50
- mAP50-95

---

## 8. confidence thresholdを変更する実験

`infer.py` の中にある `conf` の値を変更して、検出結果の違いを確認します。

例：

```python
conf=0.25
```

以下の値で試します。

```python
conf=0.10
conf=0.50
conf=0.75
```

### 考察の目安

| conf | 結果の傾向 |
|---|---|
| 0.10 | 検出数は増えるが、誤検出も増えやすい |
| 0.25 | 標準的な設定 |
| 0.50 | 自信のある検出だけが残りやすい |
| 0.75 | 厳しい設定になり、見逃しが増えやすい |

---

## 9. epoch数を変更する実験

`train.py` の中にある `epochs` の値を変更して、学習回数による結果の違いを確認します。

以下の値で比較します。

```python
epochs=10
epochs=20
epochs=40
```

### 考察の目安

| epochs | 結果の傾向 |
|---|---|
| 10 | 学習時間は短いが、性能が十分でない可能性がある |
| 20 | 標準的な設定 |
| 40 | 性能が上がる可能性があるが、学習時間が長くなる |

---

## 10. 提出物

提出するものは以下です。

1. `best.pt`
2. 成功した推論画像3枚
3. 失敗した推論画像1枚
4. 1ページ以内の短いレポート
5. 評価指標の表

---

## 11. レポート例

```markdown
# YOLOによる図形検出実験

## 目的
YOLOを用いて circle, square, triangle の3種類の図形を検出するモデルを学習し、推論結果と評価指標を確認した。

## 実験手順
1. MinicondaでYOLO用の環境を作成した。
2. requirements.txtから必要なライブラリをインストールした。
3. train.pyを実行してYOLOモデルを学習した。
4. infer.pyを実行してテスト画像に対して推論を行った。
5. evaluate.pyを実行してPrecision, Recall, mAPを確認した。

## 結果

| 指標 | 値 |
|---|---|
| Precision | ここに記入 |
| Recall | ここに記入 |
| mAP50 | ここに記入 |
| mAP50-95 | ここに記入 |

## 成功例
circle, square, triangleが正しく検出された画像を3枚保存した。

## 失敗例
検出できなかった、または別のクラスとして誤検出された画像を1枚保存した。
失敗の理由として、図形が小さい、重なっている、境界が分かりにくい、または信頼度が低かった可能性がある。

## 考察
confidence thresholdを低くすると検出数は増えるが、誤検出も増えやすくなる。一方で、confidence thresholdを高くすると信頼度の高い検出のみが残るため、誤検出は減るが見逃しが増える可能性がある。
```

---

## 12. よく使うcondaコマンド

### 環境一覧を確認する

```bash
conda env list
```

### 環境を有効化する

```bash
conda activate yolo-lab
```

### 環境を終了する

```bash
conda deactivate
```

### 環境を削除する

```bash
conda remove -n yolo-lab --all
```

---

## 13. コマンドまとめ

最初から最後まで実行する場合は、以下の流れです。

```bash
cd yolo_4h_lab_ready

conda create -n yolo-lab python=3.10 -y
conda activate yolo-lab

pip install -r requirements.txt
yolo checks

python train.py
python infer.py
python evaluate.py
```

---
