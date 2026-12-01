// SPDX-FileCopyrightText: 2026 Kavija Abesinghe
// SPDX-License-Identifier: MIT

package qa;

import com.fasterxml.jackson.databind.ObjectMapper;
import org.junit.jupiter.api.Test;
import java.net.URI;
import java.util.Map;
import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;
import static org.mockito.ArgumentMatchers.*;

class FrameworkUnitTest {
    private static final ObjectMapper JSON = new ObjectMapper();
    private static final String SUBJECT = "12345678-1234-4123-8123-123456789abc";
    private static final Environment LOCAL = Environment.from(Map.of());
    private static final AuthClient.Account ACCOUNT = new AuthClient.Account("unit", "unit@example.test", "unit-secret", SUBJECT);

    @Test void acceptsExactLoopbackDefaults() {
        assertEquals(Environment.FRONTEND, LOCAL.frontend());
        assertEquals(Environment.AUTH, LOCAL.auth());
    }
    @Test void rejectsUnapprovedPortsOriginsAndUserInfo() {
        for (String host : new String[]{"http://localhost:8080", "https://example.test",
                "http://qa@127.0.0.1:58080", "http://127.0.0.1:58080/extra", "not a url"}) {
            assertThrows(IllegalArgumentException.class, () -> Environment.from(Map.of("PROJECTFLOW_BACKEND_URL", host)));
        }
    }
    @Test void failsClosedOnMissingAuthConfiguration() {
        var transport = mock(AuthClient.Transport.class);
        assertThrows(IllegalArgumentException.class, () -> new AuthClient(LOCAL, transport, ""));
        verifyNoInteractions(transport);
    }
    @Test void delegatesOnlyToLocalPasswordGrant() throws Exception {
        var transport = mock(AuthClient.Transport.class);
        var payload = JSON.createObjectNode().put("access_token", "unit-token");
        payload.putObject("user").put("id", SUBJECT).put("email", ACCOUNT.email()).put("email_confirmed_at", "unit-time");
        when(transport.post(any(), anyMap(), anyMap())).thenReturn(new AuthClient.Result(200, payload));
        assertEquals("unit-token", new AuthClient(LOCAL, transport, "unit-key").signIn(ACCOUNT));
        verify(transport).post(URI.create("http://localhost:58000/auth/v1/token?grant_type=password"),
                Map.of("apikey", "unit-key"), Map.of("email", ACCOUNT.email(), "password", ACCOUNT.password()));
        verifyNoMoreInteractions(transport);
    }
    @Test void rejectsFailedProviderResponseWithoutRetry() throws Exception {
        var transport = mock(AuthClient.Transport.class);
        when(transport.post(any(), anyMap(), anyMap())).thenReturn(new AuthClient.Result(401, null));
        assertThrows(IllegalStateException.class, () -> new AuthClient(LOCAL, transport, "unit-key").signIn(ACCOUNT));
        verify(transport, times(1)).post(any(), anyMap(), anyMap());
    }
    @Test void rejectsMismatchedProviderIdentity() throws Exception {
        var transport = mock(AuthClient.Transport.class);
        var payload = JSON.createObjectNode().put("access_token", "unit-token");
        payload.putObject("user").put("id", "12345678-1234-4123-8123-123456789abd").put("email", ACCOUNT.email());
        when(transport.post(any(), anyMap(), anyMap())).thenReturn(new AuthClient.Result(200, payload));
        assertThrows(IllegalStateException.class, () -> new AuthClient(LOCAL, transport, "unit-key").signIn(ACCOUNT));
    }
    @Test void validatesPaginatedResponseShape() throws Exception {
        assertEquals(0, ResponseChecks.items(JSON.readTree("{\"items\":[],\"nextCursor\":null}")).size());
        assertThrows(IllegalArgumentException.class, () -> ResponseChecks.items(JSON.readTree("{\"items\":{}}")));
    }
    @Test void rejectsNoncanonicalIdentifiers() throws Exception {
        assertThrows(IllegalArgumentException.class, () -> ResponseChecks.uuid(JSON.readTree("{\"id\":\"1-1-1-1-1\"}"), "id"));
    }
    @Test void selectsOnlyConfirmedFixtureMatchingJournal() {
        var store = JSON.createObjectNode();
        var row = store.putObject("unit").put("id", SUBJECT).put("state", "confirmed")
                .put("email", FixtureData.BASELINE + "-unit@example.test").put("password", "unit");
        var subjects = JSON.createObjectNode().put("unit", SUBJECT);
        assertEquals("unit", FixtureData.approvedAccount("unit", store, subjects).alias());
        row.put("state", "planned");
        assertThrows(IllegalArgumentException.class, () -> FixtureData.approvedAccount("unit", store, subjects));
    }
}
