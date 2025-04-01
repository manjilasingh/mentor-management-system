# Use an official Node LTS image
FROM node:18

# Create app directory
WORKDIR /usr/src/app

# Write the SSL certificate to a file inside the frontend container
#ARG SSL_CERT
#RUN echo "$SSL_CERT" | base64 --decode > ./selfsigned.crt
#ARG SSL_KEY
#RUN echo "$SSL_KEY" | base64 --decode > ./selfsigned.key

# Validate SSL files
# RUN echo "test"

COPY package*.json ./

# Install dependencies
RUN npm install

# Copy the rest of the frontend code
COPY . .

# Expose port 3000
EXPOSE 3000

# Start the frontend
CMD ["npm", "start"]
