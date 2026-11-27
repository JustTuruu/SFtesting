package mn.edu.must.sqat;

// ЛАБ 11-ийн ЭХЛЭЛИЙН тестийн багц.
// АНХААР: Энэ багц JaCoCo-гоор Line 100% (Branch 38/41) өгдөг —
// гэхдээ assertion-ууд нь ЗОРИУДААР СУЛ бичигдсэн.
// Таны даалгавар: PIT-ээр амьд үлдсэн мутантуудыг олж,
// тестүүдийг ХҮЧТЭЙ болгож mutation score-ийг өсгөх.

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;

import static org.junit.jupiter.api.Assertions.*;

class ScholarshipCalculatorTest {

    ScholarshipCalculator calc;

    @BeforeEach
    void setUp() { calc = new ScholarshipCalculator(); }

    // ---- letterGrade: бүх салааг дайрдаг, гэхдээ юу ч нарийн шалгадаггүй ----

    // B1: assertNotNull -> яг утгын assertEquals
    @Test
    void letterGrade_eachRange_returnsExactLetter() {
        assertEquals("A", calc.letterGrade(95));
        assertEquals("B", calc.letterGrade(85));
        assertEquals("C", calc.letterGrade(75));
        assertEquals("D", calc.letterGrade(65));
        assertEquals("F", calc.letterGrade(30));
    }

    @Test
    void letterGrade_invalidInputs_throw() {
        assertThrows(IllegalArgumentException.class, () -> calc.letterGrade(-1));
        assertThrows(IllegalArgumentException.class, () -> calc.letterGrade(101));
    }

    // B2: заг бүрийн хоёр талын утга + 0 ба 100
    @ParameterizedTest(name = "letterGrade({0}) = {1}")
    @CsvSource({
            "100,   A", "90,    A", "89.99, B",
            "80,    B", "79.99, C",
            "70,    C", "69.99, D",
            "60,    D", "59.99, F",
            "0,     F"
    })
    void letterGrade_boundaries_returnExactLetter(double score, String expected) {
        assertEquals(expected, calc.letterGrade(score));
    }

    // B2: 0 ба 100-гийн яг гадна талын утга
    @Test
    void letterGrade_justOutsideRange_throws() {
        assertThrows(IllegalArgumentException.class, () -> calc.letterGrade(-0.01));
        assertThrows(IllegalArgumentException.class, () -> calc.letterGrade(100.01));
    }

    // ---- gpa: давталт, switch-ийн бүх салаа — гэхдээ зөвхөн муж шалгана ----

    // B1: муж шалгах assertTrue -> яг утгын assertEquals
    @Test
    void gpa_mixedGrades_returnsExactAverage() {
        assertEquals(3.5, calc.gpa(new double[]{95, 85}), 1e-9);   // (4 + 3) / 2
        assertEquals(1.5, calc.gpa(new double[]{75, 65}), 1e-9);   // (2 + 1) / 2
        assertEquals(0.0, calc.gpa(new double[]{40}), 1e-9);       // F = 0
    }

    // B2: switch-ийн үсэг бүрийг тусад нь (A=4, B=3, C=2, D=1, F=0)
    @ParameterizedTest(name = "gpa([{0}]) = {1}")
    @CsvSource({"90, 4.0", "80, 3.0", "70, 2.0", "60, 1.0", "59.99, 0.0"})
    void gpa_singleGrade_returnsLetterPoints(double score, double expected) {
        assertEquals(expected, calc.gpa(new double[]{score}), 1e-9);
    }

    // B2: бүх үсэг нэг массивт — нийлбэр ба хуваалтыг хамт шалгана
    @Test
    void gpa_allLetters_returnsExactAverage() {
        assertEquals(2.0, calc.gpa(new double[]{95, 85, 75, 65, 40}), 1e-9); // 10 / 5
    }

    @Test
    void gpa_invalidInputs_throw() {
        assertThrows(IllegalArgumentException.class, () -> calc.gpa(null));
        assertThrows(IllegalArgumentException.class, () -> calc.gpa(new double[]{}));
    }

    // ---- scholarship: бүх дүрмийн салаа — гэхдээ зөвхөн муж шалгана ----

    // B1: муж шалгах assertTrue -> яг утгын assertEquals
    @Test
    void scholarship_eachRule_returnsExactPercent() {
        assertEquals(100, calc.scholarship(3.9, 16, false));
        assertEquals(70, calc.scholarship(3.5, 13, false));
        assertEquals(50, calc.scholarship(3.1, 5, false));
        assertEquals(0, calc.scholarship(2.0, 1, false));
        assertEquals(0, calc.scholarship(4.0, 20, true));
    }

    @Test
    void scholarship_invalidInputs_throw() {
        assertThrows(IllegalArgumentException.class, () -> calc.scholarship(4.1, 10, false));
        assertThrows(IllegalArgumentException.class, () -> calc.scholarship(3.0, -1, false));
    }

    // B2: 3.8/15, 3.4/12, 3.0 заг бүрийн хоёр тал + оролтын хязгаар (gpa 0 ба 4, credits 0)
    @ParameterizedTest(name = "scholarship({0}, {1}, false) = {2}")
    @CsvSource({
            "3.8,  15, 100", "3.79, 15, 70",  "3.8,  14, 70",
            "3.4,  12, 70",  "3.39, 12, 50",  "3.4,  11, 50",
            "3.0,  0,  50",  "2.99, 20, 0",
            "0.0,  0,  0",   "4.0,  0,  50",  "4.0,  15, 100"
    })
    void scholarship_boundaries_returnExactPercent(double gpa, int credits, int expected) {
        assertEquals(expected, calc.scholarship(gpa, credits, false));
    }

    // B2: зөрчилтэй бол бусад нөхцөлөөс үл хамааран 0
    @Test
    void scholarship_violation_alwaysZero() {
        assertEquals(0, calc.scholarship(3.9, 16, true));
        assertEquals(0, calc.scholarship(3.0, 0, true));
    }

    // B2: оролтын хязгаарын яг гадна тал
    @Test
    void scholarship_justOutsideInputRange_throws() {
        assertThrows(IllegalArgumentException.class, () -> calc.scholarship(-0.01, 10, false));
        assertThrows(IllegalArgumentException.class, () -> calc.scholarship(4.01, 10, false));
        assertThrows(IllegalArgumentException.class, () -> calc.scholarship(3.0, -1, false));
    }
}
