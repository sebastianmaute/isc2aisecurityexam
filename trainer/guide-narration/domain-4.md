# Guide narration, domain 4

## 4.1.1 AI-specific security strategies

Four familiar strategies carry over to AI, each with a twist.

Zero trust, as in NIST's Special Publication 800-207, evaluates every request and gives nothing for being on the right network. For AI, it means that the model and its outputs are untrusted, and authorisation is enforced outside the model.

Defence in depth becomes mandatory, because no single control reliably stops prompt injection.

Privacy by design is a legal duty under Article 25 of the General Data Protection Regulation. AI adds new risks to it: memorisation, model inversion and embedding inversion.

Secure defaults mean that tools are off, agents are read-only, executed code has no outgoing network access, endpoints are private, and customer data is used for training only if the customer opts in.

One test sums it up. Even a jailbroken model should be unable to exceed the rights of the user it works for. For the whole lifecycle, the guidelines for secure AI system development from the UK and US cyber agencies cover design, development, deployment, and operation and maintenance.

The traps: a strong system prompt is not a security boundary. Traffic inside the private network is not trusted. Privacy by design is more than encryption. And an agent should not get broad rights in the hope that the model respects permissions.

If an agent or a retrieval system goes beyond a user's rights, enforce authorisation outside the model with tokens scoped to that user, and add a layer instead of relying on one filter.

## 4.1.2 AI threat modeling across architectural components

A threat model for AI covers far more than the model. Draw the whole picture: data, training, registry, inference, retrieval, vector database, orchestration and tools. Then mark the trust boundaries. Every source of text that reaches the context window crosses one.

In a retrieval system, threats appear at three points. Documents can be poisoned at ingestion. Retrieval can return more than the user may see. And at generation, a document can carry an indirect prompt injection. In the vector database, embeddings can be inverted, tenants can leak into each other, and content can be poisoned. So protect embeddings like their source data.

At inference, the threats are evasion, extraction, membership inference, inversion and unbounded consumption. STRIDE still works as a method. MITRE ATLAS and NIST AI 100-2 add the techniques specific to AI.

The traps: modelling only the model. Assuming embeddings are irreversible. Trusting internal documents, when anything others can write to can carry an injection. And doing the exercise once at design time, instead of whenever sources, tools or models change.

In practice, create or update the data flow diagram first. Then look for three weaknesses: untrusted content entering the context, a retriever with too much privilege, and shared vector collections. The answers are to pass permissions on to retrieval, isolate tenants, and treat retrieved content as data, not as instructions.

## 4.1.3 Architectural trade-offs

Every control costs something, and architecture is where you decide what to pay.

Explanations with SHAP or LIME need extra computation for each prediction, so they add delay and cost. Interpretable models are cheap and transparent, but may give up some accuracy. Differential privacy and adversarial training also trade accuracy, for privacy or robustness. Every guardrail adds delay and cost, whether it is a classifier, a second model as judge, or a human.

Timing matters too. A synchronous control can prevent harm, because it acts before the answer goes out. An asynchronous control adds no delay, but it only detects.

Some choices are not yours. The General Data Protection Regulation and the EU AI Act can make explanation and human oversight mandatory.

The traps: offering a model's written chain of thought as a faithful explanation to a regulator. Dropping explainability to meet a response time when the law requires it. Applying the heaviest guardrails to every request. And assuming that monitoring after the fact prevents harm.

So start from the constraint: response time, budget or regulation. A legal requirement wins over cost and speed. For everything else, tier by risk, with heavy controls on high-impact paths and lighter ones elsewhere. Do not remove a control completely to meet a performance goal. And document the trade-off, the thresholds and the residual risk, with a sign-off from the risk owner.

## 4.1.4 Build versus buy evaluations

With a hosted model, the provider secures the model and its infrastructure. You still own access, the data you send, your integrations, and accountability for the use case. If you run it yourself, you also own provenance, scanning, patching, isolation, guardrails and capacity.

For hosted services, ask the key questions early. Is our data used for training? How long is it kept, and is zero retention available? Where is it processed? Are there private endpoints, customer-managed keys and single sign-on? And pin the model version, because a silent update can break your tests and guardrails.

For self-hosting, remember that open-weight models from public hubs carry supply-chain risk: malicious files, backdoors and licence terms. If you fine-tune or rebrand, you may become a provider under the EU AI Act.

The traps: buying does not transfer accountability to the vendor. Self-hosting is not automatically safer; it moves the risk to you. And model retirement and version changes belong in both the contract and the test plan.

The order of the decision matters. Start with the risk of the use case and the classification of the data, and define requirements. Only then compare vendors, total cost and the difficulty of leaving. Strict sovereignty or an air gap points to self-managed. Limited skills, combined with adequate vendor controls, point to hosted.

## 4.1.5 Secure integration for tools, APIs, and plugins

When a model calls a function, it only proposes the call. The application executes it. That makes the application the enforcement point.

Treat the arguments a model generates as untrusted, and validate them against a strict schema. OWASP's Excessive Agency describes the risk: too many functions, permissions or too much autonomy.

The Model Context Protocol, MCP, connects models to tools. Remote servers use OAuth two point one, and passing a client's token through to other services is forbidden. Its typical risks are tool poisoning, where the description of a tool carries instructions; rug pulls, where a tool changes after approval; tool shadowing; and the confused deputy. The controls are a registry of approved servers, pinned versions, a gateway, a sandbox for local servers, and short-lived tokens for one audience.

The agent-to-agent protocol, A2A, lets agents delegate to each other. Verify the partner's agent card, authenticate in both directions, and treat its results as untrusted.

The traps: giving an agent a general tool to run any query or shell command. Approving a server once and missing later changes. Reading tool descriptions and results as if a trusted developer had written them. And trusting a partner because of a familiar name.

If a tool causes an unintended action, narrow the tool, authorise outside the model, and require human approval for irreversible steps. Assess a plugin before you enable it.

## 4.2.1 Hardening of cloud, on-premises, and hybrid AI deployments

Start with an inventory of the machine learning stack: notebooks, MLflow, Kubeflow, Ray, model servers, vector databases, GPU drivers and object stores. Many of these tools shipped without authentication by default. The ShadowRay campaign exploited exactly that, in exposed Ray clusters.

In the cloud, use private endpoints, least-privilege access, your own managed keys, and policies written as code. On your own premises, patch GPU drivers, the CUDA software, firmware and the management controllers of the servers, and harden Kubernetes and the management network. In a hybrid setup, keep one federated identity system, the same policies everywhere, and signed artefacts across environments.

In all of them, load only signed models from an internal registry, prefer safetensors, and restrict outgoing traffic from training and inference nodes.

The traps: assuming that managed AI services are secure without configuring network and access. Leaving data science tools outside IT configuration and patching. Forgetting drivers, container toolkits and firmware. And running different baselines in the cloud and on site.

If you find an exposed notebook, an unpatched GPU host or inconsistent controls, begin with discovery. Then require authentication and private networking, apply one baseline through policy as code, and federate identity instead of copying keys. Where you can harden, prefer that to adding more monitoring.

## 4.2.2 Isolation and sandboxing for AI training and inference workloads

A standard container shares the kernel of its host. For untrusted code, or code a model has written, that is not enough. Use a stronger boundary, such as gVisor, Kata Containers or Firecracker.

A sandbox for agent code should be disposable, with no outgoing network access by default, limited resources and no secrets. A model from a third party goes into quarantine first, in a sandbox without a network, and is scanned there.

Training needs its own account or project, restricted outgoing traffic, credentials for that job only, and temporary machines. Inference runs without root rights, with least privilege, without access to training data, and separated by tenant. Confidential computing protects data and models in use, with attestation as proof.

The traps: treating an ordinary container as a strong sandbox. Loading a downloaded model straight into the production training environment. Letting inference servers read training data for convenience. And forgetting side channels in shared environments, through GPU memory, caches or the network between accelerators.

When an agent executes code, or a third-party model is loaded, choose isolation at kernel level, with no outgoing traffic and no secrets. When the concern is the cloud operator, choose confidential computing with attestation. Monitoring, rules in the prompt or plain containers are not enough for either case.

## 4.2.3 Availability controls against resource exhaustion

A language model can be exhausted with very few requests, because one request can fill the entire context window. OWASP calls this Unbounded Consumption, and it includes denial of service, denial of wallet and model extraction.

So limit tokens, not only requests: tokens per minute, maximum input and maximum output. Agents need extra limits on iterations, tool calls, recursion depth and total time. On the compute side, use bounded queues, drop load when necessary, set priorities and quotas, and cap automatic scaling. Budget alerts should be able to disable a key automatically.

Two attacks to know. Sponge examples are inputs designed to use as much energy and time as possible. And in LLMjacking, attackers use stolen cloud credentials to run expensive models at your cost.

The traps: counting requests only. Scaling without a limit, which turns a denial of service into an unlimited bill. Letting agents loop with nothing to stop them. And discovering abuse on the monthly invoice.

If costs jump, a service slows down or an agent runs away, apply limits per identity that count tokens, cap the iterations, and let budgets trigger automation. If a stolen key is involved, revoke it before anything else. More GPUs alone do not solve the problem.

## 4.2.4 Isolated accelerator capacity

GPUs were built for speed, and isolation between users was weak for a long time. The LeftoverLocals flaw let one process read data another had left in GPU memory.

The ways of sharing a GPU differ greatly. Time-slicing and the multi-process service offer little isolation, so use them only within one trust domain. The multi-instance feature, MIG, partitions the hardware, with separate memory and compute for each slice. A dedicated GPU, or a dedicated host, is the strongest practical choice. Confidential GPUs, together with protected processors, also encrypt the traffic between processor and GPU, and can prove their state through attestation.

Between jobs, reset or scrub GPU memory, so that nothing is left for the next user. And because accelerators are scarce, reserve capacity and set priorities, so that critical workloads are not starved.

The traps: treating time-slicing as a boundary between tenants. Assuming that a partition equals separate hardware against every threat. Forgetting residual data when a device is reassigned. And leaving accelerator shortages out of business continuity planning.

Choose by trust. For different trust levels, use dedicated or partitioned GPUs. If the operator is not trusted, use confidential GPUs with attestation. Encryption at rest or software controls alone do not isolate a sensitive workload.

## 4.2.5 Physical and environmental security

AI changes the physics of a data centre. A traditional rack draws about five to fifteen kilowatts. AI racks often draw forty to one hundred and thirty.

Above roughly thirty to forty kilowatts per rack, air cooling is no longer enough. Liquid cooling takes over, either directly at the chip or by immersion. It brings its own risks: leaks, pump failures and failing distribution units. Plan leak detection, redundancy and shut-off valves.

For power, use redundant supplies and generators, and two separate feeds. Frequent checkpoints limit the training work lost in an outage. For fire, combine very early smoke detection with pre-action sprinklers, clean agents or inert gas. For access, use locked cages, logs for each rack, two-person access, cameras and tamper seals. And sanitise drives and GPUs before they leave for repair or disposal.

The traps: placing GPU racks in a hall designed for ordinary density. Treating liquid cooling as a matter for facilities only, when its failure is an availability risk. Relying on wet-pipe sprinklers above valuable equipment. And returning failed hardware to the vendor without sanitising it.

So check power and cooling capacity before you deploy, not after. And remember that a physical problem needs a physical control. Encryption and access management do not replace a lock, a sensor or a pump.

## 4.3.1 Secure CI/CD and model deployment pipelines

Build pipelines are attractive targets, because whatever they produce is trusted. In twenty twenty-two, a malicious package called torchtriton hit PyTorch nightly builds. In twenty twenty-four, attackers compromised releases of Ultralytics.

Harden the pipeline itself: temporary build machines, workload identity instead of stored keys, least privilege, and pinned dependencies and base models. Package models in formats that cannot execute, such as safetensors, together with a bill of materials. Sign inside the pipeline, and record how the artefact was made.

The registry should be immutable, addressed by digest, and writable only by the pipeline. At deployment, admission control checks the signature, the identity of the signer and the attestations. Container images should be minimal, pinned and scanned, hold no secrets, and run without root rights. Patch the GPU container toolkit too, because a flaw there allowed escape from the container.

The traps: securing source code while datasets and base models enter unchecked. Letting people upload models to the registry by hand. Signing with a long-lived key stored in the pipeline. Verifying signatures without enforcing the result. And leaving tokens in image layers, where anyone who pulls the image can read them.

After a compromise, contain first: revoke credentials and stop promotions. Then use provenance to find the affected artefacts. Prefer automatic enforcement to manual review.

## 4.3.2 Integrity and confidentiality controls for data ingestion and transformation

Ingestion feeds everything: training, fine-tuning, evaluation and retrieval. Poisoning and leakage both start here.

For integrity, authenticate the sources, verify checksums, and validate the schema and distributions. What fails goes into quarantine. Keep the raw data in a zone that cannot be changed, and version the datasets, so that results can be reproduced. Transformation code deserves the same review, testing and change control as any application.

For confidentiality, minimise and redact personal data before training or indexing. And check documents for a retrieval system for hidden text, or content that looks like instructions.

For high-risk systems, Article 10 of the EU AI Act requires documented data preparation and governance.

The traps: validating once at the start of the project, not every batch. Running important transformations in someone's personal notebook. Assuming personal data in training is harmless because a model is not a database. Forgetting that a retrieval corpus is an ingestion pipeline too, open to indirect prompt injection. And protecting the raw store while copies sit in logs, caches and experiment trackers.

So build preventive controls into the pipeline: validation gates with quarantine, redaction before training, immutable versions, and job identities with least privilege. They work better than manual reviews or a later audit. For confidentiality, remove sensitive data before it reaches the model. Afterwards is too late.

## 4.3.3 Lineage tracking for fine-tuning

For a fine-tuned model, lineage records the base model, datasets, code, configuration, environment, outputs, evaluations and approvals. Hashes and fixed identifiers link them, so that no link is a matter of memory.

Adapters need special care. An adapter belongs to the exact revision of the base model it was trained on.

The benefit shows when something goes wrong. If a dataset or a base model is compromised, you query downstream and see which models are affected. The same record supports erasure requests, proof of licences, and documentation and logging under the EU AI Act. Tools include MLflow, DVC, lakeFS and OpenLineage, with W3C PROV as the underlying model. Sign the records, so that tampering shows.

The traps: recording the code commit and nothing about data or base model. Keeping a spreadsheet by hand that drifts away from reality. Storing lineage in a database anyone can edit. Forgetting synthetic training data, and the model that generated it. And treating an adapter as if it were independent of its base.

If you have to trace a dataset or a person's record to the models that used it, or show a regulator how a model came about, you need lineage that was captured automatically at the time. Retraining everything without knowing the scope is expensive, and documenting afterwards is not evidence.

## 4.3.4 Validation checkpoints and pipeline gating patterns

A gate is a point where an artefact must prove something before it moves on. In AI pipelines, gates sit at ingestion, before training, after training, at security testing, before deployment and after deployment.

A common pattern is champion and challenger. The new model replaces the current one only if it shows no regression beyond a set margin. Write the rules as code, for example with Open Policy Agent, so that they are versioned, reviewed and enforced.

The most important property is to fail closed. If a check fails, or its result is missing, promotion stops. For high-risk models, add human approval, which brings accountability and separation of duties. Record the results as signed statements tied to the digest of the artefact.

Protect the test sets. If they leak into training, or become known, the scores lose their meaning.

The traps: checking only average accuracy, and missing a regression in one group or in safety. Gates that let an artefact pass when a check times out. Manual paths around the pipeline. And human approval as a formality, with no evidence to look at.

So decide where each check belongs, set explicit thresholds, and keep test sets independent. Verify the signed results at deployment. One average number, or a developer's judgement, does not replace a gate.

## 4.3.5 Data unlearning capabilities for trained artifacts

Deleting source data does not remove its influence from a trained model. Unlearning tries to do that.

Exact unlearning means retraining without the data. It becomes affordable if the training data was split into shards from the start, because only one shard needs retraining. The method is known as SISA. Approximate methods change the existing weights. They are cheaper, but weaker, and further training can bring the knowledge back.

Whatever you do, verify it. Use membership inference, extraction attempts, and a comparison with a model that was retrained without the data. Benchmarks such as TOFU, WMDP and MUSE exist for this.

Regulators take an interest. The European Data Protection Board says that models trained on personal data are not automatically anonymous. In the US, the Federal Trade Commission has required models or algorithms to be deleted in the cases of Everalbum, Rite Aid, and Kurbo, a weight-loss app.

The traps: believing that a deleted database record is gone from the model. Presenting an output filter that blocks a name as unlearning. Treating approximate methods as permanent. Forgetting retrieval indexes, embeddings, caches and backups. And ignoring the topic at design time.

For an erasure request, or data found to be poisoned or unlicensed, use lineage to find the affected models. Then choose a method in proportion to the risk, such as retraining a shard or an adapter, delete the data from retrieval, and test the result.

## 4.4.1 AI input and output handling

Four entries from the OWASP list of twenty twenty-five meet here: prompt injection, improper output handling, sensitive information disclosure, and system prompt leakage.

On the input side, remember that indirect prompt injection does not come from the user. It arrives in retrieved documents or tool results. Cleaning up prompts reduces the risk, but cannot remove it. Run content filters on input and on output, and tune the thresholds, because too strict blocks real work and too loose lets harm through.

At the context boundary, enforce permissions before anything enters the window. Once a document is in the context, the model can reveal it.

On the output side, treat what the model writes as untrusted. Encode it, validate it against a schema, and never execute it directly.

The traps: believing a sentence like "never reveal this" is a control. Filtering only what the user types, and forgetting documents, tools and memory. Showing output as raw HTML or markdown. Relying on a list of blocked words, which encoding, paraphrase or another language will pass. And asking the model itself to respect document permissions.

If an assistant leaks data or follows injected instructions, place deterministic controls outside the model: permission-aware retrieval, output encoding, schema validation and least privilege. Then add filtering in layers. Clean and mark untrusted content before it reaches the context.

## 4.4.2 Architectural guardrails for autonomous AI behavior

Guardrails for an agent must be deterministic, and they must sit outside the model. The place for them is the harness, the software that runs the agent. It holds the list of allowed tools, checks arguments, enforces budgets, asks for approvals, provides the sandbox and the kill switch, and records what happens.

Some design patterns help. In plan-then-execute, the plan is fixed before untrusted data is read. With two models, a privileged one never sees untrusted content, and a quarantined one has no tools. CaMeL goes further, separating control flow from data. All of them keep untrusted data away from privileged action.

Messages between agents are untrusted input too, so authenticate and validate them. The EU AI Act requires that people overseeing a high-risk system can stop it. And an agent must never be able to change its own guardrails.

The traps: calling a careful system prompt an architectural guardrail. Making a second language model the only barrier before an irreversible action. Giving every sub-agent all the permissions of the orchestrator. And showing the approver a summary written by the model, not the real parameters of the action.

If an agent is running out of control, stop it first. Then look for the fix in the architecture: allowed tools, policy checks, approvals, sandbox and budgets. A changed prompt or another model is not the fix.

## 4.4.3 Functional, performance, and load testing

Testing AI differs from testing ordinary software, because the same input can give different outputs. So functional tests use evaluation datasets, metrics and thresholds, not exact matches. ISO/IEC has a technical report on testing AI-based systems, and the Measure function of the NIST AI Risk Management Framework covers test, evaluation, verification and validation.

For performance, the key figures are time to first token, the time between tokens, tokens per second, and the slowest five and one per cent of requests. Averages hide the slow cases.

Load tests check the expected peak. They must also show that guardrails still hold under load, and that quotas are respected.

Test again whenever something changes: the model version, the prompt, the retrieval index or the guardrails. Use synthetic or anonymised test data, and keep evaluation sets out of training.

The traps: running an evaluation once and taking the result as final. Testing the model, but not the whole system with retrieval, guardrails and tools. Letting guardrails open up under load to save time. And skipping the regression test because only the prompt changed.

So match the test to its goal, tie it to documented acceptance criteria, and run it in an environment like production. If the provider updates the model, regression testing comes before promotion.

## 4.4.4 Stress testing and exception handling validation

A load test stays within the expected peak. A stress test goes beyond it, on purpose, to see where and how the system breaks.

AI has stressors of its own: a saturated context window, sponge examples that burn resources, inputs unlike the training data, adversarial inputs, and tools that fail.

What matters is the behaviour at failure. Security controls must fail closed. Fallback models must have the same guardrails as the main one. Retries need waiting times, a maximum number, and protection against carrying out the same action twice. Error messages must not reveal the system prompt, internal details or secrets. For high-risk systems, Article 15 of the EU AI Act asks for resilience against errors and faults, for example through backup or fail-safe plans.

The traps: a degraded mode that skips content filters or authorisation. Retries without a limit that repeat an irreversible action, such as a payment. Verbose errors that show internal addresses. And testing only with clean, familiar data.

You cannot confirm this by reading code alone. Use fault injection and chaos engineering: break a tool, delay an answer, fill the context, and watch what the system does. If it stays safe while it fails, the design is right.

## 4.5.1 Classification of human versus non-human identities

In an AI environment, non-human identities far outnumber people. They include workloads, services, agents and tools.

Agents are a class of their own. Technically, they are non-human. They behave like users, and they can be manipulated. Each agent needs a unique identity, an accountable human owner, and a record of whom it acts for. Tools, such as MCP servers, have identities separate from the agents that call them.

Workloads should prove who they are through attestation, for example with SPIFFE or managed identities, not with a stored secret. OWASP has a Top 10 for non-human identities, with entries on improper offboarding, leaked secrets, too much privilege, long-lived secrets, reuse, and people using machine identities.

The traps: letting an agent use a person's login session. Treating it as a plain service account with broad standing rights. Putting tools and agents under one identity, so that nobody can say who did what. Expecting multi-factor authentication to work for machines, which need attestation and short-lived credentials. And overlooking third-party integrations that someone approved through OAuth consent.

Classification comes first, because everything else follows from it: authentication, authorisation, lifecycle and monitoring. For each identity, ask what it is, who owns it, and on whose behalf it acts. Then choose the method that fits.

## 4.5.2 Identity architectures for non-repudiation and verified accountability

Non-repudiation means that nobody can credibly deny an action. It needs five things: unique identities, strong authentication, a cryptographic link to the action, trusted time, and logs that show tampering.

For agents, the token should name both parties. OAuth token exchange can carry a claim that says: this agent is acting for this user. Tokens bound to their sender, through mutual TLS or a method called DPoP, cannot be replayed by someone else.

The log should hold the model version, prompt and policy version, tool calls with their arguments, approvals, and an identifier that ties the steps together. For high-risk systems, the EU AI Act requires logging, and deployers keep the logs for at least six months.

A model's own explanation is not evidence. The logs of the harness are.

The traps: shared keys, which make attribution impossible. Logs that the agent or the platform administrators can change. Plain bearer tokens, which anyone who holds them can use. And losing the user along the way, when an agent calls the next service with its own fixed credential.

To make agent actions traceable, combine a unique identity per agent, tokens that carry user and agent, signatures or sender-bound tokens, and central tamper-evident logs. Encryption gives confidentiality, not non-repudiation.

## 4.5.3 Machine-to-Machine authentication protocols and API tokens

When machines talk to machines, avoid shared secrets where you can. OAuth client credentials work best with a signed token or mutual TLS as proof of the client. Sender-bound tokens stop replay. Workload identity federation and SPIFFE remove long-lived keys altogether.

If you must use a static API key, remember that whoever holds it can use it. Limit its scope, keep it in a vault, rotate it, monitor it, and route it through a gateway.

The receiving side has duties as well. Check the issuer, audience, expiry and signature of every token, and reject tokens that declare no signature algorithm.

For the Model Context Protocol, authorisation uses OAuth two point one, with a token meant for one specific server. Passing a client's token through to another service is forbidden.

The traps: putting keys in the system prompt or anywhere in the model's context. Using long-lived shared secrets when better methods exist. Accepting tokens without checking the audience, so that a token for one service opens another. And believing that ordinary TLS authenticates the client. It authenticates only the server.

Choose by situation. Inside your own environment, use workload identity or mutual TLS. Between applications, use client credentials with strong proof. For delegation, use token exchange. And keep lifetimes short everywhere.

## 4.5.4 Federated identities, MFA, and SSO

Bring AI services and machine learning platforms under single sign-on, and automate accounts with the provisioning standard SCIM. Then people who leave lose access. Blocking personal accounts on company domains also curbs shadow AI.

For privileged AI roles, use multi-factor authentication that resists phishing, such as FIDO2 security keys or passkeys. NIST's highest level, AAL3, requires a phishing-resistant authenticator whose private key cannot be exported. Passkeys that sync between devices do not meet it.

Agents should not borrow a person's session. Give them delegated tokens with a limited scope. If an agent starts something that needs consent, a protocol called CIBA can ask the user for approval on a separate device.

Attackers use AI too. Deepfakes and convincing phishing weaken voice recognition, password resets at the help desk, one-time codes and push approvals.

The traps: signing in does not mean a person is authorised for all data inside the application. An agent or browser extension should not act with the full session of its user. Text messages and one-time codes are too weak for AI administrators. And a voice or a video alone is no proof of identity for a reset or a payment. Finally, federated learning is a training method and has nothing to do with federated identity.

Against deepfakes, verify through a second, independent channel, and back it with a fixed process.

## 4.5.5 Secrets and key management for AI platforms

One rule comes first: no secrets in prompts, system prompts or the context of an agent. Anything a model can see, it can reveal.

Use a central secrets manager instead. Workloads reach it with their own identity and receive short-lived secrets. In the broker pattern, a proxy between agent and tool inserts the credential, so that the model never sees it.

Search for secrets in more places than code: notebooks, container images, training data and documents used for retrieval. For keys, follow the lifecycle in NIST's Special Publication 800-57. Use envelope encryption, with a key service or hardware module, for data, embeddings and weights. Protect the keys that sign models in the same way, with separation of duties.

The traps: storing a key in the system prompt and adding "do not reveal". Scanning only repositories. Sharing one provider key across development, test and production. Letting the team that trains models hold the production signing key. And assuming crypto-shredding makes a trained model forget. It deletes stored data, but not what the model has learned.

If an AI secret leaks, revoke and rotate it first, then investigate. Stolen AI credentials are used quickly, in an attack known as LLMjacking. To prevent the next leak, combine a vault, workload identity, the broker pattern and broad secret scanning.

## 4.6.1 Least privilege and separation of duties

Start from a pessimistic assumption: the model will do anything its permissions allow. So size permissions for the worst case, not for the behaviour you intend.

An agent acts on behalf of a user, with a subset of that user's rights. It never uses a shared super-account. In a retrieval system, the retriever enforces the permissions of the source documents. A system prompt offers guidance. It does not authorise anything.

Separation of duties applies twice. In the development process, whoever trains a model does not approve it for production alone. In agent workflows, proposing, approving and executing are separate steps, and a high-impact action needs approval by a person or by deterministic code.

The traps: thinking that "never transfer money" in the prompt is an adequate control. Using a second language model to approve the first one's action, when both read the same injected context. That is not separation of duties, because one attack fools both. Granting a service account the combined rights of all users. And applying least privilege only at run time, while the identities for training, registry and data pipelines keep broad rights.

If an agent has done something harmful, reduce its privileges or functions, scope its credentials to the requesting user, or add an independent approval outside the model. The checker must be one that the same input cannot manipulate.

## 4.6.2 Authorization methodologies and Just-in-Time access

Each model of authorisation answers a different need.

Role-based access control is simple and easy to audit, but coarse. Roles multiply, and they know nothing about context. Attribute-based access control decides from attributes of the user, the resource, the action and the environment. That suits retrieval, where each chunk of text carries its own labels. Policy-based access control keeps versioned policies in a central place, with a decision point and enforcement points, using engines such as Open Policy Agent or Cedar. Relationship-based access control decides by how people and objects are connected, and is common in search.

Just-in-time access adds time. A right is granted for one task and expires by itself, so that no standing privilege remains.

Enforcement belongs in gateways, retrievers and interfaces, never in the model. And an agent's effective permission is the intersection: what the agent may do, and what its user may do.

The traps: protecting a corpus of mixed sensitivity with roles alone. Putting the access decision into the prompt. Accepting long-lived keys for agents because they are machines. Forgetting that temporary grants still need logs and review. And confusing policy-based control with firewall rules.

So if context or labels decide, choose attributes. If many services need one central policy, choose policy-based control. If standing privilege is the problem, choose just-in-time.

## 4.6.3 Execution boundaries and API scope limitations

Two things a model produces are dangerous if you trust them: code, and the arguments for tools. Treat both as untrusted.

For code, use strong isolation, such as micro virtual machines or sandboxed runtimes, and not a plain container. Deny outgoing traffic by default. Keep credentials and the cloud metadata service out of reach. Throw the environment away after use, and limit its resources.

For interfaces, scope means more than which address may be called. It covers operations, resources, fields, volume and time. Bind each token to one audience. The Model Context Protocol forbids passing a token on to another service. And an irreversible action needs approval by a person or a policy.

The traps: assuming a container will hold hostile code. Leaving a code interpreter free to reach the internet. Handing the user's broad token straight to the next service. Checking the prompt, but not the arguments the model generates from it. And thinking that a rate limit is the same as limiting scope.

If a code interpreter, a browsing agent or a plugin does something unexpected, contain it: isolate execution, narrow the scope, and validate the parameters. Better prompts or more monitoring do not contain anything. And when you plan any feature that runs code, begin with the sandbox and control of outgoing traffic.

## 4.6.4 Prevention of excessive agency, over-delegation, and lateral movement

Excessive agency has three parts: too much functionality, too many permissions, and too much autonomy. OWASP's Top 10 for agentic applications adds hijacked goals, misused tools, abused privileges, rogue agents and failures that cascade.

Delegation should only ever narrow. At each hop, an agent passes on fewer rights than it has, and the chain stays traceable. Otherwise you get a confused deputy, a privileged agent that does what a less privileged requester could not.

To prevent lateral movement, give each agent its own identity, segment them, keep secrets out of reach, and treat messages from other agents as untrusted. High-impact actions need a human. And a kill switch with circuit breakers must be able to revoke credentials and stop an agent.

The traps: believing a better model makes limits unnecessary. Passing the orchestrator's full token to every sub-agent for convenience. Trusting output because it came from an internal agent. Relying on confirmations that people click away. And monitoring the human user, but not what the agent does.

In an active incident, revoke credentials or use the kill switch first. After that, reduce capability, narrow the delegation, segment the agents, or add approval for irreversible actions. Retraining, hardening the prompt or logging alone does not stop an agent.

## 4.7.1 AI identity inventories

You cannot govern identities you do not know. So list all of them, human and non-human, that touch AI systems. The non-human ones include service accounts, workload identities, API keys, OAuth applications, agents, MCP servers and the identities of build pipelines.

For each, record an accountable human owner and a purpose. Link it to the AI system it serves and, for an agent, to the people it acts for. Each agent has an identity of its own, never a borrowed human account.

OWASP's Top 10 for non-human identities shows what happens otherwise. Improper offboarding and leaked secrets are at the top.

Discovery has to be continuous. It should also find shadow AI and keys that have leaked.

The traps: building the inventory from the personnel directory alone, which knows nothing about machines. Recording an identity without an owner. Letting an agent run under a developer's personal account, which looks harmless until that person leaves. And keeping the inventory as a spreadsheet that was correct once.

The inventory comes before the other steps. Access reviews, least privilege and incident response all depend on it. If shadow AI or orphaned keys appear, the answer is not just more monitoring. Add new sources for discovery, and assign ownership.

## 4.7.2 Provisioning and deprovisioning transitions

People join, move and leave. Each of these events must carry over to everything they own or have delegated: agents, keys and OAuth grants.

The classic gap is this. Disabling single sign-on does not end refresh tokens, personal access tokens or API keys. They keep working. OWASP puts improper offboarding first among the risks of non-human identities.

Systems have transitions too. When a model is promoted to production, it gets new production credentials, never the keys from development. When a model is upgraded, or you switch provider, check the permissions of its tools again, because the new model may use them differently. When a system is retired, revoke its identities, remove the application registrations, and delete weights, vector stores and memory according to your retention rules.

At provisioning, prefer workload identity federation to static secrets. What was never issued cannot be forgotten.

The traps: assuming that a disabled account ends all access. Reusing development keys. Skipping the check after an upgrade. And switching off a model's endpoint while its keys and vector store stay behind.

If something still works after a person has left, a team has moved or a system has been retired, cascade the revocation to tokens, keys and agents. For a promotion, issue new scoped credentials. Updating only the documentation leaves the door open.

## 4.7.3 Periodic access reviews and Identity Security Posture Management

An access review asks whether each right is still needed. For AI, it must include agents, API keys, OAuth consents and rights in the model registry. Review high-risk systems and privileged roles more often. And give reviewers data on actual use, or they will approve everything. ISO/IEC 27001 also asks for regular review of access rights.

Between reviews, identity security posture management, or ISPM, checks continuously and automatically. It finds identities that are dormant, over-privileged, never rotated, or that combine rights in a dangerous way.

Four abbreviations are worth sorting out. ISPM is about posture and prevention. ITDR, identity threat detection and response, finds attacks in progress. IGA, identity governance and administration, runs review campaigns. CIEM, cloud infrastructure entitlement management, trims permissions in the cloud.

The traps: reviewing only human accounts. Reading a campaign with almost no revocations as good hygiene, when it more likely means rubber-stamping. Mixing up posture and threat detection. And assuming that continuous checks remove the need for owners to certify access.

So use both. Let the tool find drift every day, and let the owner decide, with context and usage data, whether access is still justified. If a campaign ends with almost nothing revoked, look at how the review was done.

## 4.7.4 Audit of AI resource utilization

Token accounting records who used which model, how many tokens went in and out, what it cost, and which tools were called. It looks like finance, but it is also a security signal. A sudden spike on one key may mean that stolen credentials are being used to run models, an abuse known as LLMjacking.

OWASP's Unbounded Consumption covers the consequences: denial of service, denial of wallet and model extraction. Set limits per identity on requests, tokens, context size and concurrency, and add budgets.

Sessions need time limits too, both after inactivity and in total. When a session ends, clear its context and memory.

The EU AI Act requires logging for high-risk systems, and deployers keep the logs for at least six months. Logs can hold personal data, so minimise them, restrict access and protect them.

The traps: leaving token figures to the finance team. Setting one global limit, which lets a single abuser use up everyone's share. Letting agent sessions and their tokens live on forever. Storing full prompts without thinking about privacy. And trusting the provider's limits without budgets of your own.

If costs jump or query patterns look suspicious, attribute the usage to an identity first. Then revoke the key if it is compromised, and apply limits and budgets for each identity.
