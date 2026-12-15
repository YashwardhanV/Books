package field;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class DeskTest {
    @Test void permit() {
        String result = Loop.run(
            s -> s.startsWith("Find") ? "LOOKUP" : "SHOW",
            q -> "R4");
        assertEquals("R4 | 14 days from delivery",result);

    }

    @Test void missing() {
        assertEquals("refer", Loop.run(s -> "LOOKUP", q -> ""));
    }

    @Test void refuseEarly() {
        assertEquals("refer", Loop.run(s -> "SHOW", q -> fail()));
    }

    @Test void loopStops() {
        assertEquals("refer", Loop.run(s -> "LOOKUP", q -> "R4"));
    }

    @Test void toolBudget() {
        var tools = new Desk.DeskTools(new Desk.Budget(1));
        assertEquals("West",tools.region());
        assertThrows(IllegalStateException.class,tools::region);
    }

    @Test void printedExample() {
        var buffer = new java.io.ByteArrayOutputStream();
        var old = System.out;
        try {
            System.setOut(new java.io.PrintStream(buffer));
            Loop.main(new String[0]);
        } finally {
            System.setOut(old);
        }
        assertEquals("R4 | 14 days from delivery\nrefer\n",
            buffer.toString().replace("\r",""));
    }
}
