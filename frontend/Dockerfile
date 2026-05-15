FROM node:20-alpine

WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .

EXPOSE 3333

CMD ["npx", "vite", "--host", "0.0.0.0", "--port", "3333"]
