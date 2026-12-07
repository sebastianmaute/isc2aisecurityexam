# Bonus episode 1: MITRE ATLAS in depth

Welcome to the first bonus episode. This one goes deeper into MITRE ATLAS, the knowledge base of adversary tactics and techniques against AI systems. In episode six you heard what ATLAS is. Now we walk through all sixteen tactics, the techniques that matter most for language models and agents, and the mitigations that counter them. This content is based on ATLAS data release twenty twenty-six point ten.

A quick reminder of the structure. A tactic is the adversary's goal at a stage of the attack: the why. A technique is how they achieve it. ATLAS currently lists sixteen tactics, one hundred and twenty-nine techniques, ninety-two sub-techniques and forty-four mitigations, plus seventy-seven real-world case studies.

Here are the sixteen tactics in matrix order.

One, reconnaissance. The adversary gathers information about the AI system to plan the attack. Two, resource development. They build or acquire resources, such as accounts, infrastructure or poisoned datasets. Three, AI attack adaptation. They turn knowledge into attack-ready outputs, such as adversarial data or crafted prompts. Four, initial access. They gain a first foothold in the AI system. Five, AI model access. They obtain some level of access to the model itself. Six, execution. They run malicious code, often embedded in AI artefacts. Seven, persistence. They keep their foothold. Eight, privilege escalation. They gain higher permissions. Nine, defence evasion. They avoid detection, including by AI-enabled security tools. Ten, credential access. They steal credentials. Eleven, discovery. They learn about your AI environment. Twelve, lateral movement. They move through it. Thirteen, collection. They gather AI artefacts and related information. Fourteen, command and control. They communicate with compromised AI systems to steer them. Fifteen, exfiltration. They steal AI artefacts or data. And sixteen, impact. They manipulate, interrupt, erode confidence in, or destroy your AI systems and data.

Two of these tactics are unique to AI. AI model access describes four ways in: access through an inference API, full access to the model, access through the physical environment the model senses, and access through an AI-enabled product or service. AI attack adaptation covers techniques such as crafting adversarial data, replicating a model's behaviour to build a local copy for testing attacks, manipulating a model, crafting prompts and retrieval content, generating deepfakes, and verifying that an attack works before launching it.

Now the techniques that matter most for language models and RAG.

LLM prompt injection is an execution technique. Malicious prompts make the model act in unintended ways. Its sibling, LLM jailbreak, sits under defence evasion and privilege escalation. It makes the model ignore its safety behaviour or guardrails. Attackers hide injections with LLM prompt obfuscation, and they may delay execution of LLM instructions until a keyword or a later interaction, which helps them evade detection. LLM prompt self-replication makes an injection copy itself into the model's output, so it spreads. LLM prompt propagation moves malicious instructions onward to other storage, agents and applications. That is lateral movement through prompts.

RAG systems have their own techniques. Gather RAG-indexed targets is reconnaissance: finding out which sources the RAG system indexes. RAG poisoning puts malicious content into indexed data, so it contaminates future answers. False RAG entry injection adds fake entries designed to look like documents. And RAG credential harvesting uses the model to find credentials stored in internal documents.

Hallucinations are attackable too. Discover LLM hallucinations finds invented package names, URLs or addresses. Publish hallucinated entities then registers those names, so users who trust the model land on attacker-controlled resources.

For exfiltration, three techniques are worth knowing. Exfiltration via AI inference API extracts data or model behaviour through queries. LLM response rendering tricks the model into embedding private data in a reference, such as an image link, which leaks the data when the client renders it. And exfiltration via AI agent tool invocation uses a tool with write access, such as email, to send data out.

Now the agent techniques, the fastest-growing part of ATLAS. AI agent tool invocation means using an agent's access to call its tools. It appears under execution, privilege escalation and lateral movement. AI agent context poisoning manipulates the context an agent relies on. AI agent tool poisoning changes a tool's definition or behaviour, so every agent using it is affected. AI agent tool data poisoning plants malicious data in a source the agent reads through a tool. Modify AI agent configuration persists malicious changes in an agent's configuration files. Credentials from AI agent configuration and AI agent tool credential harvesting steal the secrets agents use. Data destruction via AI agent tool invocation uses mutative tools to delete data. AI agent clickbait lures computer-using agents into clicking or acting. And AI agent, under command and control, abuses an agent already on the victim's system as a remote control.

The supply chain has its own entries. Supply chain compromise, publishing poisoned AI artefacts, and the AI supply chain rug pull, where an attacker publishes a legitimate component, gains users, and then pushes a malicious update.

Impact techniques include denial of AI service, cost harvesting, which drives up the victim's spending, eroding model integrity, and AI agent response biasing, which makes an assistant favour attacker-chosen sources.

Finally, mitigations. ATLAS lists forty-four. Group them in your head. For agents: manage AI agent service access, manage user-delegated agent access, enforce access controls for agent tools, human in the loop for agent actions, restrict tool invocation on untrusted data, memory hardening, segmentation of agent components, input and output validation, authority expansion controls, and scope drift detection. For generative AI: guardrails, guidelines and model alignment. For data and models: sanitise training data, maintain dataset provenance, verify AI artefacts, code signing, validate the model, and maintain an AI bill of materials. For operations: telemetry logging and monitoring, limiting query volume and rate, limiting resource consumption, AI red teams, honeypots, and a threat intelligence programme.

Time for recall. Pause after each question.

Question one. Name the two AI-specific ATLAS tactics. Pause now. Answer: AI model access and AI attack adaptation.

Question two. An attacker registers a software package with a name that a coding assistant keeps inventing. Which two techniques are involved? Pause now. Answer: discover LLM hallucinations, then publish hallucinated entities.

Question three. A model is tricked into placing private data in an image link that the chat client loads. What is this technique? Pause now. Answer: LLM response rendering, an exfiltration technique.

Question four. Which ATLAS mitigation stops an agent from calling tools based on content it just read from an untrusted website? Pause now. Answer: restrict AI agent tool invocation on untrusted data.

That's the end of bonus episode one.
