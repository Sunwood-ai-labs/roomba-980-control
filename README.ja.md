<div align="center">
  <img src="docs/public/roomba-980-control.svg" alt="Roomba 980 Control icon" width="112">
  <h1>Roomba 980 Control</h1>
  <p>iRobot Roomba 980 を micro USB シリアル / Open Interface 経由で操作する、Windows 向け Python CLI です。</p>
</div>

<p align="center">
  <strong>日本語</strong> | <a href="README.md">English</a>
</p>

<p align="center">
  <a href="https://github.com/Sunwood-ai-labs/roomba-980-control/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/Sunwood-ai-labs/roomba-980-control/actions/workflows/ci.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-green.svg"></a>
  <img alt="Python" src="https://img.shields.io/badge/python-3.10%2B-blue.svg">
  <img alt="Platform" src="https://img.shields.io/badge/platform-Windows-lightgrey.svg">
</p>

## 🚦 概要

`roomba-980-control` は、Windows の COM ポート経由で Roomba Open Interface を扱う小さなコマンドラインツールです。Roomba 980 で実際に確認した USB シリアル接続手順をもとに、短く保守的な操作だけを読みやすい形でまとめています。

確認済みの構成:

- データ通信対応 micro USB ケーブルで接続した Roomba 980
- Windows PowerShell
- Python 3.12
- `pyserial`
- USB シリアルポートは `COM5` として認識
- Open Interface のボーレートは `57600`

## ⚠️ 安全第一

最初は Roomba を少し浮かせるか、短い移動で USB ケーブルを引っ張らない場所に置いてください。`drive` コマンドは Safe mode に入り、短時間だけ動き、終了前に停止パケットを送りますが、相手は実際に動く機械です。

ケーブルの取り回しと挙動に自信が持てるまでは、移動テストは短くしてください。

## 📦 インストール

このリポジトリからインストールします:

```powershell
git clone https://github.com/Sunwood-ai-labs/roomba-980-control.git
cd roomba-980-control
python -m pip install -e .
```

コンソールコマンドを使わず、依存関係だけ入れる場合:

```powershell
python -m pip install -r requirements.txt
```

## 🔌 Roomba を接続する

データ通信対応の micro USB ケーブルを使ってください。充電専用ケーブルでは COM ポートが作成されません。

USB シリアルデバイスとして表示されない場合は、Roomba のテスト / 診断モードに入れてから USB を接続し直します:

1. Roomba をドックから外します。
2. `CLEAN` と `HOME` を押し続けます。
3. `SPOT` を 6 回押します。
4. `CLEAN` と `HOME` を離します。
5. 診断音を待ちます。
6. micro USB ケーブルを接続します。

検出されたシリアルポートを表示します:

```powershell
roomba980 ports
```

動作確認時の例:

```text
COM5    USB シリアル デバイス (COM5)    USB VID:PID=27A6:0002 ...
```

## ✅ Open Interface の確認

Roomba に ping します:

```powershell
roomba980 --port COM5 ping
```

確認済みの Roomba では次のように返りました:

```text
COM5 at 57600: got OI mode byte 1
```

この機体では `57600` が確認済みのボーレートです。環境が異なる場合は `--baud` で変更できます。

## 🎮 コマンド

主なセンサー値を読む:

```powershell
roomba980 --port COM5 sensors
```

ごく短く前進:

```powershell
roomba980 --port COM5 drive --velocity 100 --radius 32767 --seconds 0.6
```

ごく短く後退:

```powershell
roomba980 --port COM5 drive --velocity -100 --radius 32767 --seconds 0.6
```

停止:

```powershell
roomba980 --port COM5 stop
```

スクリプトを直接実行することもできます:

```powershell
python .\roomba980.py --port COM5 sensors
```

## 📊 センサー出力

例:

```text
oi_mode            1
bumps_wheel_drops  0 bits (none)
wall               0 0/1
distance           35 mm since last read
angle              0 deg since last read
charging_state     0
voltage            15725 mV
current            -234 mA
temperature        18 C
charge             2879 mAh
capacity           3414 mAh
left_encoder       205 counts
right_encoder      118 counts
```

主な項目:

- `oi_mode`: Open Interface mode。`1` は Passive を意味します。
- `bumps_wheel_drops`: バンパーとホイールドロップのビットフィールド。`0` は未検出です。
- `wall`: 壁センサー。通常は `0` または `1` です。
- `distance`: 前回読み取りからの移動距離、単位は mm。
- `angle`: 前回読み取りからの回転角、単位は度。
- `voltage`: バッテリー電圧、単位は mV。
- `current`: バッテリー電流、単位は mA。負の値は多くの場合放電中を示します。
- `charge` / `capacity`: バッテリー残量と推定容量、単位は mAh。
- `left_encoder` / `right_encoder`: 左右ホイールのエンコーダーカウント。

## 🧪 開発

テスト用依存関係を含めてインストールします:

```powershell
python -m pip install -e ".[test]"
python -m pytest
```

自動テストは、接続済み Roomba がなくても検証できるコマンドエンコードと CLI 解析を対象にしています。実際の移動については、安全な作業台で別途確認してください。

## 🛠️ トラブルシューティング

### COM ポートが表示されない

- 別の micro USB ケーブルを試してください。充電専用ケーブルは多いです。
- 別の USB ポートを試してください。
- 診断モードに入り直してから、USB ケーブルを接続し直してください。
- デバイスマネージャーで "USB Serial Device" を確認してください。

### COM ポートは見えるが開けない

切断や Roomba の状態変更後、Windows が `FAILED_START` と表示することがあります。USB ケーブルを抜き差ししてから、次を実行してください:

```powershell
roomba980 ports
```

### PermissionError または Access Denied

別のプロセスが COM ポートを開いている可能性があります。シリアルターミナルや古いスクリプトを閉じてから再試行してください。

## 📁 リポジトリ構成

- `roomba980.py`: USB シリアル / Open Interface コントローラー。
- `requirements.txt`: `pyserial` の最小ランタイム依存関係。
- `pyproject.toml`: インストール可能なパッケージ情報とコンソールコマンド。
- `tests/`: 実機なしで実行できるパケット生成と CLI のテスト。
- `docs/`: VitePress ドキュメントサイトのソース。

## 📄 ライセンス

MIT License。詳細は [LICENSE](LICENSE) を参照してください。
