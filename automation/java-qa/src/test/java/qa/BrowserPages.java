package qa;

import java.net.URI;
import java.time.Duration;
import org.openqa.selenium.*;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

final class BrowserPages {
    static final By SIGN_IN = By.cssSelector("form button.primary-button[type=submit]");
    private final WebDriver driver;
    private final WebDriverWait wait;

    BrowserPages(WebDriver driver) {
        this.driver = driver;
        wait = new WebDriverWait(driver, Duration.ofSeconds(12));
    }

    WebElement visible(By locator) {
        return wait.until(ExpectedConditions.visibilityOfElementLocated(locator));
    }

    void until(java.util.function.Function<WebDriver, Boolean> predicate) {
        wait.until(predicate);
    }

    void loginPage() {
        driver.get(Environment.FRONTEND + "/login");
    }

    void signIn(AuthClient.Account account) {
        try {
            loginPage();
            visible(By.id("email")).sendKeys(account.email());
            visible(By.id("password")).sendKeys(account.password());
            visible(SIGN_IN).click();
            until(d -> samePath("/dashboard"));
            visible(By.xpath("//*[normalize-space(text())='Authenticated' and contains(@class,'private-badge')]"));
        } catch (WebDriverException failure) {
            throw new IllegalStateException("Synthetic browser sign-in did not complete; inputs omitted");
        }
    }

    void workspace(String view, String organization) {
        if (!view.matches("[a-z]+") || !organization.matches("[0-9a-f-]{36}")) {
            throw new IllegalArgumentException("Unapproved workspace location");
        }
        driver.get(Environment.FRONTEND + "/dashboard?view=" + view + "&organizationId=" + organization);
    }

    private boolean samePath(String path) {
        URI current = URI.create(driver.getCurrentUrl());
        return "http".equals(current.getScheme()) && "localhost".equals(current.getHost())
                && current.getPort() == 53000 && path.equals(current.getPath());
    }
}
