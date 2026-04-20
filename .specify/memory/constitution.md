<!--
- Version change: [TEMPLATE] → 1.0.0
- List of modified principles:
    - [PRINCIPLE_1_NAME] → I. Python-First Development
    - [PRINCIPLE_2_NAME] → II. Market Data Integrity
    - [PRINCIPLE_3_NAME] → III. Rate-Limit & Resource Awareness
    - [PRINCIPLE_4_NAME] → IV. Natural Language Interface
    - [PRINCIPLE_5_NAME] → V. Minimal Dependency Footprint
- Added sections: None
- Removed sections: None
- Templates requiring updates:
    - ✅ .specify/templates/plan-template.md
    - ✅ .specify/templates/spec-template.md
    - ✅ .specify/templates/tasks-template.md
- Follow-up TODOs: None
-->

# mogboard-mcp Constitution

## Core Principles

### I. Python-First Development
The project MUST be built using Python 3.10+ and the `uv` package manager. The `FastMCP` framework is the mandatory foundation for all MCP tool implementations to ensure standard-compliant and high-performance agentic interfaces.

### II. Market Data Integrity
The server MUST provide accurate data sourced from the Universalis API. Every market data response MUST include a clear timestamp indicating when the data was last updated to prevent the use of stale information in decision-making.

### III. Rate-Limit & Resource Awareness
The implementation MUST strictly respect rate limits for Universalis and XIVAPI. To minimize upstream load and latency, item ID resolutions MUST be cached in memory. Caching strategies SHOULD prioritize frequently accessed items while staying within reasonable memory bounds.

### IV. Natural Language Interface
To optimize for LLM consumption, all tools MUST accept human-readable item names as strings rather than raw item IDs. The server is responsible for resolving these names to the appropriate IDs internally, ensuring a seamless natural language experience.

### V. Minimal Dependency Footprint
The project MUST maintain a lean dependency tree. Core allowed libraries are `httpx` for HTTP communication and `FastMCP` for the MCP protocol. Additional dependencies SHOULD NOT be added unless they provide a critical capability that cannot be achieved with the standard library or existing core tools.

## Governance
This constitution is the governing document for `mogboard-mcp`. Any code or architectural changes that conflict with these principles MUST be rejected or the constitution MUST be formally amended.

### Amendment Procedure
Amendments require a version bump and a clear rationale documented in the commit history. Changes to core principles require a MAJOR version bump.

### Versioning Policy
This project follows Semantic Versioning (SemVer).
- MAJOR: Backward incompatible governance/principle removals or redefinitions.
- MINOR: New principle/section added or materially expanded guidance.
- PATCH: Clarifications, wording, typo fixes, non-semantic refinements.

**Version**: 1.0.0 | **Ratified**: 2026-04-19 | **Last Amended**: 2026-04-19
