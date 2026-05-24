# MinicondaでYOLO教材を実行する手順・提出内容まとめ

## 目的

この手順書では、Minicondaを使ってYOLO用のPython環境を作成し、授業課題で求められている以下の流れを実行する。

1. YOLOモデルの学習
2. テスト画像への推論
3. 評価指標の確認
4. 検出結果画像の整理
5. 失敗例・誤検出の考察
6. Optionalとして confidence threshold の調整

今回の検出対象クラスは以下の3種類である。

- `circle`
- `square`
- `triangle`

---

## 0. 前提条件

以下がインストールされていることを確認する。

- Miniconda または Anaconda
- Pythonを実行できる環境
- YOLO教材フォルダ `yolo_4h_lab_ready`

想定されるフォルダ構成は以下の通りである。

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

ターミナル、PowerShell、またはAnaconda Promptを開き、YOLO教材のフォルダに移動する。

```bash
cd yolo_4h_lab_ready
```

現在の場所を確認したい場合は、以下を実行する。

```bash
pwd
```

WindowsのPowerShellでは、以下でも確認できる。

```powershell
Get-Location
```

---

## 2. conda環境を作成する

YOLO用の環境として `yolo-lab` を作成する。

```bash
conda create -n yolo-lab python=3.10 -y
```

環境を有効化する。

```bash
conda activate yolo-lab
```

有効化できると、ターミナルの左側に以下のように表示される。

```text
(yolo-lab)
```

---

## 3. 必要なライブラリをインストールする

READMEに用意されている `requirements.txt` を使って、必要なライブラリをインストールする。

```bash
pip install -r requirements.txt
```

conda環境の中でも `pip install` を使って問題ない。

---

## 4. YOLOが動くか確認する

以下のコマンドで、YOLOが正しく使えるか確認する。

```bash
yolo checks
```

エラーが出なければ準備完了である。

---

## 5. YOLOモデルを学習する

以下を実行して学習を開始する。

```bash
python train.py
```

学習が完了すると、以下のような重みファイルが作成される。

```text
runs/shape_detector/weights/best.pt
```

この `best.pt` が学習済みモデルである。

---

## 6. EarlyStoppingについて

今回、`train.py` では `epochs=20` に設定していたが、実際のログでは以下のように表示された。

```text
EarlyStopping: Training stopped early as no improvement observed in last 5 epochs.
Best results observed at epoch 14, best model saved as best.pt.

19 epochs completed in 0.009 hours.
```

これはエラーではなく、**EarlyStopping** によって学習が自動的に早期終了したことを意味する。

今回の流れは以下のように解釈できる。

```text
epoch 14で最も良い結果が出た
↓
その後5 epochで改善が見られなかった
↓
EarlyStoppingにより19 epochで学習が終了した
↓
最も良いモデルがbest.ptとして保存された
```

そのため、`epochs=20` に設定していたにもかかわらず19 epochで終了したことは、学習失敗ではない。改善が見られなくなったため、無駄な学習を止めた正常な挙動である。

---

## 7. 推論を実行する

学習済みモデルを使って、テスト画像に対して推論を行う。

```bash
python infer.py
```

推論結果の画像は、以下のフォルダに保存される。

```text
runs/predictions/
```

このフォルダの中から、検出結果画像を選ぶ。

提出用には、以下のような画像を用意するとよい。

```text
成功例1枚目
成功例2枚目
成功例3枚目
誤検出または失敗例1枚目
```

---

## 8. 評価を実行する

以下を実行して、モデルの性能を評価する。

```bash
python evaluate.py
```

評価結果として、以下の値を記録する。

- Precision
- Recall
- mAP50
- mAP50-95

今回の学習後の評価結果は以下の通りである。

| Class | Images | Instances | Precision | Recall | mAP50 | mAP50-95 |
|---|---:|---:|---:|---:|---:|---:|
| all | 60 | 183 | 0.999 | 1.000 | 0.995 | 0.995 |
| circle | 42 | 70 | 0.999 | 1.000 | 0.995 | 0.995 |
| square | 35 | 57 | 0.998 | 1.000 | 0.995 | 0.995 |
| triangle | 38 | 56 | 0.999 | 1.000 | 0.995 | 0.994 |

全体として非常に高い精度が得られている。

---

## 9. 失敗例・誤検出の考え方

失敗例として扱うべきなのは、以下のようなケースである。

- 本来検出すべき `circle`、`square`、`triangle` が検出されなかった
- `circle` を `square` など、別のクラスとして誤分類した
- バウンディングボックスの位置が大きくずれていた
- 実際には図形が存在しない場所を、図形として検出した

今回確認した失敗例では、**実際には図形が存在しない場所を `square` として検出する誤検出** が発生した。

原因として、学習対象である `circle`、`square`、`triangle` は輪郭がはっきりしており、図形内部には基本的にノイズが少ない。一方で、背景には小さな円形の模様が多数含まれている。そのため、背景の中でも小さな円形模様が少ない部分や色の分布が周囲と異なる部分を、モデルが誤って `square` と判断した可能性がある。

なお、画像内に小さな点状の模様や小さな円が存在していても、それが正解ラベルとしてアノテーションされていない場合は、検出されなくても失敗とは判断しない。あくまで、正解ラベルとして与えられている `circle`、`square`、`triangle` に対して検出できたかどうかを確認する。

---

## 10. Optional: confidence thresholdを0.9に変更する実験

Optionalとして、`infer.py` と `evaluate.py` の confidence threshold を `0.9` に変更し、検出結果の変化を確認した。

変更前は、`detect/val` に出力された `val_batch1_pred` において、実際には図形が存在しない場所を `square` として検出する誤検出が確認された。

そこで、`infer.py` と `evaluate.py` の `conf` を以下のように変更した。

```python
conf=0.9
```

その結果、信頼度の低い検出が除外され、`detect/val` の `val_batch1_pred` に見られた誤検出をなくすことができた。

このことから、confidence threshold の調整は、誤検出を減らすために有効であると分かった。

ただし、threshold を高くしすぎると、本来検出すべき図形まで検出されなくなる可能性がある。そのため、実際の応用では、誤検出と見逃しのバランスを考えて適切な threshold を設定する必要がある。

---

## 11. 提出内容

授業スライドで示されていた提出内容は以下である。

1. Detection result images
2. Screenshots
3. Short discussion

提出用フォルダは、以下のように整理すると分かりやすい。

```text
submission/
├── detection_results/
│   ├── success_1.jpg
│   ├── success_2.jpg
│   ├── success_3.jpg
│   └── false_positive_1.jpg
├── screenshots/
│   ├── train_screenshot.png
│   ├── inference_screenshot.png
│   ├── evaluation_screenshot.png
│   └── optional_conf_0_9_screenshot.png
└── short_discussion.md
```

### Detection result images

YOLOによる推論結果画像を提出する。バウンディングボックス、クラス名、confidence score が表示されている画像を選ぶ。

### Screenshots

以下のスクリーンショットを提出するとよい。

1. `python train.py` を実行した画面
2. EarlyStopping と `best.pt` の保存が確認できる画面
3. `python infer.py` を実行した画面
4. `python evaluate.py` の評価結果が表示されている画面
5. Optionalとして `conf=0.9` に変更後、誤検出が消えた結果画像

### Short discussion

長いレポートではなく、検出結果、誤検出の原因、Optionalの結果を短く説明する。

---

## 12. Short Discussionの提出例（英語）

```markdown
## Short Discussion

In this experiment, a YOLO object detection model was trained to detect three classes: circle, square, and triangle. The model achieved high performance on the validation dataset. The overall precision was 0.999, recall was 1.000, mAP50 was 0.995, and mAP50-95 was 0.995. These results show that the model was able to detect the target shapes accurately.

Although the number of epochs was set to 20, the training stopped at 19 epochs. This was caused by EarlyStopping. The log showed that no improvement was observed in the last 5 epochs, and the best result was obtained at epoch 14. Therefore, the best model was saved as best.pt. This means that the training did not fail; instead, it stopped automatically because further training did not improve the result.

However, one false positive was observed in the detection result. The model detected a square in an area where no actual shape existed. One possible reason is the difference between the target shapes and the background. The target shapes have clear outlines and simple colors, while the background contains many small circular noise-like patterns. In some areas, the distribution of these small patterns may have caused the model to incorrectly recognize the region as a square.

As an optional experiment, I changed the confidence threshold in infer.py and evaluate.py to 0.9. After increasing the threshold, low-confidence detections were removed, and the false positive in detect/val/val_batch1_pred disappeared. This result shows that adjusting the confidence threshold can be effective for reducing false positives.

However, setting the threshold too high may also remove correct detections and increase false negatives. Therefore, in real applications, it is important to choose an appropriate threshold by considering the balance between false positives and missed detections.
```

---

## 13. Short Discussionの提出例（日本語）

```markdown
## Short Discussion

本実験では、YOLOを用いて circle、square、triangle の3種類の図形を検出するモデルを学習した。評価結果では、全体の Precision が 0.999、Recall が 1.000、mAP50 が 0.995、mAP50-95 が 0.995 となり、高い精度で図形を検出できていることが確認できた。

学習設定では epochs=20 としていたが、実際の学習は 19 epochs で終了した。これはエラーではなく、EarlyStopping が働いたためである。ログでは、最後の5 epochで改善が見られなかったため学習が早期終了し、最も良い結果が得られた epoch 14 のモデルが best.pt として保存されたことが示されていた。そのため、今回の学習は正常に完了していると考えられる。

一方で、検出結果の中には、実際には図形が存在しない場所を square として検出する誤検出が確認された。原因として、学習対象である circle、square、triangle は輪郭がはっきりしており、図形内部には基本的にノイズが少ない。一方で、背景には小さな円形の模様が多数含まれている。そのため、背景の中でも小さな模様の分布や色の違いによって、モデルがその領域を誤って square と判断した可能性がある。

追加実験として、infer.py と evaluate.py の confidence threshold を 0.9 に変更した。その結果、detect/val の val_batch1_pred に見られた誤検出をなくすことができた。これは、confidence threshold を上げることで信頼度の低い検出が除外されたためである。

この結果から、評価指標が非常に高い場合でも、個別の画像では誤検出が発生する可能性があることが分かった。また、confidence threshold の調整は誤検出を減らすために有効であるが、高くしすぎると本来検出すべき図形も検出されなくなる可能性がある。そのため、誤検出と見逃しのバランスを考えて調整する必要がある。
```

---

## 14. よく使うcondaコマンド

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

## 15. コマンドまとめ

最初から最後まで実行する場合は、以下の流れである。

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

Optionalとして confidence threshold を変更した場合は、`infer.py` と `evaluate.py` の `conf` を `0.9` に変更してから、再度以下を実行する。

```bash
python infer.py
python evaluate.py
```

---

## 16. 食品検出研究へ応用する場合

この教材では `circle`、`square`、`triangle` を検出するが、食品検出研究ではこれらを食品クラスに置き換える。

例：

```yaml
names:
  0: rice
  1: miso_soup
  2: main_dish
  3: side_dish
  4: salad
```

YOLOで食品を検出するには、画像だけでなく、各食品の位置を示すbboxアノテーションが必要である。

YOLO形式のラベル例：

```text
0 0.512 0.431 0.220 0.180
1 0.231 0.672 0.150 0.120
```

意味は以下である。

```text
class_id x_center y_center width height
```

座標はすべて画像サイズで正規化された0から1の値である。
