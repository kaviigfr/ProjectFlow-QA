package qa;

import java.net.URI;
import java.sql.*;
import java.util.*;
import org.junit.jupiter.api.*;
import static org.junit.jupiter.api.Assertions.*;

class DatabaseIntegrityTest {
    private static final String BASELINE = "SELECT id FROM projectflow.organizations WHERE slug IN "
            + "('pfqa-202611270001-a','pfqa-202611270001-b')";
    private static final String SCOPE = "SELECT id FROM projectflow.organizations WHERE slug IN "
            + "('pfqa-202611270001-a','pfqa-202611270001-b','pfqa-202611270002-work','pfqa-202611270002-sole-owner')";
    private static Connection db;

    @BeforeAll static void open() throws Exception {
        QaRuntime.preflight();
        db = connect("backend.env");
    }
    @AfterAll static void close() throws Exception {
        if (db != null) try { db.rollback(); } finally { db.close(); }
    }

    private static Connection connect(String name) throws Exception {
        var config = QaRuntime.settings(name);
        String url = config.getOrDefault("DB_URL", "");
        if (!url.startsWith("jdbc:postgresql://127.0.0.1:56432/")) {
            throw new IllegalArgumentException("Only isolated PostgreSQL is allowed");
        }
        URI uri = URI.create(url.substring(5));
        if (uri.getUserInfo() != null || uri.getFragment() != null || !uri.getPath().matches("/[a-zA-Z0-9_]+")) {
            throw new IllegalArgumentException("Unexpected local database configuration");
        }
        var props = new Properties();
        props.setProperty("user", config.get("DB_USERNAME"));
        props.setProperty("password", config.get("DB_PASSWORD"));
        props.setProperty("sslmode", "disable");
        props.setProperty("connectTimeout", "5");
        props.setProperty("socketTimeout", "8");
        props.setProperty("options", "-c default_transaction_read_only=on -c statement_timeout=5000");
        // Rebuild the URL so launch-file query parameters cannot override safety properties.
        var connection = DriverManager.getConnection("jdbc:postgresql://127.0.0.1:56432" + uri.getPath(), props);
        connection.setReadOnly(true);
        connection.setAutoCommit(false);
        try (var s = connection.createStatement(); var r = s.executeQuery("SHOW transaction_read_only")) {
            if (!r.next() || !"on".equals(r.getString(1))) {
                connection.close();
                throw new IllegalStateException("Database transaction is not read-only");
            }
        }
        try (var statement = connection.createStatement()) { statement.execute("SET LOCAL TIME ZONE 'UTC'"); }
        return connection;
    }

    private static long count(String sql) throws Exception {
        try (var statement = db.createStatement(); var rows = statement.executeQuery(sql)) {
            assertTrue(rows.next());
            return rows.getLong(1);
        }
    }
    private static String scoped(String alias) { return alias + ".organization_id IN (" + SCOPE + ")"; }

    @Test void migrationHistoryIsV1ThroughV10Successful() throws Exception {
        var versions = new ArrayList<String>();
        try (var migration = connect("migration.env");
             var statement = migration.createStatement();
             var rows = statement.executeQuery("SELECT version,success FROM projectflow.flyway_schema_history ORDER BY installed_rank")) {
            while (rows.next()) {
                assertTrue(rows.getBoolean("success"));
                versions.add(rows.getString("version"));
            }
        }
        assertEquals(java.util.stream.IntStream.rangeClosed(1,10).mapToObj(Integer::toString).toList(), versions);
    }
    @Test void bothNamespacesMatchExpectedResourceCounts() throws Exception {
        assertEquals(4, count("SELECT count(*) FROM projectflow.organizations WHERE id IN (" + SCOPE + ")"));
        var expected = Map.of("organization_memberships",12, "organization_invitations",9, "projects",5,
                "tasks",16, "sprints",5, "chat_conversations",7, "chat_messages",13, "task_comments",1);
        for (var entry : expected.entrySet()) {
            assertEquals(entry.getValue().longValue(),
                    count("SELECT count(*) FROM projectflow."+entry.getKey()+" x WHERE "+scoped("x")),entry.getKey());
        }
    }
    @Test void foreignKeyConstraintsAreValidated() throws Exception {
        String from = " FROM pg_constraint c JOIN pg_class t ON t.oid=c.conrelid "
                + "JOIN pg_namespace n ON n.oid=t.relnamespace WHERE n.nspname='projectflow' AND c.contype='f'";
        assertTrue(count("SELECT count(*)" + from) > 0);
        assertEquals(0, count("SELECT count(*)" + from + " AND NOT c.convalidated"));
    }
    @Test void membershipProfilesAndTenantOwnersAreConsistent() throws Exception {
        assertEquals(0, count("SELECT count(*) FROM projectflow.organization_memberships m "
                + "LEFT JOIN projectflow.app_users p ON p.id=m.user_id WHERE " + scoped("m") + " AND p.id IS NULL"));
        assertEquals(0, count("SELECT count(*) FROM projectflow.organizations o WHERE o.id IN (" + SCOPE + ")"
                + " AND (SELECT count(*) FROM projectflow.organization_memberships m "
                + "WHERE m.organization_id=o.id AND m.role='OWNER')<>1"));
        assertEquals(0, count("SELECT count(*) FROM projectflow.organization_memberships m WHERE " + scoped("m")
                + " AND m.role NOT IN ('OWNER','ADMIN','MEMBER')"));
    }
    @Test void taskProjectAndAssigneeReferencesStayInsideTenant() throws Exception {
        assertEquals(0, count("SELECT count(*) FROM projectflow.tasks t LEFT JOIN projectflow.projects p "
                + "ON p.id=t.project_id AND p.organization_id=t.organization_id "
                + "LEFT JOIN projectflow.organization_memberships m ON m.organization_id=t.organization_id "
                + "AND m.user_id=t.assignee_id WHERE " + scoped("t")
                + " AND (p.id IS NULL OR (t.assignee_id IS NOT NULL AND m.user_id IS NULL))"));
    }
    @Test void sprintTaskReferencesStayInsideProjectAndTenant() throws Exception {
        assertEquals(0, count("SELECT count(*) FROM projectflow.tasks t LEFT JOIN projectflow.sprints s "
                + "ON s.id=t.sprint_id AND s.project_id=t.project_id AND s.organization_id=t.organization_id WHERE "
                + scoped("t") + " AND t.sprint_id IS NOT NULL AND s.id IS NULL"));
        assertEquals(0, count("SELECT count(*) FROM projectflow.sprints s LEFT JOIN projectflow.projects p "
                + "ON p.id=s.project_id AND p.organization_id=s.organization_id WHERE " + scoped("s") + " AND p.id IS NULL"));
    }
    @Test void messagesHaveScopedConversationAndParticipant() throws Exception {
        assertEquals(0, count("SELECT count(*) FROM projectflow.chat_messages m "
                + "LEFT JOIN projectflow.chat_conversations c ON c.id=m.conversation_id AND c.organization_id=m.organization_id "
                + "LEFT JOIN projectflow.chat_participants p ON p.conversation_id=m.conversation_id "
                + "AND p.organization_id=m.organization_id AND p.user_id=m.sender_id WHERE " + scoped("m")
                + " AND (c.id IS NULL OR p.user_id IS NULL)"));
    }
    @Test void originalFixturesMatchBatchTwoPreWriteSnapshot() throws Exception {
        var scope = QaRuntime.privateJson(FixtureData.DISPOSABLE + "-batch.json").path("baseline_before");
        assertEquals(14, scope.size());
        var queries = new ArrayList<String>();
        for (String table : List.of("organizations", "organization_memberships", "organization_invitations", "projects",
                "tasks", "sprints", "sprint_history", "task_activity", "task_comments", "notifications",
                "chat_conversations", "chat_participants", "chat_messages")) {
            String key = table.equals("organizations") ? "id" : "organization_id";
            queries.add("SELECT '"+table+"',count(*),md5(coalesce(string_agg(row_json, '' ORDER BY row_json),'')) "
                    + "FROM (SELECT row_to_json(t)::text row_json FROM projectflow."+table+" t WHERE "
                    + key+" IN ("+BASELINE+")) scoped");
        }
        queries.add("SELECT 'identity_mapping',count(*),md5(coalesce(string_agg("
                + "a.id::text||':'||a.email||':'||a.email_confirmed_at::text||':'||p.full_name, '' ORDER BY a.id),'')) "
                + "FROM auth.users a JOIN projectflow.app_users p ON p.id=a.id "
                + "WHERE p.full_name LIKE 'pfqa-202611270001-%' AND a.email_confirmed_at IS NOT NULL");
        try (var statement = db.createStatement(); var rows = statement.executeQuery(String.join(" UNION ALL ", queries))) {
            int actual = 0;
            while (rows.next()) {
                String table = rows.getString(1);
                assertEquals(scope.path(table).path("count").asLong(), rows.getLong(2), table);
                assertTrue(scope.path(table).path("checksum").asText().equals(rows.getString(3)), table);
                actual++;
            }
            assertEquals(14, actual);
        }
    }
}
