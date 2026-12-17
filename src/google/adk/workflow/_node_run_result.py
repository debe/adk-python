# Copyright 2026 Google LLC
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

"""Result of running a child node through Context.run_node_for_result."""

from __future__ import annotations

from contextvars import ContextVar
from dataclasses import dataclass
from typing import Any

from ._graph import RouteValue

# Descendants can interrupt their own caller while a result call is open.
# Publish those IDs to the scheduler only if the result call also interrupts.
result_call_scope = ContextVar('result_call_scope', default=False)


@dataclass(frozen=True)
class NodeRunResult:
  """The outcome of a completed or failed child node run.

  On failure, ``output`` is the output published in an event by the child or
  a delegate, if any. An assignment that was never published is not returned.
  ``error_node_path`` identifies the node that failed, which may be a
  descendant of ``node_path``. It is empty on success.
  """

  output: Any
  route: RouteValue | list[RouteValue] | None
  branch: str | None
  run_id: str
  node_path: str
  error: Exception | None
  error_node_path: str
