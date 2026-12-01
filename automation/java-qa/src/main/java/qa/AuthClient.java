// SPDX-FileCopyrightText: 2026 Kavija Abesinghe
// SPDX-License-Identifier: MIT

package qa;

import com.fasterxml.jackson.databind.JsonNode;
import java.net.URI;
import java.util.Map;
import java.util.Objects;

public final class AuthClient {
    @FunctionalInterface
    public interface Transport {
        Result post(URI uri, Map<String, String> headers, Map<String, String> body) throws Exception;
    }

    public record Result(int status, JsonNode body) {}
    public record Account(String alias, String email, String password, String subject) {
        @Override public String toString() { return "Synthetic account " + alias; }
    }

    private final Environment environment;
    private final Transport transport;
    private final String publicKey;

    public AuthClient(Environment environment, Transport transport, String publicKey) {
        this.environment = Objects.requireNonNull(environment);
        this.transport = Objects.requireNonNull(transport);
        if (publicKey == null || publicKey.isBlank()) throw new IllegalArgumentException("Local public Auth key required");
        this.publicKey = publicKey;
    }

    public String signIn(Account account) throws Exception {
        var result = transport.post(environment.auth().resolve("/auth/v1/token?grant_type=password"),
                Map.of("apikey", publicKey), Map.of("email", account.email(), "password", account.password()));
        if (result.status() != 200 || result.body() == null) {
            throw new IllegalStateException("Local sign-in rejected");
        }
        JsonNode user = result.body().path("user");
        if (!account.subject().equals(ResponseChecks.uuid(user, "id"))
                || !account.email().equals(ResponseChecks.text(user, "email"))) {
            throw new IllegalStateException("Local Auth subject did not match fixture");
        }
        ResponseChecks.text(user, "email_confirmed_at");
        return ResponseChecks.text(result.body(), "access_token");
    }
}
