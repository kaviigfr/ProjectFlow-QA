// SPDX-FileCopyrightText: 2026 Kavija Abesinghe
// SPDX-License-Identifier: MIT

package qa;

import com.fasterxml.jackson.databind.JsonNode;

public final class FixtureData {
    public static final String BASELINE = "pfqa-202611270001";
    public static final String DISPOSABLE = "pfqa-202611270002";

    private FixtureData() {}

    public static AuthClient.Account approvedAccount(String alias, JsonNode credentials, JsonNode subjects) {
        var record = credentials.path(alias);
        String subject = ResponseChecks.uuid(record, "id");
        String email = ResponseChecks.text(record, "email");
        if (!record.path("state").asText().equals("confirmed")
                || !email.equals(BASELINE + "-" + alias + "@example.test")
                || !subjects.path(alias).asText().equals(subject)) {
            throw new IllegalArgumentException("Account is not an approved confirmed fixture");
        }
        return new AuthClient.Account(alias, email, ResponseChecks.text(record, "password"), subject);
    }
}
