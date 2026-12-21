# Guide narration, domain 6

## 6.1.1 Threat modeling methodologies for AI/ML pipelines

STRIDE still works for AI. Its six categories are spoofing, tampering, repudiation, information disclosure, denial of service and elevation of privilege, and you apply them to each element of a data flow diagram. What changes is the examples. Data poisoning and backdoors are tampering. Model inversion, membership inference and prompt leakage are information disclosure. A prompt injection that leads to misuse of a tool is mainly elevation of privilege.

Other methods add their own focus. PASTA has seven stages and starts from business risk. LINDDUN covers privacy threats. MAESTRO, from the Cloud Security Alliance, is a model with seven layers for agents and systems of many agents.

Two well-known sources are not methods but catalogues, and you use them together with a method. MITRE ATLAS lists tactics and techniques against AI. NIST AI 100-2 is a taxonomy of adversarial machine learning.

The traps: declaring STRIDE obsolete. Modelling only the endpoint, and ignoring data sourcing, labelling, the model hub and retraining. Calling ATLAS a methodology. Doing it once at design time. And filing prompt injection under input validation, when it is a problem of trust boundaries and privilege.

So define the scope, and draw the diagram with its trust boundaries, before you choose controls. Extend the method you know with AI catalogues. And repeat the exercise whenever the data, model, retrieval corpus, tools or autonomy change.

## 6.1.2 AI threat actors, objectives, and insider threats

Attackers pursue four kinds of objective: breaking confidentiality, integrity or availability, and misusing what the model can do. Competitors typically want the model or its data. Fraudsters want to evade a classifier.

How strong an attack can be depends on access. Someone who has the weights and gradients can do much more than someone who can only send queries.

Insiders deserve special attention. In AI, they include data engineers, labellers, machine learning and prompt engineers, and contractors. The key control is separation of duties. No single person should be able to train, approve and deploy a model.

Not every actor is human. There are attackers' agents, plugins and models with malicious intent, bots, misaligned models, and your own agents after a hijack. A hijacked agent uses valid credentials, so it looks like a malicious insider.

The traps: thinking of insiders only as malicious employees, when careless use of public AI tools is a major source. Missing that an agent can be turned by content alone, without any stolen credentials. Treating agent accounts as infrastructure, without owner or review. Assuming outsiders never have the weights, when they may be leaked, or the base model is open. And seeing an attack behind every harmful output, since models also fail on their own.

From an incident, work back to the likely actor and objective. Then choose the control: separation of duties on the way to production, least privilege for agents, and monitoring of access to weights.

## 6.1.3 Adversarial ML attacks

Sort these attacks by the moment they happen.

At training time, there is poisoning, and its special form, the backdoor. A model with a backdoor behaves normally until a trigger appears, and safety fine-tuning may not remove it. In clean-label poisoning, the labels are correct, so reviewing them finds nothing.

At inference time, there is evasion. The attacker changes the input so that the model gets it wrong. Methods such as FGSM and PGD use gradients. Without access to the model, an attacker can train a substitute and transfer the attack.

Through queries, there are attacks on privacy and property. Extraction copies the model. Inversion reconstructs features of the training data. Membership inference tells whether a record was used.

Each has its main defence. Against evasion, adversarial training, with randomised smoothing for certified guarantees. Against poisoning, provenance and sanitisation. Against backdoors, vetting the supply chain and scanning for triggers. Against extraction, rate limits, monitoring, and labels in place of confidence scores. Against inversion and membership inference, differential privacy.

The traps: input validation does not stop evasion, because the inputs are perfectly valid. Good test results do not rule out a backdoor. Inversion and extraction are different things. And encrypting the model at rest does not prevent extraction, which uses the legitimate interface.

If you have to name an attack, ask first at which stage of the lifecycle it takes place. That is a strong clue.

## 6.1.4 Threats specific to generative AI, RAG, agentic workflows, and multimodal systems

Newer architectures bring newer threats.

Indirect prompt injection comes through content the model processes, not from the user. In retrieval systems, two problems dominate. Anyone who can edit an indexed source can inject. And if permissions are not checked at query time with the identity of the user, people see documents they should not. Embeddings can be inverted, so protect the vector store like its source.

For agents, remember the lethal trifecta: private data, untrusted content and external communication. Together, they allow data to be stolen. Agents also have memory, and a poisoned memory carries instructions from one session into the next.

Multimodal systems can be injected through images, audio or document metadata. Deepfakes are best countered with provenance and fixed procedures.

In the OWASP list, the matching entries are Prompt Injection, Excessive Agency, Vector and Embedding Weaknesses, and Unbounded Consumption.

The traps: believing that a stronger prompt or an input filter prevents injection. It only reduces the risk. Trusting documents because they are internal. Treating embeddings as anonymous. And giving agents broad service accounts, not scoped rights delegated by the user.

If an assistant misbehaves after reading external content, suspect indirect injection. If users find documents they should not see, suspect retrieval without permission checks. Then limit the impact: least privilege, human approval, no external communication, and validated output.

## 6.1.5 Availability attacks

Language models are expensive to run, and that makes them easy to exhaust. OWASP's Unbounded Consumption covers denial of service, denial of wallet and extraction through excessive use.

A sponge example is an input designed to use as much energy and time as possible. LLMjacking means using stolen cloud credentials to run AI workloads at the victim's cost.

The defence counts what costs money. Limit tokens and spend, not only the number of requests. Set a maximum input length, a maximum output length, time limits, and a cap on reasoning. For agents, limit steps, recursion, time and budget, with circuit breakers.

The traps: relying on requests per second, when one request can cost a thousand times as much as another. Trusting automatic scaling, which without a cap only moves the damage to the bill. Forgetting that agents multiply calls, so a limit per call does not stop a loop. Treating a leaked key only as a confidentiality problem. And overlooking poisoning that aims at availability, which damages the model itself, not the infrastructure.

Look at the symptom. If cost or delay rises while the number of requests stays normal, you need quotas based on tokens, and caps on input and output. If an agent keeps looping, you need step limits and a circuit breaker. Classic network protection against denial of service, or more capacity, will not solve either.

## 6.2.1 Security integration across the AI/ML pipeline and CI/CD environments

Security belongs in every stage: data, training, evaluation, registry, deployment and monitoring. The short name for this is MLSecOps. NIST's Special Publication 800-218A extends the Secure Software Development Framework to generative AI.

Some points deserve emphasis. Model files can run code when loaded, so scan them and prefer safetensors. The gates before release should include regression tests for jailbreaks and prompt injection, with tools such as garak, PyRIT or promptfoo. The model registry needs role-based access, fixed versions, signatures, and approval by someone other than the developer. In applications built on language models, prompts, guardrails and retrieval settings are code, and need version control and review.

Protect the pipeline's credentials and build machines especially well. Whoever controls them can change data or weights without anyone noticing.

The traps: testing only the public interface, when the pipeline and registry are equally attractive. Treating model files as passive data. Releasing on accuracy alone, without adversarial, safety and fairness checks. Leaving prompts outside version control. And relying on a vendor's model to stay the same.

So place each control as early as possible, where the risk enters. Automate it in the pipeline, and separate duties. A single manual review, or a repair after deployment, comes too late.

## 6.2.2 Environmental control adaptations

Familiar controls need some adaptation for AI environments.

In development, use masked, pseudonymised or synthetic data. If training needs production data, govern that access. Keep training and inference apart, with the model registry as the controlled border between them.

GPUs need isolation too, through dedicated devices or hardware partitions. The LeftoverLocals flaw showed that data can leak between processes through GPU memory. Tools that execute code run in temporary sandboxes, by default without access to the host or network.

Agents act with credentials delegated by the user, not with a powerful shared account. Otherwise they become confused deputies. Secrets and authorisation logic never belong in a system prompt. Check the arguments of tool calls against a schema and an allow-list, restrict outgoing traffic, and route calls through an AI gateway.

The traps: giving an agent a broad account and hoping the prompt restrains it. Copying production data into notebooks because models need realistic data. Assuming that containers isolate GPU work or code interpreters well enough. Leaving keys where every notebook can read them. And validating what the user types, but not the arguments the model generates.

The principle behind all of this is that instructions in a prompt are not access control. Enforce outside the model, keep secrets in a vault, and give nothing real to an environment that does not need it.

## 6.2.3 AI-specific change management

In AI, many things change behaviour without a single line of code: weights, data, labels, prompts, guardrails, the retrieval corpus, the embedding model, tools, the vendor's model version, and inference parameters. All of them belong in change management.

Register each model with a fixed version, a hash, and its lineage to code, data and evaluations. Pin the vendor's model to an explicit version, and evaluate again when an upgrade is forced on you. If you change the embedding model, embed the entire corpus again. For each answer, log which chunks and document versions were retrieved. Otherwise you cannot reproduce it.

The EU AI Act adds a legal question. A substantial modification of a high-risk system requires a new conformity assessment. Changes that were determined and documented in advance do not count as substantial.

The traps: concluding that nothing has changed because the code has not. Using a floating alias. Swapping the embedding model without a new index, which breaks retrieval silently. Versioning models, but not their datasets. And leaving the regulatory question out of the process.

A good test is this one. Take an output from last month. Can you say which model, which data, which prompt and which documents produced it? If you can, your change management is complete. AI changes are not routine code deployments.

## 6.2.4 Staged rollouts and rollback procedures

There are three patterns. In shadow mode, the new model receives a copy of the traffic, but nobody sees its answers. In a canary deployment, a small share of real users gets the new version. You compare the metrics, then expand or go back. In a blue-green deployment, two complete environments exist side by side, and you switch between them at once.

Define the criteria for promotion and rollback before you start, including safety and fairness. During the rollout, watch the signals that matter for AI: how often guardrails fire, successful jailbreaks, hallucinations, refusals, cost and delay.

A rollback restores everything that belongs together: model, prompt, guardrails, tools and index.

The traps: watching only delay and error rates. Rolling back the model, but leaving the new prompt or index in place. Running an agent in shadow mode with its tools active, so that it really sends the emails. Believing that a rollback undoes what an agent did, or takes back data that was disclosed. And deleting old versions, which makes a quick return impossible.

Choose by exposure. If users must not be affected at all, use shadow mode. If you need real reactions with limited risk, use a canary. When a threshold is breached, stop and roll back, then investigate. What cannot be undone is a case for incident response.

## 6.3.1 Third-party vendor risks, certifications, and assessment reports

Certificates are useful if you know what they say.

ISO/IEC 42001 certifies how an organisation manages AI. It does not certify that a particular model is secure, fair or accurate. SOC 2 comes in two types. Type one looks at the design of controls at one point in time. Type two looks at whether they worked over a period. The STAR programme of the Cloud Security Alliance has levels, from self-assessment to third-party audit, and its AI Controls Matrix extends the approach to AI.

With any report, read the scope, the period, the exceptions, the subcontractors left out, and the controls that you, the customer, must operate.

Then ask the AI questions. Is our data used for training? How long is it kept? Who are the subprocessors? Will we be told when the model changes? How are customers separated? Is there indemnity for intellectual property claims? And who provides the model behind the product? That is your fourth party. The EU AI Act obliges providers of general-purpose models to inform those who build on them.

The traps: accepting a certificate without checking that the AI service is in scope. Reading type one as proof over time. Ignoring the customer's part of the controls. And forgetting fourth parties.

So check the scope first. Prefer type two to type one, and third-party assessment to self-assessment. And turn each remaining risk into a clause in the contract.

## 6.3.2 AI acquisition practices, data ownership, licensing, and legal considerations

A contract for AI should settle who owns and may use the inputs, the outputs, derived data and fine-tuned models, and that everything is deleted when you leave.

Licences need reading. Open weights do not automatically mean open source. Some licences exclude commercial use or certain purposes, and the restrictions can carry over to a model you fine-tune.

Copyright has two sides. In the US, purely AI-generated output is not protected, as the court decided in Thaler versus Perlmutter. In the EU, rights holders can opt out of text and data mining, and providers of general-purpose models must have a copyright policy and publish a summary of their training content.

Your role can change. If you rebrand a high-risk system, modify it substantially, or turn another system to a high-risk purpose, the EU AI Act may treat you as its provider. Data protection adds the lawful basis, the impact assessment, the processor contract, and the rules on automated decisions and transfers.

The traps: assuming that anything called open can be used commercially. Confusing ownership under a contract with copyright. Forgetting weights and embeddings in the clause on deletion. And calling legal and privacy only after a trial has already used real personal data.

So before a team adopts a model or dataset, check licence, data rights and your regulatory role. Involve legal and privacy early, and verify the terms.

## 6.3.3 Pedigree and provenance verification

Pedigree is a model's family tree: base model, datasets and fine-tunes. Provenance is its verifiable origin, custody and integrity.

A hash proves that a file matches a reference value. It does not say who published it. A digital signature proves both integrity and origin, if you verify it against an identity you trust.

Sigstore makes signing practical. Cosign signs, Fulcio issues short-lived certificates based on an identity, and Rekor records signatures in a public log. OpenSSF Model Signing covers all files of a model with one signed manifest. Attestations following SLSA and in-toto describe how something was built, and can be applied to training pipelines.

But a valid signature does not make a model safe. You still have to test its behaviour and look for backdoors.

The traps: trusting a hash published next to the file, since an attacker would change both. Treating a signed model as free of backdoors or bias. Loading the latest version by name from a public hub at run time. Trying to verify a model by training it again and comparing the weights bit by bit, which will not match. And mixing up provenance of content, such as watermarks and content credentials, with provenance of models.

So pin the version, verify digest and signature automatically in the pipeline, and test behaviour in addition. Popularity or a badge on a hub is not verification.

## 6.3.4 AI Bill of Materials

An AI bill of materials lists everything an AI system depends on: models, datasets, software, hardware and services, each with version, hash, licence and origin. CycloneDX supports this, and so does SPDX from version three.

For a model, record its base model, adapters, quantisation, licence and digest. For a dataset, record the source, licence, whether it contains personal data, how it was processed, and the digest. Hardware belongs in the list too: type of accelerator, driver, firmware and CUDA version. These matter for vulnerabilities, for reproducing results, and for export controls.

An accompanying statement, called VEX, says whether a listed vulnerability can actually be exploited in your product.

The traps: listing only Python packages and calling it an AI bill of materials. Writing it once for an audit. Leaving out hardware and drivers, which have vulnerabilities of their own. Forgetting services used at run time, such as hosted models, plugins and MCP servers. And naming a model without its base, licence and digest.

So generate the document automatically in the pipeline, sign it, and update it with every change. Then it earns its keep on a bad day. When a vulnerability is announced, or a dataset turns out to be poisoned, it is the first place to look, because it tells you which systems are affected.

## 6.4.1 Scope, objectives, and test scenarios for AI security assessments

Before you test, settle what, why and how.

What: the whole system. That includes model, prompts, retrieval, tools, agents, the way output is displayed, interfaces and supply chain. Why: the objective decides the depth, whether you want to find vulnerabilities, check safety, validate controls, protect privacy, or show compliance. How: scenarios come from the threat model and from realistic attackers. Among them are people who write the documents your system will read.

The rules of engagement include written authorisation, an environment like production, synthetic data, conditions for stopping, and a budget for tokens. Check the testing policies of the model provider and of other services before you attack their endpoints.

Because results vary, run each attack many times and report a success rate, with thresholds set beforehand. For every test, record the model version, prompt version and parameters.

The traps: sending jailbreak prompts to the base model while the real risk lies in tools and data access. Drawing a conclusion from a single attempt. Testing in production because it is only prompts, when prompts can trigger real actions and real costs. Forgetting indirect channels such as documents, emails and web pages. And ignoring the provider's terms.

So the first steps come before any prompt is sent: objectives, authorisation, scope and rules.

## 6.4.2 Adversarial testing targeting generative AI, RAG, and agentic AI architectures

The architecture tells you what to test.

For a plain chat, test jailbreaks and the handling of output. Jailbreak families include role-play, fiction, obfuscation, splitting the payload, many-shot, Crescendo over several turns, optimised suffixes, and attacks refined automatically by another model. For output, check whether text from the model ends up in a web page, a database query or a shell.

For retrieval systems, test hidden instructions in indexed content, bypassed permissions, leaks between tenants, and poisoned knowledge.

For agents, test whether an indirect injection leads to misuse of a tool. Test exfiltration through links, images or email, poisoned memory, poisoned tool descriptions, ways around human approval, and endless loops. Agents that combine private data, untrusted content and external communication carry the highest risk.

Prove the impact safely, with canary data and servers you control.

The traps: letting a jailbreak score stand for the security of an entire agent. Testing only the chat box. Assuming that retrieval respects the permissions of the source. Declaring an attack fixed because one prompt no longer works, without trying other wordings and encodings. And using real secrets for a demonstration.

Report the success rate over many runs, for each technique and each channel. And prefer tests that show the effect from end to end. Those tell the owner what could really happen.

## 6.4.3 AI red teaming methodologies

AI red teaming pursues an objective, and covers safety and misuse as well as security. That makes it broader than a penetration test.

People and automation complement each other. Experts find new kinds of failure. Tools repeat known attacks at scale. A hybrid of both is best practice.

The amount of access varies. A black-box test uses only the interface. A grey-box test knows the prompts and architecture. A white-box test has the weights, gradients and data. In purple teaming, every successful attack becomes a better detection or guardrail. And automated red teaming in the build pipeline catches regressions after each change.

For guidance, look at the OWASP guide to generative AI red teaming, NIST AI 600-1, MITRE ATLAS, and the Cloud Security Alliance guide for agents. The EU AI Act requires adversarial testing for general-purpose models with systemic risk.

The traps: treating it as an ordinary penetration test and missing harm and misuse. Using only tools, or only people. Trusting a model as judge without human spot checks. Running it once, at launch. And concluding that a system is secure because nothing was found in two weeks. The space of possible inputs is enormous, and a red team only takes samples.

So match the approach to the goal: experts for new or specialised harms, automation for scale and regression, and white-box methods when the weights are available.

## 6.4.4 AI-assisted security tools for evaluating AI controls and novel attack paths

Knowing the tools means knowing what each is for.

PyRIT orchestrates attacks over several turns, using a model as attacker, with converters and scorers. Garak scans language models with a library of probes and detectors. Promptfoo runs evaluations and red-team tests from a configuration file in the build pipeline. Giskard scans models automatically.

For classic predictive models, there are the Adversarial Robustness Toolbox, Counterfit, TextAttack, CleverHans and Foolbox. For malicious model files, there are ModelScan, picklescan and fickling. Benchmarks include HarmBench, JailbreakBench, AgentDojo for agents, and CyberSecEval, and Inspect is a framework for evaluations.

Automation finds what is known, at scale. New attack paths are found by people, and increasingly by AI agents that explore. Either way, results need checking.

The traps: reading a clean scan as proof of security. Trusting automatic scores without comparing them to human judgement. Running attacking agents against production, or with real credentials. Using the wrong family of tool, such as a classic library for prompt injection, or language model probes for a classifier of tables. And forgetting that test logs contain harmful content and working exploits, and need protection.

So choose by need: a pipeline tool for regression, an orchestrator for conversations over several turns, a scanner for files, and a classic library for evasion.

## 6.5.1 Triage of assessment findings

After an assessment, you often have hundreds of raw results. Before you rate anything, validate them with a person, check that the configuration was right, and group them by root cause. Fifty successful prompts may be one finding.

Then rate along four lines. Severity: how bad is it? Exploitability: what access and skill does it take, does a user have to do something, can it be automated, is the technique public? Reproducibility: in how many of how many attempts did it work? And business impact: data, actions by agents, safety, regulation, cost and reputation.

Reproducibility is easily misread. If an attack works in only two per cent of attempts, but an attempt costs next to nothing, it will succeed.

CVSS does not fit AI well. Use a matrix with context, a severity scale made for AI, or OWASP's scoring system for AI vulnerabilities, and write down your reasons.

The traps: counting every prompt as a finding. Dismissing low success rates. Using a raw score without looking at agent permissions and the data involved. Trusting an automatic scorer unchecked. And waiting for the final report when live data is leaking.

Severity rises with an agent's privileges, with sensitive data, and with an indirect path that needs no click from the user. And if you see live exploitation or a real leak, hand it to incident response immediately.

## 6.5.2 Differentiation between security vulnerabilities and model limitations

Not every wrong answer is a vulnerability. A vulnerability needs three things: an adversary, a path to exploit, and a security property that is violated. You fix it with security controls. A limitation is a behaviour of the model that causes errors without any attacker. You manage it through design, oversight and disclosure.

Hallucination is a limitation. Honest users run into it. NIST calls it confabulation, and OWASP covers the resulting risk as misinformation.

Prompt injection sits in between. Its root is a limitation, because the model cannot separate instructions from data. It becomes a vulnerability when the system lets it reach data or tools. Slopsquatting is another hybrid. The model invents a package name, which is a limitation, and an attacker registers it, which makes it a supply-chain attack.

The distinction has consequences. Owners, fixes and metrics differ, and so do the channels: a vulnerability goes to coordinated disclosure, while a limitation goes into the model card and instructions for use. Many bug bounty programmes exclude hallucinations.

The traps: reporting every hallucination as a vulnerability. Dismissing prompt injection as a quirk of the model. And assuming that a limitation needs no management.

So ask two questions. Is there an adversary? Is a security property violated? If both answers are yes, it is a vulnerability. If ordinary users hit the error, it is a limitation.

## 6.5.3 Correlation of findings against industry frameworks

Mapping findings to frameworks gives you a shared language, shows gaps, points to mitigations, and reveals trends.

Each framework answers a different question. MITRE ATLAS describes how the attacker proceeds, with tactics and techniques for AI, mitigations and case studies. The OWASP Top 10 for language model applications names the category of risk. OWASP also has lists for agents. The Common Weakness Enumeration covers weaknesses in code, including some specific to generative AI. NIST, ISO and the EU AI Act serve governance and compliance.

One finding can map to several entries, by its root cause and by the steps of the attack chain. Record which version of the framework you used. In the OWASP list of twenty twenty-five, for example, excessive agency is number six, system prompt leakage is seven, and vector and embedding weaknesses are eight. The last two are new in that edition. The edition of twenty twenty-six changed the order again, and there excessive agency is number three.

The traps: mapping only to OWASP, and losing the attack chain. Reading a category as a severity rating. Forcing a new kind of finding into a category that does not fit, when noting the gap would be more useful. Mixing the numbers of the older and newer lists. And relying on ATT&CK alone for techniques it does not cover.

So decide first who will use the mapping. Detection engineers need ATLAS, developers need OWASP and code weaknesses, and auditors need the governance frameworks.

## 6.5.4 Documentation of evidence and reproducibility steps

A finding nobody can reproduce is hard to fix. For AI, that takes more detail than usual.

Record the exact inputs over all turns, planted content and where it was placed, the literal outputs, tool calls and side effects. Record the configuration as well: model version, system prompt version, parameters, guardrails, retrieval index, tools, and the identity used for the test.

State reproducibility as a number: so many successes in so many attempts, under these conditions. Write the steps as a numbered list, and add scripts that can later serve as regression tests.

Prove the impact with canary data and test accounts. Then protect the evidence, with restricted access, encryption, redaction, retention rules, hashes and a chain of custody. It will be used for the fix, for retesting, for audits, and for disclosure to a vendor.

The traps: keeping only the last prompt of a long conversation. Leaving out the model version, so that the result cannot be repeated after an update. Writing "it worked" without saying how often. Demonstrating with real customer data. And leaving working exploits in a shared folder or an open ticket.

If developers cannot reproduce your finding, look for two things first: missing configuration, and missing turns in the conversation. In a system based on probability, the success rate with its conditions is your strongest evidence.

## 6.5.5 Risk communication strategies for stakeholders

The same finding needs a different story for each audience.

Executives need the business impact in plain language, the options, and the decision you want from them. Put it on one page, at the front. Engineers need the evidence, the reproduction steps, the root cause, the mapping to frameworks, specific fixes and the plan for retesting. Legal and compliance need the regulatory implications. The security operations centre needs what it should detect.

Translate numbers. An attack success rate means little to a board. Explain what it means in practice, for example how often it would succeed in a month of normal use. And say what you did not test, and how certain you are.

Send each result to the right place. Limitations go to product and machine learning teams, vulnerabilities to security engineering, issues in a vendor's product to that vendor through coordinated disclosure.

The traps: giving everyone the same technical report. Using jargon or alarm in place of impact and options. Claiming that the risk is gone after the fix, when some always remains. Leaving out the untested parts, which creates false assurance. And forgetting legal, operations or the vendor.

So avoid drama and avoid playing things down. Give options, owners and deadlines. And if a finding is critical, tell the accountable owner promptly, before the report is finished.

## 6.6.1 Targeted mitigations

A targeted mitigation removes the root cause. For AI applications, that usually means permissions, authorisation at retrieval, the scope of tools, the handling of output, or taking secrets out of prompts. Changing the prompt mostly stops one variant, so use it only as an additional layer.

Three measures are specific to AI. Adversarial training includes attack examples in training. It hardens a model against known classes of attack, but it is expensive, may cost accuracy, and gives no guarantee against an attacker who adapts. Provenance tracking follows data and models through lineage, model cards, bills of materials and signatures, and content through content credentials. Data validation checks schema and statistics, looks for anomalies, backdoors and hidden instructions, and controls who may write. For high-risk systems, Article 10 of the EU AI Act requires data governance.

The traps: answering an authorisation flaw with an instruction in the prompt. Believing adversarial training protects against everything. Thinking provenance is only about watermarks. Validating data once, not at each stage and for each retrieval source. And planning adversarial training for a model you only call through an interface and cannot train.

Match measure and cause. Leaking documents need authorisation at retrieval. A misused tool needs least privilege. Poisoning needs data validation. Supply-chain risk needs provenance and signing. Evasion needs adversarial training. Then test again, with the original finding and its variants.

## 6.6.2 Filtering, sandboxing, rate limiting, and watermarking

Four controls, four purposes.

Filtering inspects inputs, retrieved content, tool calls and outputs. Use several layers, tune out false alarms, and fail closed when the action is risky. Block external links and markdown images in the output, because an image that loads by itself can carry data out without any click.

Sandboxing limits damage. It suits code execution, browsers, loading of model files, and risky agents. The sandbox has no credentials, restricted outgoing traffic, and a short life.

Rate limiting covers requests, tokens, tool calls, agent steps and spending. It slows the search for jailbreaks, extraction and denial of wallet.

Watermarking marks generated content, and content credentials add signed information about origin. Article 50 of the EU AI Act requires synthetic content to be marked in machine-readable form, and deepfakes to be disclosed.

The traps: expecting filters alone to stop prompt injection. Sandboxing the code interpreter, while the agent can still send anything through its email tool. Counting requests only. Treating a text watermark as proof, when paraphrasing weakens it. And confusing watermarks on content with watermarks in a model, which prove who owns it.

So match the control to the threat. Denial of wallet and extraction call for rate limits. Code execution calls for a sandbox. Exfiltration through images calls for output filtering. Recognising synthetic content calls for watermarking.

## 6.6.3 Mitigation prioritization based on risk feasibility and business context

You will never have the resources to fix everything at once. So weigh two things: the risk, meaning impact and likelihood in your context, and the feasibility, meaning cost, effort, side effects and dependence on a vendor.

A sensible order has three steps. First, contain what is critical or already being exploited. Disable a tool, remove a poisoned source, add an approval, or roll back. Second, take the quick wins: secrets out of prompts, least privilege for tools, external links and images blocked in the output, limits on rate and spending. Third, plan the structural fixes: authorisation redesigned at retrieval, separate models for trusted and untrusted content, an AI gateway, and pipelines with provenance.

The classic responses to risk still apply: mitigate, transfer, avoid or accept. In AI, avoiding often means reducing autonomy, which is cheap and effective. Acceptance is formal, by the accountable business owner, with an expiry date.

The traps: ordering the work by score alone. Waiting for the perfect architecture while a critical gap stays open. Stopping after containment, so that the permanent fix never comes. Planning measures you cannot carry out, such as retraining a provider's model. And accepting risk informally.

Track everything in the risk register, consider dependencies and regulatory deadlines, reorder when the threat changes, and validate a fix before you close it.

## 6.6.4 Mitigation validation via regression testing

A fix is done when it has been shown to work, and to have broken nothing else.

Run the original exploit again, along with many variants: other wordings, languages, encodings, several turns, other channels. Compare the attack success rate before and after with a threshold you set in advance. Otherwise you may have a fix that blocks only the exact prompt from the report.

Where a control is deterministic, test it that way. An approval step, a read-only tool or a blocked connection must refuse every time.

Then measure the side effects: accuracy on a reference dataset, refusals of harmless requests, fairness, delay and cost.

Add every finding to a regression suite under version control, with gates in the pipeline. Run it again after every change to model, prompt, tool, data or guardrail, and especially after an update by the vendor.

The traps: closing the finding because the reported prompt no longer works. Looking only at security, while the assistant now refuses half of its normal work. Testing once. Missing a silent update by the provider. And letting the developer of the fix be the only one who checks it.

So have someone independent validate the fix in a configuration like production, and keep the evidence. A test in a different configuration, or a vendor's assurance, shows very little.

## 6.6.5 Continuous monitoring for residual risks

In AI, residual risk is rarely zero. Injection, hallucination, new jailbreaks, drift and silent model updates remain, even after good work.

So residual risk needs two things: acceptance and observation. Acceptance is formal. The accountable owner signs, with conditions and a review date, and it goes into the risk register. For high-risk systems, Article 9 of the EU AI Act asks that residual risk be judged acceptable and be communicated. Articles 72 and 73 cover post-market monitoring and serious incidents, and Article 26 covers monitoring by deployers. The Manage function of the NIST AI Risk Management Framework covers the same ground.

For observation, monitor guardrail triggers, unusual tool calls, cost, drift, grounding in sources, and threat intelligence. Turn these into key risk indicators with thresholds. When one is crossed, something happens: a new assessment, tighter controls, or the feature is switched off. Continuous red teaming adds the trend of the attack success rate.

The traps: regarding a risk as closed for good. Accepting it without owner, conditions or expiry. Watching uptime and delay, but not behaviour and abuse. Collecting data without thresholds or actions. And ignoring provider updates and newly published attacks.

Three signs tell you that risk is rising: attacks succeed more often in your tests, a new technique becomes public, or tool calls look unusual. You will not remove the risk completely. You can know where it stands.
