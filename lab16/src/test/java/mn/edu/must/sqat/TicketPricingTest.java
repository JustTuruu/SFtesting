package mn.edu.must.sqat;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import org.junit.jupiter.params.provider.ValueSource;

/**
 * ЭХЛЭЛИЙН тестүүд — ангиудын ДУНДААС авсан "аюулгүй" утгууд.
 *
 * <p>Эдгээр бүгд ногоон. Гэхдээ Лаб 9, 11-ийн сургамжийг сана:
 * хамралт өндөр, тест ногоон байлаа гээд код зөв гэсэн үг БИШ.
 * Таны ажил: спецификациас ЗААГ утгын тестүүд нэмж зөрүүг илрүүлэх.</p>
 */
class TicketPricingTest {

    private final TicketPricing tp = new TicketPricing();

    @Test
    @DisplayName("basePrice: багачууд (3 нас) үнэгүй")
    void toddlerFree() {
        assertEquals(0, tp.basePrice(3));
    }

    @Test
    @DisplayName("basePrice: хүүхэд (12 нас) 5000")
    void childPrice() {
        assertEquals(5000, tp.basePrice(12));
    }

    @Test
    @DisplayName("basePrice: том хүн (30 нас) 10000")
    void adultPrice() {
        assertEquals(10000, tp.basePrice(30));
    }

    @Test
    @DisplayName("basePrice: ахмад (70 нас) 4000")
    void seniorPrice() {
        assertEquals(4000, tp.basePrice(70));
    }

    @Test
    @DisplayName("basePrice: сөрөг нас exception")
    void negativeAgeThrows() {
        assertThrows(IllegalArgumentException.class, () -> tp.basePrice(-1));
    }

    @Test
    @DisplayName("finalPrice: groupSize 0 exception")
    void zeroGroupThrows() {
        assertThrows(IllegalArgumentException.class, () -> tp.finalPrice(30, false, 0));
    }

    @Test
    @DisplayName("finalPrice: амралтын өдөр үнэ нэмэгддэг (СУЛ тест!)")
    void weekendCostsMore() {
        // Лаб 11-ийн 'сул assert'-ын жишээ: чиглэлийг л шалгаж байна, ХЭМЖЭЭГ биш.
        // Спецификаци яг хэд гэж хэлж байгааг тестээр шалгах нь ТАНЫ даалгавар.
        assertTrue(tp.finalPrice(30, true, 1) > tp.finalPrice(30, false, 1));
    }

    @Test
    @DisplayName("finalPrice: 10 хүний бүлэг, энгийн өдөр 8500")
    void groupDiscountWeekday() {
        assertEquals(8500, tp.finalPrice(30, false, 10));
    }

    // ---------------------------------------------------------------
    // Спецификацийн тестүүд (test-design.md, T1–T28). Хүлээгдэх утгууд
    // ЗӨВХӨН Javadoc-ийн спецификациас тооцогдсон.
    // ---------------------------------------------------------------

    @ParameterizedTest(name = "T2–T9: basePrice({0}) == {1}")
    @DisplayName("basePrice: ангиудын зааг утгууд (BVA)")
    @CsvSource({
        "0, 0",
        "5, 0",
        "6, 5000",
        "17, 5000",
        "18, 10000",
        "64, 10000",
        "65, 4000",
        "120, 4000"
    })
    void basePriceAtBoundaries(int age, int expected) {
        assertEquals(expected, tp.basePrice(age));
    }

    @ParameterizedTest(name = "T1, T10: basePrice({0}) -> IllegalArgumentException")
    @DisplayName("basePrice: хүчинтэй мужийн гаднах зааг")
    @ValueSource(ints = {-1, 121})
    void basePriceOutOfRangeThrows(int age) {
        assertThrows(IllegalArgumentException.class, () -> tp.basePrice(age));
    }

    @ParameterizedTest(name = "{0}: finalPrice({1}, {2}, {3}) == {4}")
    @DisplayName("finalPrice: weekend × groupSize × насны анги")
    @CsvSource({
        "T11, 30, false, 1, 10000",
        "T12, 30, true, 1, 12000",
        "T13, 12, true, 1, 6000",
        "T14, 70, true, 1, 4800",
        "T15, 3, true, 1, 0",
        "T16, 30, false, 9, 10000",
        "T17, 30, false, 10, 8500",
        "T18, 12, false, 10, 4250",
        "T19, 70, false, 10, 3400",
        "T20, 30, true, 10, 10200",
        "T21, 12, true, 10, 5100",
        "T22, 70, true, 10, 4080",
        "T23, 6, false, 1, 5000",
        "T24, 65, false, 1, 4000"
    })
    void finalPriceMatchesSpec(String id, int age, boolean weekend, int groupSize, int expected) {
        assertEquals(expected, tp.finalPrice(age, weekend, groupSize));
    }

    @ParameterizedTest(name = "T25, T26: finalPrice(30, false, {0}) -> IllegalArgumentException")
    @DisplayName("finalPrice: groupSize < 1")
    @ValueSource(ints = {0, -5})
    void finalPriceInvalidGroupThrows(int groupSize) {
        assertThrows(IllegalArgumentException.class, () -> tp.finalPrice(30, false, groupSize));
    }

    @ParameterizedTest(name = "T27, T28: finalPrice({0}, ...) -> IllegalArgumentException")
    @DisplayName("finalPrice: хүчингүй нас basePrice-аас дамжина")
    @ValueSource(ints = {-1, 121})
    void finalPriceInvalidAgeThrows(int age) {
        assertThrows(IllegalArgumentException.class, () -> tp.finalPrice(age, true, 10));
    }

    // ---------------------------------------------------------------
    // PR #2: спецификациас гаргасан шинж чанарууд (property) — бүх хүчинтэй
    // насыг (0–120) × weekend × groupSize (1–12) бүрэн давтаж шалгана.
    // ---------------------------------------------------------------

    @Test
    @DisplayName("finalPrice: спецификацийн шинж чанарууд бүх хүчинтэй оролтод биелнэ")
    void finalPriceInvariantsForAllValidInputs() {
        for (int age = 0; age <= 120; age++) {
            int base = tp.basePrice(age);
            for (int groupSize = 1; groupSize <= 12; groupSize++) {
                int weekday = tp.finalPrice(age, false, groupSize);
                int weekend = tp.finalPrice(age, true, groupSize);
                int surcharged = base * 120 / 100;
                int expectedWeekday = groupSize >= 10 ? base * 85 / 100 : base;
                int expectedWeekend = groupSize >= 10 ? surcharged * 85 / 100 : surcharged;
                String ctx = "age=" + age + ", groupSize=" + groupSize;
                assertEquals(expectedWeekday, weekday, ctx);
                assertEquals(expectedWeekend, weekend, ctx);
                assertTrue(weekday >= 0, "үнэ хэзээ ч сөрөг биш: " + ctx);
                assertTrue(weekend >= weekday, "амралтын өдөр хямд биш: " + ctx);
                assertTrue(tp.finalPrice(age, true, 10) <= tp.finalPrice(age, true, 1),
                        "бүлгийн үнэ ганцаарчилсанаас их биш: " + ctx);
            }
        }
    }
}
