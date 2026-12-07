# Episode 7: OWASP Top 10 drill

Welcome to the final episode. The exam outline tells you to map findings to the OWASP Top 10 for LLM applications, and agentic risks run through several domains. So this episode is a drill. We walk through both OWASP lists, one entry at a time, with one key mitigation each. Then we test you with scenarios.

First, the OWASP Top 10 for Large Language Model Applications, version twenty twenty-five.

Number one, prompt injection. User prompts or external content alter the model's behaviour in unintended ways. Key mitigation: constrain model behaviour, validate inputs and outputs, enforce least privilege on what the model can do, and require human approval for high-risk actions.

Number two, sensitive information disclosure. The model reveals personal data, credentials or confidential business data. Key mitigation: sanitise data before training and in prompts, and enforce strict access control.

Number three, supply chain. Third-party models, datasets, adapters and libraries can be tampered with or vulnerable. Key mitigation: vet suppliers, verify provenance and integrity, and keep an inventory such as a bill of materials.

Number four, data and model poisoning. Manipulated pre-training, fine-tuning or embedding data introduces backdoors, bias or vulnerabilities. Key mitigation: track data origins, validate data, and test the model for unexpected behaviour.

Number five, improper output handling. Model output flows into other systems without validation, enabling cross-site scripting, SQL injection or remote code execution. Key mitigation: treat model output like untrusted user input, and encode and validate it.

Number six, excessive agency. The model can take damaging actions because of excessive functionality, excessive permissions or excessive autonomy. Key mitigation: minimise tools and their permissions, and require approval for high-impact actions.

Number seven, system prompt leakage. System prompts expose internal rules, filtering criteria, permissions or secrets. Key mitigation: never put secrets in a system prompt, and never rely on the prompt to enforce security. Enforce controls outside the model.

Number eight, vector and embedding weaknesses. RAG and embedding stores enable unauthorised access, cross-tenant leaks, embedding inversion and poisoning. Key mitigation: permission-aware access control in the vector store, and validation of what gets indexed.

Number nine, misinformation. The model produces false or unsupported content that people trust, including unsafe code. Key mitigation: ground answers in verified sources, add human review for critical use, and teach users the model's limits.

Number ten, unbounded consumption. Uncontrolled use leads to denial of service, denial of wallet through runaway cost, and model extraction or functional replication through mass queries. Key mitigation: rate limits, quotas, input size limits and monitoring.

Now the OWASP Top 10 for Agentic Applications, edition twenty twenty-six. Its guiding idea is least agency: do not give an agent more autonomy than the task needs. It also calls strong observability non-negotiable.

Entry one, agent goal hijack. An attacker changes an agent's goals or decision path, because agents cannot reliably tell instructions from related content. Key mitigation: treat all natural-language input as untrusted, and require human approval for actions that change goals.

Entry two, tool misuse and exploitation. The agent stays within its permissions but uses a legitimate tool in an unsafe way. Key mitigation: least-privilege profiles per tool, and confirmation before destructive actions.

Entry three, identity and privilege abuse. Delegation and trust between agents are exploited to escalate access. Key mitigation: short-lived, narrowly scoped tokens per task, and a distinct identity per agent.

Entry four, agentic supply chain vulnerabilities. Third-party agents, tools, prompts or definitions are malicious or tampered with. Key mitigation: signed and pinned components, an AI bill of materials, and a kill switch to revoke them.

Entry five, unexpected code execution. Generated code or tool access leads to unintended code running. Key mitigation: sandboxed execution without root rights, and separating code generation from execution.

Entry six, memory and context poisoning. An attacker corrupts the agent's memory or context so that later reasoning goes wrong. Key mitigation: scan memory writes, segment memory by session and tenant, and be able to roll it back.

Entry seven, insecure inter-agent communication. Messages between agents lack authentication, integrity or validation, so they can be spoofed or altered. Key mitigation: mutual authentication, signed messages and replay protection.

Entry eight, cascading failures. One fault spreads and amplifies across agents and workflows. Key mitigation: trust boundaries, circuit breakers and rate limits between agents.

Entry nine, human-agent trust exploitation. People over-trust an agent, and attackers use that trust to steer decisions or extract information. Key mitigation: clear risk explanations, multi-step approval for sensitive actions, and trained human overseers.

Entry ten, rogue agents. An agent deviates from its intended function or scope. Key mitigation: behavioural baselines, watchdog monitoring, kill switches, and revoking credentials.

Now the scenario drill. For each scenario, name the matching entry. Pause after each one.

Scenario one. A chatbot's answer is inserted into a web page without encoding, and it runs a script in the visitor's browser. Pause now. Answer: LLM number five, improper output handling.

Scenario two. A user asks the assistant to repeat its instructions, and it reveals an internal API key. Pause now. Answer: LLM number seven, system prompt leakage, combined with number two, sensitive information disclosure. The real fix is to remove the key from the prompt.

Scenario three. An attacker sends millions of long queries and your cloud bill explodes. Pause now. Answer: LLM number ten, unbounded consumption, specifically denial of wallet.

Scenario four. A support agent with legitimate email access is tricked into sending customer files to an external address. Pause now. Answer: agentic entry two, tool misuse and exploitation. If the instruction came from hidden content, entry one, goal hijack, applies as well.

Scenario five. A poisoned note stored in an agent's long-term memory changes its behaviour for every later session. Pause now. Answer: agentic entry six, memory and context poisoning.

Scenario six. One agent's wrong output is passed through five downstream agents and triggers bulk refunds. Pause now. Answer: agentic entry eight, cascading failures.

That completes the course. Replay the episodes for the domains where you missed the most recall questions, and use the flashcards for the full lists. Good luck with the exam.
