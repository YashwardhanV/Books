package field;

import java.util.Arrays;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import org.springframework.ai.document.Document;
import org.springframework.core.env.Environment;
import org.springframework.ai.chat.client.ChatClient;
import org.springframework.ai.chat.client.advisor.MessageChatMemoryAdvisor;
import org.springframework.ai.chat.memory.ChatMemory;
import org.springframework.ai.chat.memory.ChatMemoryRepository;
import org.springframework.ai.chat.memory.MessageWindowChatMemory;
import org.springframework.ai.tool.ToolCallback;
import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.annotation.Tool;
import org.springframework.ai.vectorstore.SearchRequest;
import org.springframework.ai.vectorstore.VectorStore;
import org.springframework.beans.factory.ObjectProvider;
import org.springframework.boot.CommandLineRunner;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;

@SpringBootApplication
public class Desk {
    public static void main(String[] args) {
        SpringApplication.run(Desk.class, args);
    }

    static final class Budget {
        private int remaining;
        Budget(int n) { remaining = n; }
        synchronized void spend() {
            if (remaining <= 0) throw new IllegalStateException("stop");
            remaining--;
        }
    }

    // A single local demonstration tool with a per-run budget.
    static class DeskTools {
        private final Budget budget;
        DeskTools(Budget budget) { this.budget = budget; }
        @Tool(description = "Return the synthetic region code")
        public String region() {
            budget.spend();
            return "West";
        }
    }

    @Bean
    CommandLineRunner demo(ChatClient.Builder builder,
                           ChatMemoryRepository repository,
                           VectorStore store, Environment env,
                           ObjectProvider<ToolCallbackProvider> providers) {
        return args -> {
            if (env.matchesProfiles("seed")) {
                var card = new Document("West R4 | 14 days from delivery",
                    Map.of("tenant","demo","code","R4"));
                store.add(List.of(card));
                System.out.println("Seeded one synthetic record");
                return;
            }
            ChatMemory memory = MessageWindowChatMemory.builder()
                .chatMemoryRepository(repository).maxMessages(6).build();
            ChatClient client = builder.defaultAdvisors(
                MessageChatMemoryAdvisor.builder(memory).build()).build();
            String id = UUID.randomUUID().toString();
            try {
                if (List.of(args).contains("tools")) {
                    // Separate automatic calling demo on public test data.
                    ToolCallback[] approved = providers.orderedStream()
                        .flatMap(p -> Arrays.stream(p.getToolCallbacks()))
                        .filter(t -> "public_edition".equals(
                            t.getToolDefinition().name()))
                        .limit(1).toArray(ToolCallback[]::new);
                    var request = client.prompt()
                        .advisors(a -> a.param(ChatMemory.CONVERSATION_ID,id))
                        .tools(new DeskTools(new Budget(1)))
                        .user("Read the region. If available read public_edition.");
                    if (approved.length != 0) request.toolCallbacks(approved);
                    request.call().content();
                    System.out.println("Tool demo finished");
                    return;
                }
                String result = Loop.run(state -> client.prompt()
                    .advisors(a -> a.param(ChatMemory.CONVERSATION_ID,id))
                    .user(state).call().content(), query -> {
                        var found = store.similaritySearch(SearchRequest.builder()
                            .query(query).topK(2)
                            .filterExpression("tenant == 'demo' && code == 'R4'")
                            .build());
                        if (found == null || found.size() != 1) return "";
                        Map<String,Object> m = found.get(0).getMetadata();
                        return "demo".equals(m.get("tenant"))
                            && "R4".equals(m.get("code")) ? "R4" : "";
                    });
                System.out.println(result);
            } finally {
                memory.clear(id);
            }
        };
    }
}
