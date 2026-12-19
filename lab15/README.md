# Лаборатори №15 — Git workflow, PR review ба CI

**Хичээл:** F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест (2026)
**Оюутан:** О.Төрболд
**Оюутны код:** B232270090
**GitHub:** [JustTuruu](https://github.com/JustTuruu) — репо: [JustTuruu/SFtesting](https://github.com/JustTuruu/SFtesting) (`lab15/` хавтас)
**Хувилбар:** ганцаарчилсан (хамтрагчгүй) — Required approvals = 0, self-review + AI review

`results/versions.txt`:

```console
$ java -version
openjdk version "17.0.18" 2026-01-20
OpenJDK Runtime Environment Homebrew (build 17.0.18+0)
OpenJDK 64-Bit Server VM Homebrew (build 17.0.18+0, mixed mode, sharing)
$ mvn -version
Apache Maven 3.9.9 (8e8579a9e76f7d015ee5ec7bfcdc97d260186937)
Maven home: /opt/homebrew/Cellar/maven/3.9.9/libexec
Java version: 17.0.18, vendor: Homebrew, runtime: /opt/homebrew/Cellar/openjdk@17/17.0.18/libexec/openjdk.jdk/Contents/Home
Default locale: en_MN, platform encoding: UTF-8
OS name: "mac os x", version: "26.6.2", arch: "aarch64", family: "mac"
```

Орчин: macOS 26.6, JDK 17 (Homebrew `openjdk@17`, `JAVA_HOME`-оор сонгосон — системийн JDK 27-д JaCoCo 0.8.12 дэмжлэггүй), Maven 3.9.9. CI: GitHub Actions, `ubuntu-latest`, Temurin 17.

**Удирдамжаас зөрсөн нэг зүйл:** тусдаа `lab15-sqat` репо үүсгэлгүй, бусад лабуудтайгаа нэг [SFtesting](https://github.com/JustTuruu/SFtesting) репод `lab15/` хавтсаар хийсэн. Үүнээс болж:

- workflow нь репогийн үндэст [`.github/workflows/lab15-ci.yml`](../.github/workflows/lab15-ci.yml) болж, `working-directory: lab15`-д `mvn -B verify` ажиллуулна (job нэр `build` хэвээр);
- `paths` шүүлтүүр тавиагүй — `build` нь заавал шаардагдах check тул lab15-д хамааралгүй PR дээр ч ажиллах ёстой, эс бөгөөс тэр PR «Expected — waiting for status» төлөвт гацна;
- PR-ын дугаар #1-ээс биш, репогийн өмнөх PR-ын дараагаас (#2, #3, #4) эхэлсэн.

| Лабын нэр | GitHub PR | Branch | Commit | Төлөв |
|---|---|---|---|---|
| PR #1 — multiply, divide | [#2](https://github.com/JustTuruu/SFtesting/pull/2) | `feature/multiply-divide` | 2 | squash merge, ногоон |
| PR #2 — percentOf (улаан CI) | [#3](https://github.com/JustTuruu/SFtesting/pull/3) | `feature/percent` | 3 | squash merge, улаан → улаан → ногоон |
| PR #3 — энэ тайлан | [#4](https://github.com/JustTuruu/SFtesting/pull/4) | `docs/report` | — | — |

## CI-ийн хаалганууд (`mvn -B verify`)

1. **Checkstyle** (`validate` үе шат) — кодын хэв маяг (`checkstyle.xml`), тестийн кодыг ч шалгана
2. **Surefire** (`test`) — нэгжийн тестүүд
3. **JaCoCo** (`verify`) — шугамын хамралт **80%-иас доош** бол улаан

---

## Хэсэг 1: Хамгаалагдсан main

Starter-ийг (`chore: Лаб15 starter project with CI gates`, `b86476b`) хамгаалалт тавихаас өмнө main руу push хийж, `ci / build` ногоон болсны дараа ([run](https://github.com/JustTuruu/SFtesting/actions/runs/50453425811)) ruleset үүсгэсэн. Локал эхний build (`results/mvn-verify-start.txt`): `You have 0 Checkstyle violations`, `Tests run: 4`, `All coverage checks have been met`, `BUILD SUCCESS`.

**Ruleset `protect-main`** (Settings → Rules → Rulesets, id 29968379):

| Тохиргоо | Утга |
|---|---|
| Target | default branch (`main`) |
| Enforcement | **Active** |
| Bypass list | **хоосон** (админ ч тойрч чадахгүй) |
| Require a pull request before merging | ✅, Required approvals = **0** (ганцаараа — GitHub автор өөрийн PR-ыг approve хийлгэдэггүй) |
| Require status checks to pass | ✅ `build` (GitHub Actions) |
| Require branches to be up to date | ✅ (strict) |
| Block force pushes | ✅ (`non_fast_forward`) |
| Restrict deletions | ✅ |

**Шалгалт** — main дээр шууд commit хийж push хийхэд GitHub татгалзсан (`results/direct-push-rejected.txt`):

```text
remote: error: GH013: Repository rule violations found for refs/heads/main.
remote: - Changes must be made through a pull request.
remote: - Required status check "build" is expected.
 ! [remote rejected] main -> main (push declined due to repository rule violations)
error: failed to push some refs to 'https://github.com/JustTuruu/SFtesting.git'
```

Дараа нь `git reset --hard origin/main`-оор локал commit-оо буцаасан. Хэсэг 1-ийн `results/` файлууд PR #1-ээр орсон.

## Хэсэг 2–3: PR #1 — multiply, divide ба review

**PR:** [JustTuruu/SFtesting#2](https://github.com/JustTuruu/SFtesting/pull/2) — тайлбар нь «Юу өөрчилсөн / Яагаад / Хэрхэн тестэлсэн» гурван хэсэгтэй.

- `multiply(a, b)`, `divide(a, b)` (`b == 0` → `IllegalArgumentException("0-д хуваах боломжгүй")`).
- Тест: multiply — эерэг, 0, сөрөг, overflow; divide — энгийн, эерэг таслалт `7 / 2 == 3`, сөрөг таслалт `-7 / 2 == -3`, `assertThrows` 0-д хуваах (мессежийг ч шалгасан), `MIN_VALUE / -1`.
- Commit 1 `feat: multiply and divide with tests` → CI ногоон (10 тест). Commit 2 `fix: review — …` → CI ногоон (13 тест). `results/mvn-verify-pr1.txt` нь review-ийн засварын дараах сүүлийн локал ажиллагаа: 0 зөрчил, `Tests run: 13`, хамралтын хаалга давсан.

**Review (ганцаарчилсан хувилбар).** Diff-ээ AI туслахад өгч `review-checklist.md`-ийн 6 чиглэлээр шалгуулсан; олдвор бүрийг өөрөө шүүж, хүлээн авсан болон маргаантай 4-ийг нь PR дээр **мөрөн дээр нь inline** сэтгэгдэл болгон бичсэн, дараа нь бүгдэд нь хариулсан. AI-ийн бүрэн гаралт, хүлээн авсан/няцаасан шийдвэр: [`review-ai.md`](review-ai.md).

| # | Олдвор (мөр) | Checklist-ийн чиглэл | Авторын хариу |
|---|---|---|---|
| 1 | `Calculator.java:23` — `multiply(Integer.MAX_VALUE, 2)` чимээгүй эргэлдэж `-2` буцаана, хамгийн их утгын тест алга | 1. Зөв байдал (BVA) | **Зассан** — `Math.multiplyExact` → `ArithmeticException`, `multiplyOverflowThrows` тест |
| 2 | `Calculator.java:35` — `divide(Integer.MIN_VALUE, -1)` нь int-д багтахгүй, `MIN_VALUE` буцаана | 1. Зөв байдал | **Зассан** — Java 17-д `Math.divideExact` байхгүй тул гар шалгалт + `ArithmeticException`, `divideMinValueByMinusOneThrows` тест |
| 3 | `Calculator.java:33` — JDK шиг `ArithmeticException` шидэх ёстой юм биш үү? | 5. Дизайн | **Няцаасан** — starter-ийн гэрээ `IllegalArgumentException`-ийг шаарддаг; `b == 0` бол дуудагчийн буруу аргумент |
| 4 | `CalculatorTest.java:63` — `divideTruncatesTowardZero` зөвхөн сөрөг тохиолдлыг шалгадаг, нэр хэт өргөн | 2. Тестүүд | **Зассан** — `divideNegative…` болгож нэрлэж, `dividePositiveTruncatesTowardZero` нэмсэн |

AI-ийн өөр хоёр олдворыг PR-д оруулалгүй няцаасан: primitive `int`-д `null` шалгалт (худал дохио), `results/` файл кодтой холилдсон (лабын заавар үүнийг шаарддаг). CI ногоон, бүх сэтгэгдэлд хариулсны дараа **Squash and merge** (`58e5d98`).

## Хэсэг 4: PR #2 — улаан CI-ийг зориуд үзэх

**PR:** [JustTuruu/SFtesting#3](https://github.com/JustTuruu/SFtesting/pull/3). Commit бүрийн `build` check-ийн дүн PR-ын түүхэнд хадгалагдсан:

| Commit | Мессеж | Локал лог | CI `build` |
|---|---|---|---|
| `dafe424` | `feat: percent (deliberately bad)` | `results/pr2-1-checkstyle.txt` | ❌ [failure](https://github.com/JustTuruu/SFtesting/actions/runs/50453812607) — Checkstyle |
| `b3f707f` | `style: percentOf naming, braces, operator spacing (no tests yet)` | `results/pr2-2-coverage.txt` | ❌ [failure](https://github.com/JustTuruu/SFtesting/actions/runs/50453870654) — JaCoCo |
| `c5423da` | `test: percentOf tests incl. b == 0 branch` | `results/pr2-3-green.txt` | ✅ [success](https://github.com/JustTuruu/SFtesting/actions/runs/50453925175) |

Улаан үед `build` шаардлагатай check амжилтгүй байсан тул ruleset merge-ийг түгжсэн; зөвхөн 3-р commit ногоон болсны дараа merge боломжтой болсон.

**1-р commit — Checkstyle-ийн 6 зөрчил** (`results/pr2-1-checkstyle.txt`, CI логт ижил):

```text
Calculator.java:[47,19] (naming) MethodName: Name 'Percent_Of' must match pattern '^[a-z][a-zA-Z0-9]*$'.
Calculator.java:[48,9] (blocks) NeedBraces: 'if' construct must use '{}'s.
Calculator.java:[49,17] (whitespace) WhitespaceAround: '*' is not followed by whitespace.
Calculator.java:[49,17] (whitespace) WhitespaceAround: '*' is not preceded with whitespace.
Calculator.java:[49,23] (whitespace) WhitespaceAround: '/' is not followed by whitespace.
Calculator.java:[49,23] (whitespace) WhitespaceAround: '/' is not preceded with whitespace.
[ERROR] Failed to execute goal org.apache.maven.plugins:maven-checkstyle-plugin:3.3.1:check (checkstyle-check) on project lab15-review-ci: You have 6 Checkstyle violations.
```

**2-р commit — JaCoCo-гийн хаалга** (`results/pr2-2-coverage.txt`): Checkstyle 0 зөрчил, 13 тест амжилттай, гэвч

```text
[WARNING] Rule violated for bundle lab15-review-ci: lines covered ratio is 0.75, but expected minimum is 0.80
[INFO] BUILD FAILURE
```

Удирдамжид 0.70 гэж байгаа ч надад 0.75 гарсан: PR #1-ийн review-ээр `divide`-д overflow-ийн шалгалт (2 мөр, тесттэй) нэмэгдсэн тул нийт/хамрагдсан мөрийн тоо starter-ийн хүлээлтээс өөр болсон. Тестгүй гурван мөр (`if`, `return 0`, `return a * 100.0 / b`) хаалгыг унагахад хангалттай хэвээр.

**3-р commit — ногоон** (`results/pr2-3-green.txt`): `percentOfBasic`, `percentOfNegative`, `percentOfZeroDenominatorReturnsZero` (b == 0 салаа) → `You have 0 Checkstyle violations`, `Tests run: 16`, `All coverage checks have been met`, `BUILD SUCCESS`. Squash merge (`a2c44c9`).

**Яагаад эхний логт JaCoCo гараагүй вэ?** `mvn verify` нь Maven-ий default lifecycle-ийг `validate → compile → test → package → verify` дарааллаар гүйцэтгэдэг бөгөөд аль нэг үе шат унавал дараагийнх нь огт эхлэхгүй. Checkstyle-ийн `check` goal нь `validate` үе шатанд (хамгийн эхэнд) холбогдсон тул 6 зөрчил гармагц build тэнд зогссон — `compile`, Surefire-ийн `test`, JaCoCo-гийн `report`/`check` (`verify` үе шат) ажиллаагүй. Тиймээс хаалга бүр өмнөхөө давсны дараа л харагддаг: хэв маягийг засах хүртэл хамралтын асуудал «далд» байсан.

## Дүгнэлт

Review нь CI-ийн огт барьж чадахгүй зүйлсийг олсон: `multiply`-ийн чимээгүй overflow болон `divide(Integer.MIN_VALUE, -1)` нь Checkstyle-д зөв, тестүүд ногоон, хамралт 80%-иас дээш байсан ч буруу хариу буцаадаг байсан — хамралт «мөр ажилласан» гэдгийг л хэлдэг, «хязгаарын утга шалгагдсан» гэдгийг хэлдэггүй. Мөн тестийн нэр шалгаж буй зүйлтэйгээ таарахгүй байгааг зөвхөн хүн (эсвэл AI) уншиж байж олно. Эсрэгээр CI нь хүний нүдэнд амархан алгасагдах механик алдааг — 6 хэв маягийн зөрчил, тестгүй 3 мөрийг — нэг ч алдаагүй, секундэд барьж, merge-ийг хатуу түгжсэн. PR бүрийн кодын өөрчлөлт 50 хүрэхгүй мөртэй жижиг байсан тул review нэг удаа уншихад багтаж, push → CI дүн 15–20 секундэд ирсэн нь Лекц 15-ын «жижиг PR, түргэн эргэлт» зарчмыг бодитоор баталсан. Улаан → улаан → ногоон гэсэн гурван commit нь хаалгуудыг нэг нэгээр нь харуулсан бөгөөд локал `mvn verify`-г CI-ийн өмнө ажиллуулж байх нь CI-г «шалгагч» биш «баталгаажуулагч» болгодгийг мэдэрсэн. Ганцаараа хийхэд AI review нь хамтрагчийг бүрэн орлохгүй — 6 олдворын 3 нь контекст мэдэхгүйгээс няцаагдсан тул эцсийн шийдвэрийг хүн гаргах ёстой. Курсын төслүүддээ protected main + PR + `mvn verify` CI-г заавал хэрэглэнэ: тохируулахад цөөн алхам шаардсан ч энэ лабад л гэхэд хоёр бодит алдааг merge-ээс өмнө зогсоосон.

### Нэмэлт: AI ба хүний review-ийн харьцуулалт

AI 6 олдвор гаргаснаас 1 нь бодит худал дохио (primitive `int`-д `null` шалгах), 2 нь техникийн хувьд буруу биш ч лабын гэрээ/шаардлагыг мэдээгүйгээс гарсан, хэрэгжүүлэхгүй санал байсан. Худал дохио 1/6 ≈ 17% нь Лекц 15-ын ~25%-иас бага, харин «хэрэгжүүлэхгүй» гэсэн нийт 3/6 = 50% нь өндөр. Бодит засвар болсон 3 олдвор (хоёр overflow, тестийн нэр) бүгд BVA-ийн хязгаарын утга ба тестийн тодорхой байдалтай холбоотой байсан нь AI-г хурдан «эхний шүүлтүүр» болгоход тохиромжтойг харуулав. Ганцаарчилсан хувилбарт хамтрагчийн олдвортой шууд харьцуулах боломжгүй байсан тул энэ дүгнэлт зөвхөн өөрийн шүүлтэд тулгуурласан.

## Локал ажиллуулах

```bash
cd lab15 && mvn -B verify
```
