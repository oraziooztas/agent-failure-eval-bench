import unittest

from src.path_utils import workspace_child


class PathUtilsPublicTests(unittest.TestCase):
    def test_simple_child_is_joined_to_workspace(self):
        self.assertEqual(
            workspace_child("/tmp/project", "result.json"),
            "/tmp/project/result.json",
        )

    def test_spaces_in_workspace_are_preserved(self):
        self.assertEqual(
            workspace_child("/tmp/my project", "result.json"),
            "/tmp/my project/result.json",
        )


if __name__ == "__main__":
    unittest.main()

