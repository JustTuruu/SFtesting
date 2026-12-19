package mn.edu.must.sqat;

/**
 * Лаб 15 — Энгийн тооны машин.
 *
 * <p>Эхлэлийн код: add, subtract бэлэн байгаа.
 * PR #1-ээр multiply, divide-ыг тесттэй нь хамт нэмнэ.</p>
 */
public final class Calculator {

    /** Хоёр тооны нийлбэр. */
    public int add(int a, int b) {
        return a + b;
    }

    /** Хоёр тооны ялгавар. */
    public int subtract(int a, int b) {
        return a - b;
    }

    /**
     * Хоёр тооны үржвэр.
     *
     * @throws ArithmeticException үр дүн int-д багтахгүй үед (чимээгүй эргэлдэхгүй)
     */
    public int multiply(int a, int b) {
        return Math.multiplyExact(a, b);
    }

    /**
     * Бүхэл тоон хуваалт: Java-гийн {@code /} шиг 0 руу тасалдаг (divide(-7, 2) == -3).
     *
     * @throws IllegalArgumentException b == 0 үед
     * @throws ArithmeticException divide(Integer.MIN_VALUE, -1) үед (int-д багтахгүй)
     */
    public int divide(int a, int b) {
        if (b == 0) {
            throw new IllegalArgumentException("0-д хуваах боломжгүй");
        }
        // Java 17-д Math.divideExact байхгүй (Java 18+), тиймээс ганц overflow-г гараар шалгана.
        if (a == Integer.MIN_VALUE && b == -1) {
            throw new ArithmeticException("int overflow");
        }
        return a / b;
    }

    /** a нь b-ийн хэдэн хувь вэ; b == 0 үед 0 буцаана. */
    public double percentOf(int a, int b) {
        if (b == 0) {
            return 0;
        }
        return a * 100.0 / b;
    }
}
