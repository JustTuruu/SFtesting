# Лаборатори №16 — Эцсийн нэгтгэсэн даалгавар

**Хичээл:** F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест (2026)
**Оюутан:** О.Төрболд
**Оюутны код:** B232270090
**Репо:** [JustTuruu/SFtesting](https://github.com/JustTuruu/SFtesting), `lab16/` хавтас (ганцаарчилсан, self-review)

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

Орчин: macOS 26.6, JDK 17 (Homebrew `openjdk@17`), Maven 3.9.9. CI: GitHub Actions, `ubuntu-latest`, Temurin 17.

**Удирдамжаас зөрсөн зүйл:** тусдаа `lab16-sqat` репо үүсгээгүй. Лаб 15-ын адил бусад лабуудтайгаа нэг [SFtesting](https://github.com/JustTuruu/SFtesting) репод `lab16/` хавтсаар хийсэн. Үүнээс болж:

- `main` нь Лаб 15-д тавьсан ruleset-ээр хамгаалагдсан байсан тул starter-ийг ч шууд push хийлгүй PR-аар ([#5](https://github.com/JustTuruu/SFtesting/pull/5)) оруулсан;
- шаардлагатай `build` check нь нэг job ([`.github/workflows/lab15-ci.yml`](../.github/workflows/lab15-ci.yml)) бөгөөд `lab15/`, `lab16/`-д `mvn -B verify`-г дараалан ажиллуулна;
- PR-ын дугаар репогийн түүхийн дагуу үргэлжилсэн.

| Лабын нэр | GitHub PR | Branch | Merge | CI |
|---|---|---|---|---|
| Starter | [#5](https://github.com/JustTuruu/SFtesting/pull/5) | `lab16/starter` | squash | ногоон |
| PR #1 — спецификацийн тест + засвар | [#6](https://github.com/JustTuruu/SFtesting/pull/6) | `feature/spec-tests` | merge commit (түүх хадгалагдана) | улаан ×3 → ногоон |
| PR #2 — mutation score | [#7](https://github.com/JustTuruu/SFtesting/pull/7) | `feature/mutation` | merge commit | ногоон |
| PR #3 — энэ тайлан | [#8](https://github.com/JustTuruu/SFtesting/pull/8) | `docs/lab16-report` | — | — |

## Алхам 1: Эхлэлийн байдал — «бүх зүйл ногоон, гэвч код алдаатай»

| Хэмжүүр | Утга | Файл |
|---|---|---|
| Тест | `Tests run: 8, Failures: 0` | `results/mvn-verify-start.txt` |
| Checkstyle | `You have 0 Checkstyle violations.` | `results/mvn-verify-start.txt` |
| Мөрийн хамралт | LINE_MISSED = 0, LINE_COVERED = 18 (100%); BRANCH 15/16 | `results/jacoco-start.csv` |
| PIT | `Generated 31 mutations Killed 23 (74%)` | `results/pit-start.txt` |

## Хэсэг 1: Тест дизайн

Бөглөсөн хүснэгт: [`test-design.md`](test-design.md). Үүнд 6 EP анги (E1–E6), finalPrice-ийн 7 анги (F1–F7), 9 BVA зааг (-1/0, 5/6, 17/18, 64/65, 120/121, groupSize 0/1 ба 9/10, weekend, нэмэгдэл+хөнгөлөлтийн дараалал), 28 тестийн төлөвлөгөө (T1–T28) орсон. Хүлээгдэх утга бүрийг зөвхөн Javadoc-оос гараар тооцсон.

Дизайн тестээс өмнө хийгдсэн нь `git log`-оос харагдана: PR #1-ийн эхний commit нь `8af604a docs: test design (EP/BVA tables) before tests`, тестүүд нь дараагийн `b1526b3` commit-д орсон.

## Хэсэг 2: Хамгаалагдсан main

Ruleset `protect-main` (Лаб 15-д үүсгэсэн, идэвхтэй) нь merge-ийг PR-аар хийлгэдэг (Required approvals = 0), `build` status check-ийг шаарддаг (strict / up to date), force push болон устгахыг хориглодог, bypass list хоосон. Шууд push хийхийг оролдоход гарсан гаралт (`results/direct-push-rejected.txt`):

```text
remote: error: GH013: Repository rule violations found for refs/heads/main.
remote: - Changes must be made through a pull request.
remote: - Required status check "build" is expected.
 ! [remote rejected] main -> main (push declined due to repository rule violations)
```

## Хэсэг 3: PR #1 — тестүүд алдааг илчилнэ

**PR:** [JustTuruu/SFtesting#6](https://github.com/JustTuruu/SFtesting/pull/6). Тестүүд нь 5 `@ParameterizedTest`: `basePriceAtBoundaries`, `basePriceOutOfRangeThrows`, `finalPriceMatchesSpec`, `finalPriceInvalidGroupThrows`, `finalPriceInvalidAgeThrows`. Starter-ийн 8 тест регресс болж хэвээр үлдсэн.

`mvn -B test` (`results/mvn-test-red.txt`): **`Tests run: 36, Failures: 10`**. Унасан 10 тест кодын **3 өөр байрлалд** хамаарна:

| Алдаа № | Мөр/код (засахаас өмнө) | Спецификаци юу гэдэг | Тест яаж барив (`results/mvn-test-red.txt`) | Төрөл |
|---|---|---|---|---|
| 1 | `TicketPricing.java:36` `if (age <= 6)` | 0–5 нас үнэгүй, **6**–17 нас 5000 | `basePriceAtBoundaries` age=6: `expected: <5000> but was: <0>`; `finalPriceMatchesSpec` T23 (6, false, 1): `expected: <5000> but was: <0>` | Зааг (off-by-one, 5/6) |
| 2 | `TicketPricing.java:42` `if (age > 65)` | **65**–120 нас 4000 | `basePriceAtBoundaries` age=65: `expected: <4000> but was: <10000>`; `finalPriceMatchesSpec` T24 (65, false, 1): `expected: <4000> but was: <10000>` | Зааг (off-by-one, 64/65) |
| 3 | `TicketPricing.java:55` `price = price + price / 20;` | weekend бол **20%** нэмэгдэл | `finalPriceMatchesSpec` T12: `expected: <12000> but was: <10500>`, T13: `<6000>`/`<5250>`, T14: `<4800>`/`<4200>`, T20: `<10200>`/`<8925>`, T21: `<5100>`/`<4462>`, T22: `<4080>`/`<3570>` | Тогтмол (20% биш 5%) |

Алдаа бүрийг зөвхөн `src/main`-ийг өөрчилсөн тусдаа commit-оор зассан. Commit бүрийн `build` check:

| Commit | Мессеж | Локал | CI `build` |
|---|---|---|---|
| `b1526b3` | `test: spec-based EP/BVA tests (red: 10 failures expose bugs)` | 10 унасан | ❌ [failure](https://github.com/JustTuruu/SFtesting/actions/runs/50455006695) |
| `7d47fd9` | `fix: bug #1 — basePrice 5/6 boundary …` | 8 унасан | ❌ [failure](https://github.com/JustTuruu/SFtesting/actions/runs/50455067543) |
| `1c21886` | `fix: bug #2 — basePrice 64/65 boundary …` | 6 унасан | ❌ [failure](https://github.com/JustTuruu/SFtesting/actions/runs/50455109011) |
| `8520963` | `fix: bug #3 — weekend surcharge is 20% …` | 0 унасан | ✅ [success](https://github.com/JustTuruu/SFtesting/actions/runs/50455159991) |
| `bd0c267` | `chore: results/mvn-verify-fixed.txt (all green)` | — | ✅ [success](https://github.com/JustTuruu/SFtesting/actions/runs/50455212186) |
| `f887e77` | `refactor: review — weekend surcharge written as percent` | — | ✅ [success](https://github.com/JustTuruu/SFtesting/actions/runs/50455354383) |

(Fix commit-уудын мессежид `/` тэмдэгт shell-ээс болж `\/` болж үлдсэн. Force push хориотой тул түүхийг засаагүй.)

`results/mvn-verify-fixed.txt`: `Tests run: 36, Failures: 0`, `You have 0 Checkstyle violations.`, `All coverage checks have been met.`, `BUILD SUCCESS`.

### Self-review (PR #1 дээрх inline сэтгэгдлүүд)

| Олдвор (мөр) | Checklist-ийн чиглэл | Хариу |
|---|---|---|
| `TicketPricing.java:55`: `price / 5` нь «20%» гэдгийг шууд хэлэхгүй, bug #3 яг энэ хэлбэрээс үүссэн | 3. Уншигдах байдал | **Зассан** (`f887e77`): `price * 120 / 100`, доорх `* 85 / 100`-тэй ижил хэлбэр. p ≥ 0 үед `p * 120 / 100 == p + p / 5` тул зан төлөв өөрчлөгдөөгүй |
| `TicketPricingTest.java:120`: «бүх тооцоо int» гэдэг ч бүхэл тоон таслалтыг шалгасан тест алга | 2. Тестүүд / 1. Зөв байдал | **Няцаасан**: хүчинтэй суурь үнэ {0, 4000, 5000, 10000} бүгд 5-д хуваагддаг тул ×1.2 ба ×0.85-ын бүх хослол бүхэл гардаг. Спецификацийн мужид таслалт үүсэх оролт байхгүй. Үнийн жагсаалт өөрчлөгдвөл энэ тест нэмэгдэх ёстой |
| `TicketPricingTest.java:98`: exception-ий мессежийг шалгахгүй байна | 2. Тестүүд | **Няцаасан**: спецификаци exception-ий зөвхөн төрлийг заадаг. Мессежийг assert хийвэл текст өөрчлөгдөх бүрт хуурамч улаан гарна (brittle) |

## Хэсэг 4: PR #2 — mutation score (PIT)

**PR:** [JustTuruu/SFtesting#7](https://github.com/JustTuruu/SFtesting/pull/7)

| Хэмжилт | Generated | Killed | Score | Файл |
|---|---:|---:|---:|---|
| Starter (8 тест, алдаатай код) | 31 | 23 | **74%** | `results/pit-start.txt` |
| PR #2-ийн өмнө (PR #1-ийн дараах main, 36 тест) | 31 | 31 | **100%** | `results/pit-before.txt` |
| PR #2-ийн дараа (37 тест, STRONGER) | 31 | 31 | **100%** | `results/pit-after.txt` |
| PR #2-ийн дараа, `-Dmutators=ALL` | 57 | 57 | **100%** | `results/pit-after-all-mutators.txt` |

**PR #1-ийн тестүүд алсан мутантууд.** PR #2-ийн өмнө амьд мутант үлдээгүй тул «2 амьд мутант алах» боломжгүй байсан. Starter-ийн 8 тест дээр PIT-ийг тусад нь ажиллуулахад (засварласан кодон дээр ч мөн адил) 8 мутант амьд үлдсэн. Тэдгээрийг PR #1-ийн зааг тестүүд дараах байдлаар алсан:

| Мөр | Мутант | Алсан тест (утга) |
|---|---|---|
| 33 | `age < 0` → `age <= 0` (ConditionalsBoundary) | `basePriceAtBoundaries` age=0 |
| 33 | `age > 120` → `age >= 120` (ConditionalsBoundary) | `basePriceAtBoundaries` age=120 |
| 33 | `age > 120` салааг `false` болгосон (RemoveConditional) | `basePriceOutOfRangeThrows` age=121 |
| 36 | `age <= 5` → `age < 5` | `basePriceAtBoundaries` age=5 |
| 39 | `age <= 17` → `age < 17` | `basePriceAtBoundaries` age=17 |
| 42 | `age >= 65` → `age > 65` | `basePriceAtBoundaries` age=65 |
| 55 | weekend тооцоонд хуваахыг үржүүлэхээр сольсон (Math) | `finalPriceMatchesSpec` T12 (12000 яг) |
| 57 | `groupSize >= 10`-ийг `true` болгосон (RemoveConditional) | `finalPriceMatchesSpec` T16 (groupSize 9 → 10000) |

Эндээс харахад starter-ийн 8 амьд мутантын 5 нь зааг мутант байсан. Тэд яг ангиудын заагийг тестлээгүй газрыг заажээ, тэр газарт нь 3 алдааны 2 нь нуугдаж байсан.

**PR #2-т хийсэн сайжруулалт:**

1. `finalPriceInvariantsForAllValidInputs` тест нь бүх хүчинтэй насыг (0–120), weekend-ийн хоёр утгыг, groupSize 1–12-ыг хослуулж (121 × 12 × 2 = 2904 тохиолдол) спецификацийн томьёо болон шинж чанаруудыг шалгана: үнэ сөрөг биш, амралтын өдөр энгийн өдрөөс хямд биш, бүлгийн үнэ ганцаарчилсанаас их биш. Нэмэлт даалгаврын (б) хувилбарыг random биш, бүрэн давталтаар хийсэн: оролтын муж жижиг тул бүх утгыг шалгах боломжтой.
2. `pom.xml`-д `mutationThreshold = 95` нэмсэн. Score 95%-иас доош унавал PIT-ийн ажиллагаа `BUILD FAILURE` болно, ингэснээр хүрсэн түвшин регрессээс хамгаалагдана.
3. Илүү өргөн `ALL` мутаторын олонлогоор (57 мутант) шалгахад ч амьд үлдэгч гараагүй.

## Дүгнэлт

Тест дизайны техник бүр тодорхой алдааг барьсан. BVA-ийн 5/6 ба 64/65 зааг утгууд хоёр off-by-one алдааг (bug #1, #2) илрүүлсэн. EP-ийн «weekend = true» ангийг хэмжээгээр нь шалгасан тест (T12–T14, T20–T22) буруу тогтмолыг (bug #3, 20%-ийн оронд 5%) илрүүлсэн. Starter-ийн 8 «ногоон» тест юу ч олоогүй. Учир нь тэд ангиудын дундаас (3, 12, 30, 70 нас) утга авдаг бөгөөд 5/6, 64/65 зааг дээр нуугдсан алдаанд хүрдэггүй. Амралтын өдрийн тест нь «үнэ нэмэгдсэн үү» гэдгийг л шалгадаг сул assert байсан тул 5% ч, 20% ч ялгаагүй давна. Мөрийн хамралт эхнээсээ 100% байсан ч энэ нь «мөр ажилласан» гэдгийг л хэлнэ, «зөв үр дүн гарсан» гэдгийг хэлэхгүй. Mutation score (74%) харин сул газрыг шууд зааж өгсөн: амьд 8 мутантын 5 нь яг алдаатай заагуудын хажуугийн зааг мутант байсан. PR #1-ийн дараа хамралт 100% хэвээр байхад mutation score 74%-иас 100% болсон. Тиймээс тестийн чанарыг хамралт биш, mutation score илүү үнэн хэмжинэ. Бодит ажилд би энэ урсгалыг ингэж хэрэглэнэ: шаардлагаас эхлээд EP/BVA хүснэгт гаргана, алдааг эхлээд улаан тестээр баримтжуулна, засварыг жижиг тусдаа commit-оор хийнэ, protected branch + CI-ээр түгжинэ, mutation score-ийг үе үе хэмжиж босго тавина. Хамгийн чухал сургамж нь хүлээгдэх үр дүнг кодоос биш, спецификациас тооцох явдал юм: кодоос тооцсон бол энэ гурван алдаа бүгд «зөв» гэж батлагдах байсан.

## Командууд

```bash
cd lab16
mvn -B clean verify                                          # 3 хаалга: checkstyle + тест + хамралт (80%)
mvn -B test-compile org.pitest:pitest-maven:mutationCoverage # PIT (threshold 95%), тайлан: target/pit-reports/index.html
```
