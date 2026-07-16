<template>
  <div class="calendar">
    <div class="calendar-header">
      <button @click="prevMonth" class="nav-btn">&lt;</button>
      <div class="calendar-month-year">{{ currentMonthName }} {{ currentYear }}</div>
      <button @click="nextMonth" class="nav-btn">&gt;</button>
    </div>

    <div class="calendar-weekdays">
      <div v-for="day in weekdays" :key="day" class="weekday">{{ day }}</div>
    </div>

    <div class="calendar-days">
      <div
        v-for="cell in calendarDays"
        :key="cell.date || cell.isEmpty"
        class="calendar-day"
        :class="{
          today: cell.isToday,
          empty: cell.isEmpty,
          'has-tasks': cell.hasTasks,
        }"
        @click="cell.isEmpty ? null : selectDate(cell)"
      >
        {{ cell.day }}
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'Calendar',
  data() {
    return {
      currentDate: new Date(),
      selectedDate: null,
      weekdays: ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс'],
    }
  },

  computed: {
    currentYear() {
      return this.currentDate.getFullYear()
    },

    currentMonth() {
      return this.currentDate.getMonth()
    },

    currentMonthName() {
      const months = [
        'Январь',
        'Февраль',
        'Март',
        'Апрель',
        'Май',
        'Июнь',
        'Июль',
        'Август',
        'Сентябрь',
        'Октябрь',
        'Ноябрь',
        'Декабрь',
      ]
      return months[this.currentMonth]
    },

    calendarDays() {
      const year = this.currentYear
      const month = this.currentMonth

      const firstDayOfMonth = new Date(year, month, 1)
      const daysInMonth = new Date(year, month + 1, 0).getDate()

      // Определяем день недели (0 - Вс, 1 - Пн, ..., 6 - Сб)
      let startingDay = firstDayOfMonth.getDay()
      // Сдвигаем, чтобы неделя начиналась с понедельника (Пн=0, Вс=6)
      startingDay = startingDay === 0 ? 6 : startingDay - 1

      const days = []

      // Пустые ячейки до начала месяца
      for (let i = 0; i < startingDay; i++) {
        days.push({ isEmpty: true })
      }

      // Дни месяца
      const today = new Date()
      for (let day = 1; day <= daysInMonth; day++) {
        const date = new Date(year, month, day)
        const isToday = date.toDateString() === today.toDateString()

        // Здесь можно добавить проверку на наличие задач
        // Пока заглушка - всегда false
        const hasTasks = false

        days.push({
          day,
          date,
          isToday,
          hasTasks,
        })
      }

      return days
    },
  },

  methods: {
    prevMonth() {
      this.currentDate = new Date(this.currentYear, this.currentMonth - 1, 1)
    },

    nextMonth() {
      this.currentDate = new Date(this.currentYear, this.currentMonth + 1, 1)
    },

    selectDate(cell) {
      this.selectedDate = cell.date
      this.$emit('date-selected', cell.date)
    },
  },
}
</script>

<style scoped>
.calendar {
  background: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}

.dark-mode .calendar {
  background: #16213e;
}

.calendar-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.calendar-header button {
  background: #3498db;
  color: white;
  border: none;
  border-radius: 4px;
  width: 30px;
  height: 30px;
  cursor: pointer;
  font-size: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.calendar-header button:hover {
  background: #2980b9;
}

.calendar-month-year {
  font-weight: bold;
  color: #333;
  font-size: 16px;
}

.dark-mode .calendar-month-year {
  color: #e0e0e0;
}

.calendar-weekdays {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 5px;
  margin-bottom: 10px;
}

.weekday {
  text-align: center;
  font-weight: bold;
  color: #666;
  font-size: 12px;
  padding: 5px;
}

.dark-mode .weekday {
  color: #a0a0a0;
}

.calendar-days {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 5px;
}

.calendar-day {
  aspect-ratio: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 4px;
  cursor: default;
  font-size: 14px;
  position: relative;
  color: #333;
}

.dark-mode .calendar-day {
  color: #e0e0e0;
}

.calendar-day:not(.empty) {
  cursor: pointer;
}

.calendar-day:not(.empty):hover {
  background: #f0f0f0;
}

.dark-mode .calendar-day:not(.empty):hover {
  background: #0f3460;
}

.calendar-day.today {
  background: #3498db;
  color: white;
  font-weight: bold;
}

.calendar-day.has-tasks::after {
  content: '';
  position: absolute;
  bottom: 2px;
  width: 4px;
  height: 4px;
  background: #e74c3c;
  border-radius: 50%;
}

.calendar-day.empty {
  cursor: default;
  background: transparent;
}
</style>
