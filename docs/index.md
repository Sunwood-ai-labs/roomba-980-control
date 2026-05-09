---
layout: home

hero:
  name: Roomba 980 Control
  text: USB serial control for Roomba 980
  tagline: A small Windows-friendly Python CLI for safe Open Interface checks, sensor reads, and short movement tests.
  image:
    src: /roomba-980-control.svg
    alt: Roomba 980 Control icon
  actions:
    - theme: brand
      text: Get Started
      link: /guide/getting-started
    - theme: alt
      text: 日本語
      link: /ja/

features:
  - title: Hardware-aware
    details: Documents the tested Roomba 980, Windows COM port, and 57600 baud workflow instead of hiding the hardware assumptions.
  - title: Conservative movement
    details: Drive commands enter Safe mode, cap duration, and send a stop packet before closing the port.
  - title: Testable core
    details: Packet encoding and CLI behavior are covered by hardware-free tests, with real robot checks kept explicit.
---
