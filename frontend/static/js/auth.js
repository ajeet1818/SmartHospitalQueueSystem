document.addEventListener(
    "DOMContentLoaded",
    () => {

        const loginForm =
            document.getElementById("loginForm");

        const registerForm =
            document.getElementById("registerForm");


        if (loginForm) {
            loginForm.addEventListener(
                "submit",
                handleLogin
            );
        }


        if (registerForm) {
            registerForm.addEventListener(
                "submit",
                handleRegister
            );
        }
    }
);


async function handleLogin(event) {
    event.preventDefault();

    const button =
        document.getElementById("loginButton");

    const username =
        document.getElementById("username").value;

    const password =
        document.getElementById("password").value;

    button.disabled = true;
    button.textContent = "Signing in...";

    try {
        const tokenData = await apiRequest(
            API.login,
            {
                method: "POST",
                body: JSON.stringify({
                    username,
                    password
                })
            }
        );

        localStorage.setItem(
            "access_token",
            tokenData.access
        );

        localStorage.setItem(
            "refresh_token",
            tokenData.refresh
        );

        const profile =
            await apiRequest(API.profile);

        localStorage.setItem(
            "user_role",
            profile.role
        );

        localStorage.setItem(
            "username",
            profile.username
        );

        showToast(
            `Welcome ${profile.username}`
        );

        setTimeout(() => {
            redirectByRole(profile.role);
        }, 500);

    } catch (error) {
        showToast(
            error.data?.detail ||
            "Invalid username or password.",
            "error"
        );

        button.disabled = false;
        button.textContent = "Sign In";
    }
}


async function handleRegister(event) {
    event.preventDefault();

    const button =
        document.getElementById("registerButton");

    const password =
        document.getElementById("regPassword").value;

    const confirmPassword =
        document.getElementById(
            "confirmPassword"
        ).value;

    if (password !== confirmPassword) {
        showToast(
            "Passwords do not match.",
            "error"
        );
        return;
    }

    const payload = {
        username:
            document.getElementById(
                "regUsername"
            ).value,

        email:
            document.getElementById(
                "regEmail"
            ).value,

        phone_number:
            document.getElementById(
                "regPhone"
            ).value,

        password,

        role:
            document.getElementById(
                "regRole"
            ).value
    };

    button.disabled = true;
    button.textContent =
        "Creating Account...";

    try {
        await apiRequest(
            API.register,
            {
                method: "POST",
                body: JSON.stringify(payload)
            }
        );

        showToast(
            "Account created successfully."
        );

        setTimeout(() => {
            window.location.href = "/login/";
        }, 1200);

    } catch (error) {
        const message =
            Object.values(
                error.data || {}
            ).flat().join(" ") ||
            "Registration failed.";

        showToast(message, "error");

        button.disabled = false;
        button.textContent =
            "Create Account";
    }
}


function redirectByRole(role) {
    const routes = {
        PATIENT: "/patient-dashboard/",
        DOCTOR: "/doctor-dashboard/",
        RECEPTIONIST:
            "/receptionist-dashboard/",
        ADMIN:
            "/hospital-admin-dashboard/"
    };

    window.location.href =
        routes[role] || "/";
}