# Episode 4: Secure architecture and identity for AI

Welcome to episode four. This episode covers domain four: secure AI architecture, engineering, and identity and access management, worth eighteen percent. The first half is about design. The second half applies identity governance to a new kind of actor: AI agents.

The outline names four secure design strategies: zero trust, defence in depth, privacy by design, and secure defaults. Apply them to the AI-specific parts of the stack: the RAG pipeline, the vector database, and the inference endpoints. Threat-model each one. Who can write to the knowledge base? Can retrieval return documents the user is not allowed to read? Who can call the inference endpoint, and how often?

Design always involves trade-offs. More explainability can cost latency. Stronger isolation can cost money. Build versus buy is a classic trade-off as well. A hosted model service gives you less operational burden, but less control over data and versions. Self-hosting open-weight models gives you control, but you own patching, hardening and monitoring.

The outline also names two integration protocols. The Model Context Protocol, MCP, connects agents to tools and data sources. The Agent-to-Agent protocol, A2A, lets agents communicate with each other. Treat both as integration surfaces that need authentication, narrow scopes, input validation and logging, just like any other API.

Infrastructure comes next. Harden the cloud, on-premises or hybrid platforms that host AI. Isolate and sandbox both training and inference. Use rate limiting and compute throttling against resource exhaustion. For sensitive workloads, use isolated accelerator capacity rather than shared GPUs. And do not forget physical security: AI hardware is dense, so power, cooling, rack security and fire suppression appear in the outline.

Machine learning operations pipelines need the same discipline as software pipelines. Secure the CI/CD process, sign containers and packages, and protect data during ingestion and transformation. Track lineage for every fine-tuning run. Place validation checkpoints, or gates, between stages: a model is promoted only if it passes evaluation thresholds, security tests and an approval. The outline also lists the ability to unlearn data.

Guardrails sit around the model. Sanitise prompts, filter content, and enforce context boundaries. Context-boundary validation means keeping trusted instructions apart from untrusted data, such as user input, retrieved documents and tool output, so that data cannot act as instructions. For autonomous systems, the harness or orchestrator around the model enforces which actions are allowed, how many steps may run, and when a human must approve.

Now identity. The outline separates human identities from non-human identities: workloads, services, agents and tools. Every agent should have its own identity, with a named owner. Why? Non-repudiation. If three agents share one API key, or an agent borrows a human's credentials, you cannot prove which actor did what.

For machine-to-machine authentication, common options are OAuth client credentials, mutual TLS, workload identity federation, and short-lived tokens. Keep secrets in a vault, never in prompts or code. Humans still use federation, multi-factor authentication and single sign-on.

Authorisation is where agents create new risk. Apply least privilege and separation of duties across models and agentic workflows. The outline lists role-based, attribute-based and policy-based access control, plus just-in-time access. Define execution boundaries and narrow API scopes.

OWASP describes the core risk as excessive agency, entry six of its Top 10 for LLM applications. It has three root causes. Excessive functionality: a tool offers more functions than the task needs, for example a read tool that can also delete. Excessive permissions: the tool runs with more rights than needed. Excessive autonomy: high-impact actions run without independent verification or approval.

Two rules follow. First, enforce authorisation outside the model, at the tool or API layer. An instruction in a system prompt is not an access control. Second, when an agent acts on behalf of a user, scope the delegation down. Exchange the user's token for one with only the rights the task needs, instead of letting the agent impersonate the user completely. Over-delegation leads to privilege escalation and lateral movement.

The OWASP Top 10 for Agentic Applications makes this concrete in entry three, identity and privilege abuse. Its guidance includes short-lived, narrowly scoped tokens per task, a separate identity per agent, isolating and wiping session state, re-verifying each privileged step, and human approval for irreversible actions.

Finally, the identity lifecycle. Keep an inventory of all human and non-human AI identities, each with an owner. Provision them with scoped access. Review access periodically. Use identity security posture management to spot drift. And deprovision when an agent or model is retired, because forgotten identities are an open door. The outline also asks you to audit AI resource use: token accounting, rate limits and session time-outs.

OWASP maps its Non-Human Identities Top 10 onto the agentic risks. Two examples. Overprivileged non-human identities map to tool misuse and to identity and privilege abuse. Humans using a non-human identity's credentials map to human-agent trust exploitation and to agent goal hijack, because accountability is lost.

Time for recall. Pause after each question.

Question one. Name the three root causes of excessive agency. Pause now. Answer: excessive functionality, excessive permissions and excessive autonomy.

Question two. Where must authorisation for an agent's actions be enforced? Pause now. Answer: outside the model, at the tool or API layer.

Question three. Why should agents never share one API key? Pause now. Answer: it breaks non-repudiation and least privilege. You cannot attribute actions to a specific agent.

Question four. What does context-boundary validation protect against? Pause now. Answer: untrusted data, such as retrieved documents or tool output, being treated as instructions. In other words, indirect prompt injection.

That's the end of episode four. Next time: AI operations and incident response.
