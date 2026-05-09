# はじめる

## 必要なもの

- Windows と PowerShell
- Python 3.10 以上
- データ通信対応 micro USB ケーブル
- USB シリアルデバイスとして認識できる Roomba 980

確認済みの構成では `COM5`、`57600` baud を使いました。

## インストール

```powershell
git clone https://github.com/Sunwood-ai-labs/roomba-980-control.git
cd roomba-980-control
python -m pip install -e .
```

## COM ポートを探す

```powershell
roomba980 ports
```

ポートが出ない場合は、データ通信対応ケーブルを使い、Roomba を診断モードに入れてから接続し直してください。

## 最初の ping

```powershell
roomba980 --port COM5 ping
```

接続できている場合は、次のように Open Interface mode の 1 バイトが返ります:

```text
COM5 at 57600: got OI mode byte 1
```

## 安全確認

`drive` コマンドを実行する前に、Roomba を少し浮かせるか、USB ケーブルを引っ張らない場所に置いてください。
