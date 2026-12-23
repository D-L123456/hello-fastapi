"""GET /items 接口与查询参数校验测试"""
import unittest

from fastapi.testclient import TestClient

from app.main import app


class ItemsEndpointTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)

    def test_default_returns_200_and_list(self):
        response = self.client.get("/items")
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertIsInstance(payload, list)
        self.assertTrue(payload)
        for item in payload:
            self.assertEqual(set(item.keys()), {"id", "name"})
            self.assertIsInstance(item["id"], int)
            self.assertIsInstance(item["name"], str)

    def test_default_limit_is_ten(self):
        response = self.client.get("/items")
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(len(payload), 10)
        self.assertEqual([item["id"] for item in payload], list(range(1, 11)))

    def test_skip_and_limit_slice(self):
        response = self.client.get("/items", params={"skip": 2, "limit": 3})
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual([item["id"] for item in payload], [3, 4, 5])

    def test_skip_beyond_data_returns_empty_list(self):
        response = self.client.get("/items", params={"skip": 999, "limit": 10})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), [])

    def test_negative_skip_returns_422(self):
        response = self.client.get("/items", params={"skip": -1})
        self.assertEqual(response.status_code, 422)

    def test_limit_zero_returns_422(self):
        response = self.client.get("/items", params={"limit": 0})
        self.assertEqual(response.status_code, 422)

    def test_limit_over_100_returns_422(self):
        response = self.client.get("/items", params={"limit": 101})
        self.assertEqual(response.status_code, 422)

    def test_non_integer_params_return_422(self):
        for params in ({"skip": "abc"}, {"limit": "abc"}):
            with self.subTest(params=params):
                response = self.client.get("/items", params=params)
                self.assertEqual(response.status_code, 422)

    def test_docs_exposes_items_query_params(self):
        self.assertEqual(self.client.get("/docs").status_code, 200)
        schema = self.client.get("/openapi.json")
        self.assertEqual(schema.status_code, 200)
        params = schema.json()["paths"]["/items"]["get"]["parameters"]
        by_name = {param["name"]: param for param in params}
        self.assertEqual(set(by_name.keys()), {"skip", "limit"})

        skip_schema = by_name["skip"]["schema"]
        self.assertEqual(skip_schema["type"], "integer")
        self.assertEqual(skip_schema["default"], 0)
        self.assertEqual(skip_schema["minimum"], 0)

        limit_schema = by_name["limit"]["schema"]
        self.assertEqual(limit_schema["type"], "integer")
        self.assertEqual(limit_schema["default"], 10)
        self.assertEqual(limit_schema["minimum"], 1)
        self.assertEqual(limit_schema["maximum"], 100)

    def test_existing_endpoints_unchanged(self):
        root = self.client.get("/")
        self.assertEqual(root.status_code, 200)
        self.assertEqual(root.json(), {"message": "Hello, World!"})

        health = self.client.get("/health")
        self.assertEqual(health.status_code, 200)
        self.assertEqual(health.json(), {"status": "ok", "service": "hello-fastapi"})


if __name__ == "__main__":
    unittest.main()