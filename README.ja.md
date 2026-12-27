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

今あるゲームのほかの部分を壊さずに、AIは新しいルールを加えられるでしょうか。それも、頼んだ子どもがその日の活動の中で試せる速さで。たとえば、重い荷車が渡ると落ちる橋を加え、子どもがスイッチ一つで置き、試し、取り消せるようにします。この変更はRustのシミュレーション、Godotの画面、World Studioの編集画面のすべてで動く必要があります。

GPT-Adaを使えるようになれば、職員が操作し、子どもが試す前に毎回確かめます。最初は架空の依頼と、スイッチの模擬入力を使います。GPT-Adaと現行のコーディングエージェントに、同じ初見の課題、コード、道具、時間を与え、繰り返し試して次の数を比べます。

- 制限時間内に、手直しなしで非公開のテストと職員の確認に通った結果
- それまで動いていたのに動かなくなった機能
- 編集画面とゲームで食い違った結果
- 職員の確認にかかった時間（分）

この比較はまだ始めていません。掲載した結果はこれまでの開発で得たものです。子どもが制作に参加しやすくなるかは、本人と一緒に別途確かめます。

## 公開するものと問い合わせ先

このリポジトリには、短い実験のコード、テスト、集計結果を収めています。アプリ全体、ゲーム素材、モデルの重み、個々の入力記録は含みません。結果についてお問い合わせの際は、プロジェクト名、コミット、実行したコマンドをお書きください。個人情報や支援記録は送らないでください。

[ハスノハLabo](https://github.com/Hasunoha-Labo) · [研究開発のお問い合わせ](mailto:research@hasunoha-labo.com)
