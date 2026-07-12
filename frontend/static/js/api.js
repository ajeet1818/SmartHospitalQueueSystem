const API = {
    register: "/api/auth/register/",
    login: "/api/auth/login/",
    refresh: "/api/auth/token/refresh/",
    profile: "/api/auth/profile/",

    doctors: "/api/doctors/",

    bookAppointment: "/api/appointments/book/",
    myAppointments: "/api/appointments/my/",
    doctorAppointments: "/api/appointments/doctors/",

    checkIn: "/api/queue/check-in/",
    myQueueStatus: "/api/queue/my-status/",
    doctorQueue: "/api/queue/doctor/",
    callNext: "/api/queue/call-next/",
    receptionistQueue: "/api/queue/receptionist/",

    notifications: "/api/notifications/",
    unreadNotifications: "/api/notifications/unread/",
    readAllNotifications: "/api/notifications/read-all/",

    analytics: "/api/analytics/dashboard/"
};


function getAccessToken() {
    return localStorage.getItem("access_token");
}


function getRefreshToken() {
    return localStorage.getItem("refresh_token");
}


async function apiRequest(url, options = {}) {
    const token = getAccessToken();

    const headers = {
        "Content-Type": "application/json",
        ...(options.headers || {})
    };

    if (token) {
        headers["Authorization"] = `Bearer ${token}`;
    }

    let response = await fetch(url, {
        ...options,
        headers
    });

    if (response.status === 401 && getRefreshToken()) {
        const refreshed = await refreshAccessToken();

        if (refreshed) {
            headers["Authorization"] =
                `Bearer ${getAccessToken()}`;

            response = await fetch(url, {
                ...options,
                headers
            });
        }
    }

    let data = {};

    try {
        data = await response.json();
    } catch {
        data = {};
    }

    if (!response.ok) {
        const error = new Error(
            data.detail ||
            data.error ||
            "Something went wrong."
        );

        error.data = data;
        throw error;
    }

    return data;
}


async function refreshAccessToken() {
    try {
        const response = await fetch(API.refresh, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                refresh: getRefreshToken()
            })
        });

        if (!response.ok) {
            logout();
            return false;
        }

        const data = await response.json();

        localStorage.setItem(
            "access_token",
            data.access
        );

        return true;

    } catch {
        logout();
        return false;
    }
}


function logout() {
    localStorage.removeItem("access_token");
    localStorage.removeItem("refresh_token");
    localStorage.removeItem("user_role");
    localStorage.removeItem("username");

    window.location.href = "/login/";
}


function showToast(message, type = "success") {
    let container =
        document.querySelector(".toast-container");

    if (!container) {
        container = document.createElement("div");
        container.className = "toast-container";
        document.body.appendChild(container);
    }

    const toast = document.createElement("div");

    toast.className = `toast ${type}`;
    toast.textContent = message;

    container.appendChild(toast);

    setTimeout(() => {
        toast.remove();
    }, 4000);
}


function formatDate(date) {
    if (!date) return "-";

    return new Date(date).toLocaleDateString(
        "en-IN",
        {
            day: "2-digit",
            month: "short",
            year: "numeric"
        }
    );
}


function getPriorityBadge(priority) {
    const value = priority || "NORMAL";

    return `
        <span class="badge badge-${value.toLowerCase()}">
            ${value}
        </span>
    `;
}


function getStatusBadge(status) {
    const value = status || "UNKNOWN";

    return `
        <span class="badge badge-status">
            ${value}
        </span>
    `;
}