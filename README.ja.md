# ハスノハLaboの研究開発

[English](README.md) · 日本語

私たちは沖縄県石垣市で子どもや家族の支援に携わりながら、ソフトウェアを開発しています。ここでは、開発中の四つのプロジェクトから一部のコードを取り出しました。ゲームのインストールや個人情報の入力は不要です。世界の動きを決める規則を試したり、地図を変えたり、実験結果を再計算したりできます。

## 各プロジェクトの実装と起動手順

[goccha-v2](https://github.com/Hasunoha-Labo/goccha-v2/blob/main/README.ja.md) · [World Studio](https://github.com/Hasunoha-Labo/world-studio/blob/main/README.ja.md) · [FTL-Agent](https://github.com/Hasunoha-Labo/ftl-agent/blob/main/README.ja.md) · [Typo IME](https://github.com/Hasunoha-Labo/typo-ime/blob/main/README.ja.md)

## 手元で試す

| プロジェクト | 確かめること | リポジトリの直下で実行するコマンド |
| --- | --- | --- |
| [goccha-v2](goccha-v2/README.ja.md) | 予定を中断した住人は、次にどこへ向かうか | `rustc --edition 2024 --test goccha-v2/check.rs -o resident-tests && ./resident-tests` |
| [World Studio](world-studio/README.ja.md) | 同じ距離の道が二つあるとき、どちらを選ぶか | `node --test world-studio/check.js` |
| [FTL-Agent](ftl-agent/README.ja.md) | ゲームの一時停止中に選んだ行動を強化学習でどう扱うか | `python3 ftl-agent/check.py` |
| [Typo IME](typo-ime/README.ja.md) | 打ち間違えても意図した読みになる割合はどれくらいか | `python3 typo-ime/check.py` |

リポジトリをクローンするか、ZIPをダウンロードして展開し、ターミナルでそのフォルダを開いてください。試したいサンプルの言語と標準ライブラリだけで実行できます。macOSでRust 1.94、Node.js 26、Python 3.15を使って確認しました。各ページに元のコミット、実行結果の例、検証の範囲を載せています。

## 次に試したいこと

World Studioに、スイッチ一つでマスを選べる操作方法を加える案があります。道をつくり、歩いて試し、編集を取り消すところまで、作り手が自分でできるかを確かめたいと考えています。今回のサンプルで試せるのは経路の選択です。

GPT-Adaを使えるようになれば、同じ開発時間でもっと多くの操作方法を試したいと考えています。今の開発ツールにも同じ課題を与え、どの編集操作ができるか、意図しない編集が何回起きるか、職員の確認に何分かかるかを比べます。掲載した結果はこれまでの開発で得たものです。子どもが制作に参加しやすくなるかは、本人と一緒に別途確かめます。

## 公開するものと問い合わせ先

このリポジトリには、短い実験のコード、テスト、集計結果を収めています。アプリ全体、ゲーム素材、モデルの重み、個々の入力記録は含みません。結果についてお問い合わせの際は、プロジェクト名、コミット、実行したコマンドをお書きください。個人情報や支援記録は送らないでください。

[ハスノハLabo](https://github.com/Hasunoha-Labo) · [研究開発のお問い合わせ](mailto:research@hasunoha-labo.com)
