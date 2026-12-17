# Third-party notices

The quality rules, compatibility and migration guidance, and selected
verification practices draw on [Agent Skills by Addy Osmani](https://github.com/addyosmani/agent-skills/tree/57d90c8b288b6d87787e6451f24af6e095ef4488).
The shared Codex and Claude Code plugin uses these ideas in its existing
commands. No upstream installation, agent profiles or tool settings are needed.

| Upstream skills | Where the practice applies |
| --- | --- |
| `idea-refine` | `aw-discover` compares alternatives and identifies an assumption to test. |
| `constraint-driven-development` | `aw-spec` separates accepted rules from measurements. Planning, implementation and review check that enforcement survives changes. |
| `source-driven-development` | `aw-plan` checks version-sensitive decisions against the dependency in use. |
| `api-and-interface-design`, `deprecation-and-migration` | `aw-architecture` maps old and new consumers, replay behavior and safe removal. |
| `accessibility-engineering`, `performance-optimization`, `observability-and-instrumentation` | Verification distinguishes observed results from inferred behavior, timing noise and missing evidence. |

The plugin keeps its existing interview rounds, fresh-eyes review, delivery
authorization and Git policy. Projects retain control of tools and thresholds.

## License

MIT License

Copyright (c) 2025 Addy Osmani

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
