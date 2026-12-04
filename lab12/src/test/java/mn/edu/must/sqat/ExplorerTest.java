package mn.edu.must.sqat;

import static org.junit.jupiter.api.Assertions.assertEquals;

import java.util.ArrayList;
import java.util.List;

import org.junit.jupiter.api.Test;

/**
 * Хэсэг C: мини bounded model checker.
 * Гүн 0..5 хүртэлх 4 event-ийн БҮХ дарааллыг, эхний бохь {0, 1, 3} дээр
 * гүнийг өсгөж (iterative deepening) ажиллуулж I1-I3 инвариантыг шалгана.
 */
class ExplorerTest {

    static final String[] EVENTS = {"insertCoin", "ejectCoin", "turnCrank", "refill(2)"};
    static final int[] INITIAL = {0, 1, 3};
    static final int MAX_DEPTH = 5;

    static void apply(GumballMachine m, int e) {
        switch (e) {
            case 0 -> m.insertCoin();
            case 1 -> m.ejectCoin();
            case 2 -> m.turnCrank();
            case 3 -> m.refill(2);
            default -> throw new IllegalArgumentException();
        }
    }

    /** Зөрчигдсөн инвариантын нэр, эсвэл бүгд хадгалагдсан бол null. */
    static String violated(GumballMachine m) {
        if (!(m.getGumballs() >= 0)) return "I1 (gumballs >= 0)";
        if ((m.getState() == GumballMachine.State.SOLD_OUT) != (m.getGumballs() == 0))
            return "I2 (state==SOLD_OUT <=> gumballs==0)";
        if (m.hasCoin() != (m.getState() == GumballMachine.State.READY))
            return "I3 (hasCoin <=> state==READY)";
        return null;
    }

    static String describe(int init, int[] seq, GumballMachine m, String inv) {
        List<String> names = new ArrayList<>();
        for (int e : seq) names.add(EVENTS[e]);
        return "эхний бохь=" + init + ", дараалал=" + names + " (урт " + seq.length + ")"
                + " -> state=" + m.getState() + ", hasCoin=" + m.hasCoin()
                + ", gumballs=" + m.getGumballs() + " :: зөрчигдсөн " + inv;
    }

    @Test
    void allSequencesUpToDepth5_keepInvariants() {
        int checked = 0, nonEmpty = 0, violations = 0;
        String shortest = null;

        for (int depth = 0; depth <= MAX_DEPTH; depth++) {
            int perDepth = 0, perDepthViol = 0;
            int combos = (int) Math.pow(EVENTS.length, depth);
            for (int init : INITIAL) {
                for (int code = 0; code < combos; code++) {
                    int[] seq = new int[depth];           // code-ийг 4-тын тооллын цифр болгож задална
                    for (int i = depth - 1, c = code; i >= 0; i--, c /= EVENTS.length) seq[i] = c % EVENTS.length;

                    GumballMachine m = new GumballMachine(init);
                    for (int e : seq) apply(m, e);
                    checked++;
                    perDepth++;
                    if (depth > 0) nonEmpty++;

                    String inv = violated(m);
                    if (inv != null) {
                        violations++;
                        perDepthViol++;
                        if (shortest == null) shortest = describe(init, seq, m, inv);
                    }
                }
            }
            System.out.printf("гүн %d: %d дараалал шалгав, зөрчилтэй %d%n", depth, perDepth, perDepthViol);
        }

        System.out.println("НИЙТ шалгасан дараалал (хоосныг оруулбал): " + checked);
        System.out.println("НИЙТ шалгасан дараалал (хоосон биш):      " + nonEmpty);
        System.out.println("Зөрчилтэй дараалал:                       " + violations);
        System.out.println(shortest == null
                ? "Гүн " + MAX_DEPTH + " хүртэл зөрчилгүй."
                : "ХАМГИЙН БОГИНО СӨРӨГ ЖИШЭЭ: " + shortest);

        assertEquals(4095, checked, "бүх дарааллыг шалгаагүй");
        assertEquals(0, violations, "инвариант зөрчигдсөн: " + shortest);
    }
}
