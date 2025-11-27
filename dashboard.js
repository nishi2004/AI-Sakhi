// Motivational Quotes
const quotes = [
    "The secret of getting ahead is getting started. - Mark Twain",
    "Success is not final, failure is not fatal: it is the courage to continue that counts. - Winston Churchill",
    "Believe you can and you're halfway there. - Theodore Roosevelt",
    "The only way to do great work is to love what you do. - Steve Jobs",
    "Don't watch the clock; do what it does. Keep going. - Sam Levenson",
    "The future belongs to those who believe in the beauty of their dreams. - Eleanor Roosevelt",
    "It always seems impossible until it's done. - Nelson Mandela",
    "You are never too old to set another goal or to dream a new dream. - C.S. Lewis",
    "Education is the most powerful weapon which you can use to change the world. - Nelson Mandela",
    "The expert in anything was once a beginner. - Helen Hayes",
    "Study while others are sleeping; work while others are loafing. - William Arthur Ward",
    "Your limitation—it's only your imagination.",
    "Push yourself, because no one else is going to do it for you.",
    "Great things never come from comfort zones.",
    "Dream it. Wish it. Do it."
];

// Initialize variables
let timerInterval;
let timerSeconds = 1500; // 25 minutes in seconds
let timerMode = 'pomodoro';
let isTimerRunning = false;
let studyTime = 0;
let tasks = JSON.parse(localStorage.getItem('tasks')) || [];
let streak = parseInt(localStorage.getItem('streak')) || 0;

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    initializeClock();
    initializePieChart();
    changeQuote();
    loadTasks();
    updateStreak();
    updateStats();
    setInterval(updateClock, 1000);
});

// Clock Functions
function updateClock() {
    const now = new Date();
    const hours = String(now.getHours()).padStart(2, '0');
    const minutes = String(now.getMinutes()).padStart(2, '0');
    const seconds = String(now.getSeconds()).padStart(2, '0');
    
    document.getElementById('currentTime').textContent = `${hours}:${minutes}:${seconds}`;
}

function initializeClock() {
    const now = new Date();
    const options = { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' };
    document.getElementById('currentDate').textContent = now.toLocaleDateString('en-US', options);
    updateClock();
}

// Pie Chart
let timeChart;
function initializePieChart() {
    const ctx = document.getElementById('timeChart').getContext('2d');
    timeChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: ['Study', 'Rest', 'Exercise', 'Leisure', 'Other'],
            datasets: [{
                data: [6, 7, 1, 4, 6],
                backgroundColor: [
                    '#FF6B9D',
                    '#C44569',
                    '#FFA07A',
                    '#98D8C8',
                    '#6C5CE7'
                ],
                borderWidth: 0
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            return context.label + ': ' + context.parsed + ' hours';
                        }
                    }
                }
            },
            animation: {
                animateRotate: true,
                animateScale: true
            }
        }
    });
}

// Quote Functions
function changeQuote() {
    const randomQuote = quotes[Math.floor(Math.random() * quotes.length)];
    document.getElementById('motivationalQuote').textContent = randomQuote;
}

// Timer Functions
function setMode(mode) {
    // Remove active class from all buttons
    document.querySelectorAll('.mode-btn').forEach(btn => btn.classList.remove('active'));
    
    // Add active class to clicked button
    event.target.classList.add('active');
    
    timerMode = mode;
    resetTimer();
    
    switch(mode) {
        case 'pomodoro':
            timerSeconds = 1500; // 25 minutes
            break;
        case 'short':
            timerSeconds = 300; // 5 minutes
            break;
        case 'long':
            timerSeconds = 900; // 15 minutes
            break;
    }
    
    updateTimerDisplay();
}

function updateTimerDisplay() {
    const minutes = Math.floor(timerSeconds / 60);
    const seconds = timerSeconds % 60;
    document.getElementById('timerDisplay').textContent = 
        `${String(minutes).padStart(2, '0')}:${String(seconds).padStart(2, '0')}`;
    
    // Update progress bar
    let totalSeconds;
    switch(timerMode) {
        case 'pomodoro':
            totalSeconds = 1500;
            break;
        case 'short':
            totalSeconds = 300;
            break;
        case 'long':
            totalSeconds = 900;
            break;
    }
    
    const progress = ((totalSeconds - timerSeconds) / totalSeconds) * 100;
    document.getElementById('progressFill').style.width = progress + '%';
}

function startTimer() {
    if (!isTimerRunning) {
        isTimerRunning = true;
        timerInterval = setInterval(() => {
            if (timerSeconds > 0) {
                timerSeconds--;
                updateTimerDisplay();
                
                // Track study time if in pomodoro mode
                if (timerMode === 'pomodoro') {
                    studyTime++;
                    updateStudyProgress();
                }
            } else {
                pauseTimer();
                playNotification();
                if (timerMode === 'pomodoro') {
                    showConfetti();
                }
            }
        }, 1000);
    }
}

function pauseTimer() {
    isTimerRunning = false;
    clearInterval(timerInterval);
}

function resetTimer() {
    pauseTimer();
    
    switch(timerMode) {
        case 'pomodoro':
            timerSeconds = 1500;
            break;
        case 'short':
            timerSeconds = 300;
            break;
        case 'long':
            timerSeconds = 900;
            break;
    }
    
    updateTimerDisplay();
}

function playNotification() {
    // Visual notification
    alert('Timer completed! Great job! 🎉');
}

// Study Progress
function updateStudyProgress() {
    const hours = (studyTime / 3600).toFixed(1);
    const targetHours = 8;
    const percentage = Math.min((hours / targetHours) * 100, 100);
    
    document.getElementById('studyHours').textContent = `${hours}/${targetHours} hrs`;
    document.getElementById('studyProgress').style.width = percentage + '%';
    document.getElementById('totalStudyTime').textContent = hours + 'h';
    
    updateProductivity();
}

// To-Do List Functions
function addTask() {
    const taskInput = document.getElementById('taskInput');
    const taskText = taskInput.value.trim();
    
    if (taskText === '') return;
    
    const task = {
        id: Date.now(),
        text: taskText,
        completed: false
    };
    
    tasks.push(task);
    saveTasks();
    renderTasks();
    taskInput.value = '';
    
    updateTaskProgress();
}

function toggleTask(id) {
    const task = tasks.find(t => t.id === id);
    if (task) {
        task.completed = !task.completed;
        saveTasks();
        renderTasks();
        updateTaskProgress();
        
        if (task.completed) {
            showConfetti();
        }
    }
}

function deleteTask(id) {
    tasks = tasks.filter(t => t.id !== id);
    saveTasks();
    renderTasks();
    updateTaskProgress();
}

function renderTasks() {
    const todoList = document.getElementById('todoList');
    todoList.innerHTML = '';
    
    tasks.forEach(task => {
        const li = document.createElement('li');
        li.className = 'todo-item' + (task.completed ? ' completed' : '');
        
        li.innerHTML = `
            <input type="checkbox" ${task.completed ? 'checked' : ''} 
                   onchange="toggleTask(${task.id})">
            <span>${task.text}</span>
            <button class="delete-task" onclick="deleteTask(${task.id})">
                <i class="fas fa-trash"></i>
            </button>
        `;
        
        todoList.appendChild(li);
    });
}

function saveTasks() {
    localStorage.setItem('tasks', JSON.stringify(tasks));
}

function loadTasks() {
    renderTasks();
    updateTaskProgress();
}

function updateTaskProgress() {
    const totalTasks = tasks.length;
    const completedTasks = tasks.filter(t => t.completed).length;
    const percentage = totalTasks > 0 ? (completedTasks / totalTasks) * 100 : 0;
    
    document.getElementById('tasksCompleted').textContent = `${completedTasks}/${totalTasks}`;
    document.getElementById('taskProgress').style.width = percentage + '%';
    document.getElementById('completedTasks').textContent = completedTasks;
    
    updateProductivity();
}

// Streak Functions
function updateStreak() {
    const lastVisit = localStorage.getItem('lastVisit');
    const today = new Date().toDateString();
    
    if (lastVisit !== today) {
        const yesterday = new Date();
        yesterday.setDate(yesterday.getDate() - 1);
        
        if (lastVisit === yesterday.toDateString()) {
            streak++;
        } else if (lastVisit !== null) {
            streak = 1;
        } else {
            streak = 1;
        }
        
        localStorage.setItem('streak', streak);
        localStorage.setItem('lastVisit', today);
    }
    
    document.getElementById('streak').textContent = streak;
}

// Stats Functions
function updateStats() {
    updateStudyProgress();
    updateTaskProgress();
    updateAchievements();
    updateProductivity();
}

function updateAchievements() {
    let achievements = 0;
    
    // Achievement criteria
    if (streak >= 7) achievements++;
    if (studyTime >= 3600) achievements++; // 1 hour
    if (tasks.filter(t => t.completed).length >= 5) achievements++;
    
    document.getElementById('achievements').textContent = achievements;
}

function updateProductivity() {
    const studyProgress = (studyTime / (8 * 3600)) * 100;
    const taskProgress = tasks.length > 0 ? (tasks.filter(t => t.completed).length / tasks.length) * 100 : 0;
    const productivity = Math.min(Math.round((studyProgress + taskProgress) / 2), 100);
    
    document.getElementById('productivity').textContent = productivity + '%';
}

// Confetti Animation
function showConfetti() {
    const container = document.getElementById('confettiContainer');
    const colors = ['#FF6B9D', '#C44569', '#FFA07A', '#98D8C8', '#6C5CE7', '#667eea', '#f5576c'];
    
    for (let i = 0; i < 50; i++) {
        setTimeout(() => {
            const confetti = document.createElement('div');
            confetti.className = 'confetti';
            confetti.style.left = Math.random() * 100 + '%';
            confetti.style.background = colors[Math.floor(Math.random() * colors.length)];
            confetti.style.animationDelay = Math.random() * 0.5 + 's';
            
            container.appendChild(confetti);
            
            setTimeout(() => {
                confetti.remove();
            }, 3000);
        }, i * 30);
    }
}

// Keyboard shortcuts
document.addEventListener('keydown', function(e) {
    // Enter key to add task
    if (e.key === 'Enter' && document.activeElement.id === 'taskInput') {
        addTask();
    }
    
    // Space to start/pause timer (when not typing)
    if (e.key === ' ' && document.activeElement.tagName !== 'INPUT') {
        e.preventDefault();
        if (isTimerRunning) {
            pauseTimer();
        } else {
            startTimer();
        }
    }
});

// Auto-save study time
setInterval(() => {
    localStorage.setItem('studyTime', studyTime);
}, 5000);

// Load saved study time
const savedStudyTime = parseInt(localStorage.getItem('studyTime')) || 0;
studyTime = savedStudyTime;
updateStudyProgress();
