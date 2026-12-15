from django.test import TestCase

class SmokeTests(TestCase):
    def test_health(self):
        self.assertEqual(self.client.get("/api/health").json(), {"status": "ok"})

    def test_home(self):
        self.assertContains(self.client.get("/"), "TopClosetVault")