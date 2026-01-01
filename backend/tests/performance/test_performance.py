import pytest
import time
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_health_endpoint_performance():
    """Test that health endpoint responds within 100ms"""
    start_time = time.time()
    response = client.get("/api/v1/health")
    end_time = time.time()
    
    response_time = (end_time - start_time) * 1000  # Convert to milliseconds
    assert response.status_code == 200
    assert response_time < 100, f"Health endpoint took {response_time}ms, expected < 100ms"


def test_modules_endpoint_performance():
    """Test that modules endpoint responds within 500ms"""
    start_time = time.time()
    response = client.get("/api/v1/content/modules")
    end_time = time.time()
    
    response_time = (end_time - start_time) * 1000  # Convert to milliseconds
    assert response.status_code in [200, 404]  # 404 is acceptable if no modules exist
    assert response_time < 500, f"Modules endpoint took {response_time}ms, expected < 500ms"


def test_search_endpoint_performance():
    """Test that search endpoint responds within 1000ms"""
    start_time = time.time()
    response = client.get("/api/v1/content/search", params={"q": "test"})
    end_time = time.time()
    
    response_time = (end_time - start_time) * 1000  # Convert to milliseconds
    assert response.status_code == 200
    assert response_time < 1000, f"Search endpoint took {response_time}ms, expected < 1000ms"


def test_root_endpoint_performance():
    """Test that root endpoint responds within 50ms"""
    start_time = time.time()
    response = client.get("/")
    end_time = time.time()
    
    response_time = (end_time - start_time) * 1000  # Convert to milliseconds
    assert response.status_code == 200
    assert response_time < 50, f"Root endpoint took {response_time}ms, expected < 50ms"


def test_multiple_concurrent_requests_performance():
    """Test performance under concurrent load"""
    import concurrent.futures
    
    def make_request():
        start_time = time.time()
        response = client.get("/api/v1/content/modules")
        end_time = time.time()
        return (response.status_code, (end_time - start_time) * 1000)  # response time in ms
    
    # Make 10 concurrent requests
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        futures = [executor.submit(make_request) for _ in range(10)]
        results = [future.result() for future in futures]
    
    # All requests should succeed
    for status_code, response_time in results:
        assert status_code in [200, 404], f"Request failed with status {status_code}"
    
    # Calculate average response time
    response_times = [rt for _, rt in results]
    avg_response_time = sum(response_times) / len(response_times)
    
    assert avg_response_time < 1000, f"Average response time {avg_response_time}ms is too slow for concurrent requests"


def test_search_with_multiple_queries_performance():
    """Test search performance with different query types"""
    queries = ["test", "robotics", "ai", "neural", "algorithm"]
    
    for query in queries:
        start_time = time.time()
        response = client.get("/api/v1/content/search", params={"q": query})
        end_time = time.time()
        
        response_time = (end_time - start_time) * 1000  # Convert to milliseconds
        assert response.status_code == 200
        assert response_time < 1000, f"Search for '{query}' took {response_time}ms, expected < 1000ms"


def test_api_overhead():
    """Test that API overhead is minimal"""
    # Measure the time for a simple endpoint
    times = []
    for _ in range(5):
        start_time = time.time()
        response = client.get("/api/v1/health")
        end_time = time.time()
        times.append((end_time - start_time) * 1000)  # Convert to milliseconds
    
    avg_time = sum(times) / len(times)
    assert avg_time < 50, f"Average API overhead {avg_time}ms is too high"
    
    # Ensure consistency (response times shouldn't vary wildly)
    max_time = max(times)
    min_time = min(times)
    assert (max_time - min_time) < 100, f"Response time variation too high: {max_time - min_time}ms"


def test_memory_usage_stability():
    """Test that repeated requests don't cause memory leaks (simulated)"""
    # This is a simplified test - in a real scenario, we'd monitor actual memory
    # Here we just ensure response times don't degrade significantly over multiple requests
    
    initial_times = []
    for _ in range(5):
        start_time = time.time()
        client.get("/api/v1/health")
        end_time = time.time()
        initial_times.append((end_time - start_time) * 1000)
    
    # Make many requests
    for _ in range(20):
        client.get("/api/v1/health")
    
    # Test response times again
    final_times = []
    for _ in range(5):
        start_time = time.time()
        client.get("/api/v1/health")
        end_time = time.time()
        final_times.append((end_time - start_time) * 1000)
    
    initial_avg = sum(initial_times) / len(initial_times)
    final_avg = sum(final_times) / len(final_times)
    
    # Ensure performance didn't significantly degrade
    assert final_avg < initial_avg * 2, f"Performance significantly degraded: {initial_avg}ms -> {final_avg}ms"