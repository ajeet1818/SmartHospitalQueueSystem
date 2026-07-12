document.addEventListener(
    "DOMContentLoaded",
    loadReceptionistQueue
);


async function loadReceptionistQueue() {
    const container =
        document.getElementById(
            "receptionistQueue"
        );

    try {
        const queue =
            await apiRequest(
                API.receptionistQueue
            );

        if (!queue.length) {
            container.innerHTML = `
                <div class="empty-state">
                    Queue is currently empty.
                </div>
            `;
            return;
        }

        container.innerHTML =
            queue.map(item => `
                <div class="queue-row">

                    <div class="token-circle">
                        ${item.token_number}
                    </div>

                    <div class="queue-patient">
                        <h4>
                            ${item.patient_username}
                        </h4>

                        <p>
                            Dr.
                            ${item.doctor_username}
                            • Position:
                            ${item.queue_position}
                        </p>
                    </div>

                    <div class="queue-actions">

                        ${getPriorityBadge(
                            item.priority
                        )}

                        <select
                            id="priority-${item.id}"
                            class="mini-select"
                        >
                            <option value="NORMAL">
                                Normal
                            </option>

                            <option value="URGENT">
                                Urgent
                            </option>

                            <option value="EMERGENCY">
                                Emergency
                            </option>
                        </select>

                        <button
                            class="small-btn"
                            onclick="
                                updatePriority(
                                    ${item.id}
                                )
                            "
                        >
                            Update
                        </button>

                        <button
                            class="small-btn ai-btn"
                            onclick="
                                openAITriage(
                                    ${item.id},
                                    '${item.patient_username}'
                                )
                            "
                        >
                            AI Triage
                        </button>

                    </div>

                </div>
            `).join("");

    } catch {
        container.innerHTML =
            "Could not load queue.";
    }
}


async function updatePriority(id) {
    const priority =
        document.getElementById(
            `priority-${id}`
        ).value;

    try {
        await apiRequest(
            `/api/queue/${id}/priority/`,
            {
                method: "PATCH",
                body: JSON.stringify({
                    priority
                })
            }
        );

        showToast(
            "Priority updated."
        );

        await loadReceptionistQueue();

    } catch {
        showToast(
            "Priority update failed.",
            "error"
        );
    }
}


function openAITriage(id, patient) {
    document.getElementById(
        "triageQueueId"
    ).value = id;

    document.getElementById(
        "triagePatient"
    ).textContent = patient;

    document.getElementById(
        "triageModal"
    ).classList.add("show");
}


function closeAITriage() {
    document.getElementById(
        "triageModal"
    ).classList.remove("show");
}


async function runAITriage() {
    const id =
        document.getElementById(
            "triageQueueId"
        ).value;

    const symptoms =
        document.getElementById(
            "symptoms"
        ).value;

    const resultBox =
        document.getElementById(
            "aiResult"
        );

    resultBox.innerHTML =
        `<div class="loading">
            AI is analysing symptoms...
        </div>`;

    try {
        const result =
            await apiRequest(
                `/api/queue/${id}/ai-triage/`,
                {
                    method: "POST",
                    body: JSON.stringify({
                        symptoms
                    })
                }
            );

        const ai =
            result.ai_suggestion;

        resultBox.innerHTML = `
            <div class="ai-result-card">

                <h4>
                    AI Recommendation
                </h4>

                <p>
                    <strong>Priority:</strong>
                    ${ai.priority}
                </p>

                <p>
                    <strong>Department:</strong>
                    ${ai.department}
                </p>

                <p>
                    <strong>Reason:</strong>
                    ${ai.reason}
                </p>

                <p>
                    <strong>Confidence:</strong>
                    ${Math.round(
                        ai.confidence * 100
                    )}%
                </p>

                <small>
                    AI recommendation requires
                    staff review.
                </small>

            </div>
        `;

    } catch (error) {
        resultBox.innerHTML = `
            <div class="error-box">
                ${error.data?.error ||
                "AI service unavailable."}
            </div>
        `;
    }
}