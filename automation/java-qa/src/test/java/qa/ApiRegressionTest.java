package qa;

import com.fasterxml.jackson.databind.JsonNode;
import io.restassured.config.RedirectConfig;
import io.restassured.config.RestAssuredConfig;
import io.restassured.specification.RequestSpecification;
import org.junit.jupiter.api.*;
import java.util.*;
import java.util.stream.StreamSupport;
import static io.restassured.RestAssured.given;
import static org.junit.jupiter.api.Assertions.*;

class ApiRegressionTest {
    private static QaRuntime runtime;
    private static String a;
    private static String b;
    private static String work;
    private static String project;
    private static String task;

    @BeforeAll static void configure() throws Exception {
        runtime = new QaRuntime();
        a = "/api/v1/organizations/" + runtime.baseline("org-a");
        b = "/api/v1/organizations/" + runtime.baseline("org-b");
        work = "/api/v1/organizations/" + runtime.disposable("work");
        project = a + "/projects/" + runtime.baseline("a1");
        task = project + "/tasks/" + runtime.baseline("a1-t1");
    }

    private RequestSpecification request(String alias) throws Exception {
        var spec = given().baseUri(QaRuntime.ENV.backend().toString())
                .config(RestAssuredConfig.config().redirect(RedirectConfig.redirectConfig().followRedirects(false)))
                .accept("application/json");
        return alias == null ? spec : spec.header("Authorization", "Bearer " + runtime.token(alias));
    }

    private JsonNode get(String alias, String path, int status) throws Exception {
        assertTrue(path.startsWith("/api/v1/"), "Only approved API paths are allowed");
        var response = request(alias).get(path);
        assertEquals(status, response.statusCode(), "Fixture HTTP status differs");
        return status == 401 ? null : QaRuntime.JSON.readTree(response.asString());
    }

    private static Set<String> field(JsonNode array, String key) {
        return StreamSupport.stream(array.spliterator(), false).map(x -> x.path(key).asText())
                .collect(java.util.stream.Collectors.toSet());
    }

    @Test void anonymousIdentityRejected() throws Exception {
        get(null, "/api/v1/users/me", 401);
    }
    @Test void authenticatedIdentityMatchesSyntheticSubject() throws Exception {
        var identity = get("member-a1", "/api/v1/users/me", 200);
        assertTrue(runtime.account("member-a1").subject().equals(ResponseChecks.uuid(identity, "id")));
    }
    @Test void membershipListMatchesOnlyApprovedWorkspaces() throws Exception {
        var rows = ResponseChecks.items(get("member-a1", "/api/v1/organizations", 200));
        var approved = new HashSet<>(Set.of(runtime.baseline("org-a"), runtime.disposable("work")));
        var batchFour = QaRuntime.PRIVATE.resolve("pfqa-202611270003-batch.json");
        if (java.nio.file.Files.isRegularFile(batchFour)) {
            var state = QaRuntime.privateJson(batchFour.getFileName().toString());
            assertTrue(state.path("complete").asBoolean() && state.path("previous_preserved").asBoolean());
            approved.add(ResponseChecks.uuid(state.path("records"), "organization"));
        }
        assertTrue(field(rows, "id").equals(approved));
        assertEquals("MEMBER", get("member-a1", a, 200).path("membershipRole").asText());
        assertEquals("ADMIN", get("admin-a", a, 200).path("membershipRole").asText());
    }
    @Test void projectAndTasksHaveExpectedScopeAndAssignments() throws Exception {
        assertTrue(runtime.baseline("org-a").equals(ResponseChecks.uuid(get("member-a1", project, 200), "organizationId")));
        assertEquals(4, ResponseChecks.items(get("member-a1", project + "/tasks", 200)).size());
        var found = get("member-a1", task, 200);
        assertTrue(runtime.baseline("a1").equals(ResponseChecks.uuid(found, "projectId")));
        assertTrue(runtime.account("member-a1").subject().equals(ResponseChecks.uuid(found, "assigneeId")));
    }
    @Test void myTasksStatusAndProjectFiltersReturnOnlyAssignedWork() throws Exception {
        var seed = get("member-a1", task, 200);
        var result = get("member-a1", a + "/tasks/mine?projectId=" + runtime.baseline("a1")
                + "&status=" + seed.path("status").asText(), 200);
        var tasks = ResponseChecks.items(result);
        assertEquals(1, tasks.size());
        assertTrue(runtime.baseline("a1-t1").equals(ResponseChecks.uuid(tasks.get(0).path("task"), "id")));
        assertEquals(seed.path("status").asText(), tasks.get(0).path("task").path("status").asText());
    }
    @Test void sprintReadShowsActiveStateAndProject() throws Exception {
        var sprint = get("member-a1", project + "/sprints/" + runtime.baseline("a1-s1"), 200);
        assertEquals("ACTIVE", sprint.path("status").asText());
        assertTrue(runtime.baseline("a1").equals(ResponseChecks.uuid(sprint, "projectId")));
    }
    @Test void managerOnlyInvitationEndpointRejectsMember() throws Exception {
        assertEquals("TEAM_FORBIDDEN", get("member-a1", a + "/invitations", 403).path("code").asText());
        assertEquals(3, ResponseChecks.items(get("admin-a", a + "/invitations", 200)).size());
    }
    @Test void tenantBIsDeniedTenantAOrganizationProjectTaskAndSprint() throws Exception {
        for (String path : List.of(a, project, task, project + "/sprints/" + runtime.baseline("a1-s1"))) {
            get("member-b", path, 404);
        }
        get("member-a1", b, 404);
    }
    @Test void nonparticipantAdminAndOtherTenantCannotReadFixtureDm() throws Exception {
        var owned = get("owner-a", a + "/chats", 200);
        var dm = StreamSupport.stream(owned.spliterator(), false).filter(x -> "DIRECT".equals(x.path("kind").asText()))
                .findFirst().orElseThrow();
        String path = a + "/chats/" + ResponseChecks.uuid(dm, "id") + "/messages";
        assertEquals(3, get("member-a1", path, 200).size());
        get("admin-a", path, 404);
        get("member-b", path, 404);
    }
    @Test void invitationActivityIsRoleScoped() throws Exception {
        String invites = work + "/activity?type=INVITATION_ACCEPTED";
        var events = ResponseChecks.items(get("owner-a", invites, 200));
        assertEquals(4, events.size());
        assertEquals(Set.of("INVITATION_ACCEPTED"), field(events, "type"));
        get("member-a1", invites, 403);
        var memberFeed = ResponseChecks.items(get("member-a1", work + "/activity", 200));
        assertFalse(field(memberFeed, "type").contains("INVITATION_ACCEPTED"));
    }
    @Test void assignmentNotificationReadStateIsRecipientScoped() throws Exception {
        String id = runtime.disposable("task");
        var a1 = ResponseChecks.items(get("member-a1", work + "/notifications", 200));
        var a2 = ResponseChecks.items(get("member-a2", work + "/notifications", 200));
        var assignment = StreamSupport.stream(a1.spliterator(), false)
                .filter(x -> id.equals(x.path("taskId").asText()) && "TASK_ASSIGNED".equals(x.path("kind").asText()))
                .findFirst().orElseThrow();
        assertTrue(assignment.path("readAt").isTextual());
        assertFalse(field(a2, "taskId").contains(id));
    }

    @Test void myTasksSearchPriorityAndSprintFiltersAgreeWithAssignedFixture() throws Exception {
        var seed = get("member-a1", task, 200);
        var filtered = ResponseChecks.items(get("member-a1", a + "/tasks/mine?q=pfqa-202611270001-a1-t1"
                + "&priority=" + seed.path("priority").asText()
                + "&sprint=" + runtime.baseline("a1-s1"), 200));
        assertEquals(1, filtered.size());
        var result = filtered.get(0).path("task");
        assertTrue(runtime.baseline("a1-t1").equals(ResponseChecks.uuid(result, "id")));
        assertTrue(runtime.baseline("a1-s1").equals(ResponseChecks.uuid(result, "sprintId")));
        assertEquals(seed.path("priority").asText(), result.path("priority").asText());
    }

    @Test void activityProjectAndActorFiltersAgreeWithFixture() throws Exception {
        var owner = runtime.account("owner-a").subject();
        var projectId = runtime.baseline("a1");
        var events = ResponseChecks.items(get("member-a1", a + "/activity?type=TASK_CREATED&projectId="
                + projectId + "&actorId=" + owner, 200));
        assertEquals(4, events.size());
        assertTrue(field(events, "projectId").equals(Set.of(projectId)));
        assertTrue(field(events, "actorId").equals(Set.of(owner)));
        assertEquals(Set.of("TASK_CREATED"), field(events, "type"));
    }

    private static String continuation(JsonNode page) {
        String cursor = ResponseChecks.text(page, "nextCursor");
        assertTrue(cursor.matches("[A-Za-z0-9_-]+"), "Expected an opaque URL-safe cursor");
        return cursor;
    }

    @Test void myTasksNameSortContinuesAcrossBothProjects() throws Exception {
        String path = a + "/tasks/mine?sort=NAME_ASC&limit=1";
        var first = get("member-a1", path, 200);
        var next = get("member-a1", path + "&cursor=" + continuation(first), 200);
        assertEquals(1, ResponseChecks.items(first).size());
        assertEquals(1, ResponseChecks.items(next).size());
        assertTrue(runtime.baseline("a1-t1").equals(ResponseChecks.uuid(first.path("items").get(0).path("task"), "id")));
        assertTrue(runtime.baseline("a2-t1").equals(ResponseChecks.uuid(next.path("items").get(0).path("task"), "id")));
        assertTrue(next.path("nextCursor").isNull());
    }

    @Test void activityProjectCursorRetainsFiltersAndReturnsDistinctEvents() throws Exception {
        String path = a + "/activity?type=TASK_CREATED&limit=2&projectId=" + runtime.baseline("a1")
                + "&actorId=" + runtime.account("owner-a").subject();
        var first = get("member-a1", path, 200);
        var next = get("member-a1", path + "&cursor=" + continuation(first), 200);
        var firstPage = ResponseChecks.items(first);
        var nextPage = ResponseChecks.items(next);
        assertEquals(2, firstPage.size());
        assertEquals(2, nextPage.size());
        assertTrue(Collections.disjoint(field(firstPage, "id"), field(nextPage, "id")));
        for (var page : List.of(firstPage, nextPage)) {
            assertTrue(field(page, "projectId").equals(Set.of(runtime.baseline("a1"))));
            assertTrue(field(page, "actorId").equals(Set.of(runtime.account("owner-a").subject())));
            assertEquals(Set.of("TASK_CREATED"), field(page, "type"));
        }
        assertTrue(next.path("nextCursor").isNull());
    }

    @Test void otherTenantCannotReadBaselineCommentsActivityOrNotifications() throws Exception {
        for (String path : List.of(task + "/comments", a + "/activity", a + "/notifications")) {
            get("member-b", path, 404);
        }
    }

    @Test void projectAnalyticsOverviewUsesScopedFixtureAndRejectsOtherTenant() throws Exception {
        String path = project + "/analytics/overview";
        var overview = get("member-a1", path, 200);
        assertTrue(runtime.baseline("org-a").equals(ResponseChecks.uuid(overview, "organizationId")));
        assertTrue(runtime.baseline("a1").equals(ResponseChecks.uuid(overview, "projectId")));
        assertTrue(overview.path("totalTasks").isIntegralNumber());
        assertEquals(4, overview.path("totalTasks").asInt());
        get("member-b", path, 404);
    }

    @Test void activityShowsTheKnownCompletedSprintWithActorAttribution() throws Exception {
        String path = work + "/activity?type=SPRINT_COMPLETED&projectId=" + runtime.disposable("project");
        var events = ResponseChecks.items(get("member-a1", path, 200));
        assertEquals(1, events.size());
        var event = events.get(0);
        assertEquals("SPRINT_COMPLETED", event.path("type").asText());
        assertEquals("SPRINT", event.path("source").asText());
        assertTrue(runtime.disposable("project").equals(ResponseChecks.uuid(event, "projectId")));
        assertTrue(runtime.account("owner-a").subject().equals(ResponseChecks.uuid(event, "actorId")));
        assertDoesNotThrow(() -> java.time.OffsetDateTime.parse(ResponseChecks.text(event, "createdAt")));
    }
}
