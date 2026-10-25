document.addEventListener("DOMContentLoaded", () => {
    const loginTab = document.getElementById("login-tab");
    const signupTab = document.getElementById("signup-tab");

    const loginForm = document.getElementById("login-form");
    const signupForm = document.getElementById("signup-form");

    const loginMessage = document.getElementById("login-message");
    const signupMessage = document.getElementById("signup-message");

    const loginSubmit = document.getElementById("login-submit");
    const signupSubmit = document.getElementById("signup-submit");

    // Password visibility toggles
    document.querySelectorAll(".password-toggle").forEach((button) => {
        button.addEventListener("click", () => {
            const input = document.getElementById(
                button.dataset.passwordTarget
            );

            if (!input) return;

            const shouldShow = input.type === "password";
            input.type = shouldShow ? "text" : "password";

            button.setAttribute(
                "aria-label",
                shouldShow ? "Hide password" : "Show password"
            );

            button.setAttribute("aria-pressed", String(shouldShow));
        });
    });

    function showForm(formName) {
        const showLogin = formName === "login";

        loginForm.hidden = !showLogin;
        signupForm.hidden = showLogin;

        loginTab.classList.toggle("active", showLogin);
        signupTab.classList.toggle("active", !showLogin);

        loginTab.setAttribute("aria-selected", String(showLogin));
        signupTab.setAttribute("aria-selected", String(!showLogin));

        loginMessage.hidden = true;
        signupMessage.hidden = true;
    }

    loginTab.addEventListener("click", () => showForm("login"));
    signupTab.addEventListener("click", () => showForm("signup"));

    document.querySelectorAll("[data-switch]").forEach((button) => {
        button.addEventListener("click", () => {
            showForm(button.dataset.switch);
        });
    });

    function getCsrfHeaders() {
        const headers = {
            "Content-Type": "application/json"
        };

        const csrfToken = document.querySelector(
            'meta[name="csrf-token"]'
        )?.content;

        if (csrfToken) {
            headers["X-CSRFToken"] = csrfToken;
        }

        return headers;
    }

    async function sendRequest(url, payload) {
        const response = await fetch(url, {
            method: "POST",
            headers: getCsrfHeaders(),
            credentials: "same-origin",
            body: JSON.stringify(payload)
        });

        const result = await response.json().catch(() => ({}));

        if (!response.ok) {
            throw new Error(
                result.error ||
                result.message ||
                "Something went wrong. Please try again."
            );
        }

        return result;
    }

    function showError(element, message) {
        element.textContent = message;
        element.hidden = false;
    }

    function setLoading(button, loading, label) {
        button.disabled = loading;
        button.innerHTML = loading
            ? "Please wait..."
            : `${label} <span>→</span>`;
    }

    // Sign in
    loginForm.addEventListener("submit", async (event) => {
        event.preventDefault();

        loginMessage.hidden = true;

        if (!loginForm.reportValidity()) {
            return;
        }

        const email = document.getElementById("login-email").value.trim();
        const password = document.getElementById("login-password").value;

        setLoading(loginSubmit, true, "Sign in");

        try {
            await sendRequest("/api/auth/login", {
                email,
                password
            });

            // The server has established the login session.
            window.location.assign("/dashboard");
        
} catch (error) {
    const message = error.message || "";

    if (
        message.toLowerCase().includes("already exists") ||
        message.toLowerCase().includes("already registered") ||
        message.toLowerCase().includes("already have an account")
    ) {
        showError(
            signupMessage,
            "An account with this email already exists. Please sign in instead."
        );
    } else {
        showError(
            signupMessage,
            message || "Something went wrong. Please try again later."
        );
    }
} finally {
    setLoading(signupSubmit, false, "Create my account");
}

    });

    // Create account
    signupForm.addEventListener("submit", async (event) => {
        event.preventDefault();

        signupMessage.hidden = true;

        if (!signupForm.reportValidity()) {
            return;
        }

        const name = document.getElementById("signup-name").value.trim();
        const email = document.getElementById("signup-email").value.trim();
        const password = document.getElementById("signup-password").value;

        if (!name) {
            showError(signupMessage, "Please enter your name.");
            return;
        }

        setLoading(signupSubmit, true, "Create my account");

        try {
            await sendRequest("/api/auth/register", {
                name,
                email,
                password
            });

            signupForm.reset();
            loginForm.reset();

            showForm("login");

            loginMessage.textContent =
                "Your account was created successfully. Please sign in.";
            loginMessage.hidden = false;

            document.getElementById("login-email").value = email;
            document.getElementById("login-password").focus();
        } catch (error) {
            showError(signupMessage, error.message);
        } finally {
            setLoading(signupSubmit, false, "Create my account");
        }
    });
});
