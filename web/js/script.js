// ================================
// CYBERPUNK IA INTERFACE - JS
// ================================

class CyberpunkIA {
    constructor() {
        this.currentSection = 'dashboard';
        this.chatHistory = [];
        this.tasks = [];
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.loadSampleData();
        console.log('🤖 IA Autónoma Interface Inicializada');
    }

    setupEventListeners() {
        // Navigation
        document.querySelectorAll('.nav-btn').forEach(btn => {
            btn.addEventListener('click', (e) => this.switchSection(e.target.closest('.nav-btn').dataset.section));
        });

        // Chatbot
        document.getElementById('sendBtn')?.addEventListener('click', () => this.sendMessage());
        document.getElementById('chatInput')?.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.sendMessage();
        });

        // Sugerencias de chat
        document.querySelectorAll('.suggestion-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                document.getElementById('chatInput').value = e.target.textContent;
                this.sendMessage();
            });
        });

        // Search
        document.querySelector('.search-btn')?.addEventListener('click', () => this.performSearch());
        document.getElementById('searchInput')?.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.performSearch();
        });

        // Tasks
        document.querySelector('.add-task-btn')?.addEventListener('click', () => this.addTask());
        document.getElementById('taskInput')?.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.addTask();
        });

        // Theme Toggle
        document.getElementById('toggleTheme')?.addEventListener('click', () => this.toggleTheme());

        // FAB
        document.querySelector('.fab-main')?.addEventListener('click', (e) => {
            e.currentTarget.parentElement.classList.toggle('active');
        });
    }

    switchSection(section) {
        // Hide current section
        document.querySelectorAll('.section').forEach(s => s.classList.remove('active'));
        document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));

        // Show new section
        document.getElementById(section).classList.add('active');
        document.querySelector(`[data-section="${section}"]`).classList.add('active');

        this.currentSection = section;
        this.showToast(`Sección: ${section.toUpperCase()}`);
    }

    sendMessage() {
        const input = document.getElementById('chatInput');
        const message = input.value.trim();

        if (!message) return;

        // Add user message
        this.addChatMessage(message, 'user');
        input.value = '';

        // Simulate bot response
        setTimeout(() => {
            const responses = [
                '¡Interesante pregunta! Déjame procesarlo...',
                'Entendido. Estoy analizando tu solicitud.',
                '¿Te refieres a eso? Cuéntame más.',
                'Excelente. He procesado la información.'
            ];
            const randomResponse = responses[Math.floor(Math.random() * responses.length)];
            this.addChatMessage(randomResponse, 'bot');
        }, 800);
    }

    addChatMessage(text, sender) {
        const messagesContainer = document.getElementById('chatMessages');
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}-message`;

        const avatar = sender === 'user' ? '👤' : '🤖';
        const avatarClass = sender === 'user' ? 'fas fa-user' : 'fas fa-brain';

        messageDiv.innerHTML = `
            <div class="message-avatar">
                <i class="${avatarClass}"></i>
            </div>
            <div class="message-content">
                <p>${text}</p>
                <span class="message-time">Ahora</span>
            </div>
        `;

        messagesContainer.appendChild(messageDiv);
        messagesContainer.scrollTop = messagesContainer.scrollHeight;

        this.chatHistory.push({ sender, text, timestamp: new Date() });
    }

    performSearch() {
        const query = document.getElementById('searchInput').value.trim();
        if (!query) return;

        this.showToast(`Buscando: ${query}...`);

        // Simulate search results
        setTimeout(() => {
            const resultsContainer = document.getElementById('resultsContainer');
            resultsContainer.innerHTML = `
                <div class="result-item">
                    <div class="result-header">
                        <h3>🔍 Resultados para "${query}"</h3>
                        <span class="result-source">web</span>
                    </div>
                    <p>Se encontraron múltiples resultados relacionados con "${query}". El sistema está procesando la información más relevante...</p>
                    <div class="result-footer">
                        <a href="#" class="result-link">Ver todos los resultados →</a>
                    </div>
                </div>
            `;
            this.showToast('Búsqueda completada');
        }, 1000);
    }

    addTask() {
        const input = document.getElementById('taskInput');
        const priority = document.getElementById('prioritySelect').value;
        const taskText = input.value.trim();

        if (!taskText) return;

        const task = {
            id: Date.now(),
            text: taskText,
            priority: priority,
            completed: false
        };

        this.tasks.push(task);

        const tasksList = document.getElementById('tasksList');
        const taskDiv = document.createElement('div');
        taskDiv.className = `task-item ${priority === 'alta' ? 'high-priority' : ''}`;
        taskDiv.innerHTML = `
            <div class="task-checkbox">
                <input type="checkbox" id="task${task.id}">
                <label for="task${task.id}"></label>
            </div>
            <div class="task-content">
                <h4>${taskText}</h4>
                <p>Prioridad: ${priority}</p>
            </div>
            <div class="task-actions">
                <button class="task-btn edit-btn" onclick="ia.editTask(${task.id})"><i class="fas fa-edit"></i></button>
                <button class="task-btn delete-btn" onclick="ia.deleteTask(${task.id})"><i class="fas fa-trash"></i></button>
            </div>
        `;

        // Add checkbox listener
        taskDiv.querySelector('input').addEventListener('change', (e) => {
            task.completed = e.target.checked;
            e.target.closest('.task-item').style.opacity = e.target.checked ? '0.6' : '1';
        });

        tasksList.appendChild(taskDiv);
        input.value = '';
        document.getElementById('prioritySelect').value = 'media';

        this.showToast(`✅ Tarea agregada: ${taskText}`);
    }

    editTask(id) {
        this.showToast('Función de edición en desarrollo');
    }

    deleteTask(id) {
        this.tasks = this.tasks.filter(t => t.id !== id);
        document.querySelector(`#task${id}`).closest('.task-item').remove();
        this.showToast('Tarea eliminada');
    }

    toggleTheme() {
        document.body.classList.toggle('dark-theme');
        this.showToast('Tema cambiado');
    }

    loadSampleData() {
        // Load some sample tasks
        const sampleTasks = [
            { text: 'Completar proyecto IA', priority: 'alta' },
            { text: 'Revisar código', priority: 'media' },
            { text: 'Documentación', priority: 'baja' }
        ];

        sampleTasks.forEach(task => {
            document.getElementById('taskInput').value = task.text;
            document.getElementById('prioritySelect').value = task.priority;
            this.addTask();
        });
    }

    showToast(message) {
        const toast = document.getElementById('toast');
        toast.textContent = message;
        toast.classList.add('show');

        setTimeout(() => {
            toast.classList.remove('show');
        }, 3000);
    }
}

// Initialize
const ia = new CyberpunkIA();

// Easter Egg
console.log(`
%c 🤖 IA AUTÓNOMA v1.0
%c Sistema operativo y listo para interactuar
%c Interfaz Cyberpunk - Diseño Futurista
`, 'color: #00ff41; font-size: 20px; font-weight: bold;', 'color: #00d4ff; font-size: 12px;', 'color: #d946ef; font-size: 12px;');
