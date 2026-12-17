import unittest
from experiments.policy_demo import validate


class PolicyTests(unittest.TestCase):
    def test_allowed_widgets(self):
        for widget in ("overview", "status"):
            self.assertTrue(validate({"operation": "view_widget", "widget": widget}).accepted)

    def test_brightness_boundaries(self):
        for value in (0, 50, 100):
            self.assertTrue(validate({"operation": "set_demo_brightness", "value": value}).accepted)

    def test_invalid_brightness(self):
        for value in (-1, 101, True, 7.0, "50", None):
            with self.subTest(value=value):
                self.assertEqual(validate({"operation": "set_demo_brightness", "value": value}).reason,
                                 "invalid_brightness")

    def test_missing_extra_fields(self):
        for proposal in ({"operation": "view_widget"},
                         {"operation": "view_widget", "widget": "overview", "extra": 1},
                         {"operation": "set_demo_brightness"}):
            self.assertEqual(validate(proposal).reason, "invalid_fields")

    def test_unknown_widget(self):
        for widget in ("unknown", [], None):
            self.assertEqual(validate({"operation": "view_widget", "widget": widget}).reason,
                             "unknown_widget")

    def test_unsupported_operation(self):
        self.assertEqual(validate({"operation": "unrecognized"}).reason, "unsupported_operation")

    def test_invalid_structure(self):
        for proposal in (None, [], "text", {}, {"operation": []}):
            self.assertEqual(validate(proposal).reason, "invalid_structure")


if __name__ == "__main__":
    unittest.main()
