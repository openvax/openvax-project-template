# Copyright (c) 2018-2026. Mount Sinai School of Medicine / OpenVax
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

"""Template package for OpenVax Python 3.11+ libraries."""

from __future__ import annotations

from .lines import count_lines

__version__ = "2.1.0"

__all__ = ["__version__", "count_lines"]
