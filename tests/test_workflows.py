import json
import os
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import yaml


def load(path):
    return yaml.safe_load(Path(path).read_text())


def workflow(name):
    return load(f".github/workflows/{name}.yml")["jobs"]


def action_inputs(job, name):
    return next(s["with"] for s in job["steps"] if s.get("uses") == f"$/actions/{name}")


def action_script(name):
    steps = load(f"actions/{name}/action.yml")["runs"]["steps"]
    return next(step["run"] for step in steps if "run" in step)


class WorkflowTests(unittest.TestCase):
    def test_filter_names(self):
        for name in ("build", "test", "lint-cpp", "lint-qml", "check-cpp-format", "check-qml-format"):
            with self.subTest(workflow=name):
                jobs = workflow(name)
                filters = yaml.safe_load(jobs["changes"]["with"]["filters"])
                gate = next(job for key, job in jobs.items() if key.endswith("-check"))
                checks = json.loads(action_inputs(gate, "verify-checks")["checks"])
                self.assertEqual(set(gate["needs"]), {"changes", *checks})
                self.assertEqual(set(filters), set(checks.values()))
                for job, key in checks.items():
                    self.assertIn(f"'{key}'", jobs[job]["if"])

    def test_verifier(self):
        script = action_script("verify-checks")
        checks = action_inputs(workflow("build")["build-check"], "verify-checks")["checks"]
        # run all, matched filters, Nix result, C++ result, expected exit code
        for all_jobs, changed, nix, cpp, expected in (
            ("true", "[]", "success", "success", 0),
            ("false", "[]", "skipped", "skipped", 0),
            ("false", '["nix"]', "success", "skipped", 0),
            ("false", '["nix"]', "skipped", "skipped", 1),
            ("true", "[]", "success", "failure", 1),
            ("false", '["typo"]', "skipped", "skipped", 1),
            ("false", "", "skipped", "skipped", 1),
        ):
            with self.subTest(all_jobs=all_jobs, changed=changed, nix=nix, cpp=cpp):
                needs = {
                    "changes": {"result": "success", "outputs": {"all": all_jobs, "changes": changed}},
                    "build-nix": {"result": nix},
                    "build-cpp": {"result": cpp},
                }
                result = subprocess.run(
                    [sys.executable, "-c", script],
                    check=False,
                    capture_output=True,
                    text=True,
                    env=dict(os.environ, NEEDS_JSON=json.dumps(needs), CHECKS_JSON=checks),
                )
                self.assertNotIn("Traceback", result.stderr)
                self.assertEqual(result.returncode, expected, result.stdout + result.stderr)

    def test_cmake_arguments(self):
        options = action_inputs(workflow("lint-qml")["lint-qml"], "cmake-build")["options"]
        # Print each argument on its own line instead of compiling a project.
        script = 'cmake() { printf "%s\\n" "$@"; }\n' + action_script("cmake-build")
        with TemporaryDirectory() as tmp:
            args = subprocess.check_output(
                ["bash", "-eo", "pipefail", "-c", script],
                cwd=tmp,
                text=True,
                env=dict(
                    os.environ,
                    VERSION="0.0.0",
                    GIT_REVISION="abc123",
                    WORKFLOW_OPTIONS=options,
                    CMAKE_ARGS="-DFOO=ON -DBAR=OFF",
                ),
            ).splitlines()
        self.assertIn("-DCMAKE_CXX_FLAGS=-Xclang -fno-pch-timestamp", args)
        self.assertIn("-DFOO=ON", args)
        self.assertIn("-DBAR=OFF", args)


if __name__ == "__main__":
    unittest.main()
