FROM node:22-slim

WORKDIR /app

# Instalar dependencias de Node
COPY package.json package-lock.json ./
RUN npm ci

# Copiar el código fuente del frontend
COPY . .

# Exponer el puerto de Vite
EXPOSE 5173

# Ejecutar Vite escuchando en 0.0.0.0
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0", "--port", "5173"]
