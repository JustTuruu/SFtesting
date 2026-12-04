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

## B — Шилжилтийн 100% хамралттай тестүүд

Тест бүр `src/test/java/mn/edu/must/sqat/GumballMachineTest.java`-д бий (шилжилт бүрд нэг тест).

| № | Эх төлөв | Event | Guard | Очих төлөв | Тестийн нэр |
|---|----------|-------|-------|------------|-------------|
| S1 | [*] | new GumballMachine(n) | n > 0 | IDLE | `init_positive_toIdle` |
| S2 | [*] | new GumballMachine(n) | n == 0 | SOLD_OUT | `init_zero_toSoldOut` |
| T1 | IDLE | insertCoin | — | READY | `idle_insertCoin_toReady` |
| T2 | IDLE | ejectCoin | — | IDLE (false) | `idle_ejectCoin_ignored` |
| T3 | IDLE | turnCrank | — | IDLE (false) | `idle_turnCrank_ignored` |
| T4 | IDLE | refill(n) | n > 0 | IDLE | `idle_refill_staysIdle` |
| T5 | READY | insertCoin | — | READY (false) | `ready_insertCoin_ignored` |
| T6 | READY | ejectCoin | — | IDLE | `ready_ejectCoin_toIdle` |
| T7 | READY | turnCrank | gumballs > 1 | IDLE | `ready_turnCrank_manyLeft_toIdle` |
| T8 | READY | turnCrank | gumballs == 1 | SOLD_OUT | `ready_turnCrank_lastOne_toSoldOut` |
| T9 | READY | refill(n) | n > 0 | READY | `ready_refill_staysReady` |
| T10 | SOLD_OUT | insertCoin | — | SOLD_OUT (false) | `soldOut_insertCoin_ignored` |
| T11 | SOLD_OUT | ejectCoin | — | SOLD_OUT (false) | `soldOut_ejectCoin_ignored` |
| T12 | SOLD_OUT | turnCrank | — | SOLD_OUT (false) | `soldOut_turnCrank_ignored` |
| T13 | SOLD_OUT | refill(n) | n > 0 | IDLE | `soldOut_refill_toIdle` |
| R0 | дурын | refill(n) | n <= 0 | өөрчлөлтгүй (false) | `refill_nonPositive_ignored` |

Үр дүн (`results/mvn-test-B.txt`): **Tests run: 16, Failures: 0, Errors: 0, Skipped: 0 — BUILD SUCCESS** (13 шилжилт + эхлэлийн 2 + R0).

**Юу батлав / юу баталж чадахгүй вэ.** Бүх тест ногоон гарсан нь шилжилт бүр нэг удаа, тухайн бэлтгэлээс эхэлж ажиллахад зөв төлөв рүү очиж, зөв утга буцааж, үлдэгдэл ба `dispensed`-ийг зөв өөрчилж байгааг л батална. Гэхдээ тест бүр зөвхөн төлөв/буцаах утга/тоолуурыг шалгаж, `hasCoin` талбарыг (I3) огт шалгаагүй, мөн шилжилт бүрийг ганц урьдчилан сонгосон богино бэлтгэл дээр л туршсан. Тиймээс «шилжилтийн 100% хамралт» нь инвариантууд ямар ч дарааллын дараа хадгалагдана гэдгийг баталж чадахгүй — далд талбарт үлдсэн алдаа ногоон тестийн цаана нуугдаж болно.

## C — Мини bounded model checker

`src/test/java/mn/edu/must/sqat/ExplorerTest.java` нь JUnit тест: 4 event (`insertCoin`, `ejectCoin`, `turnCrank`, `refill(2)`), эхний бохь {0, 1, 3}, гүнийг 0→5 хүртэл **өсгөж** (iterative deepening) бүх дарааллыг ажиллуулаад дараалал бүрийн эцэст I1–I3-ыг шалгана. Зөрчил олдсон ч хайлт зогсохгүй; гүн бүрийн тоо, нийт тоо, зөрчилтэй дарааллын тоо, эхний (= хамгийн богино) сөрөг жишээг хэвлээд `assertEquals(0, violations)`-оор унана. Бүх угтвар (prefix) өөрөө тусдаа дараалал болж шалгагддаг тул зөвхөн эцсийн төлөвийг шалгахад завсрын төлөв алдагдахгүй.

`results/checker-bug.txt`-ийн гаралт:

```text
гүн 0: 3 дараалал шалгав, зөрчилтэй 0
гүн 1: 12 дараалал шалгав, зөрчилтэй 0
гүн 2: 48 дараалал шалгав, зөрчилтэй 1
гүн 3: 192 дараалал шалгав, зөрчилтэй 7
гүн 4: 768 дараалал шалгав, зөрчилтэй 35
гүн 5: 3072 дараалал шалгав, зөрчилтэй 153
НИЙТ шалгасан дараалал (хоосныг оруулбал): 4095
НИЙТ шалгасан дараалал (хоосон биш):      4092
Зөрчилтэй дараалал:                       196
ХАМГИЙН БОГИНО СӨРӨГ ЖИШЭЭ: эхний бохь=1, дараалал=[insertCoin, turnCrank] (урт 2) -> state=SOLD_OUT, hasCoin=true, gumballs=0 :: зөрчигдсөн I3 (hasCoin <=> state==READY)
...
[ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0
[INFO] BUILD FAILURE
```

**Хамгийн богино сөрөг жишээ:** `new GumballMachine(1)` → `insertCoin` → `turnCrank` (2 алхам). Үр дүнд `state = SOLD_OUT`, `gumballs = 0`, гэхдээ `hasCoin = true` — **I3 зөрчигдөнө** (зоос READY биш төлөвт «гацсан»). 4092 хоосон биш дарааллаас 196 нь зөрчилтэй.

**Яагаад Хэсэг B алдсан бэ.** Яг энэ дарааллыг B-гийн `ready_turnCrank_lastOne_toSoldOut` (T8) тест ажиллуулдаг — өөрөөр хэлбэл шилжилт *хамрагдсан*. Гэвч тэр тест зөвхөн очих төлөв (`SOLD_OUT`), буцаах утга, `gumballs == 0`, `dispensed == 1`-ийг шалгадаг, `hasCoin()`-ийг шалгадаггүй тул алдаа ногоон тестийн дотор нуугдсан. Шилжилтийн хамралт нь «шилжилт бүр ажилласан» гэсэн хэмжүүр, «шилжилт бүрийн дараа төлөв бүхэлдээ зөв» гэсэн шалгуур биш; харин checker тест бичигч юуг assert хийхээ мартсанаас үл хамааран инвариантыг дараалал бүр дээр шалгадаг тул олсон.
