# Лаборатори №11 — Mutation testing: PIT-ээр тестийн чанараа хэмжих

**Хичээл:** F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест (2026)
**Оюутан:** О.Төрболд
**Оюутны код:** B232270090

```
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

`src/main` нь starter-ийн хувилбартайгаа яг ижил — лабын турш зөвхөн [`ScholarshipCalculatorTest.java`](src/test/java/mn/edu/must/sqat/ScholarshipCalculatorTest.java)-г өөрчилсөн.

## Эхний хэмжилт

```bash
mvn clean verify 2>&1 | tee results/mvn-verify-start.txt
cp target/site/jacoco/jacoco.csv results/jacoco-start.csv
mvn test-compile org.pitest:pitest-maven:mutationCoverage 2>&1 | tee results/pit-start.txt
```

**JaCoCo** ([`results/jacoco-start.csv`](results/jacoco-start.csv): `LINE_MISSED 0, LINE_COVERED 25, BRANCH_MISSED 3, BRANCH_COVERED 38`) — Line **100% (25/25)**, Branch **38/41 (92%)**; 6 тест бүгд ногоон ([`results/mvn-verify-start.txt`](results/mvn-verify-start.txt)).

![JaCoCo — starter багц: Line 25/25, Branch 38/41](screenshots/jacoco-start.png)

**PIT** ([`results/pit-start.txt`](results/pit-start.txt)):

```
>> Line Coverage (for mutated classes only): 25/25 (100%)
>> Generated 63 mutations Killed 17 (27%)
>> Mutations with no coverage 0. Test strength 27%
```

**Ажиглалт.** Line coverage 100% байхад mutation coverage ердөө 27% — мөр бүр ажилласан ч 63 мутантын 46 нь (73%) ямар ч тестийг унагаагүй. Энэ нь хамралт зөвхөн "код ажилласан уу" гэдгийг хэмждэг бол mutation score "код буруу болоход тест үүнийг анзаарах уу" гэдгийг хэмждэгийг харуулна. Starter-ийн `assertNotNull`, `assertTrue(0 <= x <= 4)` зэрэг сул assertion-ууд кодыг бүрэн дайрч өнгөрсөн ч үр дүнг нь бараг шалгаагүй.

## Хэсэг A — Амьд мутантуудын ангилал (starter, 46 SURVIVED)

Мөрийн дугаар [`ScholarshipCalculator.java`](src/main/java/mn/edu/must/sqat/ScholarshipCalculator.java)-ийнх. "Арга хэмжээ" баганад тухайн мутантыг аль засвар (B1 эсвэл B2) алсныг бичсэн — [`results/pit-B1.txt`](results/pit-B1.txt)-ийн 18 амьд мутант яг "B2" гэж тэмдэглэсэн мөрүүд.

| Мөр | Код | Мутаци (PIT-ийн тайлбар) | Тоо | Ангилал | Үндэслэл | Арга хэмжээ |
| --- | --- | --- | --- | --- | --- | --- |
| 20 | `score < 0 \|\| score > 100` | changed conditional boundary (`<`→`<=`, `>`→`>=`) | 2 | Тест дутуу | 0 нь "F", 100 нь "A" байх ёстой бол мутант дээр exception шидэх тул зан төлөв өөрчлөгддөг. | B2: `letterGrade(0)="F"`, `letterGrade(100)="A"` |
| 23 | `score >= 90` → "A" | changed conditional boundary | 1 | Тест дутуу | 90 оноо "A" биш "B" болох тул зан төлөв өөрчлөгддөг; 90 гэсэн зааг тест байгаагүй. | B2: 90→A, 89.99→B |
| 23 | 〃 | replaced comparison check with false / true | 2 | Тест дутуу | 95 нь "A" биш "B" (false) эсвэл бүх оноо "A" (true) болох тул зан төлөв өөрчлөгддөг; `assertNotNull` ялгаагүй. | B1: `assertEquals("A", letterGrade(95))` |
| 23 | 〃 | replaced return value with "" | 1 | Тест дутуу | `""` ч null биш тул `assertNotNull` давсан — assertion сул. | B1 |
| 24 | `score >= 80` → "B" | changed conditional boundary | 1 | Тест дутуу | 80 оноо "C" болох тул зан төлөв өөрчлөгддөг. | B2: 80→B, 79.99→C |
| 24 | 〃 | replaced comparison check with false / true; replaced return value with "" | 3 | Тест дутуу | 85-ын үр дүн "C"/"" болж өөрчлөгддөг ч `assertNotNull` барихгүй. | B1 |
| 25 | `score >= 70` → "C" | changed conditional boundary | 1 | Тест дутуу | 70 оноо "D" болох тул зан төлөв өөрчлөгддөг. | B2: 70→C, 69.99→D |
| 25 | 〃 | replaced comparison check with false / true; replaced return value with "" | 3 | Тест дутуу | 75-ын үр дүн өөрчлөгддөг ч сул assertion барихгүй. | B1 |
| 26 | `score >= 60` → "D" | changed conditional boundary | 1 | Тест дутуу | 60 оноо "F" болох тул зан төлөв өөрчлөгддөг. | B2: 60→D, 59.99→F |
| 26 | 〃 | replaced comparison check with false / true; replaced return value with "" | 3 | Тест дутуу | 65-ын үр дүн өөрчлөгддөг ч сул assertion барихгүй. | B1 |
| 27 | `return "F"` | replaced return value with "" | 1 | Тест дутуу | F-ийн оронд `""` буцаадаг болох ч `assertNotNull` давдаг. | B1: `assertEquals("F", letterGrade(30))` |
| 36 | `switch (letterGrade(s))` | Changed switch default to be first case | 1 | Тест дутуу | Эхний case default руу шилжиж голч буурдаг ч 0-4 муж дотор үлдэх тул `assertTrue` барихгүй. | B1: `gpa({95,85}) = 3.5` |
| 38 | `case "B": total += 3` | Replaced double addition with subtraction | 1 | Тест дутуу | `{95,85}`-ын голч 3.5 биш 0.5 болдог ч муж дотор. | B1 |
| 40 | `case "D": total += 1` | Replaced double addition with subtraction | 1 | Тест дутуу | `{75,65}`-ын голч 1.5 биш 0.5 болдог ч муж дотор. | B1: `gpa({75,65}) = 1.5` |
| 44 | `return total / scores.length` | replaced double return with 0.0d | 1 | Тест дутуу | 0.0 нь 0-4 муж дотор тул `assertTrue` давдаг. | B1 |
| 48 | `gpa < 0 \|\| gpa > 4 \|\| credits < 0` | changed conditional boundary | 2 | Тест дутуу | gpa 0/4 эсвэл credits 0 хүчинтэй оролт exception шиддэг болох тул зан төлөв өөрчлөгддөг. | B2: `(0.0, 0)`, `(4.0, 0)`, `(4.0, 15)` |
| 48 | 〃 | replaced comparison check with true | 1 | Тест дутуу | Хязгаарын шалгалтын нэг нь алга болоход хязгаарын яг гаднах оролт exception шидэхээ больдог; тийм тест байгаагүй. | B2: `scholarship(-0.01, …)`, `(4.01, …)` |
| 51 | `if (hasViolation) return 0` | replaced equality check with false / true | 2 | Тест дутуу | Зөрчилтэй оюутан 100%, эсвэл зөрчилгүй бүх оюутан 0% авдаг болох ч 0-100 муж дотор. | B1: `scholarship(4.0, 20, true) = 0`, `(3.9, 16, false) = 100` |
| 52 | `gpa >= 3.8 && credits >= 15` | changed conditional boundary | 2 | Тест дутуу | 3.8/15 яг заагт 100 биш 70 болох тул зан төлөв өөрчлөгддөг. | B2: `(3.8, 15) = 100` |
| 52 | 〃 | replaced comparison check with false | 2 | Тест дутуу | 3.9/16 оюутан 100 биш 70 авдаг болох ч муж дотор. | B1: `(3.9, 16) = 100` |
| 52 | 〃 | replaced comparison check with true | 2 | Тест дутуу | Нэг нөхцөл нь үргэлж үнэн болоход 3.79/15 эсвэл 3.8/14 оюутан 100 авна; тийм оролт байгаагүй. | B2: `(3.79, 15) = 70`, `(3.8, 14) = 70` |
| 52 | `return 100` | replaced int return with 0 | 1 | Тест дутуу | 0 нь 0-100 муж дотор. | B1 |
| 53 | `gpa >= 3.4 && credits >= 12` | changed conditional boundary | 2 | Тест дутуу | 3.4/12 заагт 70 биш 50 болдог. | B2: `(3.4, 12) = 70` |
| 53 | 〃 | replaced comparison check with false | 2 | Тест дутуу | 3.5/13 оюутан 70 биш 50 авдаг ч муж дотор. | B1: `(3.5, 13) = 70` |
| 53 | 〃 | replaced comparison check with true | 2 | Тест дутуу | 3.39/12 эсвэл 3.4/11 оюутан 70 авна; тийм оролт байгаагүй. | B2: `(3.39, 12) = 50`, `(3.4, 11) = 50` |
| 53 | `return 70` | replaced int return with 0 | 1 | Тест дутуу | 0 нь муж дотор. | B1 |
| 54 | `gpa >= 3.0` | changed conditional boundary | 1 | Тест дутуу | 3.0 голчтой оюутан 50 биш 0 авдаг болно. | B2: `(3.0, 0) = 50`, `(2.99, 20) = 0` |
| 54 | 〃 | replaced comparison check with false / true; replaced int return with 0 | 3 | Тест дутуу | 3.1 → 0 эсвэл 2.0 → 50 болох ч муж дотор. | B1: `(3.1, 5) = 50`, `(2.0, 1) = 0` |
| | | | **46** | | | |

**Equivalent мутант олдсонгүй.** 46 мутант бүгд "тест дутуу" ангилалд орсон — B2-ийн дараа 63/63 бүгд үхсэн нь энэ ангиллыг баталж байна. Үүнд 28 мутант (assertion сул: `replaced return value`, `replaced … check with false`, арифметик, switch) B1-ээр, 18 мутант (`changed conditional boundary` болон зааг дээрх `… with true`) B2-ээр үхсэн. Энэ нь зааврын "boundary мутант → зааг тест дутуу, return value мутант → assertion сул" гэсэн дүрэмтэй таарч байна.

## Хэсэг B — Тестүүдээ хүчтэй болгох

| Хэмжилт | Тест | Mutation Coverage | Test Strength | Нотолгоо |
| --- | --- | --- | --- | --- |
| Эхлэл | 6 тест, сул assertion | **17/63 (27%)** | 27% | [`results/pit-start.txt`](results/pit-start.txt) |
| B1 — яг утгын assertion | 6 тест (оролт хэвээр) | **45/63 (71%)** | 71% | [`results/pit-B1.txt`](results/pit-B1.txt) |
| B2 — зааг утгын тест | 36 тест (13 метод, 3 нь параметржүүлсэн) | **63/63 (100%)** | 100% | [`results/pit-B2.txt`](results/pit-B2.txt) |

Line coverage гурван хэмжилтэд бүгд 25/25 (100%) — хамралт огт өөрчлөгдөөгүй байхад mutation score 27% → 71% → 100% болсон.

**B1** — оролтуудыг хэвээр үлдээж зөвхөн assertion-уудыг солисон: `assertNotNull(letterGrade(95))` → `assertEquals("A", …)`, `assertTrue(g1 >= 0 && g1 <= 4)` → `assertEquals(3.5, gpa({95,85}), 1e-9)`, `assertTrue(s1 >= 0 && s1 <= 100)` → `assertEquals(100, scholarship(3.9, 16, false))`. Шинэ тест нэмэлгүйгээр 28 мутант нэмж үхсэн.

**B2** — нэмсэн тестүүд:
- `letterGrade_boundaries_returnExactLetter` — 100, 90/89.99, 80/79.99, 70/69.99, 60/59.99, 0 (10 мөр);
- `letterGrade_justOutsideRange_throws` — −0.01, 100.01;
- `gpa_singleGrade_returnsLetterPoints` — switch-ийн A/B/C/D/F үсэг тус бүр (5 мөр);
- `gpa_allLetters_returnsExactAverage` — `{95,85,75,65,40}` → 2.0;
- `scholarship_boundaries_returnExactPercent` — 3.8/15, 3.79/15, 3.8/14, 3.4/12, 3.39/12, 3.4/11, 3.0/0, 2.99/20, 0.0/0, 4.0/0, 4.0/15 (11 мөр);
- `scholarship_violation_alwaysZero`, `scholarship_justOutsideInputRange_throws` (−0.01, 4.01, credits −1).

Эцсийн [`results/pit-B2.txt`](results/pit-B2.txt):

```
>> Line Coverage (for mutated classes only): 25/25 (100%)
>> Generated 63 mutations Killed 63 (100%)
>> Mutations with no coverage 0. Test strength 100%
```

![PIT — эцсийн тайлан: Mutation Coverage 63/63](screenshots/pit-final.png)

Зорилт (≥ 85%) биелсэн; equivalent мутант үлдээгүй тул Test Strength мөн 100%.

## Хэсэг C — Гараар нэг мутант

`scholarship()`-ийн 52-р мөрийг `if (gpa >= 3.8 && credits >= 15)` → `if (gpa > 3.8 && credits >= 15)` болгож гараар өөрчлөөд `mvn test 2>&1 | tee results/mvn-test-manual-mutant.txt` ажиллуулсан ([`results/mvn-test-manual-mutant.txt`](results/mvn-test-manual-mutant.txt)):

```
[ERROR] mn.edu.must.sqat.ScholarshipCalculatorTest.scholarship_boundaries_returnExactPercent(double, int, int)[1] -- Time elapsed: 0.002 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <100> but was: <70>
[ERROR] Tests run: 36, Failures: 1, Errors: 0, Skipped: 0
[INFO] BUILD FAILURE
```

Унасан тест нь `scholarship_boundaries_returnExactPercent` — `@CsvSource`-ийн эхний мөр `3.8, 15, 100`: яг заагийн оюутан мутант дээр 100 биш 70 авсан. Дараа нь `src/main`-ийг буцааж сэргээсэн; мутацитай код commit-д ороогүй.

**Өөрийн equivalent мутант.** `letterGrade()`-ийн 23-р мөрийг `if (score >= 90) return "A";` → `if (score >= 90 && score <= 100) return "A";` болгосон — 36 тест бүгд ногоон (`Tests run: 36, Failures: 0`). Энэ мөрөнд хүрэхийн өмнө 20-р мөрийн хамгаалалт `score > 100` бүх утгыг exception-оор аль хэдийн хаадаг тул нэмсэн `score <= 100` нөхцөл үргэлж үнэн бөгөөд ямар ч оролтод зан төлөв өөрчлөгддөггүй. Ялгах оролт огт байхгүй учир ямар ч тест энэ мутантыг барьж чадахгүй — энэ нь тест дутуу биш, жинхэнэ equivalent мутант.

## Дүгнэлт

Энэ лабад Line coverage эхнээсээ эцэс хүртэл 100% (25/25) хэвээр байхад mutation score 27% → 71% → 100% болж өссөн нь хамралт ба тестийн чанар хоёр өөр зүйл гэдгийг тоогоор харуулсан. Хамралт зөвхөн аль мөр, аль салаа ажилласныг хэмждэг бөгөөд үр дүнг нь шалгасан эсэхийг огт хардаггүй; mutation score харин кодыг жижиг алдаагаар эвдээд тест үүнийг анзаарч байгаа эсэхийг хэмждэг тул assertion-ы хүчийг шууд үнэлдэг. Сул assertion (`assertNotNull`, муж шалгах `assertTrue`) нь 28 мутантыг амьд үлдээсэн бол зааг утгын тест байхгүй нь 18 boundary мутантыг амьд үлдээсэн — эдгээр хоёр төрлийн цоорхойг хамралт огт харуулаагүй. Equivalent мутант ховор: энэ лабын 63 мутант бүгд үхэх боломжтой байсан тул амьд үлдсэн мутантыг "equivalent" гэж хурдан дүгнэхээсээ өмнө үнэхээр ялгах оролт байхгүйг батлах ёстой, харин C хэсэгт өөрөө зохиосон equivalent мутантыг ямар ч тест барьж чадахгүй. AI-гаар тест бичүүлбэл тест ногоон болж, хамралт өндөр гарах нь амархан ч, энэ нь assertion хүчтэй, зааг утга бүрэн гэсэн үг биш — яг starter-ийн багц шиг Line 100% байхад mutation score 27% байж болно. Тестийг хүн бичсэн ч, AI бичсэн ч mutation score нь кодыг бодитоор эвдэж үзэж шалгадаг тул бичсэн хүний чадвар, итгэлээс үл хамаарсан объектив хэмжүүр болдог. Иймээс AI-ийн бичсэн тестийг "ногоон байна" гэж хүлээж авахгүйгээр PIT-ийг өөрөө ажиллуулж, амьд мутант бүрийг "тест дутуу" эсвэл "equivalent" гэж ангилж, B1/B2-т хийснээр assertion-ыг яг утгын болгож, зааг утгын тест нэмдэг байх ёстой.
