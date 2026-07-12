document.addEventListener(
    "DOMContentLoaded",
    loadAnalytics
);


async function loadAnalytics() {
    try {
        const data =
            await apiRequest(
                API.analytics
            );

        setMetric(
            "totalAppointments",
            data.total_appointments
        );

        setMetric(
            "todayAppointments",
            data.today_appointments
        );

        setMetric(
            "completedAppointments",
            data.completed_appointments
        );

        setMetric(
            "waitingPatients",
            data.waiting_patients
        );

        setMetric(
            "emergencyPatients",
            data.emergency_patients
        );

        setMetric(
            "averageWait",
            data.average_waiting_time
        );

    } catch {
        showToast(
            "Analytics unavailable.",
            "error"
        );
    }
}


function setMetric(id, value) {
    const element =
        document.getElementById(id);

    if (element) {
        element.textContent =
            value ?? 0;
    }
}