document.addEventListener("DOMContentLoaded", () => {
    const cards = document.querySelectorAll(".domain-card");
    const selectionPanel = document.getElementById("selection-panel");
    const selectionTitle = document.getElementById("selection-title");
    const selectionDescription = document.getElementById("selection-description");
    const continueButton = document.getElementById("continue-button");
    const questionnaireSection = document.getElementById("questionnaire-section");
    const questionnaireContent = document.getElementById("questionnaire-content");

    const domainDetails = {
        skin: {
            title: "Skin care",
            description: "Let's understand your skin and your personal-care goals.",
            questions: [
                {
                    id: "skin_type",
                    title: "How would you describe your skin?",
                    options: [
                        ["oily", "Oily"],
                        ["dry", "Dry"],
                        ["combination", "Combination"],
                        ["normal", "Normal"],
                        ["sensitive", "Sensitive"],
                        ["unsure", "I'm not sure"]
                    ]
                },
                {
                    id: "skin_goals",
                    title: "What would you like help with?",
                    multiple: true,
                    options: [
                        ["acne", "Acne or breakouts"],
                        ["dark_spots", "Dark spots or uneven tone"],
                        ["dryness", "Dryness"],
                        ["oiliness", "Excess oil"],
                        ["texture", "Texture or pores"],
                        ["sensitivity", "Sensitivity"]
                    ]
                },
                {
                    id: "skin_budget",
                    title: "What is your monthly budget for skin care?",
                    options: [
                        ["0", "₹0 — home-care suggestions"],
                        ["500", "Up to ₹500"],
                        ["1000", "₹500–₹1,000"],
                        ["2000", "₹1,000+"]
                    ]
                }
            ]
        },

        hair: {
            title: "Hair care",
            description: "Let's understand your hair type and the goals you have in mind.",
            questions: [
                {
                    id: "hair_type",
                    title: "How would you describe your hair?",
                    options: [
                        ["straight", "Straight"],
                        ["wavy", "Wavy"],
                        ["curly", "Curly"],
                        ["coily", "Coily"],
                        ["unsure", "I'm not sure"]
                    ]
                },
                {
                    id: "hair_goals",
                    title: "What would you like help with?",
                    multiple: true,
                    options: [
                        ["hair_fall", "Hair fall or breakage"],
                        ["frizz", "Frizz"],
                        ["dryness", "Dry or damaged hair"],
                        ["growth", "Hair growth goals"],
                        ["dullness", "Dullness"],
                        ["other", "Other concerns"]
                    ]
                },
                {
                    id: "hair_budget",
                    title: "What is your monthly budget for hair care?",
                    options: [
                        ["0", "₹0 — home-care suggestions"],
                        ["500", "Up to ₹500"],
                        ["1000", "₹500–₹1,000"],
                        ["2000", "₹1,000+"]
                    ]
                }
            ]
        },

        scalp: {
            title: "Scalp care",
            description: "Let's focus on your scalp's needs and your care preferences.",
            questions: [
                {
                    id: "scalp_type",
                    title: "How does your scalp usually feel?",
                    options: [
                        ["oily", "Oily"],
                        ["dry", "Dry or tight"],
                        ["balanced", "Generally balanced"],
                        ["sensitive", "Sensitive or easily irritated"],
                        ["unsure", "I'm not sure"]
                    ]
                },
                {
                    id: "scalp_goals",
                    title: "Which concerns would you like help with?",
                    multiple: true,
                    options: [
                        ["flakes", "Flakes or dandruff"],
                        ["itching", "Itching"],
                        ["oiliness", "Excess oil"],
                        ["dryness", "Dryness"],
                        ["sensitivity", "Sensitivity"],
                        ["hair_fall", "Hair fall concerns"]
                    ]
                },
                {
                    id: "scalp_budget",
                    title: "What is your monthly budget for scalp care?",
                    options: [
                        ["0", "₹0 — home-care suggestions"],
                        ["500", "Up to ₹500"],
                        ["1000", "₹500–₹1,000"],
                        ["2000", "₹1,000+"]
                    ]
                }
            ]
        }
    };

    let selectedDomain = null;

    function selectDomain(domain) {
        if (!domainDetails[domain]) return;

        selectedDomain = domain;

        cards.forEach(card => {
            const selected = card.dataset.domain === domain;
            card.classList.toggle("selected", selected);
            card.setAttribute("aria-pressed", String(selected));
        });

        selectionTitle.textContent = domainDetails[domain].title;
        selectionDescription.textContent = domainDetails[domain].description;
        selectionPanel.hidden = false;
        questionnaireSection.hidden = true;
    }

    function renderQuestionnaire(domain) {
        const details = domainDetails[domain];

        if (!details) return;

        const questionsHTML = details.questions.map((question, index) => {
            const inputType = question.multiple ? "checkbox" : "radio";

            const optionsHTML = question.options.map(([value, label]) => `
                <label class="question-option">
                    <input
                        type="${inputType}"
                        name="${question.id}"
                        value="${value}"
                    >
                    <span>${label}</span>
                </label>
            `).join("");

            return `
                <fieldset class="question-card">
                    <legend>
                        <span class="question-number">0${index + 1}</span>
                        ${question.title}
                    </legend>
                    <div class="question-options">${optionsHTML}</div>
                </fieldset>
            `;
        }).join("");

        questionnaireContent.innerHTML = `
            <div class="questionnaire-heading">
                <p class="eyebrow">YOUR PERSONAL CARE ASSESSMENT</p>
                <h2>${details.title}</h2>
                <p>Choose the answers that best describe you. Your answers will help personalise your recommendations.</p>
            </div>

            <form id="assessment-form">
                ${questionsHTML}

                <p id="assessment-error" class="assessment-message" role="alert" hidden></p>

                <div class="questionnaire-actions">
                    <button type="button" class="secondary-button" id="back-to-domains">
                        ← Change focus
                    </button>
                    <button type="submit" class="primary-button" id="submit-assessment">
                        Save assessment <span>→</span>
                    </button>
                </div>
            </form>
        `;

        questionnaireSection.hidden = false;
        questionnaireSection.scrollIntoView({
            behavior: "smooth",
            block: "start"
        });

        document.getElementById("back-to-domains").addEventListener("click", () => {
            questionnaireSection.hidden = true;
            selectionPanel.hidden = false;
            selectionPanel.scrollIntoView({ behavior: "smooth", block: "nearest" });
        });

        document.getElementById("assessment-form").addEventListener("submit", submitAssessment);
    }

    async function submitAssessment(event) {
        event.preventDefault();

        const form = event.currentTarget;
        const errorElement = document.getElementById("assessment-error");
        const submitButton = document.getElementById("submit-assessment");

        errorElement.hidden = true;

        const answers = {};
        const concerns = [];

        for (const question of domainDetails[selectedDomain].questions) {
            const checked = form.querySelectorAll(
                `input[name="${question.id}"]:checked`
            );

            if (checked.length === 0 && !question.multiple) {
                errorElement.textContent = "Please answer each question before saving.";
                errorElement.hidden = false;
                return;
            }

            if (checked.length === 0 && question.multiple) {
                errorElement.textContent = "Please select at least one concern.";
                errorElement.hidden = false;
                return;
            }

            const values = Array.from(checked, input => input.value);

            answers[question.id] = question.multiple ? values : values[0];

            if (question.multiple) {
                values.forEach(value => {
                    concerns.push({
                        code: value,
                        severity: "unspecified"
                    });
                });
            }
        }

        // The budget answer is also included in answers.
        submitButton.disabled = true;
        submitButton.textContent = "Saving...";

        try {
            const csrfToken = document.querySelector(
                'meta[name="csrf-token"]'
            )?.content;

            const headers = {
                "Content-Type": "application/json"
            };

            if (csrfToken) {
                headers["X-CSRFToken"] = csrfToken;
            }

            const response = await fetch("/api/assessments", {
                method: "POST",
                headers,
                credentials: "same-origin",
                body: JSON.stringify({
                    domain: selectedDomain,
                    answers,
                    concerns,
                    summary: `${domainDetails[selectedDomain].title} assessment`
                })
            });

            const result = await response.json().catch(() => ({}));

            if (!response.ok) {
                if (response.status === 401 || response.status === 403) {
                    throw new Error(
                        "You may need to sign in before saving your assessment. Please sign in and try again."
                    );
                }

                throw new Error(
                    result.error || result.message ||
                    "We couldn't save your assessment. Please try again."
                );
            }


            questionnaireContent.innerHTML = `
    <div class="assessment-success">
        <span class="success-icon">✓</span>
        <p class="eyebrow">ASSESSMENT SAVED</p>
        <h2>Your assessment is complete.</h2>
        <p>We're finding products that match your concerns and budget.</p>
        <div id="recommendations-results" aria-live="polite">
            <p>Loading your recommendations...</p>
        </div>
        <a class="secondary-button" href="/dashboard">
            Return to dashboard <span>→</span>
        </a>
    </div>
`;

            const recommendationsContainer = document.getElementById(
                "recommendations-results"
            );

            try {
                const recommendationResponse = await fetch(
                    `/api/recommendations/${encodeURIComponent(selectedDomain)}`,
                    {
                        method: "GET",
                        credentials: "same-origin"
                    }
                );

                const recommendationData = await recommendationResponse.json()
                    .catch(() => ({}));

                if (!recommendationResponse.ok) {
                    throw new Error(
                        recommendationData.error ||
                        recommendationData.message ||
                        "Recommendations are not available yet."
                    );
                }

                const recommendations = recommendationData.recommendations || [];

                if (recommendations.length === 0) {
                    recommendationsContainer.innerHTML = `
            <p>No matching products are available yet.</p>
            <p>As our product catalogue grows, more personalised recommendations will appear here.</p>
        `;
                } else {
                    const productsHTML = recommendations.map(product => {
                        const price = product.price_amount !== null
                            ? `${product.price_currency || ""} ${product.price_amount}`
                            : "Price unavailable";


                        const escapeHTML = value => String(value ?? "").replace(
                            /[&<>"']/g,
                            character => ({
                                "&": "&amp;",
                                "<": "&lt;",
                                ">": "&gt;",
                                '"': "&quot;",
                                "'": "&#39;"
                            })[character]
                        );

                        const productLink = product.product_url &&
                            /^https?:\/\//i.test(product.product_url)
                            ? `
        <a
            class="secondary-button"
            href="${escapeHTML(product.product_url)}"
            target="_blank"
            rel="noopener noreferrer"
        >
            View product ↗
        </a>
    `
                            : "";


                        return `
                <article class="recommendation-card">
                    <p class="eyebrow">${escapeHTML(product.brand || "Recommended product")}</p>
                    <h3>${escapeHTML(product.name)}</h3>
                    <p>${escapeHTML(product.description || "")}</p>
                    <p><strong>${escapeHTML(price)}</strong></p>
                    ${productLink}
                </article>
            `;
                    }).join("");

                    recommendationsContainer.innerHTML = `
            <h3>Your recommendations (${recommendations.length})</h3>
            <div class="recommendation-list">
                ${productsHTML}
            </div>
        `;
                }
            } catch (recommendationError) {
                recommendationsContainer.innerHTML = `
        <p>Assessment saved successfully, but we couldn't load recommendations right now.</p>
        <p>You can return to your dashboard and try again later.</p>
    `;
                console.error("Recommendation loading failed:", recommendationError);
            }

            questionnaireSection.scrollIntoView({
                behavior: "smooth",
                block: "start"
            });

        } catch (error) {
            errorElement.textContent = error.message;
            errorElement.hidden = false;
        } finally {
            const currentButton = document.getElementById("submit-assessment");

            if (currentButton) {
                currentButton.disabled = false;
                currentButton.innerHTML = 'Save assessment <span>→</span>';
            }
        }
    }

    cards.forEach(card => {
        card.setAttribute("aria-pressed", "false");

        card.addEventListener("click", () => {
            selectDomain(card.dataset.domain);
        });
    });

    continueButton.addEventListener("click", () => {
        if (!selectedDomain) return;

        renderQuestionnaire(selectedDomain);
    });

    // Restore the chosen domain when the URL contains ?domain=skin, hair, or scalp.
    const requestedDomain = new URLSearchParams(window.location.search).get("domain");

    if (requestedDomain && domainDetails[requestedDomain]) {
        selectDomain(requestedDomain);
        renderQuestionnaire(requestedDomain);
    }
});
