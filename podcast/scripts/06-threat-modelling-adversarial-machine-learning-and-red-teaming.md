# Episode 6: Threat modelling, adversarial machine learning and red teaming

Welcome to episode six. This episode covers domain six: AI threats, testing and lifecycle management, worth seventeen percent. We look at how to model threats, how attackers target machine learning, how to test AI systems, and how to turn findings into fixes.

The outline names three threat modelling methods. First, STRIDE. It stands for spoofing, tampering, repudiation, information disclosure, denial of service and elevation of privilege. It is a general security method that works well for the software around a model.

Second, PASTA, the Process for Attack Simulation and Threat Analysis. It is risk-centric and has seven stages: define objectives, define the technical scope, decompose the application, analyse threats, analyse vulnerabilities and weaknesses, model attacks, and analyse risk and impact.

Third, MAESTRO, from the Cloud Security Alliance. It was built for agentic AI, where classic methods miss autonomy, agent-to-agent interaction and machine-learning-specific attacks. MAESTRO uses a reference architecture with seven layers. Layer one, foundation models. Layer two, data operations, including vector stores and RAG pipelines. Layer three, agent frameworks. Layer four, deployment and infrastructure. Layer five, evaluation and observability. Layer six, security and compliance, which runs vertically across all the others. And layer seven, the agent ecosystem, where agents meet users and other agents. You model threats in each layer, and then look for cross-layer threats, such as a supply chain compromise in one layer that spreads to another.

Now adversarial machine learning, using the NIST taxonomy, AI one hundred dash two, edition twenty twenty-five. NIST classifies attacks by the attacker's objective. There are three objectives for all AI: availability breakdown, integrity violation and privacy compromise. For generative AI, NIST adds a fourth, misuse enablement, which means circumventing the restrictions on what a model will do. Supply chain attacks form a separate category.

NIST also describes the attacker's knowledge. In a white-box attack, the attacker knows the data, architecture and parameters. In a grey-box attack, they know part of it. In a black-box attack, they only have query access.

For predictive AI, the main attack families are evasion, poisoning and privacy attacks. Evasion creates adversarial examples at inference time. Defences include adversarial training and certified techniques, and NIST stresses evaluating them against adaptive attackers. Privacy attacks include data reconstruction, membership inference, property inference, which learns properties of the training data distribution, and model extraction.

For generative AI, the key attacks are direct prompt injection, where the attacker is the user, and indirect prompt injection, where the attacker plants instructions in content the model ingests. NIST explains why indirect injection works: generative models combine the data channel and the instruction channel. Other generative AI attacks include prompt extraction, which steals system prompts, and compromising connected resources, where injection makes the model leak data from the email, files or tools it can access. Defences span training, such as safety training; evaluation, such as red teaming; and deployment, such as separating instructions from input, detecting harmful interactions and monitoring.

Next, MITRE ATLAS, the adversarial threat landscape for AI systems. It is built like MITRE ATT&CK, with tactics, techniques, mitigations and real-world case studies. The current release has sixteen tactics. Most mirror ATT&CK, such as reconnaissance, initial access and exfiltration. Two are specific to AI: AI model access and AI attack adaptation. AI attack adaptation was called AI attack staging until mid twenty twenty-six, and older material says ML model access and ML attack staging, so recognise all of these names.

Now the secure AI development lifecycle. Build security gates into the machine learning pipeline and the CI/CD process. Separate environments and apply least privilege. Under change management, version three things: the model, the dataset and the retrieval corpus. Roll out with canary releases, so that a small share of traffic sees the new model first, and keep a rollback plan ready before release. For the supply chain, verify pedigree and provenance with hashes and digital signatures, and maintain an AI bill of materials covering hardware, software and data.

When you buy AI, read assurance evidence for its scope. An ISO certificate or a SOC two report covers only the services and the period it names. A SOC two type one report checks control design at one date; a type two report tests whether the controls worked over a period. Check model and dataset licences as well. Open weights do not mean free for commercial use, and licence terms can bind fine-tuned derivatives too.

Red teaming tests all of this. Start with scope, objectives and rules of engagement. Test generative AI, RAG and agents with adversarial scenarios: direct and indirect injection, tool abuse, memory poisoning, and data exfiltration through outputs.

Evaluating findings has its own rules. Rate each finding by severity, exploitability, reproducibility and business impact. Because model outputs are not deterministic, run each test several times and report a success rate, together with the exact prompts, the model version and the settings. Separate real vulnerabilities from model limitations such as hallucination. Map findings to MITRE ATLAS and the OWASP Top 10 for LLM applications. And adapt the report to the audience: technical detail for engineers, business impact for executives.

Mitigations close the loop. The outline lists adversarial training, provenance tracking and data validation, plus filtering, sandboxing, rate limiting and watermarking. Prioritise by risk and feasibility. Validate fixes with regression testing, and keep monitoring the residual risk.

One last lens: NIST's draft Cyber AI Profile and its Thwart focus area, about defending against attacks that use AI. NIST names three things that make AI-enabled attacks different: their speed and scale, how easily adversaries can deploy them, and the dynamic, optimised nature of AI. Examples include AI-generated spear-phishing and deepfakes, malware generated to evade signature-based detection, and AI agents that run the phases of an attack on their own.

Time for recall. Pause after each question.

Question one. What does STRIDE stand for? Pause now. Answer: spoofing, tampering, repudiation, information disclosure, denial of service and elevation of privilege.

Question two. Which MAESTRO layer is cross-cutting? Pause now. Answer: layer six, security and compliance.

Question three. Which attacker objective does NIST add for generative AI? Pause now. Answer: misuse enablement.

Question four. Why must AI red-team findings include a success rate? Pause now. Answer: model outputs are non-deterministic, so a single run does not prove or disprove a finding.

That's the end of episode six. Next time, the final episode: a drill on the OWASP Top 10 lists.
