package qa;

import java.nio.file.*;
import java.nio.file.attribute.PosixFilePermissions;
import java.time.Duration;
import java.util.*;
import org.junit.jupiter.api.*;
import org.junit.jupiter.api.extension.*;
import org.openqa.selenium.*;
import org.openqa.selenium.chrome.*;
import org.openqa.selenium.support.ui.Select;
import static org.junit.jupiter.api.Assertions.*;

@TestInstance(TestInstance.Lifecycle.PER_CLASS)
class SeleniumRegressionTest {
    private QaRuntime runtime;
    private final Map<String, ChromeDriver> drivers = new HashMap<>();
    private final Set<String> failedSignIns = new HashSet<>();
    private WebDriver active;
    private String a;
    private String b;
    private Path evidence;

    @RegisterExtension
    final TestWatcher watcher = new TestWatcher() {
        @Override public void testFailed(ExtensionContext context, Throwable cause) {
            if (!(active instanceof TakesScreenshot browser)) return;
            try {
                Path image = Files.createFile(evidence.resolve(context.getRequiredTestMethod().getName() + ".png"),
                        PosixFilePermissions.asFileAttribute(PosixFilePermissions.fromString("rw-------")));
                Files.write(image, browser.getScreenshotAs(OutputType.BYTES));
            } catch (Exception ignored) {
                System.err.println("Private browser screenshot unavailable");
            }
        }
    };

    @BeforeAll void start() throws Exception {
        runtime = new QaRuntime();
        a = runtime.baseline("org-a");
        b = runtime.baseline("org-b");
        Path folder = QaRuntime.PRIVATE.resolve("java-selenium");
        if (!Files.exists(folder)) Files.createDirectory(folder,
                PosixFilePermissions.asFileAttribute(PosixFilePermissions.fromString("rwx------")));
        evidence = Files.createTempDirectory(folder, "run-",
                PosixFilePermissions.asFileAttribute(PosixFilePermissions.fromString("rwx------")));
    }
    @BeforeEach void forgetActive() { active = null; }
    @AfterAll void stop() { drivers.values().forEach(ChromeDriver::quit); }

    private BrowserPages browser(String alias) {
        if (failedSignIns.contains(alias)) throw new IllegalStateException("Fixture browser sign-in already failed");
        if (!drivers.containsKey(alias)) {
            String binary = System.getenv("QA_CHROME_BINARY");
            String executable = System.getenv("QA_CHROMEDRIVER");
            if (binary == null || executable == null || !Files.isExecutable(Path.of(binary))
                    || !Files.isExecutable(Path.of(executable))) {
                throw new IllegalStateException("Set local matching QA_CHROME_BINARY and QA_CHROMEDRIVER");
            }
            var service = new ChromeDriverService.Builder().usingDriverExecutable(Path.of(executable).toFile())
                    .withSilent(true).build();
            var options = new ChromeOptions().setBinary(binary);
            options.addArguments("--headless=new", "--window-size=1440,960", "--disable-background-networking",
                    "--disable-component-update", "--disable-extensions", "--disable-sync", "--no-first-run",
                    "--no-proxy-server", "--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE localhost");
            var driver = new ChromeDriver(service, options);
            drivers.put(alias, driver);
            active = driver;
            driver.manage().timeouts().pageLoadTimeout(Duration.ofSeconds(20));
            if (!alias.equals("public")) {
                try { new BrowserPages(driver).signIn(runtime.account(alias.equals("logout-member-a1") ? "member-a1" : alias)); }
                catch (IllegalStateException failure) {
                    failedSignIns.add(alias);
                    throw failure;
                }
            }
        }
        active = drivers.get(alias);
        return new BrowserPages(active);
    }

    @Test void publicSignInControlsRender() {
        var page = browser("public");
        page.loginPage();
        page.visible(By.id("email"));
        page.visible(By.id("password"));
        assertEquals("Sign in", page.visible(BrowserPages.SIGN_IN).getAccessibleName());
    }
    @Test void validAuthenticationAndWorkspaceOverview() {
        var page = browser("member-a1");
        page.workspace("overview", a);
        page.visible(By.cssSelector(".private-badge"));
        page.visible(By.xpath("//h1[normalize-space()='Overview']"));
        page.visible(By.xpath("//main//*[normalize-space(text())='pfqa-202611270001-a' and self::p]"));
        page.visible(By.xpath("//main//*[normalize-space(text())='MEMBER']"));
    }
    @Test void adminSeesMemberWithoutChangeRole() {
        var page = browser("admin-a");
        page.workspace("overview", a);
        page.visible(By.xpath("//main//*[normalize-space(text())='ADMIN']"));
        page.workspace("team", a);
        page.visible(By.id("team-search")).sendKeys("pfqa-202611270001-member-a1");
        var row = page.visible(By.xpath("//section[contains(@class,'team-members')]//li[.//strong[contains(.,'pfqa-202611270001-member-a1')]]"));
        assertTrue(row.getText().contains("MEMBER"));
        assertTrue(row.findElements(By.xpath(".//button[contains(.,'Change role')]")).isEmpty());
    }
    @Test void projectNavigationAndMemberReadOnlyControls() {
        var page = browser("member-a1");
        page.workspace("projects", a);
        page.visible(By.cssSelector("button[aria-label='Open pfqa-202611270001-a1 task board']")).click();
        page.visible(By.cssSelector(".project-view-nav"));
        page.visible(By.xpath("//*[normalize-space(text())='pfqa-202611270001-a1']"));
        assertTrue(active.findElements(By.xpath("//button[contains(.,'New Project')]")).stream().noneMatch(WebElement::isDisplayed));
    }
    @Test void adminCanSeeProjectCreationAffordance() {
        var page = browser("admin-a");
        page.workspace("projects", a);
        page.visible(By.xpath("//button[contains(.,'New Project')]"));
    }
    @Test void myTasksProjectFilterNarrowsAssignedTasks() {
        var page = browser("member-a1");
        page.workspace("tasks", a);
        By first = By.xpath("//div[contains(@class,'my-tasks-results')]//strong[normalize-space()='pfqa-202611270001-a1-t1']");
        By second = By.xpath("//div[contains(@class,'my-tasks-results')]//strong[normalize-space()='pfqa-202611270001-a2-t1']");
        page.visible(first);
        page.visible(second);
        new Select(page.visible(By.xpath("//select[option[normalize-space()='All projects']]")))
                .selectByVisibleText("pfqa-202611270001-a1");
        page.until(d -> d.findElements(second).stream().noneMatch(WebElement::isDisplayed));
        page.visible(first);
    }
    @Test void themeSelectionsPersistInBrowser() {
        var page = browser("member-a1");
        page.workspace("settings", a);
        for (String theme : List.of("light", "dark")) {
            page.visible(By.cssSelector("#appearance label:has(input[value='"+theme+"'])")).click();
            page.until(d -> theme.equals(d.findElement(By.tagName("html")).getDomAttribute("data-theme")));
            active.navigate().refresh();
            page.until(d -> d.findElement(By.cssSelector("#appearance input[value='"+theme+"']")).isSelected());
            assertEquals(theme, active.findElement(By.tagName("html")).getDomAttribute("data-theme"));
        }
    }
    @Test void approvedForeignWorkspaceLinkShowsNoTenantBProjects() {
        var foreign = browser("member-b");
        foreign.workspace("projects", b);
        foreign.visible(By.cssSelector("button[aria-label='Open pfqa-202611270001-b1 task board']"));
        String target = active.getCurrentUrl();
        var page = browser("member-a1");
        assertTrue(target.startsWith(Environment.FRONTEND + "/dashboard?"));
        active.get(target);
        page.visible(By.xpath("//main//*[contains(text(),'linked workspace is unavailable')]"));
        assertTrue(active.findElements(By.cssSelector("button[aria-label='Open pfqa-202611270001-b1 task board']"))
                .stream().noneMatch(WebElement::isDisplayed));
    }

    @Test void localSessionLogoutProtectsDashboardOnRevisit() {
        var page = browser("logout-member-a1");
        page.workspace("overview", a);
        page.visible(By.cssSelector(".private-badge"));
        page.visible(By.xpath("//button[normalize-space()='Sign out']")).click();
        page.visible(BrowserPages.SIGN_IN);
        page.workspace("overview", a);
        page.visible(BrowserPages.SIGN_IN);
        assertTrue(active.findElements(By.cssSelector(".private-badge")).stream().noneMatch(WebElement::isDisplayed));
    }
}
