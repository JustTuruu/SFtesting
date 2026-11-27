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

Мөрийн дугаар [`ScholarshipCalculator.java`](src/main/java/mn/edu/must/sqat/ScholarshipCalculator.java)-ийнх. "Арга хэмжээ" баганад тухайн мутантыг аль засвар (B1 эсвэл B2) алсныг бичсэн (төлөвлөгөө — B хэсэгт гүйцэтгэнэ).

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

**Equivalent мутант олдсонгүй.** 46 мутант бүгд "тест дутуу" ангилалд орсон: мутант бүрийн хувьд ялгах оролт (дээрх "Арга хэмжээ" багана) олдсон. 28 мутант нь assertion сул (`replaced return value`, `replaced … check with false`, арифметик, switch) тул B1-ээр, 18 мутант нь зааг тест дутуу (`changed conditional boundary` болон зааг дээрх `… with true`) тул B2-оор алагдах ёстой. Энэ нь зааврын "boundary мутант → зааг тест дутуу, return value мутант → assertion сул" гэсэн дүрэмтэй таарч байна.
