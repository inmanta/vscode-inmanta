"""
Copyright 2026 Inmanta

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.

Contact: code@inmanta.com

Fails when the installed inmanta-core is not the newest release on the package index.

pip only installs releases that support the running Python. A test environment that should test the latest release
silently stays on an older one when the newest release requires a newer Python. This check makes that visible.
"""

import importlib.metadata
import re
import subprocess
import sys

output: str = subprocess.check_output(
    [sys.executable, "-m", "pip", "index", "versions", "inmanta-core", "--ignore-requires-python"],
    text=True,
)
match = re.match(r"inmanta-core \((?P<version>[^)]+)\)", output)
if match is None:
    sys.exit(f"Could not read the newest inmanta-core release from the output of pip index versions:\n{output}")

newest: str = match.group("version")
installed: str = importlib.metadata.version("inmanta-core")
if installed != newest:
    sys.exit(
        f"inmanta-core {installed} is installed, but the newest release is {newest}."
        f" It probably requires a newer Python than {sys.version_info.major}.{sys.version_info.minor}:"
        " bump the Python version of this test environment."
    )
print(f"inmanta-core {installed} is the newest release.")
