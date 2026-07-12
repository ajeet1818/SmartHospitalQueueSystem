document.addEventListener(
    "DOMContentLoaded",
    async () => {

        await loadPatientProfile();
        await loadDoctors();
        await loadAppointments();
        await loadQueueStatus();
        await loadNotifications();

        const form =
            document.getElementById(
                "appointmentForm"
            );

        if (form) {
            form.addEventListener(
                "submit",
                bookAppointment
            );
        }
    }
);


async function loadPatientProfile() {
    try {
        const user =
            await apiRequest(API.profile);

        document.getElementById(
            "patientName"
        ).textContent = user.username;

    } catch {
        logout();
    }
}


async function loadDoctors() {
    try {
        const doctors =
            await apiRequest(API.doctors);

        const select =
            document.getElementById(
                "doctorSelect"
            );

        select.innerHTML =
            `<option value="">
                Select Doctor
            </option>`;

        doctors.forEach(doctor => {

            select.innerHTML += `
                <option value="${doctor.id}">
                    Dr. ${doctor.username}
                </option>
            `;
        });

    } catch (error) {
        showToast(
            "Could not load doctors.",
            "error"
        );
    }
}


async function bookAppointment(event) {
    event.preventDefault();

    const payload = {
        doctor:
            document.getElementById(
                "doctorSelect"
            ).value,

        appointment_date:
            document.getElementById(
                "appointmentDate"
            ).value,

        appointment_time:
            document.getElementById(
                "appointmentTime"
            ).value,

        reason:
            document.getElementById(
                "appointmentReason"
            ).value
    };

    try {
        await apiRequest(
            API.bookAppointment,
            {
                method: "POST",
                body: JSON.stringify(payload)
            }
        );

        showToast(
            "Appointment booked successfully."
        );

        event.target.reset();

        await loadAppointments();

    } catch (error) {
        const message =
            Object.values(
                error.data || {}
            ).flat().join(" ") ||
            "Booking failed.";

        showToast(message, "error");
    }
}


async function loadAppointments() {
    const container =
        document.getElementById(
            "appointmentsList"
        );

    try {
        const appointments =
            await apiRequest(
                API.myAppointments
            );

        if (!appointments.length) {
            container.innerHTML = `
                <div class="empty-state">
                    No appointments yet.
                </div>
            `;
            return;
        }

        container.innerHTML =
            appointments.map(
                appointment => `
                <div class="appointment-item">
                    <div>
                        <h4>
                            Dr.
                            ${appointment.doctor_username}
                        </h4>

                        <p>
                            ${appointment.appointment_date}
                            •
                            ${appointment.appointment_time}
                        </p>

                        <small>
                            ${appointment.reason}
                        </small>
                    </div>

                    <div>
                        ${getStatusBadge(
                            appointment.status
                        )}

                        <button
                            class="small-btn"
                            onclick="checkIn(
                                ${appointment.id}
                            )"
                        >
                            Check In
                        </button>
                    </div>
                </div>
            `
            ).join("");

    } catch {
        container.innerHTML =
            "Could not load appointments.";
    }
}


async function checkIn(appointmentId) {
    try {
        await apiRequest(
            API.checkIn,
            {
                method: "POST",
                body: JSON.stringify({
                    appointment:
                        appointmentId
                })
            }
        );

        showToast(
            "Checked in successfully."
        );

        await loadQueueStatus();

    } catch (error) {
        showToast(
            error.data?.detail ||
            error.data?.error ||
            "Check-in failed.",
            "error"
        );
    }
}


async function loadQueueStatus() {
    const container =
        document.getElementById(
            "queueStatus"
        );

    try {
        const queue =
            await apiRequest(
                API.myQueueStatus
            );

        const item =
            Array.isArray(queue)
            ? queue[0]
            : queue;

        if (!item) {
            container.innerHTML = `
                <div class="empty-state">
                    You are not currently
                    in a queue.
                </div>
            `;
            return;
        }

        container.innerHTML = `
            <div class="queue-number">
                ${item.token_number}
            </div>

            <p>Your Token</p>

            <div class="queue-metrics">

                <div>
                    <strong>
                        ${item.queue_position}
                    </strong>
                    <span>Position</span>
                </div>

                <div>
                    <strong>
                        ${item.estimated_waiting_time}
                        min
                    </strong>
                    <span>Estimated Wait</span>
                </div>

            </div>

            ${getPriorityBadge(
                item.priority
            )}
        `;

    } catch {
        container.innerHTML = `
            <div class="empty-state">
                No active queue.
            </div>
        `;
    }
}


async function loadNotifications() {
    const container =
        document.getElementById(
            "notificationList"
        );

    try {
        const notifications =
            await apiRequest(
                API.notifications
            );

        if (!notifications.length) {
            container.innerHTML =
                `<div class="empty-state">
                    No notifications.
                </div>`;
            return;
        }

        container.innerHTML =
            notifications.slice(0, 5)
            .map(item => `
                <div class="notification-item">
                    <strong>
                        ${item.title}
                    </strong>
                    <p>${item.message}</p>
                </div>
            `)
            .join("");

    } catch {
        container.innerHTML =
            "Notifications unavailable.";
    }
}