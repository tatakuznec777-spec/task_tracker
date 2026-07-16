<template>
  <div id="app" :class="{ 'dark-mode': isDarkMode }">
    <header>
      <h1>🚀 Планер задач</h1>
      <div class="header-controls">
        <button @click="toggleTheme" class="theme-btn">
          {{ isDarkMode ? '☀️ Светлая' : '🌙 Темная' }}
        </button>
        <button v-if="token" @click="logout" class="logout-btn">Выйти</button>
      </div>
    </header>

    <!-- Авторизация -->
    <div v-if="!token" class="auth-container">
      <div class="auth-tabs">
        <button :class="{ active: isLogin }" @click="isLogin = true">Вход</button>
        <button :class="{ active: !isLogin }" @click="isLogin = false">Регистрация</button>
      </div>
      <form @submit.prevent="handleSubmit" class="auth-form">
        <input v-model="form.email" type="email" placeholder="Email" required />
        <input v-model="form.password" type="password" placeholder="Пароль" required />
        <button type="submit">{{ isLogin ? 'Войти' : 'Зарегистрироваться' }}</button>
      </form>
      <p v-if="error" class="error">{{ error }}</p>
    </div>

    <!-- Основной контент -->
    <div v-else class="main-layout">
      <aside class="sidebar">
        <Calendar @date-selected="filterByDate" />

        <!-- Прогресс выполнения -->
        <div class="stats">
          <h3>Прогресс</h3>
          <div class="progress-bar-bg">
            <div class="progress-bar-fill" :style="{ width: progressPercent + '%' }"></div>
          </div>
          <p class="progress-text">
            {{ progressPercent }}% выполнено ({{ completedTasks }} из {{ tasks.length }})
          </p>
        </div>

        <!-- Кнопки экспорта -->
        <div class="export-controls">
          <button @click="exportToJSON" class="export-btn">💾 Скачать backup (JSON)</button>
          <button @click="printToPDF" class="export-btn">🖨️ Печать / PDF</button>
        </div>
      </aside>

      <main class="tasks-container">
        <h2>Мои задачи</h2>

        <!-- Панель управления -->
        <div class="controls-panel">
          <input v-model="searchQuery" placeholder="🔍 Поиск по названию..." class="search-input" />

          <div class="filters">
            <select v-model="filterStatus">
              <option value="all">Все статусы</option>
              <option value="todo">Сделать</option>
              <option value="in_progress">В процессе</option>
              <option value="done">Сделано</option>
            </select>

            <select v-model="filterPriority">
              <option value="all">Все приоритеты</option>
              <option value="high">🔴 Высокий</option>
              <option value="medium">🟡 Средний</option>
              <option value="low">Низкий</option>
            </select>

            <select v-model="sortBy">
              <option value="created">По дате создания</option>
              <option value="priority">По приоритету</option>
              <option value="due_date">По дедлайну</option>
            </select>
          </div>
        </div>

        <!-- Форма создания задачи -->
        <form @submit.prevent="createTask" class="task-form">
          <input v-model="newTask.title" placeholder="Название задачи" required />
          <textarea v-model="newTask.description" placeholder="Описание"></textarea>
          <div class="form-row">
            <select v-model="newTask.priority">
              <option value="low">Низкий приоритет</option>
              <option value="medium">Средний приоритет</option>
              <option value="high">Высокий приоритет</option>
            </select>
            <input v-model="newTask.due_date" type="date" class="due-date-input" />
          </div>
          <button type="submit">Добавить задачу</button>
        </form>

        <!-- Drag-and-Drop список задач -->
        <draggable v-model="tasks" item-key="id" class="tasks-list" @end="onDragEnd">
          <template #item="{ element: task }">
            <div class="task-card" :class="[task.status, { 'is-overdue': isOverdue(task) }]">
              <div class="task-header">
                <h3>{{ task.title }}</h3>
                <span class="priority" :class="task.priority">{{ task.priority }}</span>
              </div>

              <p>{{ task.description }}</p>

              <!-- Визуальный индикатор дедлайна -->
              <div
                v-if="task.due_date"
                class="due-date-badge"
                :class="{ overdue: isOverdue(task) }"
              >
                📅 {{ formatDate(task.due_date) }} <span v-if="isOverdue(task)">(Просрочено!)</span>
              </div>

              <div class="task-footer">
                <select v-model="task.status" @change="updateTaskStatus(task)">
                  <option value="todo">Сделать</option>
                  <option value="in_progress">В процессе</option>
                  <option value="done">Сделано</option>
                </select>
                <button @click="deleteTask(task.id)" class="delete-btn">Удалить</button>
              </div>
            </div>
          </template>
        </draggable>

        <div v-if="filteredTasks.length === 0" class="no-tasks">
          <p>Задачи не найдены. Попробуй изменить фильтры или создай новую!</p>
        </div>
      </main>
    </div>
  </div>
</template>

<script>
import axios from 'axios'
import Calendar from './components/Calendar.vue'
import draggable from 'vuedraggable'

export default {
  components: { Calendar, draggable },
  data() {
    return {
      token: localStorage.getItem('token') || null,
      isLogin: true,
      form: { email: '', password: '' },
      newTask: { title: '', description: '', priority: 'medium', due_date: '' },
      tasks: [],
      error: null,
      selectedDate: null,
      isDarkMode: localStorage.getItem('darkMode') === 'true',
      searchQuery: '',
      filterStatus: 'all',
      filterPriority: 'all',
      sortBy: 'created',
    }
  },

  computed: {
    filteredTasks() {
      let result = [...this.tasks]

      // Поиск
      if (this.searchQuery) {
        const query = this.searchQuery.toLowerCase()
        result = result.filter(
          (t) =>
            t.title.toLowerCase().includes(query) || t.description.toLowerCase().includes(query)
        )
      }

      // Фильтр по статусу
      if (this.filterStatus !== 'all') {
        result = result.filter((t) => t.status === this.filterStatus)
      }

      // Фильтр по приоритету
      if (this.filterPriority !== 'all') {
        result = result.filter((t) => t.priority === this.filterPriority)
      }

      // Сортировка
      const priorityWeight = { high: 3, medium: 2, low: 1 }
      result.sort((a, b) => {
        if (this.sortBy === 'priority') {
          return priorityWeight[b.priority] - priorityWeight[a.priority]
        }
        if (this.sortBy === 'due_date') {
          if (!a.due_date) return 1
          if (!b.due_date) return -1
          return new Date(a.due_date) - new Date(b.due_date)
        }
        return 0
      })

      return result
    },

    completedTasks() {
      return this.tasks.filter((t) => t.status === 'done').length
    },

    progressPercent() {
      if (this.tasks.length === 0) return 0
      return Math.round((this.completedTasks / this.tasks.length) * 100)
    },
  },

  watch: {
    isDarkMode(newValue) {
      localStorage.setItem('darkMode', newValue)
    },
  },

  mounted() {
    if (this.token) {
      this.loadTasks()
    }
    this.checkDeadlines()
  },

  methods: {
    async handleSubmit() {
      try {
        if (this.isLogin) {
          const formData = new FormData()
          formData.append('username', this.form.email)
          formData.append('password', this.form.password)

          const response = await axios.post('/token', formData, {
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
          })

          this.token = response.data.access_token
          localStorage.setItem('token', this.token)
          this.loadTasks()
        } else {
          await axios.post('/register', this.form)
          alert('Регистрация успешна! Теперь войдите.')
          this.isLogin = true
        }
        this.error = null
      } catch (err) {
        this.error = err.response?.data?.detail || 'Ошибка'
      }
    },

    async loadTasks() {
      try {
        const response = await axios.get('/api/v1/tasks/', {
          headers: { Authorization: `Bearer ${this.token}` },
        })
        this.tasks = response.data
      } catch (err) {
        if (err.response?.status === 401) {
          // Токен истек - выходим
          this.logout()
          alert('Сессия истекла. Пожалуйста, войдите снова.')
        } else {
          console.error('Ошибка загрузки задач:', err)
        }
      }
    },

    async createTask() {
      try {
        const response = await axios.post('/api/v1/tasks/', this.newTask, {
          headers: { Authorization: `Bearer ${this.token}` },
        })
        this.tasks.push(response.data)
        this.newTask = { title: '', description: '', priority: 'medium', due_date: '' }
      } catch (err) {
        if (err.response?.status === 401) {
          this.logout()
          alert('Сессия истекла. Пожалуйста, войдите снова.')
        } else {
          console.error('Ошибка создания задачи:', err)
        }
      }
    },

    async updateTaskStatus(task) {
      try {
        await axios.put(
          `/api/v1/tasks/${task.id}`,
          { status: task.status },
          {
            headers: { Authorization: `Bearer ${this.token}` },
          }
        )
      } catch (err) {
        console.error('Ошибка обновления задачи:', err)
      }
    },

    async deleteTask(id) {
      try {
        await axios.delete(`/api/v1/tasks/${id}`, {
          headers: { Authorization: `Bearer ${this.token}` },
        })
        this.tasks = this.tasks.filter((t) => t.id !== id)
      } catch (err) {
        console.error('Ошибка удаления задачи:', err)
      }
    },

    async onDragEnd(event) {
      const task = this.tasks[event.newIndex]
      await this.updateTaskStatus(task)
    },

    isOverdue(task) {
      if (!task.due_date || task.status === 'done') return false
      const today = new Date()
      today.setHours(0, 0, 0, 0)
      const due = new Date(task.due_date)
      return due < today
    },

    formatDate(dateString) {
      return new Date(dateString).toLocaleDateString('ru-RU')
    },

    checkDeadlines() {
      this.tasks.forEach((task) => {
        if (task.due_date && task.status !== 'done') {
          const daysLeft = Math.ceil((new Date(task.due_date) - new Date()) / (1000 * 60 * 60 * 24))
          if (daysLeft === 1 || daysLeft === 0) {
            console.warn(
              `Внимание: задача "${task.title}" должна быть выполнена ${daysLeft === 0 ? 'сегодня' : 'завтра'}!`
            )
          }
        }
      })
    },

    filterByDate(date) {
      this.selectedDate = date
      const dateStr = date.toISOString().split('T')[0]
      this.searchQuery = dateStr
    },

    exportToJSON() {
      const dataStr = JSON.stringify(this.tasks, null, 2)
      const blob = new Blob([dataStr], { type: 'application/json' })
      const url = URL.createObjectURL(blob)
      const link = document.createElement('a')
      link.href = url
      link.download = `tasks_backup_${new Date().toISOString().split('T')[0]}.json`
      link.click()
    },

    printToPDF() {
      window.print()
    },

    toggleTheme() {
      this.isDarkMode = !this.isDarkMode
    },

    logout() {
      this.token = null
      localStorage.removeItem('token')
      this.tasks = []
    },
  },
}
</script>

<style>
:root {
  --bg-color: #f5f5f5;
  --text-color: #333;
  --card-bg: #ffffff;
  --border-color: #ddd;
}

.dark-mode {
  --bg-color: #1a1a2e;
  --text-color: #e0e0e0;
  --card-bg: #16213e;
  --border-color: #0f3460;
}

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  background: var(--bg-color);
  color: var(--text-color);
  transition:
    background 0.3s,
    color 0.3s;
}

#app {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}

header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
  padding-bottom: 20px;
  border-bottom: 2px solid var(--border-color);
}

.header-controls {
  display: flex;
  gap: 10px;
}
.theme-btn,
.logout-btn,
.export-btn {
  padding: 8px 16px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  color: white;
}
.theme-btn {
  background: #9b59b6;
}
.logout-btn {
  background: #e74c3c;
}
.export-btn {
  background: #34495e;
  width: 100%;
  margin-bottom: 10px;
}

.auth-container {
  max-width: 400px;
  margin: 40px auto;
  background: var(--card-bg);
  padding: 30px;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}
.auth-tabs {
  display: flex;
  margin-bottom: 20px;
}
.auth-tabs button {
  flex: 1;
  padding: 10px;
  border: none;
  background: #f0f0f0;
  cursor: pointer;
}
.auth-tabs button.active {
  background: #3498db;
  color: white;
}
.auth-form {
  display: flex;
  flex-direction: column;
  gap: 15px;
}
.auth-form input {
  padding: 12px;
  border: 1px solid var(--border-color);
  border-radius: 4px;
  font-size: 16px;
}
.auth-form button {
  padding: 12px;
  background: #3498db;
  color: white;
  border: none;
  border-radius: 4px;
  font-size: 16px;
  cursor: pointer;
}
.error {
  color: #e74c3c;
  margin-top: 15px;
  text-align: center;
}

.main-layout {
  display: grid;
  grid-template-columns: 300px 1fr;
  gap: 30px;
  align-items: start;
}
.sidebar {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.stats {
  background: var(--card-bg);
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}
.progress-bar-bg {
  background: #eee;
  border-radius: 10px;
  height: 10px;
  margin: 10px 0;
  overflow: hidden;
}
.progress-bar-fill {
  background: #2ecc71;
  height: 100%;
  transition: width 0.5s ease;
}
.progress-text {
  font-size: 14px;
  color: #666;
  text-align: center;
}

.controls-panel {
  background: var(--card-bg);
  padding: 15px;
  border-radius: 8px;
  margin-bottom: 20px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.search-input {
  width: 100%;
  padding: 10px;
  border: 1px solid var(--border-color);
  border-radius: 4px;
  background: var(--bg-color);
  color: var(--text-color);
}
.filters {
  display: flex;
  gap: 10px;
}
.filters select {
  flex: 1;
  padding: 10px;
  border: 1px solid var(--border-color);
  border-radius: 4px;
  background: var(--bg-color);
  color: var(--text-color);
}

.task-form {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-bottom: 30px;
  background: var(--card-bg);
  padding: 20px;
  border-radius: 8px;
}
.form-row {
  display: flex;
  gap: 10px;
}
.form-row select,
.form-row input {
  flex: 1;
  padding: 10px;
  border: 1px solid var(--border-color);
  border-radius: 4px;
}
.task-form button {
  padding: 12px;
  background: #2ecc71;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

.tasks-list {
  display: flex;
  flex-direction: column;
  gap: 15px;
  min-height: 100px;
}

.task-card {
  background: var(--card-bg);
  padding: 20px;
  border-radius: 8px;
  border-left: 4px solid #3498db;
  box-shadow: 0 2px 5px rgba(0, 0, 0, 0.05);
  cursor: grab;
}
.task-card:active {
  cursor: grabbing;
}
.task-card.todo {
  border-left-color: #95a5a6;
}
.task-card.in_progress {
  border-left-color: #f39c12;
}
.task-card.done {
  border-left-color: #2ecc71;
  opacity: 0.7;
}

.task-card.is-overdue {
  border: 2px solid #e74c3c;
  background: #fdf2f2;
}
.dark-mode .task-card.is-overdue {
  background: #2c1a1a;
}

.due-date-badge {
  font-size: 13px;
  color: #666;
  margin: 10px 0;
  padding: 4px 8px;
  background: #f0f0f0;
  border-radius: 4px;
  display: inline-block;
}
.due-date-badge.overdue {
  color: #e74c3c;
  font-weight: bold;
  background: #fadbd8;
}

.task-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
}
.priority {
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 12px;
  text-transform: uppercase;
  font-weight: bold;
}
.priority.low {
  background: #95a5a6;
  color: white;
}
.priority.medium {
  background: #f39c12;
  color: white;
}
.priority.high {
  background: #e74c3c;
  color: white;
}

.task-footer {
  display: flex;
  gap: 10px;
  margin-top: 15px;
}
.task-footer select {
  flex: 1;
  padding: 8px;
  border: 1px solid var(--border-color);
  border-radius: 4px;
  background: var(--bg-color);
  color: var(--text-color);
}
.delete-btn {
  padding: 8px 16px;
  background: #e74c3c;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

.no-tasks {
  text-align: center;
  padding: 40px;
  color: #999;
  background: var(--card-bg);
  border-radius: 8px;
}

@media print {
  .sidebar,
  .controls-panel,
  .task-form,
  .task-footer,
  header button {
    display: none !important;
  }
  .main-layout {
    display: block;
  }
  .task-card {
    break-inside: avoid;
    border: 1px solid #ccc;
    box-shadow: none;
  }
  body {
    background: white;
    color: black;
  }
}
</style>
