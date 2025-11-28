/**
 * ==========================================================================
 * MAIN APPLICATION LOGIC
 * Handles DOM manipulation, Event Listeners, and Mock API calls.
 * ==========================================================================
 */

document.addEventListener('DOMContentLoaded', () => {

    /* ==========================================================================
       [MODULE] TABS NAVIGATION SYSTEM
       Handles switching between search modes (Job, Internship, Specific).
       ========================================================================== */
    const tabs = document.querySelectorAll('.tab-btn');
    const panes = document.querySelectorAll('.tab-pane');

    tabs.forEach(tab => {
        tab.addEventListener('click', () => {
            // [State Management] Reset active state for all elements
            tabs.forEach(t => t.classList.remove('active'));
            panes.forEach(p => p.classList.remove('active'));

            // [UI Update] Activate the clicked tab and corresponding panel
            tab.classList.add('active');
            const targetId = tab.getAttribute('data-target');

            const targetPane = document.getElementById(targetId);
            if (targetPane) targetPane.classList.add('active');
        });
    });

    /* ==========================================================================
       [MODULE] SCRAPER ORCHESTRATION
       Manages form submission, UI loading states, and data rendering.
       ========================================================================== */
    const scrapeForms = document.querySelectorAll('.scrape-form');
    const resultsArea = document.getElementById('results-area');
    const loader = document.getElementById('loader');

    scrapeForms.forEach(form => {
        form.addEventListener('submit', async (e) => {
            e.preventDefault();

            // [UI State] Clear previous results and show loading spinner
            resultsArea.innerHTML = '';
            loader.classList.remove('hidden');

            // [Data Preparation] Construct payload from form data
            const formData = new FormData(form);
            const searchType = form.getAttribute('data-type');
            const payload = Object.fromEntries(formData.entries());
            payload.type = searchType; // Inject metadata (job, internship, custom)

            try {
                /* 
                 * [API MOCK] Simulation of backend processing latency.
                 * TODO: Replace this block with actual fetch() to production endpoint.
                 * 
                 * Example implementation:
                 * const response = await fetch('/api/scrape', { 
                 *    method: 'POST', 
                 *    headers: {'Content-Type': 'application/json'},
                 *    body: JSON.stringify(payload) 
                 * });
                 */

                // Simulate network delay (1000ms)
                await new Promise(resolve => setTimeout(resolve, 1000));

                // Mock Data Response
                const fakeResults = [
                    { title: "Développeur Python Junior", company: "TechCorp", desc: "Paris - CDI" },
                    { title: "Data Analyst", company: "DataSols", desc: "Remote - Freelance" },
                    { title: "Stage Backend", company: "StartUp", desc: "Lyon - 6 mois" }
                ];

                displayResults(fakeResults);

            } catch (error) {
                console.error('[Scraper Error] Request failed:', error);
                resultsArea.innerHTML = `
                    <div class="result-item" style="border-left-color: #ef4444;">
                        <h4>Erreur système</h4>
                        <p>Impossible de récupérer les résultats. Veuillez réessayer.</p>
                    </div>
                `;
            } finally {
                // [UI State] Hide loader regardless of success or failure
                loader.classList.add('hidden');
            }
        });
    });

    /**
     * Helper: Renders the list of results into the DOM.
     * @param {Array} data - Array of result objects {title, company, desc}
     */
    function displayResults(data) {
        if (!data || data.length === 0) {
            resultsArea.innerHTML = '<p style="color: var(--text-muted);">Aucun résultat trouvé.</p>';
            return;
        }

        // Use DocumentFragment for better performance (reflow optimization)
        const fragment = document.createDocumentFragment();

        data.forEach(item => {
            const div = document.createElement('div');
            div.className = 'result-item';
            div.innerHTML = `
                <h4>${item.title}</h4>
                <small style="color: var(--secondary); font-weight: 600;">${item.company}</small>
                <p style="margin-top: 5px; color: var(--text-main);">${item.desc}</p>
            `;
            fragment.appendChild(div);
        });

        resultsArea.appendChild(fragment);
    }

    /* ==========================================================================
       [MODULE] AI CHAT WIDGET
       Handles the floating chatbot interaction and simulated responses.
       ========================================================================== */
    const chatWidget = document.getElementById('chatbot-widget');
    const chatForm = document.getElementById('chat-form');
    const chatInput = document.getElementById('chat-input');
    const chatMessages = document.getElementById('chat-messages');

    /**
     * Global function exposed to window for the 'onclick' attribute in HTML.
     * Toggles the minimized/expanded state of the widget.
     */
    window.toggleChatbot = function () {
        chatWidget.classList.toggle('chatbot-closed');
        const icon = chatWidget.querySelector('.toggle-icon');
        const isClosed = chatWidget.classList.contains('chatbot-closed');

        // Update UI icon
        icon.textContent = isClosed ? '▲' : '▼';
    };

    // Chat Submission Handler
    chatForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const userMsg = chatInput.value.trim();

        // Validator: Ignore empty submissions
        if (!userMsg) return;

        // [UI] Append User Message
        addMessage(userMsg, 'user');
        chatInput.value = '';

        // [UI] Show "Thinking" Placeholder
        const thinkingMsg = addMessage("L'IA réfléchit...", 'bot');

        try {
            // [LOGIC] APPEL AU SERVEUR PYTHON
            const response = await fetch('http://127.0.0.1:5000/api/keywords', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ message: userMsg })
            });

            if (!response.ok) throw new Error('Erreur serveur');

            const data = await response.json();

            // [UI] Construire la réponse
            let botText = "";
            if (data.suggestions && data.suggestions.length > 0) {
                botText = "Voici des mots-clés suggérés : " + data.suggestions.join(', ');
            } else {
                botText = "Je n'ai pas trouvé de mot-clé pertinent pour cette demande.";
            }

            // [UI] Replace placeholder with actual response
            thinkingMsg.remove();
            addMessage(botText, 'bot');

        } catch (error) {
            console.error("Erreur de connexion à l'IA:", error);
            thinkingMsg.remove();
            addMessage("Désolé, je n'arrive pas à joindre le cerveau Python (vérifie qu'il est lancé).", 'bot');
        }
    });

    /**
     * Helper: Appends a message bubble to the chat history.
     * @param {string} text - Message content
     * @param {string} sender - 'user' or 'bot' (controls styling)
     * @returns {HTMLElement} The created message node
     */
    function addMessage(text, sender) {
        const div = document.createElement('div');
        div.classList.add('msg', sender);
        div.textContent = text;

        chatMessages.appendChild(div);

        // Auto-scroll to the bottom
        chatMessages.scrollTop = chatMessages.scrollHeight;

        return div;
    }
});