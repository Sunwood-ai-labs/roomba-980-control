---
layout: home

hero:
  name: Roomba 980 Control
  text: Roomba 980 の USB シリアル操作
  tagline: Windows から Open Interface の確認、センサー読み取り、短い移動テストを行う小さな Python CLI です。
  image:
    src: /roomba-980-control.svg
    alt: Roomba 980 Control icon
  actions:
    - theme: brand
      text: はじめる
      link: /ja/guide/getting-started
    - theme: alt
      text: English
      link: /

features:
  - title: 実機前提を明示
    details: 確認済みの Roomba 980、Windows COM ポート、57600 baud の条件を明確に書いています。
  - title: 保守的な移動
    details: drive コマンドは Safe mode に入り、時間を制限し、終了前に停止パケットを送ります。
  - title: テスト可能な中核
    details: パケット生成と CLI 動作は実機なしのテストで確認し、ロボット実機確認は別扱いにしています。
---
