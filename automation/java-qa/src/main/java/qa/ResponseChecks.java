// SPDX-FileCopyrightText: 2026 Kavija Abesinghe
// SPDX-License-Identifier: MIT

package qa;

import com.fasterxml.jackson.databind.JsonNode;
import java.util.UUID;

public final class ResponseChecks {
    private ResponseChecks() {}

    public static JsonNode items(JsonNode response) {
        if (response == null || !response.isObject() || !response.path("items").isArray()
                || !response.has("nextCursor")) {
            throw new IllegalArgumentException("Expected paginated collection");
        }
        return response.path("items");
    }

    public static String uuid(JsonNode node, String field) {
        try {
            String value = node.path(field).asText();
            if (!UUID.fromString(value).toString().equals(value)) throw new IllegalArgumentException();
            return value;
        } catch (IllegalArgumentException invalid) {
            throw new IllegalArgumentException("Expected canonical fixture ID");
        }
    }

    public static String text(JsonNode node, String field) {
        if (!node.path(field).isTextual() || node.path(field).asText().isBlank()) {
            throw new IllegalArgumentException("Expected nonblank response field");
        }
        return node.path(field).asText();
    }
}
