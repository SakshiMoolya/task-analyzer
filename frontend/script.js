let tasks = [];

document.addEventListener('DOMContentLoaded', init);

function init() {
    console.log('Initializing Task Analyzer...');

    // Tab switching
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.addEventListener('click', switchTab);
        console.log('Tab button listener attached:', btn.dataset.tab);
    });

    // Form submission
    document.getElementById('taskForm').addEventListener('submit', addTask);

    // Button event listeners
    const analyzeBulkBtn = document.getElementById('analyzeBulk');
    if (analyzeBulkBtn) {
        analyzeBulkBtn.addEventListener('click', analyzeBulk);
        console.log('Bulk import button listener attached');
    } else {
        console.error('Bulk import button not found!');
    }

    document.getElementById('analyzeAll').addEventListener('click', analyzeTasks);
    document.getElementById('getSuggestions').addEventListener('click', getSuggestions);
    document.getElementById('showMatrix').addEventListener('click', showEisenhowerMatrix);
    document.getElementById('showDependencies').addEventListener('click', showDependencyGraph);
    document.getElementById('clearResults').addEventListener('click', clearResults);

    // Strategy selection
    document.querySelectorAll('input[name="strategy"]').forEach(radio => {
        radio.addEventListener('change', updateStrategySelection);
    });

    console.log('Task Analyzer initialized successfully');
}

function switchTab(e) {
    const tabName = e.target.dataset.tab;

    // Update tab buttons
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    e.target.classList.add('active');

    // Update tab content
    document.querySelectorAll('.tab-content').forEach(content => {
        content.style.display = 'none';
    });
    document.getElementById(tabName + 'Tab').style.display = 'block';
}

function addTask(e) {
    e.preventDefault();

    const task = {
        id: Date.now().toString(),
        title: document.getElementById('title').value.trim(),
        duedate: document.getElementById('duedate').value,
        estimatedhours: parseInt(document.getElementById('hours').value),
        importance: parseInt(document.getElementById('importance').value),
        dependencies: document.getElementById('dependencies').value
            .split(',')
            .map(id => id.trim())
            .filter(Boolean)
    };

    // Validation
    if (!task.title || !task.duedate) {
        showToast('Please fill in all required fields', 'error');
        return;
    }

    tasks.push(task);
    updateTaskList();
    updateTaskCount();
    e.target.reset();
    showToast('Task added successfully!', 'success');
}

function analyzeBulk() {
    console.log('analyzeBulk function called');

    const bulkTasksTextarea = document.getElementById('bulkTasks');
    console.log('bulkTasksTextarea element:', bulkTasksTextarea);

    if (!bulkTasksTextarea) {
        console.error('bulkTasks textarea not found!');
        showToast('❌ Bulk import form not found', 'error');
        return;
    }

    const jsonStr = bulkTasksTextarea.value.trim();
    console.log('JSON string:', jsonStr);

    if (!jsonStr) {
        console.log('No JSON data found');
        showToast('Please enter JSON data', 'error');
        return;
    }

    try {
        const parsedTasks = JSON.parse(jsonStr);
        console.log('Parsed tasks:', parsedTasks);

        if (!Array.isArray(parsedTasks)) {
            throw new Error('Data must be an array of tasks');
        }

        tasks = parsedTasks;
        updateTaskList();
        updateTaskCount();
        showToast(`✅ ${tasks.length} tasks loaded successfully!`, 'success');
        console.log('Bulk import completed successfully');
    } catch (e) {
        console.error('JSON parsing error:', e);
        showToast('❌ Invalid JSON format: ' + e.message, 'error');
    }
}

function updateTaskList() {
    const list = document.getElementById('taskList');
    if (tasks.length === 0) {
        list.innerHTML = `
            <div class="empty-state">
                <i class="fas fa-inbox"></i>
                <p>No tasks added yet. Add some tasks above to get started!</p>
            </div>
        `;
        return;
    }

    list.innerHTML = '';
    tasks.forEach(task => {
        const taskElement = document.createElement('div');
        taskElement.className = 'task-item';
        taskElement.innerHTML = `
            <div class="task-content">
                <h4>${task.title}</h4>
                <small>
                    <i class="fas fa-calendar-alt"></i> ${formatDate(task.duedate)} |
                    <i class="fas fa-clock"></i> ${task.estimatedhours}h |
                    <i class="fas fa-star"></i> ${task.importance}
                    ${task.dependencies.length > 0 ? ` | <i class="fas fa-link"></i> ${task.dependencies.join(', ')}` : ''}
                </small>
            </div>
            <button class="btn-ghost" onclick="removeTask('${task.id}')">
                <i class="fas fa-trash"></i>
            </button>
        `;
        list.appendChild(taskElement);
    });
}

function removeTask(taskId) {
    tasks = tasks.filter(task => task.id !== taskId);
    updateTaskList();
    updateTaskCount();
    showToast('Task removed', 'success');
}

function updateTaskCount() {
    const countElement = document.getElementById('taskCount');
    countElement.textContent = `${tasks.length} task${tasks.length !== 1 ? 's' : ''}`;
}

function updateStrategySelection() {
    // Visual feedback for selected strategy
    document.querySelectorAll('.strategy-option').forEach(option => {
        option.classList.remove('selected');
    });

    const selectedRadio = document.querySelector('input[name="strategy"]:checked');
    if (selectedRadio) {
        selectedRadio.closest('.strategy-option').classList.add('selected');
    }
}

async function analyzeTasks() {
    if (tasks.length === 0) {
        showToast('❌ Add some tasks first!', 'error');
        return;
    }

    const strategy = document.querySelector('input[name="strategy"]:checked')?.value || 'smart_balance';

    showLoading(true);
    try {
        const response = await fetch('http://127.0.0.1:8000/api/tasks/analyze/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ tasks, strategy })
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.error || 'API Error');
        }

        const data = await response.json();
        displayResults(data.tasks, `📊 Analysis Results (${tasks.length} tasks)`);
        showToast('Analysis completed successfully!', 'success');
    } catch (error) {
        showToast('❌ Analysis failed: ' + error.message, 'error');
    } finally {
        showLoading(false);
    }
}

async function getSuggestions() {
    showLoading(true);
    try {
        const response = await fetch('http://127.0.0.1:8000/api/tasks/suggest/');
        if (!response.ok) {
            throw new Error('Failed to get suggestions');
        }

        const data = await response.json();
        displayResults(data.top_tasks, data.message);
        showToast('Suggestions loaded!', 'success');
    } catch (error) {
        showToast('❌ Suggestions failed: ' + error.message, 'error');
    } finally {
        showLoading(false);
    }
}

async function showEisenhowerMatrix() {
    if (tasks.length === 0) {
        showToast('❌ Add some tasks first!', 'error');
        return;
    }

    showLoading(true);
    try {
        const response = await fetch('http://127.0.0.1:8000/api/tasks/matrix/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ tasks })
        });

        if (!response.ok) {
            throw new Error('Failed to generate matrix');
        }

        const data = await response.json();
        displayEisenhowerMatrix(data);
        showToast('Eisenhower Matrix generated!', 'success');
    } catch (error) {
        showToast('❌ Matrix generation failed: ' + error.message, 'error');
    } finally {
        showLoading(false);
    }
}

async function showDependencyGraph() {
    if (tasks.length === 0) {
        showToast('❌ Add some tasks first!', 'error');
        return;
    }

    showLoading(true);
    try {
        const response = await fetch('http://127.0.0.1:8000/api/tasks/dependencies/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ tasks })
        });

        if (!response.ok) {
            throw new Error('Failed to generate dependency graph');
        }

        const data = await response.json();
        displayDependencyGraph(data);
        showToast('Dependency Graph generated!', 'success');
    } catch (error) {
        showToast('❌ Graph generation failed: ' + error.message, 'error');
    } finally {
        showLoading(false);
    }
}

function displayResults(tasks, title) {
    const resultsDiv = document.getElementById('results');
    const outputSection = document.getElementById('outputSection');

    outputSection.style.display = 'block';
    resultsDiv.innerHTML = `<h3>${title}</h3>`;

    if (tasks.length === 0) {
        resultsDiv.innerHTML += '<p>No results to display.</p>';
        return;
    }

    tasks.forEach(task => {
        const priorityClass = task.priority_score > 15 ? 'priority-high' :
                             task.priority_score > 8 ? 'priority-medium' : 'priority-low';

        const taskElement = document.createElement('div');
        taskElement.className = `task-item ${priorityClass}`;
        taskElement.innerHTML = `
            <div class="task-content">
                <h4>${task.title} <span class="score">${task.priority_score.toFixed(1)}</span></h4>
                <p>${task.explanation}</p>
                <small>
                    <i class="fas fa-calendar-alt"></i> ${formatDate(task.duedate)} |
                    <i class="fas fa-clock"></i> ${task.estimatedhours}h |
                    <i class="fas fa-star"></i> ${task.importance}
                </small>
            </div>
        `;
        resultsDiv.appendChild(taskElement);
    });

    // Scroll to results
    outputSection.scrollIntoView({ behavior: 'smooth' });
}

function displayEisenhowerMatrix(data) {
    const resultsDiv = document.getElementById('results');
    const outputSection = document.getElementById('outputSection');

    outputSection.style.display = 'block';
    resultsDiv.innerHTML = `<h3>🗂️ Eisenhower Matrix</h3>`;

    const matrixHTML = `
        <div class="eisenhower-matrix">
            <div class="matrix-row">
                <div class="matrix-cell quadrant-header">Urgent</div>
                <div class="matrix-cell quadrant-header">Not Urgent</div>
            </div>
            <div class="matrix-row">
                <div class="matrix-cell quadrant-header">Important</div>
                <div class="matrix-cell quadrant-header">Important</div>
            </div>
            <div class="matrix-row">
                <div class="matrix-cell quadrant do-first">
                    <h4>🔥 Do First</h4>
                    <p>Urgent & Important</p>
                    ${data.do_first.map(task => `<div class="task-item">${task.title}</div>`).join('')}
                </div>
                <div class="matrix-cell quadrant schedule">
                    <h4>📅 Schedule</h4>
                    <p>Important but Not Urgent</p>
                    ${data.schedule.map(task => `<div class="task-item">${task.title}</div>`).join('')}
                </div>
            </div>
            <div class="matrix-row">
                <div class="matrix-cell quadrant delegate">
                    <h4>👥 Delegate</h4>
                    <p>Urgent but Not Important</p>
                    ${data.delegate.map(task => `<div class="task-item">${task.title}</div>`).join('')}
                </div>
                <div class="matrix-cell quadrant eliminate">
                    <h4>🗑️ Eliminate</h4>
                    <p>Neither Urgent nor Important</p>
                    ${data.eliminate.map(task => `<div class="task-item">${task.title}</div>`).join('')}
                </div>
            </div>
        </div>
    `;

    resultsDiv.innerHTML += matrixHTML;
    outputSection.scrollIntoView({ behavior: 'smooth' });
}

function displayDependencyGraph(data) {
    const resultsDiv = document.getElementById('results');
    const outputSection = document.getElementById('outputSection');

    outputSection.style.display = 'block';
    resultsDiv.innerHTML = `<h3>🔗 Dependency Graph</h3>`;

    if (data.warnings && data.warnings.length > 0) {
        resultsDiv.innerHTML += `<div class="warnings">${data.warnings.map(w => `<p>⚠️ ${w}</p>`).join('')}</div>`;
    }

    const graphHTML = `
        <div class="dependency-graph">
            <div class="graph-nodes">
                ${data.nodes.map(node => `
                    <div class="graph-node ${node.group === 'cycle' ? 'cycle-node' : ''}" data-id="${node.id}">
                        ${node.label}
                    </div>
                `).join('')}
            </div>
            <div class="graph-edges">
                ${data.edges.map(edge => `
                    <div class="graph-edge">
                        ${edge.from} → ${edge.to} (${edge.label})
                    </div>
                `).join('')}
            </div>
        </div>
    `;

    resultsDiv.innerHTML += graphHTML;
    outputSection.scrollIntoView({ behavior: 'smooth' });
}

function clearResults() {
    document.getElementById('outputSection').style.display = 'none';
    document.getElementById('results').innerHTML = '';
}

function showLoading(show) {
    const overlay = document.getElementById('loadingOverlay');
    overlay.style.display = show ? 'flex' : 'none';
}

function showToast(message, type = 'info') {
    const toastContainer = document.getElementById('toastContainer');
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;

    const icon = type === 'success' ? 'fas fa-check-circle' :
                 type === 'error' ? 'fas fa-exclamation-circle' : 'fas fa-info-circle';

    toast.innerHTML = `
        <i class="${icon}"></i>
        <span>${message}</span>
    `;

    toastContainer.appendChild(toast);

    // Auto remove after 4 seconds
    setTimeout(() => {
        toast.style.animation = 'slideOut 0.3s ease forwards';
        setTimeout(() => toast.remove(), 300);
    }, 4000);
}

function formatDate(dateString) {
    if (!dateString) return 'No date';
    try {
        const date = new Date(dateString);
        return date.toLocaleDateString('en-US', {
            year: 'numeric',
            month: 'short',
            day: 'numeric'
        });
    } catch (e) {
        return dateString;
    }
}

// Add slideOut animation to CSS dynamically
const style = document.createElement('style');
style.textContent = `
    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);
