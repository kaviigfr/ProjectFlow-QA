// SPDX-FileCopyrightText: 2026 Kavija Abesinghe
// SPDX-License-Identifier: MIT

package qa;

import java.net.URI;
import java.util.Map;

/** The four endpoints intentionally use their configured loopback spelling. */
public record Environment(URI frontend, URI backend, URI auth, URI mailpit) {
    public static final URI FRONTEND = URI.create("http://localhost:53000");
    public static final URI BACKEND = URI.create("http://127.0.0.1:58080");
    public static final URI AUTH = URI.create("http://localhost:58000");
    public static final URI MAILPIT = URI.create("http://127.0.0.1:58025");

    public Environment {
        if (!FRONTEND.equals(frontend) || !BACKEND.equals(backend)
                || !AUTH.equals(auth) || !MAILPIT.equals(mailpit)) {
            throw new IllegalArgumentException("Exact isolated endpoints required");
        }
    }

    public static Environment from(Map<String, String> values) {
        return new Environment(
                read(values, "PROJECTFLOW_FRONTEND_URL", FRONTEND),
                read(values, "PROJECTFLOW_BACKEND_URL", BACKEND),
                read(values, "PROJECTFLOW_AUTH_URL", AUTH),
                read(values, "PROJECTFLOW_MAILPIT_URL", MAILPIT));
    }

    private static URI read(Map<String, String> values, String name, URI fallback) {
        try {
            return URI.create(values.getOrDefault(name, fallback.toString()));
        } catch (IllegalArgumentException invalid) {
            throw new IllegalArgumentException("Invalid isolated URL setting");
        }
    }
}
