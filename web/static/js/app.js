// API Base URL
const API_BASE = '/api';

// Утилита для fetch
async function fetchAPI(endpoint) {
    try {
        const response = await fetch(`${API_BASE}${endpoint}`);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return await response.json();
    } catch (error) {
        console.error('Ошибка загрузки данных:', error);
        return null;
    }
}

// Отображение контента
function displayContent(title, content) {
    const contentSection = document.getElementById('content');
    const contentTitle = document.getElementById('content-title');
    const contentBody = document.getElementById('content-body');

    contentTitle.textContent = title;
    contentBody.innerHTML = formatJSON(content);
    contentSection.classList.remove('hidden');
    contentSection.scrollIntoView({ behavior: 'smooth' });
}

// Форматирование JSON для отображения
function formatJSON(data) {
    if (typeof data === 'object') {
        return `<pre>${JSON.stringify(data, null, 2)}</pre>`;
    }
    return `<p>${data}</p>`;
}

// Загрузка правил FIG
async function loadFIGRules() {
    const data = await fetchAPI('/rules/fig');
    if (data) {
        displayContent('Правила FIG', data);
    } else {
        displayContent('Ошибка', 'Не удалось загрузить данные FIG');
    }
}

// Загрузка правил ВФХГ
async function loadVFHGRules() {
    const data = await fetchAPI('/rules/vfhg');
    if (data) {
        displayContent('Правила ВФХГ', data);
    } else {
        displayContent('Ошибка', 'Не удалось загрузить данные ВФХГ');
    }
}

// Загрузка системы оценивания
async function loadScoringSystem() {
    const data = await fetchAPI('/rules/combined/scoring');
    if (data) {
        displayContent('Система оценивания', data);
    } else {
        displayContent('Ошибка', 'Не удалось загрузить систему оценивания');
    }
}

// Навигация
document.querySelectorAll('.main-nav a').forEach(link => {
    link.addEventListener('click', (e) => {
        e.preventDefault();
        document.querySelectorAll('.main-nav a').forEach(l => l.classList.remove('active'));
        link.classList.add('active');
    });
});

// Инициализация
console.log('Веб-интерфейс правил гимнастики загружен');
