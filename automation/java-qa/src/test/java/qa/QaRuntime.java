package qa;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import java.net.*;
import java.net.http.*;
import java.nio.file.*;
import java.nio.file.attribute.PosixFilePermission;
import java.time.Duration;
import java.util.*;

final class QaRuntime {
    static final ObjectMapper JSON = new ObjectMapper();
    static final Path ROOT = Path.of(System.getProperty("qa.root")).normalize();
    static final Path PRIVATE = ROOT.resolve("fixtures/.local");
    static final Path LAUNCH = Path.of(System.getProperty("user.home"), ".local/share/projectflow/pfchat-local-v1");
    static final Environment ENV = Environment.from(System.getenv());
    static final HttpClient HTTP = HttpClient.newBuilder().connectTimeout(Duration.ofSeconds(5))
            .version(HttpClient.Version.HTTP_1_1).followRedirects(HttpClient.Redirect.NEVER).proxy(HttpClient.Builder.NO_PROXY).build();
    private final JsonNode journal;
    private final JsonNode disposable;
    private final JsonNode credentials;
    private final AuthClient auth;
    private final Map<String, String> tokens = new HashMap<>();

    QaRuntime() throws Exception {
        preflight();
        journal = privateJson(FixtureData.BASELINE + ".json");
        disposable = privateJson(FixtureData.DISPOSABLE + "-batch.json");
        credentials = privateJson(FixtureData.BASELINE + "-credentials.json");
        if (!FixtureData.DISPOSABLE.equals(disposable.path("namespace").asText())
                || !disposable.path("complete").asBoolean()
                || !disposable.path("baseline_preserved").asBoolean()) {
            throw new IllegalStateException("Reviewed disposable batch state required");
        }
        var frontend = settings("frontend.env");
        if (!ENV.auth().toString().equals(frontend.get("NEXT_PUBLIC_SUPABASE_URL"))
                || !ENV.frontend().toString().equals(frontend.get("NEXT_PUBLIC_SITE_URL"))
                || !ENV.backend().toString().equals(frontend.get("NEXT_PUBLIC_API_URL"))) {
            throw new IllegalStateException("Launch endpoints differ from isolation policy");
        }
        auth = new AuthClient(ENV, (uri, headers, body) -> {
            HttpRequest.Builder builder = HttpRequest.newBuilder(uri).timeout(Duration.ofSeconds(8))
                    .header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(JSON.writeValueAsString(body)));
            headers.forEach(builder::header);
            var result = HTTP.send(builder.build(), HttpResponse.BodyHandlers.ofString());
            return new AuthClient.Result(result.statusCode(), JSON.readTree(result.body()));
        }, frontend.get("NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY"));
    }

    static JsonNode privateJson(String filename) throws Exception {
        Path path = PRIVATE.resolve(filename);
        var perms = Files.getPosixFilePermissions(path);
        if (perms.stream().anyMatch(p -> p.name().startsWith("GROUP") || p.name().startsWith("OTHERS"))
                || !perms.contains(PosixFilePermission.OWNER_READ)) {
            throw new IllegalStateException("Restrict fixture file permissions before testing");
        }
        return JSON.readTree(Files.readString(path));
    }

    static Map<String, String> settings(String file) throws Exception {
        var values = new HashMap<String, String>();
        for (String line : Files.readAllLines(LAUNCH.resolve(file))) {
            int separator = line.indexOf('=');
            if (separator > 0 && !line.startsWith("#")) {
                values.put(line.substring(0, separator), line.substring(separator + 1).replaceAll("^['\"]|['\"]$", ""));
            }
        }
        return values;
    }

    static HttpResponse<String> get(URI uri) throws Exception {
        return HTTP.send(HttpRequest.newBuilder(uri).timeout(Duration.ofSeconds(7)).GET().build(),
                HttpResponse.BodyHandlers.ofString());
    }

    static void preflight() throws Exception {
        var health = get(ENV.backend().resolve("/actuator/health"));
        var authKeys = get(ENV.auth().resolve("/auth/v1/.well-known/jwks.json"));
        boolean es256 = false;
        if (authKeys.statusCode() == 200) {
            for (JsonNode key : JSON.readTree(authKeys.body()).path("keys")) {
                es256 |= "ES256".equals(key.path("alg").asText());
            }
        }
        if (health.statusCode() != 200 || !"UP".equals(JSON.readTree(health.body()).path("status").asText())
                || !es256 || get(ENV.frontend().resolve("/login")).statusCode() != 200
                || get(ENV.mailpit().resolve("/readyz")).statusCode() != 200
                || get(ENV.backend().resolve("/api/v1/users/me")).statusCode() != 401) {
            throw new IllegalStateException("Isolated runtime preflight failed");
        }
    }

    AuthClient.Account account(String alias) {
        return FixtureData.approvedAccount(alias, credentials, journal.path("subjects"));
    }

    String token(String alias) throws Exception {
        if (!tokens.containsKey(alias)) tokens.put(alias, auth.signIn(account(alias)));
        return tokens.get(alias);
    }

    String baseline(String key) { return ResponseChecks.uuid(journal.path("records"), key); }
    String disposable(String key) { return ResponseChecks.uuid(disposable.path("records"), key); }
}
