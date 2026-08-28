# Architecture

MYTHARA Studio AI is organized as a layered platform rather than independent chatbots:

Owner -> Assistant -> Autonomous Brain -> Agentic Orchestrator -> Agent Workforce -> Tools/Providers/Plugins -> QA -> Analytics -> Learning -> Memory.

The Phase 1 code implements this flow locally with typed Python services. External providers and autonomous execution are represented by interfaces and honest statuses until credentials, provider adapters, budgets, and approvals are configured.
