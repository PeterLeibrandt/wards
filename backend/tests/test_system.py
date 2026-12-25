import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import app


class SystemTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_liveness(self):
        response = self.client.get("/api/v1/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok", "service": "wards-api"})

    def test_database_required_for_readiness(self):
        with patch("app.api.router.get_settings", return_value=Settings(database_url=None, _env_file=None)):
            response = self.client.get("/api/v1/ready")
        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.json(), {"status": "not_ready", "database": "not_configured"})

    def test_no_patient_endpoint_before_authentication(self):
        response = self.client.get("/api/v1/patients")
        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()
