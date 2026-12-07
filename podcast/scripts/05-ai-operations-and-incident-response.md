# Episode 5: AI operations and incident response

Welcome to episode five. This episode covers domain five: secure AI operations and incident response. At nineteen percent, it is tied for the largest domain. The structure will feel familiar: prepare, detect, respond, recover. What changes is what you log, how you contain, and what counts as evidence.

Start with readiness. Apply least privilege and separation of duties in operations, just as in design. Define who owns what: model owners, data owners, the machine learning operations team and the security operations team. Set release requirements before go-live. The outline gives two examples: human-override baselines and reject-rate thresholds. Write playbooks and runbooks for AI incidents, and rehearse them in tabletop exercises, for example a data poisoning scenario or a tampered model. Manage configuration carefully, including automated model updates, and track configuration drift.

Next, telemetry. The outline lists what to capture: prompts, completions, embeddings, tool calls and API traffic. Feed it into your security information and event management platform and your security orchestration tools, and correlate it with threat intelligence. Protect the integrity of the logs, because they may become evidence. And mask sensitive data in the telemetry. Prompts often contain personal data, so logging them raw creates a new privacy problem.

Runtime detection watches for several things. Malicious inputs, retrieval chains and outputs. Abnormal token or resource consumption. Misuse of access and agency, such as unauthorised identities or over-privileged agents. Secret exposure and unusual tool execution. And the integrity of data, knowledge bases, models and pipelines. AI can also help defenders here, with user and entity behaviour analytics, alert triage and threat hunting.

Vulnerability management needs an AI view as well. Keep a register of model vulnerabilities and exposures. Prioritise by context and consequence, not by a generic score alone. Ask what data the model can reach, how autonomous it is, and what the business impact would be. Patch pipelines, dependencies and open-source components. For legacy models that cannot be fixed, apply compensating controls or restrict their use.

Now the incident itself. Triage uses an AI-specific taxonomy: prompt injection, jailbreak, data poisoning and model theft. Escalation crosses teams. The outline names security operations, machine learning operations, data science, legal and compliance.

Containment options are specific to AI. The outline lists model rollback, endpoint isolation, rate limiting, pipeline suspension and agent termination. Before you change anything, preserve the investigative artefacts: model states, weights, configurations and dataset snapshots.

Here is a judgement call the exam likes. Evidence or kill switch first? As a rule, preserve evidence before rollback or retraining destroys it. The exception is active harm to people or the business. Then you stop the harm first, and preserve what you can.

Investigation reconstructs the kill chain. How did the poisoned data get in? Which untrusted tool output steered the agent? Use root cause analysis, forensics and a timeline, and attempt attribution where possible. Eradication means sanitising the data, retraining and patching.

One trap: do not simply retrain after a poisoning incident. If you retrain on the same corrupted sources without finding the root cause, you reintroduce the compromise. Clean the data and verify its provenance first. And before a remediated model returns to production, it must pass safety regression testing.

Recovery has its own AI vocabulary. Roll back to a trusted model, restore a clean checkpoint, and recover the vector store. Build circuit breakers and kill switches in advance, so a model or agent stops automatically when it crosses thresholds for errors, cost or unusual actions. Map AI dependencies in your business continuity and disaster recovery plans. If a business process depends on an external model service, an outage of that service is a business outage. After the incident, hold a post-incident review and update your register of adversary tactics, techniques and procedures. And when a model is retired, decommission it securely, including machine unlearning and sanitisation where needed.

NIST's draft Cyber AI Profile, IR eighty-five ninety-six, adds a useful lens here. Its Defend focus area is about using AI for cyber defence. It groups the opportunities into four areas: mission assurance, predictive and proactive defence, investigation and analysis, and response and remediation. Examples include anomaly detection, behaviour analytics, automated incident playbooks, and drafting incident reports. NIST adds that organisations must keep evaluating whether these capabilities are mature enough for their needs.

Time for recall. Pause after each question.

Question one. Name three AI-specific containment actions. Pause now. Answer: any three of model rollback, endpoint isolation, rate limiting, pipeline suspension and agent termination.

Question two. Which artefacts must you preserve before rollback? Pause now. Answer: model states, weights, configurations and dataset snapshots.

Question three. Why is retraining immediately after data poisoning a mistake? Pause now. Answer: without root cause analysis and data sanitisation, you retrain on the same corrupted data and reintroduce the compromise.

Question four. Which test must a remediated model pass before returning to production? Pause now. Answer: safety regression testing.

That's the end of episode five. Next time: threat modelling, adversarial machine learning and red teaming.
