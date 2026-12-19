# Лаб 16 — Тест дизайны хүснэгт (Хэсэг 1)

Тест БИЧИХЭЭС ӨМНӨ энэ хүснэгтийг бөглөв. Спецификаци — `TicketPricing.java`-гийн Javadoc.
Хүлээгдэх үр дүн бүрийг **зөвхөн спецификациас** гараар тооцсон; кодын одоогийн зан төлөвийг «үнэн» гэж аваагүй.

Спецификацийн товч:

- `basePrice(age)`: `age < 0` эсвэл `age > 120` → `IllegalArgumentException`; 0–5 → 0; 6–17 → 5000; 18–64 → 10000; 65–120 → 4000.
- `finalPrice(age, weekend, groupSize)`: `groupSize < 1` → `IllegalArgumentException`; суурь = `basePrice(age)`; weekend бол **+20%**; `groupSize >= 10` бол нэмэгдлийн **дараах** үнээс **−15%**; бүх тооцоо `int`.

Тооцоонд хэрэглэх үнүүд (бүгд бүхлээр хуваагдана, бутархай үүсэхгүй):

| Суурь | +20% (weekend) | −15% (бүлэг, энгийн өдөр) | +20% → −15% (бүлэг, weekend) |
|------:|------:|------:|------:|
| 0 | 0 | 0 | 0 |
| 5000 | 6000 | 4250 | 5100 |
| 10000 | 12000 | 8500 | 10200 |
| 4000 | 4800 | 3400 | 4080 |

## 1. Equivalence partitioning — ангиуд

`basePrice(age)`-ийн оролтын огторгуй:

| № | Анги | Муж | Хүлээгдэх үр дүн |
|---|------|-----|------------------|
| E1 | Хүчингүй доод | age < 0 | IllegalArgumentException |
| E2 | Багачууд | 0 <= age <= 5 | 0 |
| E3 | Хүүхэд | 6 <= age <= 17 | 5000 |
| E4 | Том хүн | 18 <= age <= 64 | 10000 |
| E5 | Ахмад | 65 <= age <= 120 | 4000 |
| E6 | Хүчингүй дээд | age > 120 | IllegalArgumentException |

`finalPrice`-ийн нэмэлт хэмжигдэхүүнүүд (weekend, groupSize):

| № | Анги | Муж/утга | Хүлээгдэх нөлөө |
|---|------|----------|-----------------|
| F1 | Энгийн өдөр | weekend = false | Суурь үнэ өөрчлөгдөхгүй |
| F2 | Амралтын өдөр | weekend = true | Суурь үнэ × 1.2 (+20%) |
| F3 | Хүчингүй бүлэг | groupSize < 1 | IllegalArgumentException |
| F4 | Ганц/жижиг бүлэг | 1 <= groupSize <= 9 | Хөнгөлөлтгүй |
| F5 | Том бүлэг | groupSize >= 10 | (нэмэгдлийн дараах үнэ) × 0.85 (−15%) |
| F6 | Хослол | weekend = true ба groupSize >= 10 | Эхлээд +20%, дараа нь −15% (спецификаци дарааллыг тодорхой заасан; бүхэл тоон тооцоонд дараалал үр дүнд нөлөөлж болно) |
| F7 | Хүчингүй нас finalPrice-д | age ∉ [0, 120] | basePrice-ийн IllegalArgumentException дамжина |

## 2. Boundary value analysis — зааг утгууд

| Зааг | Тестлэх утгууд | Яагаад |
|------|----------------|--------|
| E1/E2: -1 / 0 | -1, 0 | Хүчингүй ↔ багачуудын зааг (0 хүчинтэй эсэх) |
| E2/E3: 5 / 6 | 5, 6 | Багачууд (0) ↔ хүүхэд (5000); `<= 5`-ыг `<= 6` гэж андуурах off-by-one |
| E3/E4: 17 / 18 | 17, 18 | Хүүхэд (5000) ↔ том хүн (10000) |
| E4/E5: 64 / 65 | 64, 65 | Том хүн (10000) ↔ ахмад (4000); `>= 65`-ыг `> 65` гэж андуурах off-by-one |
| E5/E6: 120 / 121 | 120, 121 | Ахмад ↔ хүчингүй дээд (120 хүчинтэй эсэх) |
| F3/F4: groupSize 0 / 1 | 0, 1 | Хүчингүй ↔ хамгийн жижиг хүчинтэй бүлэг |
| F4/F5: groupSize 9 / 10 | 9, 10 | Хөнгөлөлтгүй ↔ хөнгөлөлттэй; `>= 10`-ыг `> 10` гэж андуурах |
| F1/F2: weekend false / true | false, true | Boolean-ийн хоёр утга; нэмэгдлийн ХЭМЖЭЭ (20%) яг таарч буйг шалгах |
| F6: weekend + groupSize 10 | (30, true, 10) | Нэмэгдэл ба хөнгөлөлтийн ДАРААЛАЛ: 10000 → 12000 → 10200 |

## 3. Тестийн төлөвлөгөө

Мөр бүр нэг JUnit тест (эсвэл `@ParameterizedTest`-ийн нэг мөр) болно:

| ID | Дуудлага | Хүлээгдэх үр дүн | EP/BVA эх |
|----|----------|------------------|-----------|
| T1 | basePrice(-1) | IllegalArgumentException | E1, зааг -1/0 |
| T2 | basePrice(0) | 0 | E2 доод зааг |
| T3 | basePrice(5) | 0 | E2 дээд зааг |
| T4 | basePrice(6) | 5000 | E3 доод зааг |
| T5 | basePrice(17) | 5000 | E3 дээд зааг |
| T6 | basePrice(18) | 10000 | E4 доод зааг |
| T7 | basePrice(64) | 10000 | E4 дээд зааг |
| T8 | basePrice(65) | 4000 | E5 доод зааг |
| T9 | basePrice(120) | 4000 | E5 дээд зааг |
| T10 | basePrice(121) | IllegalArgumentException | E6, зааг 120/121 |
| T11 | finalPrice(30, false, 1) | 10000 | F1 + F4 (groupSize доод зааг 1) |
| T12 | finalPrice(30, true, 1) | 12000 | F2 — нэмэгдлийн яг хэмжээ |
| T13 | finalPrice(12, true, 1) | 6000 | F2 × E3 |
| T14 | finalPrice(70, true, 1) | 4800 | F2 × E5 |
| T15 | finalPrice(3, true, 1) | 0 | F2 × E2 (0-ийн 20% = 0) |
| T16 | finalPrice(30, false, 9) | 10000 | F4 дээд зааг 9 |
| T17 | finalPrice(30, false, 10) | 8500 | F5 доод зааг 10 |
| T18 | finalPrice(12, false, 10) | 4250 | F5 × E3 |
| T19 | finalPrice(70, false, 10) | 3400 | F5 × E5 |
| T20 | finalPrice(30, true, 10) | 10200 | F6 — +20% дараа −15% |
| T21 | finalPrice(12, true, 10) | 5100 | F6 × E3 |
| T22 | finalPrice(70, true, 10) | 4080 | F6 × E5 |
| T23 | finalPrice(6, false, 1) | 5000 | E3 доод зааг finalPrice-аар дамжин |
| T24 | finalPrice(65, false, 1) | 4000 | E5 доод зааг finalPrice-аар дамжин |
| T25 | finalPrice(30, false, 0) | IllegalArgumentException | F3, зааг 0/1 |
| T26 | finalPrice(30, false, -5) | IllegalArgumentException | F3 дотоод утга |
| T27 | finalPrice(-1, false, 1) | IllegalArgumentException | F7 |
| T28 | finalPrice(121, true, 10) | IllegalArgumentException | F7 |

Тайлбар: T1–T10 нь `basePriceAtBoundaries` / `basePriceOutOfRangeThrows` гэсэн хоёр `@ParameterizedTest`, T11–T24 нь `finalPriceMatchesSpec` нэг `@ParameterizedTest @CsvSource` болно. Starter-ийн 8 тестийг регресс болгон хэвээр үлдээнэ.

АНХААР: хүлээгдэх үр дүнг СПЕЦИФИКАЦИАС тооцсон — кодоос БИШ.
Код спецификациас зөрвөл тест улаан гарна — энэ бол алдаа олдлоо гэсэн үг (Лаб 14-ийн сургамж).
