# Troubleshooting Guide: AI-native Textbook

## Overview

This guide provides solutions to common issues that may arise when using or deploying the AI-native textbook with RAG chatbot. If you encounter a problem not listed here, please refer to the support section at the end of this document.

## Common Issues

### Backend Service Issues

#### 1. Service won't start
**Problem**: The backend service fails to start with an error.

**Solutions**:
- Check that all required environment variables are set:
  ```bash
  env | grep -E "(QDRANT|NEON|COHERE|OPENAI|BACKEND)"
  ```
- Verify that all dependencies are installed:
  ```bash
  cd backend
  pip install -r requirements.txt
  ```
- Check the logs for specific error messages:
  ```bash
  tail -f app.log
  ```

#### 2. Database connection errors
**Problem**: The application cannot connect to the Neon database.

**Solutions**:
- Verify the `NEON_DATABASE_URL` environment variable is correct
- Check that the database is accessible from your network
- Ensure the database credentials are valid
- Verify the database is running and not in a paused state

#### 3. Qdrant connection errors
**Problem**: The application cannot connect to the Qdrant vector store.

**Solutions**:
- Verify the `QDRANT_URL` and `QDRANT_API_KEY` environment variables
- Check that the Qdrant cluster is accessible from your network
- Ensure the API key has the necessary permissions
- Verify the Qdrant service is running and responsive

#### 4. API keys not working
**Problem**: External services (Cohere, OpenAI) return authentication errors.

**Solutions**:
- Verify the `COHERE_API_KEY` and `OPENAI_API_KEY` environment variables
- Check that the API keys are valid and not expired
- Ensure you have sufficient credits for the services
- Verify the API endpoints are accessible from your network

### Frontend Issues

#### 1. Frontend won't build
**Problem**: The frontend fails to build with errors.

**Solutions**:
- Ensure you have Node.js 18 or higher installed
- Clear the npm cache:
  ```bash
  npm cache clean --force
  ```
- Delete node_modules and reinstall:
  ```bash
  rm -rf node_modules package-lock.json
  npm install
  ```
- Check that all required environment variables are set for the build

#### 2. Chatbot widget not appearing
**Problem**: The chatbot widget doesn't appear on textbook pages.

**Solutions**:
- Verify the ChatbotWidget component is properly integrated in the Layout wrapper
- Check that the backend API endpoint is accessible from the frontend
- Ensure the API URL is correctly configured
- Check browser console for JavaScript errors

#### 3. Content not displaying correctly
**Problem**: Textbook content doesn't render properly or displays errors.

**Solutions**:
- Verify the content files are in the correct format (MDX)
- Check that all required frontmatter is included in content files
- Ensure the Docusaurus configuration is correct
- Check browser console for rendering errors

### RAG System Issues

#### 1. Chatbot responses are not relevant
**Problem**: The RAG chatbot provides responses that are not relevant to the questions.

**Solutions**:
- Ensure content has been properly indexed in the system
- Check that the content ingestion process completed successfully
- Verify the embedding model is working correctly
- Consider adjusting the retrieval parameters (top-k, threshold)

#### 2. Slow chatbot responses
**Problem**: The RAG chatbot takes too long to respond to queries.

**Solutions**:
- Check the performance of external services (Cohere, OpenAI)
- Verify the Qdrant vector store is responding quickly
- Consider caching frequently asked questions
- Monitor system resources for potential bottlenecks

#### 3. Content not found for queries
**Problem**: The chatbot reports "no content found" even for valid queries.

**Solutions**:
- Verify content has been properly indexed
- Check that the content is in the right format and location
- Ensure the content contains the information being queried
- Verify the search/retrieval functionality is working

### Deployment Issues

#### 1. Deployment fails
**Problem**: The application fails to deploy to the target platform.

**Solutions**:
- Check that all environment variables are properly configured
- Verify that the deployment platform has access to external services
- Ensure all required files are included in the deployment package
- Check the deployment logs for specific error messages

#### 2. Performance issues in production
**Problem**: The application performs poorly in the production environment.

**Solutions**:
- Monitor resource usage (CPU, memory, network)
- Check that the database connection pool is properly configured
- Verify the CDN is properly serving static assets
- Consider scaling the backend service

#### 3. CORS errors
**Problem**: Cross-Origin Resource Sharing errors when frontend tries to access backend.

**Solutions**:
- Verify CORS settings in the backend configuration
- Ensure the frontend domain is allowed in the backend settings
- Check that the API URL is correctly configured in the frontend
- Verify the deployment domains are correctly configured

## Debugging Steps

### General Debugging
1. Check application logs for error messages
2. Verify all environment variables are set correctly
3. Test connectivity to external services
4. Review recent changes that might have introduced the issue

### Backend Debugging
1. Enable debug logging in the backend:
   ```bash
   export LOG_LEVEL=DEBUG
   ```
2. Check the database connection:
   ```bash
   python -c "from src.models.database import engine; engine.connect()"
   ```
3. Test external service connectivity:
   ```bash
   curl -X GET "https://api.cohere.ai/check-api-key" -H "Authorization: Bearer $COHERE_API_KEY"
   ```

### Frontend Debugging
1. Open browser developer tools and check the Console tab for errors
2. Check the Network tab for failed API requests
3. Verify all required environment variables are available to the frontend
4. Test API endpoints directly using tools like curl or Postman

## Performance Issues

### Slow Response Times
- Monitor external API response times (Cohere, OpenAI)
- Check database query performance
- Verify Qdrant vector search performance
- Monitor system resource usage

### High Resource Usage
- Profile the application to identify bottlenecks
- Check for memory leaks in long-running processes
- Verify proper connection pooling for databases and external services
- Consider implementing caching for frequently accessed data

## Security Issues

### Authentication Problems
- Verify API keys are not exposed in client-side code
- Check that sensitive information is properly protected
- Ensure proper authentication for administrative endpoints
- Review access logs for unauthorized access attempts

### Data Security
- Verify sensitive data is encrypted in transit
- Check that database connections use SSL
- Ensure proper validation of user inputs
- Review security headers configuration

## Support and Resources

### Getting Help
- Check the project documentation and FAQs
- Search the project's issue tracker for similar problems
- Review the logs for error details
- Use debugging tools to isolate the issue

### Useful Commands
```bash
# Check backend health
curl http://localhost:8000/api/v1/health

# Test content endpoint
curl http://localhost:8000/api/v1/content/modules

# Check frontend build
cd frontend && npm run build

# Monitor logs
tail -f backend/app.log

# Check environment variables
env | grep -E "(QDRANT|NEON|COHERE|OPENAI)"
```

### Log Analysis
- Look for error patterns in the logs
- Check timestamps to correlate events
- Review stack traces for detailed error information
- Monitor for recurring issues that might indicate systemic problems

## When to Escalate

Contact the development team if you encounter:
- Systematic issues affecting multiple users
- Security vulnerabilities
- Data corruption or loss
- Performance problems that impact user experience
- Issues that persist after following troubleshooting steps

## Reporting Issues

When reporting an issue, please include:
- Detailed description of the problem
- Steps to reproduce the issue
- Expected vs. actual behavior
- Environment information (OS, browser, version)
- Relevant log entries or error messages
- Screenshots if applicable
- Any recent changes that might be related