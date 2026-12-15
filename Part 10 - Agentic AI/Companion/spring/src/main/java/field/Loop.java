package field;

import java.util.function.Function;

public class Loop {
    static String run(Function<String,String> propose,
                      Function<String,String> read) {
        String state = "Find West R4. Return LOOKUP or REFER.";
        for (int i = 0; i < 2; i++) {
            String action = propose.apply(state);
            if ("LOOKUP".equals(action) && i == 0) {
                String observed = read.apply("West R4");
                if (!"R4".equals(observed)) {
                    return "refer";
                }
                state = "R4 found. Reply SHOW or REFER.";
            } else if ("SHOW".equals(action) && i == 1) {
                return "R4 | 14 days from delivery";
            } else {
                return "refer";
            }
        }
        return "refer";
    }

    public static void main(String[] args) {
        String result = run(
            s -> s.startsWith("Find") ? "LOOKUP" : "SHOW",
            q -> "R4");
        System.out.println(result);
        System.out.println(run(s -> "SHOW", q -> "R4"));
    }
}
