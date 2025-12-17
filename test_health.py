import requests

# Verify code via GET request
URL = "https://python-cicd-demo-jade-test-fybebzh6amcycdck.southafricanorth-01.azurewebsites.net/health"

def test_health_endpoint():
    response = requests.get(URL)
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

if __name__ == "__main__":
    test_health_endpoint()
    print("Health check passed ✅")

