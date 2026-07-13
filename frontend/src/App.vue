<template>
  <div id="app">
    <header>
      <h1> Планер - твои задачи</h1>
      <button v-if="token" @click="logout">Выйти</button>
    </header>

    <!-- Авторизация/Регистрация -->
    <div v-if="!token" class="auth-container">
      <div class="auth-tabs">
        <button :class="{ active: isLogin }" @click="isLogin = true">Вход</button>
        <button :class="{ active: !isLogin }" @click="isLogin = false">Регистрация</button>
      </div>

      <form @submit.prevent="handleSubmit" class="auth-form">
        <input 
          v-model="form.email" 
          type="email" 
          placeholder="Email" 
          required
        >
        <input 
          v-model="form.password" 
          type="password" 
          placeholder="Пароль" 
          required
        >
        <button type="submit">{{ isLogin ? 'Войти' : 'Зарегистрироваться' }}</button>
      </form>
      
      <p v-if="error" class="error">{{ error }}</p>
    </div>

    <!-- Задачи -->
    <div v-else class="tasks-container">
      <h2>Мои задачи</h2>
      
      <!-- Форма создания задачи -->
      <form @submit.prevent="createTask" class="task-form">
        <input v-model="newTask.title" placeholder="Название задачи" required>
        <textarea v-model="newTask.description" placeholder="Описание"></textarea>
        <select v-model="newTask.priority">
          <option value="low">Низкий приоритет</option>
          <option value="medium">Средний приоритет</option>
          <option value="high">Высокий приоритет</option>
        </select>
        <button type="submit">Добавить задачу</button>
      </form>

      <!-- Список задач -->
      <div v-if="tasks.length === 0" class="no-tasks">
        <p>Нет задач. Создайте первую!</p>
      </div>

      <div v-else class="tasks-list">
        <div v-for="task in tasks" :key="task.id" class="task-card" :class="task.status">
          <div class="task-header">
            <h3>{{ task.title }}</h3>
            <span class="priority" :class="task.priority">{{ task.priority }}</span>
          </div>
          <p>{{ task.description }}</p>
          <div class="task-footer">
            <select v-model="task.status" @change="updateTaskStatus(task)">
              <option value="todo">Сделать</option>
              <option value="in_progress">В процессе</option>
              <option value="done">Сделано</option>
            </select>
            <button @click="deleteTask(task.id)" class="delete-btn">Удалить</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  data() {
    return {
      token: localStorage.getItem('token') || null,
      isLogin: true,
      form: {
        email: '',
        password: ''
      },
      newTask: {
        title: '',
        description: '',
        priority: 'medium'
      },
      tasks: [],
      error: null
    }
  },

  mounted() {
    if (this.token) {
      this.loadTasks()
    }
  },

  methods: {
    async handleSubmit() {
      try {
        if (this.isLogin) {
          // Логин
          const formData = new FormData()
          formData.append('username', this.form.email)
          formData.append('password', this.form.password)
          
          const response = await axios.post('/token', formData, {
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
          })
          
          this.token = response.data.access_token
          localStorage.setItem('token', this.token)
          this.loadTasks()
        } else {
          // Регистрация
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
          headers: { Authorization: `Bearer ${this.token}` }
        })
        this.tasks = response.data
      } catch (err) {
        console.error('Ошибка загрузки задач:', err)
      }
    },

    async createTask() {
      try {
        const response = await axios.post('/api/v1/tasks/', this.newTask, {
          headers: { Authorization: `Bearer ${this.token}` }
        })
        this.tasks.push(response.data)
        this.newTask = { title: '', description: '', priority: 'medium' }
      } catch (err) {
        console.error('Ошибка создания задачи:', err)
      }
    },

    async updateTaskStatus(task) {
      try {
        await axios.put(`/api/v1/tasks/${task.id}`, { status: task.status }, {
          headers: { Authorization: `Bearer ${this.token}` }
        })
      } catch (err) {
        console.error('Ошибка обновления задачи:', err)
      }
    },

    async deleteTask(id) {
      try {
        await axios.delete(`/api/v1/tasks/${id}`, {
          headers: { Authorization: `Bearer ${this.token}` }
        })
        this.tasks = this.tasks.filter(t => t.id !== id)
      } catch (err) {
        console.error('Ошибка удаления задачи:', err)
      }
    },

    logout() {
      this.token = null
      localStorage.removeItem('token')
      this.tasks = []
    }
  }
}
</script>

<style>
* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  background: #f5f5f5;
}

#app {
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
}

header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
  padding-bottom: 20px;
  border-bottom: 2px solid #ddd;
}

header h1 {
  color: #333;
}

header button {
  padding: 8px 16px;
  background: #e74c3c;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

/* Авторизация */
.auth-container {
  max-width: 400px;
  margin: 0 auto;
  background: white;
  padding: 30px;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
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
  border: 1px solid #ddd;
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

/* Задачи */
.tasks-container h2 {
  margin-bottom: 20px;
  color: #333;
}

.task-form {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-bottom: 30px;
  background: white;
  padding: 20px;
  border-radius: 8px;
}

.task-form input,
.task-form textarea,
.task-form select {
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 14px;
}

.task-form textarea {
  min-height: 80px;
  resize: vertical;
}

.task-form button {
  padding: 12px;
  background: #2ecc71;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 16px;
}

.no-tasks {
  text-align: center;
  padding: 40px;
  color: #999;
  background: white;
  border-radius: 8px;
}

.tasks-list {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.task-card {
  background: white;
  padding: 20px;
  border-radius: 8px;
  border-left: 4px solid #3498db;
}

.task-card.todo { border-left-color: #95a5a6; }
.task-card.in_progress { border-left-color: #f39c12; }
.task-card.done { border-left-color: #2ecc71; }

.task-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
}

.task-header h3 {
  color: #333;
}

.priority {
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 12px;
  text-transform: uppercase;
}

.priority.low { background: #95a5a6; color: white; }
.priority.medium { background: #f39c12; color: white; }
.priority.high { background: #e74c3c; color: white; }

.task-footer {
  display: flex;
  gap: 10px;
  margin-top: 15px;
}

.task-footer select {
  flex: 1;
  padding: 8px;
  border: 1px solid #ddd;
  border-radius: 4px;
}

.delete-btn {
  padding: 8px 16px;
  background: #e74c3c;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}
</style>