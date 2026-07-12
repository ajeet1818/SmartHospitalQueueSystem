document.addEventListener(
    "DOMContentLoaded",
    async () => {

        await loadDoctorProfile();
        await loadDoctorQueue();
        await loadDoctorAppointments();
    }
);


async function loadDoctorProfile() {
    try {
        const user =
            await apiRequest(API.profile);

        document.getElementById(
            "doctorName"
        ).textContent =
            `Dr. ${user.username}`;

    } catch {
        logout();
    }
}


async function loadDoctorQueue() {
    const container =
        document.getElementById(
            "doctorQueue"
        );

    try {
        const queue =
            await apiRequest(
                API.doctorQueue
            );

        document.getElementById(
            "waitingCount"
        ).textContent = queue.length;

        if (!queue.length) {
            container.innerHTML = `
                <div class="empty-state">
                    No patients waiting.
                </div>
            `;
            return;
        }

        container.innerHTML =
            queue.map(item => `
                <div class="queue-row">

                    <div>
                        <div class="token-circle">
                            ${item.token_number}
                        </div>
                    </div>

                    <div class="queue-patient">
                        <h4>
                            ${item.patient_username}
                        </h4>

                        <p>
                            Position:
                            ${item.queue_position}
                            • Wait:
                            ${item.estimated_waiting_time}
                            min
                        </p>
                    </div>

                    <div>
                        ${getPriorityBadge(
                            item.priority
                        )}

                        <button
                            class="small-btn success"
                            onclick="
                                completeConsultation(
                                    ${item.id}
                                )
                            "
                        >
                            Complete
                        </button>
                    </div>

                </div>
            `).join("");

    } catch {
        container.innerHTML =
            "Could not load queue.";
    }
}


async function callNextPatient() {
    try {
        const result =
            await apiRequest(
                API.callNext,
                {
                    method: "POST"
                }
            );

        showToast(
            result.message ||
            "Next patient called."
        );

        await loadDoctorQueue();

    } catch (error) {
        showToast(
            error.data?.message ||
            "Unable to call patient.",
            "error"
        );
    }
}


async function completeConsultation(id) {
    try {
        await apiRequest(
            `/api/queue/${id}/complete/`,
            {
                method: "POST"
            }
        );

        showToast(
            "Consultation completed."
        );

        await loadDoctorQueue();

    } catch {
        showToast(
            "Could not complete consultation.",
            "error"
        );
    }
}


async function loadDoctorAppointments() {
    const container =
        document.getElementById(
            "doctorAppointments"
        );

    try {
        const appointments =
            await apiRequest(
                API.doctorAppointments
            );

        container.innerHTML =
            appointments.length
            ? appointments.map(item => `
                <div class="appointment-item">
                    <div>
                        <h4>
                            ${item.patient_username}
                        </h4>
                        <p>
                            ${item.appointment_date}
                            •
                            ${item.appointment_time}
                        </p>
                    </div>

                    ${getStatusBadge(
                        item.status
                    )}
                </div>
            `).join("")
            : `<div class="empty-state">
                No appointments.
               </div>`;

    } catch {
        container.innerHTML =
            "Appointments unavailable.";
    }
}