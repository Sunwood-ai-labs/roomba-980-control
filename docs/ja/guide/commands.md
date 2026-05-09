# コマンド

## ポート一覧

```powershell
roomba980 ports
```

検出されたシリアルポートのデバイス名、説明、ハードウェア ID を表示します。

## Ping

```powershell
roomba980 --port COM5 ping
```

Open Interface mode を開始し、現在の OI mode である packet `35` を読みます。

## センサー読み取り

```powershell
roomba980 --port COM5 sensors
```

バンパー、壁、距離、角度、電圧、電流、残量、ホイールエンコーダーなどの代表的な packet を読みます。

## 短く移動

```powershell
roomba980 --port COM5 drive --velocity 100 --radius 32767 --seconds 0.6
```

速度、半径、秒数を検証します。秒数は `0` より大きく `10` 以下である必要があります。

便利な radius 値:

- `32767`: 直進
- `-1`: 時計回りにその場旋回
- `1`: 反時計回りにその場旋回
- `-2000..2000`: mm 単位の旋回半径

## 停止

```powershell
roomba980 --port COM5 stop
```

保守的な停止パケットを送ります。
