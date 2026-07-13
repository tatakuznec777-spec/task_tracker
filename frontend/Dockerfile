FROM node:20-alpine

WORKDIR /app

# Копируем package.json
COPY package*.json ./
RUN npm install

# Копируем код
COPY . .

# Открываем порт
EXPOSE 3000

# Запускаем
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]