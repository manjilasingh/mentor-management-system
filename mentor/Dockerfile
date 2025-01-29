# Use an official Node LTS image
FROM node:18

# Create app directory
WORKDIR /usr/src/app

# Copy package*.json
COPY package*.json ./

# Install dependencies
RUN npm install

# Copy the rest of the frontend code
COPY . .

# Expose port 3000
EXPOSE 3000

# Start the frontend
CMD ["npm", "start"]
