# Лаборатори №12 — Загварт суурилсан тест ба мини model checker

Нэр: О.Төрболд
Оюутны код: B232270090

Орчны гаралт (`java -version`, `mvn -version`):

```text
openjdk version "27.0.1.0.3" 2026-10-24
OpenJDK Runtime Environment Homebrew (build 27.0.1.0.3)
OpenJDK 64-Bit Server VM Homebrew (build 27.0.1.0.3, mixed mode, sharing)

Apache Maven 3.9.9 (8e8579a9e76f7d015ee5ec7bfcdc97d260186937)
Maven home: /opt/homebrew/Cellar/maven/3.9.9/libexec
Java version: 27.0.1.0.3, vendor: Homebrew, runtime: /opt/homebrew/Cellar/openjdk/27.0.1.0.3/libexec/openjdk.jdk/Contents/Home
Default locale: en_MN, platform encoding: UTF-8
OS name: "mac os x", version: "26.6.2", arch: "aarch64", family: "mac"
```

## A — Бохь зарагч машины FSM (Mermaid)

Спецификаци нь `GumballMachine.java`-ийн толгойн тайлбараас. Шошго нь `event [guard] / activity (буцаах утга)` хэлбэртэй. Өөр рүүгээ буцах (үл тоомсорлох) шилжилтүүдийг ч бүгдийг нь зурсан: 3 төлөв × 4 event = 12, READY + turnCrank нь guard-аараа хоёр салсан тул **13 шилжилт** (IDLE 4, READY 5, SOLD_OUT 4) + эхлэлийн 2.

```mermaid
stateDiagram-v2
    [*] --> IDLE : new GumballMachine(n) [n > 0]
    [*] --> SOLD_OUT : new GumballMachine(n) [n == 0]

    IDLE --> READY : insertCoin / hasCoin=true (true)
    IDLE --> IDLE : ejectCoin / үл тоомсорлоно (false)
    IDLE --> IDLE : turnCrank / үл тоомсорлоно (false)
    IDLE --> IDLE : refill(n) [n > 0] / gumballs+=n (true)

    READY --> READY : insertCoin / илүү зоос буцаана (false)
    READY --> IDLE : ejectCoin / зоос буцаана, hasCoin=false (true)
    READY --> IDLE : turnCrank [gumballs > 1] / бохь гаргана, hasCoin=false (true)
    READY --> SOLD_OUT : turnCrank [gumballs == 1] / бохь гаргана, hasCoin=false (true)
    READY --> READY : refill(n) [n > 0] / gumballs+=n (true)

    SOLD_OUT --> SOLD_OUT : insertCoin / зоосыг шууд буцаана (false)
    SOLD_OUT --> SOLD_OUT : ejectCoin / үл тоомсорлоно (false)
    SOLD_OUT --> SOLD_OUT : turnCrank / үл тоомсорлоно (false)
    SOLD_OUT --> IDLE : refill(n) [n > 0] / gumballs+=n (true)
```

`refill(n)` `[n <= 0]` нь аль ч төлөвт юу ч өөрчлөхгүй, `false` буцаана (хүснэгтэд R0 мөрөөр тэмдэглэсэн).
