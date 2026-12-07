# Bonus episode 4: Cloud Security Alliance, MAESTRO and the AI Controls Matrix

Welcome to bonus episode four. This one covers two Cloud Security Alliance frameworks. MAESTRO is named in the exam outline as a threat modelling method. The AI Controls Matrix is not named, but it is a useful control catalogue for governance and data questions.

Part one, MAESTRO. The name stands for Multi-Agent Environment, Security, Threat, Risk and Outcome. It was published in February twenty twenty-five, by Ken Huang, to fill gaps that classic methods leave for agentic AI. Those gaps fall into four groups. Autonomy: agents can be unpredictable and drift from their goals. Machine learning: poisoning, evasion, model extraction and a lack of robustness. Interaction: agents can collude or compete. And the system level: explainability, auditability and the supply chain.

MAESTRO builds on STRIDE, PASTA and LINDDUN, the privacy threat modelling method. Its principles are extended security categories, a focus on multiple agents and their environment, layered security, AI-specific threats, a risk-based approach, and continuous monitoring.

Now the seven layers, with their typical threats.

Layer one, foundation models. Threats are adversarial examples, model stealing, backdoors, membership inference, poisoning during training, reprogramming attacks, and denial of service through expensive sponge inputs.

Layer two, data operations. This is where data is processed, prepared and stored, including databases, vector stores and RAG pipelines. Threats are data poisoning, exfiltration, denial of service on the data infrastructure, data tampering, and compromised RAG pipelines.

Layer three, agent frameworks, the toolkits used to build agents. Threats are compromised framework components, backdoors, input validation attacks, supply chain attacks, denial of service on framework APIs, and evasion of the framework's controls.

Layer four, deployment and infrastructure: cloud, on-premises, containers and orchestration. Threats are compromised container images, attacks on orchestration such as Kubernetes, manipulation of infrastructure as code, denial of service, resource hijacking, and lateral movement.

Layer five, evaluation and observability. Threats are manipulated evaluation metrics, compromised observability tools, denial of service on evaluation infrastructure, evasion of detection, data leakage through logs, and poisoned observability data.

Layer six, security and compliance. This layer is vertical. It cuts across all others and assumes AI agents are also used as security tools. Threats are poisoning, evasion or compromise of security agents, regulatory non-compliance, bias in security agents, lack of explainability, and model extraction of security agents.

Layer seven, the agent ecosystem, the marketplace where agents meet real applications and users. Threats include compromised or impersonated agents, agent identity attacks, tool misuse, goal manipulation, marketplace manipulation, integration risks in APIs and SDKs, repudiation, malicious discovery or compromised registries, pricing model manipulation, and inaccurate capability descriptions.

MAESTRO also asks you to look for cross-layer threats. Examples are a supply chain attack that starts in one layer and spreads, lateral movement between layers, privilege escalation, data leaking through another layer, and goal misalignment that cascades from one agent to the next.

The method has six steps. Decompose the system into the seven layers. Model threats per layer. Identify cross-layer threats. Assess risk by likelihood and impact. Plan mitigations. Then implement and monitor continuously.

MAESTRO also gives threats and mitigations for common agent patterns. A single agent faces goal manipulation, countered by input validation and restricting access to internal parameters. In multi-agent systems, communication channels can be intercepted and identities spoofed, so use secure protocols and mutual authentication. Unconstrained chat agents face prompt injection and jailbreaks, countered by input validation and safety filters. Task-oriented agents face denial of service through overload, so use rate limiting and load balancing. In hierarchical systems, a compromised supervisor controls its subordinates, so use secure communication, strong access control and monitoring. Distributed ecosystems face Sybil attacks through impersonation, countered by identity management and reputation systems. Human-in-the-loop setups face manipulated human feedback, so validate inputs and keep audit trails. And self-learning agents face backdoor triggers through poisoned data, countered by sanitising and validating training data.

Part two, the AI Controls Matrix, often shortened to AICM. It is a vendor-neutral control framework for securing and governing AI systems in the cloud. It is built on the Cloud Security Alliance's Cloud Controls Matrix. Version one point zero, from July twenty twenty-five, had two hundred and forty-three control objectives in eighteen domains. Version one point one, from July twenty twenty-six, has two hundred and forty-seven. It is the foundation of the STAR for AI assurance programme.

Of the eighteen domains, seventeen extend existing Cloud Controls Matrix domains, such as identity and access management, data security and privacy, logging and monitoring, threat and vulnerability management, and supply chain management. The one new, AI-specific domain is Model Security, with thirteen controls.

Each control is analysed along five pillars: control type, applicability and ownership, architectural relevance, relevance to the LLM lifecycle, and threat category.

The ownership pillar is the one to remember. AICM gives role-specific guidance for five provider roles: model providers, orchestrated service providers, application providers, AI customers and cloud service providers. That is shared responsibility for AI, made explicit, and it fits the exam topic of shared responsibility in domain two.

The package also includes a questionnaire for self-assessment, implementation and auditing guidelines, and mappings to ISO 42001, the NIST AI RMF and its generative AI profile, the EU AI Act and the German BSI AI cloud criteria.

Time for recall. Pause after each question.

Question one. Which MAESTRO layer covers vector stores and RAG pipelines? Pause now. Answer: layer two, data operations.

Question two. In which MAESTRO layer do agent identity attacks and malicious registries sit? Pause now. Answer: layer seven, the agent ecosystem.

Question three. Which AI Controls Matrix domain is new and specific to AI? Pause now. Answer: Model Security.

Question four. Name three of the five provider roles in the AI Controls Matrix. Pause now. Answer: any three of model provider, orchestrated service provider, application provider, AI customer and cloud service provider.

That's the end of bonus episode four.
