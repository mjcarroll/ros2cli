# Copyright 2026 Open Source Robotics Foundation, Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.


import subprocess
import sys


def test_cli_import_does_not_load_rclpy():
    # Commands that don't need rclpy shouldn't pay for importing it.
    code = (
        'import sys\n'
        'import ros2cli.cli\n'
        'sys.exit(1 if "rclpy" in sys.modules else 0)\n'
    )
    result = subprocess.run([sys.executable, '-c', code])
    assert result.returncode == 0, 'importing ros2cli.cli imported rclpy'
