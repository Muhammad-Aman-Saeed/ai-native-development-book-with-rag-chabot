# Validation Guide: AI-native Textbook

## Overview

This document provides validation steps to ensure the AI-native textbook system is working correctly. Follow these steps to verify all components are functioning as expected.

## Pre-deployment Validation

### Environment Setup
1. Verify all required environment variables are set:
   - QDRANT_URL
   - QDRANT_API_KEY
   - QDRANT_COLLECTION_NAME
   - NEON_DATABASE_URL
   - COHERE_API_KEY
   - OPENAI_API_KEY (optional, fallback)
   - BACKEND_HOST
   - BACKEND_PORT

2. Check that all required services are accessible:
   - Qdrant Cloud cluster
   - Neon Postgres database
   - Cohere/OpenAI API endpoints

### Dependency Validation
1. Verify backend dependencies:
   ```bash
   cd backend
   pip check
   ```

2. Verify frontend dependencies:
   ```bash
   cd frontend
   npm audit
   ```

## Deployment Validation

### Backend Service Validation
1. Start the backend service:
   ```bash
   cd backend
   uvicorn main:app --reload
   ```

2. Verify the service is running:
   ```bash
   curl http://localhost:8000/
   ```

3. Check the health endpoint:
   ```bash
   curl http://localhost:8000/api/v1/health
   ```

### Frontend Service Validation
1. Start the frontend:
   ```bash
   cd frontend
   npm run start
   ```

2. Verify the site is accessible at http://localhost:3000

### API Endpoint Validation
1. Test content endpoints:
   ```bash
   curl http://localhost:8000/api/v1/content/modules
   ```

2. Test chat endpoints (with mocked services):
   ```bash
   curl -X POST http://localhost:8000/api/v1/chat/query \
     -H "Content-Type: application/json" \
     -d '{"query": "test", "session_id": "test-session"}'
   ```

3. Test hardware endpoints:
   ```bash
   curl http://localhost:8000/api/v1/hardware/components
   ```

4. Test assessment endpoints:
   ```bash
   curl http://localhost:8000/api/v1/assessments/
   ```

## Content Ingestion Validation

### Ingestion Process
1. Run the content ingestion script:
   ```bash
   cd backend
   python -m scripts.ingest_content --source-path /path/to/test/content
   ```

2. Verify content was indexed by searching:
   ```bash
   curl "http://localhost:8000/api/v1/content/search?q=test"
   ```

### RAG Functionality
1. Test the RAG chatbot with a query related to the ingested content
2. Verify the response is relevant and properly sourced
3. Check that source attribution is working correctly

## Frontend Validation

### UI Components
1. Verify the chatbot widget appears and functions correctly
2. Test the chatbot with various queries
3. Verify selected text functionality works
4. Check that all textbook content is displayed correctly
5. Verify navigation between modules and chapters works

### Responsive Design
1. Test the site on various screen sizes
2. Verify the layout adapts correctly
3. Check that all interactive elements are accessible on mobile

### Accessibility
1. Verify the site is navigable with keyboard only
2. Check that screen readers can properly interpret the content
3. Verify proper contrast ratios for text
4. Test with accessibility tools like axe-core

## Performance Validation

### Response Times
1. Measure API response times under normal load
2. Test performance with concurrent requests
3. Verify static content loads quickly
4. Check that the RAG system responds within acceptable timeframes

### Resource Usage
1. Monitor memory usage under load
2. Check database connection pooling
3. Verify efficient use of external API calls

## Security Validation

### Input Sanitization
1. Test API endpoints with malicious input
2. Verify HTML is properly escaped
3. Check that XSS attempts are blocked

### Authentication
1. Verify that protected endpoints require proper authentication
2. Test rate limiting functionality
3. Check that sensitive information is not exposed

## Integration Validation

### End-to-End Testing
1. Perform complete user journey tests
2. Verify all components work together
3. Test error handling across the system
4. Validate data flow between components

### Cross-Component Validation
1. Verify frontend-backend communication
2. Test content flow from ingestion to display
3. Validate RAG pipeline from query to response

## Error Handling Validation

### Graceful Degradation
1. Test behavior when external services are unavailable
2. Verify fallback mechanisms work
3. Check that error messages are user-friendly
4. Validate that system remains stable during errors

## Monitoring Validation

### Logging
1. Verify that all important events are logged
2. Check that logs contain sufficient information for debugging
3. Test log rotation and retention

### Metrics
1. Verify performance metrics are being collected
2. Check that error rates are being tracked
3. Validate that usage metrics are accurate

## Deployment-Specific Validation

### Production Environment
1. Verify HTTPS is properly configured
2. Check that all environment variables are set correctly
3. Validate security headers are present
4. Test backup and recovery procedures

## Validation Checklist

### Backend
- [ ] API endpoints are accessible
- [ ] Database connections are working
- [ ] External service integrations are functional
- [ ] Error handling is appropriate
- [ ] Performance meets requirements

### Frontend
- [ ] Site loads correctly
- [ ] All content displays properly
- [ ] Chatbot widget functions
- [ ] Responsive design works
- [ ] Accessibility features work

### RAG System
- [ ] Content ingestion works
- [ ] Search functionality works
- [ ] Chat responses are relevant
- [ ] Source attribution is correct

### Security
- [ ] Input sanitization is effective
- [ ] Authentication is working
- [ ] Rate limiting is active
- [ ] Sensitive data is protected

## Troubleshooting

### Common Issues
1. **API endpoints returning 500 errors**: Check logs for specific error messages
2. **Chatbot not responding**: Verify external API keys and connectivity
3. **Content not displaying**: Check content ingestion and indexing
4. **Performance issues**: Monitor resource usage and optimize as needed

### Verification Commands
```bash
# Health check
curl http://localhost:8000/api/v1/health

# Content check
curl http://localhost:8000/api/v1/content/modules

# Performance test
ab -n 100 -c 10 http://localhost:8000/api/v1/health
```

## Validation Report

After completing the validation, document:
- Any issues found and their resolution
- Performance metrics
- Security findings
- Recommendations for improvements