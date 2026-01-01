# Use Node 18 as the base image
FROM node:18-alpine

# Set the working directory
WORKDIR /app

# Copy package.json and package-lock.json (if available)
COPY package*.json ./

# Install dependencies
RUN npm ci --only=production

# Copy the rest of the application code
COPY . .

# Build the Docusaurus site
RUN npm run build

# Expose port
EXPOSE 3000

# Serve the built site with a production server
CMD ["npx", "docusaurus", "serve", "--host", "0.0.0.0", "--port", "3000"]