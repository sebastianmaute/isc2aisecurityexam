# Guide narration, domain 5

## 5.1.1 Core security principles in AI operations

Least privilege, separation of duties, failing closed, and checking every access: the classic principles hold for AI operations. What changes is where you enforce them.

Never rely on the system prompt to enforce permissions. Under prompt injection, the model may simply ignore it. Enforce permissions in access management, in gateways and in the code of the tools. Authorise every tool call, not just the session. And when a retrieval system fetches documents, it respects the rights of the person asking.

OWASP describes the main failure as Excessive Agency: too much functionality, permission or autonomy.

Separation of duties means that whoever trains a model does not approve its release. And if a guardrail or policy service is unavailable, the system stops. It does not carry on without protection.

The traps: calling a well-written prompt an access control. Granting permissions to the whole application, not to each agent and each tool. Letting one engineer tune, evaluate and promote a model because the team is small, without any compensating control. And failing open when a guardrail times out, to keep users happy.

Remember how an agent is misused after an injection. It does not break in. It uses a permission it legitimately has. So reduce those permissions, and authorise outside the model. Do not share credentials between agents, and do not depend on the model's judgement.

## 5.1.2 AI operational roles and responsibilities

Clear roles decide how fast you can act when something goes wrong.

The model owner is accountable for accepting risk, for release and for retirement. The data owner approves how data is used in AI, and decides on classification, legal basis and retention. Custodians, usually the machine learning operations or platform team, implement the controls. They are not accountable for the risk.

Every AI asset in the inventory needs a named owner and an on-call contact. ISO/IEC 42001 asks for assigned roles and authorities, and the EU AI Act has deployers of high-risk systems assign oversight to competent, trained people. Decide in advance who may suspend or roll back a model during an incident.

The traps: the data scientist who built a model is not automatically its owner, because ownership is a business role. The provider of a model does not carry all the operational risk; the deployer has duties of its own. Two accountable people for one decision slow everything down. Retrieval documents, embeddings and prompt logs are data assets, and need owners as well. And the security operations centre should not handle AI incidents alone, without operations and data science.

When you find a model without an owner, settle that first, in the inventory. Everything else, from risk acceptance to rollback, depends on someone being entitled to decide.

## 5.1.3 Release requirements

Before a model goes live, it must meet criteria that were fixed before the evaluation, with measurable thresholds.

One criterion is human override. Define who can intervene, how fast, at which points, and how often you expect it to happen. Article 14 of the EU AI Act asks that people overseeing a high-risk system can disregard or reverse its output, and stop it.

Another is refusal. Thresholds work in both directions. A model that refuses too few harmful requests is unsafe, and one that refuses too many harmless ones is useless.

Test the rollback to the previous version before release, not in an emergency. And keep the release metrics. In production, they become the baseline against which you detect drift and attacks.

The traps: treating release testing as finished once the model is live. Setting only one side of the refusal threshold. Assuming that the stop button works without testing it from end to end. Letting developers change thresholds after seeing the results. And confusing approval before an action with monitoring during it.

If a small first rollout, a canary, breaches a threshold, stop or roll back and investigate. Do not move the threshold. And read override rates carefully. A sudden rise suggests drift or attack. A fall to almost zero may mean that people have stopped checking.

## 5.1.4 Operational playbooks, runbooks, and tabletop simulations

A playbook describes decisions and roles. A runbook describes technical steps. You need both for AI incidents.

For data poisoning, freeze ingestion, preserve evidence, trace the lineage, remove the bad data, then retrain or roll back, and validate again. For model tampering, verify hashes and signatures, isolate the model, deploy a signed copy known to be good, and investigate the supply chain. In both cases, preserve before you roll back: data versions, model files, vector indexes and logs.

Practise with tabletop exercises, and invite the right people: data science, machine learning operations, the model owner, legal and privacy. Include the reporting deadlines of the EU AI Act, the General Data Protection Regulation, with seventy-two hours, and NIS2, with an early warning after twenty-four hours. Every exercise ends with a report and an updated playbook.

The traps: retraining before the evidence is safe. Calling every change in behaviour drift, without considering poisoning or tampering. Running the exercise with the security team only. Assuming your existing playbooks already cover AI, when triggers, artefacts and clean-up steps are new. And believing that a tabletop proves you can recover. It tests decisions, not whether a restore actually works.

If you detect poisoning or tampering, contain and preserve first. Retraining, and calls to the vendor, come after that.

## 5.1.5 Configuration management, automated model updates, and configuration drift tracking

In AI systems, prompts, guardrails, tool definitions and inference parameters are configuration items. They belong under change control, like code.

Pin the version of a provider's model, and avoid aliases that move. If retraining is automated, every new model passes the same gates as a manual release, and a failure blocks it automatically. With each inference, log the model version, the prompt version and a hash of the configuration. A bill of materials for AI records models, datasets and dependencies.

Keep two kinds of drift apart. Configuration drift means the running system differs from its approved baseline. Data drift and concept drift are statistical changes in the world. Unexplained configuration drift may be tampering, so treat it as a security event until you know better.

The traps: editing prompts as if they were mere text. Using an alias like latest, and being surprised when behaviour changes. Letting a pipeline promote new models without security and fairness gates. And repairing drift by changing the baseline to match production, without asking why it changed.

When behaviour changes and nobody knows why, compare the running configuration with the approved one, and verify the model's version and hash. The answer to risky automation is not to switch it off. Gate the updates with evaluations, and keep a rollback ready.

## 5.2.1 AI telemetry data

Traditional logs show that a request was made. To understand an AI system, you must also see what was said and done.

So capture prompts, completions, retrieval results, tool calls and interface traffic, and link them with one trace identifier. Add the model version, the version of the prompt template, and the verdict of the guardrails. For retrieval, log the identifiers and sources of the documents, not the raw vectors. For agents, log each tool call like a privileged command: the tool, its arguments, the identity, the result and any approval. OpenTelemetry has conventions for generative AI that keep this independent of a vendor. For high-risk systems, the EU AI Act requires automatic event logging.

The traps: logging only web metadata, which hides attacks inside the content. Storing raw embeddings, which opens a new path for leaks. Leaving out the identity and scope behind a tool call. Forgetting the system prompt, so that an output cannot be explained. And relying on the provider's logs instead of your own.

Match the telemetry to the attack. For prompt injection, you need prompts and retrieved content. For agent misuse, tool-call logs. For stolen keys and extraction, interface traffic. For unauthorised retrieval, document identifiers. Firewall and login records do not show any of this.

## 5.2.2 AI event correlation across SIEM, SOAR, and threat intelligence

AI events become useful when they meet the rest of your security data.

First, normalise them into a common schema, with fields for AI and the trace identifier. Map detections to MITRE ATLAS techniques. Send structured events to your SIEM, the central event platform, but keep full prompts in a restricted store and refer to them by identifier.

The best alerts combine signals. An injection attempt alone may be noise. An injection followed by an unusual tool call is probably an incident. The same goes for an odd key together with a spike in usage.

Orchestration tools can then contain automatically, as long as the step is reversible: revoke a key, disable an agent or tool, quarantine a document. Irreversible steps need a person. Threat intelligence adds malicious models, packages, servers, domains and known jailbreak texts, for enrichment and for blocking at the gateway.

The traps: forwarding only what the guardrail blocked, and so missing the attacks that got through. Sending complete prompts to a platform many people can read. Letting automation retrain models or delete data. Looking at AI alerts in isolation from identity and endpoint events. And forgetting that the automation's own account needs least privilege and monitoring.

So correlate first, automate reversible containment, and leave the rest to people.

## 5.2.3 Log integrity and evidence documentation

A log is evidence only if nobody could have changed it. So the first rule is that agents and model services never have write or delete rights on their own audit logs.

Make the logs tamper-evident with write-once storage, hash chains, signatures and trusted timestamps, ideally in a separate account. Synchronise the clocks of all components. With each piece of evidence, record the model version, prompt and guardrail versions, retrieved content and parameters. Before a rollback or rebuild, take snapshots of models, datasets and indexes. For chain of custody, follow ISO/IEC 27037 and NIST's guide to forensics. For high-risk systems, the EU AI Act requires logs to be kept for at least six months.

The traps: assuming you can reproduce an incident later by sending the same prompt again, since a model may answer differently. Rolling back before capturing evidence. Letting the platform team manage the logs of its own platform. Relying on a cloud tool's default retention. And sampling security-relevant events, which leaves gaps nobody can explain.

Keep in mind what each control does. Encryption keeps logs confidential, but does not show that they are unchanged. Hashing, write-once storage and separation do that. And your provider's logs are a supplement, not a substitute for your own.

## 5.2.4 Privacy-preserving telemetry masking

Prompts contain personal data and sometimes secrets. So mask telemetry at the source, in the gateway or the library, before it leaves the application.

Choose the method by what you still need. Tokenisation and keyed hashing keep the link, so you can follow one user's activity without knowing who it is. Redaction removes the value for good, and the link with it. Format-preserving encryption keeps the shape when a system expects it. A plain hash of an email address is weak, because an attacker can hash a list of addresses and compare.

To find personal data in free text, combine entity recognition with patterns, and measure how much it misses. A tiered design works well: masked events for the central platform, full content in a restricted store with emergency access. Secrets are always removed.

The traps: believing masked data is anonymous. Under the General Data Protection Regulation, pseudonymised data is still personal data. Masking only in the central platform, after raw data has already passed through other tools. Redacting everything, so that nothing can be correlated. And assuming the model provider keeps no prompts, without reading the terms.

So neither extreme is right. Switching logging off gives up security, and logging everything in the clear gives up privacy. Mask early, and keep what you need to investigate.

## 5.2.5 Real-time monitoring of AI behavior, performance drift, and agent actions

Monitor three things: behaviour, drift and actions.

Behaviour includes refusals, toxicity, grounding in sources, and detected injections. Drift shows up in the distribution of data, measured with the population stability index, the Kolmogorov-Smirnov test, or changes in embeddings. Data drift means the inputs have changed. Concept drift means the relationship between input and result has changed. True labels usually arrive late, so in real time you work with substitute signals.

For agents, watch the individual actions: how often tools are called, in what order, with which new targets, in what loops, and at what cost. Circuit breakers and budgets turn this monitoring into automatic containment.

The traps: leaving drift to the data scientists, when it can come from poisoning or probing. Retraining automatically on recent data each time an alert fires. Watching only latency and errors. Judging an agent by its final result, and not by its steps. And expecting the provider to announce every change in behaviour.

When an anomaly appears, do two things together. Contain automatically, for example by suspending a tool. And investigate, starting with one question: is this natural or malicious? Only then decide about retraining. If the drift was an attack, retraining would build the attacker's data into the model.

## 5.3.1 Runtime threat detection

At run time, there are five places to detect an attack: the input, the assembled prompt, the retrieval chain, the output, and the consumption of resources.

Each shows something different. The input shows direct attacks. The retrieval chain and tool results show indirect prompt injection, which never passes through the user's text field. A canary string hidden in the system prompt reveals a leak if it appears in an answer. The output is checked for sensitive data, secrets, claims without a source, malicious links or images, and executable content. And resource use reveals denial of service, denial of wallet, runaway loops and model extraction.

Connect all this to the security operations centre, using common conventions such as OpenTelemetry, and a mapping to MITRE ATLAS.

The traps: monitoring only what users type. Treating a classifier's score as proof, when detection is a matter of probability and needs tuning and a second signal. Ignoring tokens and cost as security data. And logging complete prompts without thinking about the personal data in them.

Start from the symptom to find the place. If a malicious instruction came from a document or web page, inspect retrieval and tool results. If data left the system, scan the output. If costs jumped, look at consumption. Several detectors at a gateway are better than a single classifier.

## 5.3.2 AI access and agency misuse

Two situations belong together here: identities that should not be there, and identities that may do too much.

Unauthorised identities include stolen keys, unregistered agents, shadow AI, applications that tricked a user into granting consent, and rogue tool servers. Your identity inventory is the reference. What is not in it is unknown, and needs an explanation.

To find agents with too much privilege, compare what they were granted with what they use, and with the tools they declare. A telling sign is an agent that does something the user behind it could not do. That points to a confused deputy. Behaviour analytics can keep a baseline for machine identities as well as for people.

The traps: assuming authenticated means authorised. Monitoring the person, but not the agent's own identity. Overlooking OAuth consent as a way in. And leaving excess privilege to the yearly access review, when it is also a detection signal. When you monitor staff for misuse, stay within privacy and labour law.

With an unknown key, a strange agent action or a malicious application, contain first. Revoke tokens, disable the agent, remove the consent, block the tool server. Then investigate. And build detection around your inventory and each agent's declared purpose, because generic thresholds miss an agent that misbehaves quietly.

## 5.3.3 Secret exposure and tool execution anomalies

Secrets find many ways out of an AI system: prompts, system prompts, outputs, logs, agent memory, training data and documents used for retrieval. So scan all of them. For documents and training data, do it before ingestion. And never put credentials into a system prompt.

Honeytokens help with detection. These are fake secrets planted in a knowledge base. Nobody has a legitimate reason to use one, so any use is a strong signal.

Tool calls need their own watch. Look for unusual tools, sequences, parameters and destinations, sudden bursts, and code execution nobody expected. With the Model Context Protocol, there are three known tricks. In tool poisoning, the description of a tool contains hidden instructions. In a rug pull, a tool changes after approval. In tool shadowing, one tool interferes with another. Pin and hash tool definitions, so that a change is noticed.

The traps: deleting a leaked key from the chat log without rotating it. Believing that users cannot see the system prompt. Monitoring only failed calls, when a successful but unusual call is the bigger concern. And trusting a tool forever because it was approved once.

If a secret turns up somewhere, revoke and rotate it first, then remove the cause. If a tool call looks odd, block or contain it, and find the content that triggered it.

## 5.3.4 AI asset and lifecycle integrity

Integrity in AI covers more than the model. It includes data, knowledge bases, models and deployment pipelines, and also prompts, guardrail settings and tool definitions.

For datasets, use hashes and versions, and record lineage from the source to the training run. For a knowledge base, hash the chunks with a reference to their source, monitor ingestion, and run canary queries with known answers. For models, sign them and verify the signature when they are loaded. The deployed hash must match the approved version in the registry, and behavioural regression tests confirm that the model still acts as expected. For pipelines, use provenance attestations and admission control.

The traps: believing that a valid signature proves a model has no backdoor. It proves who signed, not that the content is harmless. Protecting training data, but not evaluation data or retrieval sources. Leaving prompts and configurations out. And loading pickle files from third parties without scanning them.

So at every stage, combine three things: signing with verification, provenance with lineage, and testing of behaviour. If integrity fails in production, preserve the evidence, then roll back to a signed version known to be good. Do not expect accuracy figures or a firewall to reveal tampering. A well-made manipulation leaves both untouched.

## 5.3.5 AI-driven security operations

AI helps the security operations centre in several ways. Behaviour analytics learns what is normal for users and entities, including agents and keys, and scores deviations. Language models enrich, summarise and prioritise alerts, and suggest queries for threat hunting. People remain accountable for the decisions.

Each has weaknesses. Behaviour analytics needs time to learn, produces false alarms, and can be poisoned slowly, by an attacker who shifts the baseline step by step. Language models invent indicators, and people tend to believe them.

There is also a direct attack. The contents of logs and alerts are partly written by attackers. An assistant that reads them can be prompt-injected.

The traps: treating security data as trusted input. Letting AI close alerts by itself without measuring what it missed. Accepting a generated hunting query unchecked, since a wrong query finds nothing and looks like good news. Giving an agent broad rights to isolate systems without approval. And regarding baselines as fixed.

So check AI conclusions against evidence. Give security agents least privilege, with approval gates for containment. Treat log data as untrusted. A gain in efficiency does not justify full automation, and a model specialised in security can still be wrong.

## 5.4.1 Model vulnerability and exposure registers

You cannot manage weaknesses in systems you have not listed. The register builds on the AI inventory, which ISO/IEC 42001 and the NIST AI Risk Management Framework both expect.

Record two things separately. A vulnerability is a weakness. An exposure describes how reachable the model is, what it can do, and which data it can touch. The same weakness matters far more in an exposed agent.

Many AI weaknesses have no CVE number: jailbreaks, poisoning, backdoors, memorisation and bias. They belong in the register all the same. A bill of materials for AI adds the origin of models and datasets. Hosted models and shadow AI go in too.

Update the register when a model is retrained, when prompts or tools change, when a supplier changes the version, and when a new attack technique appears.

The traps: assuming your asset database or dependency scanner covers this, when both miss weights, datasets, prompts and behaviour. Recording only CVEs, and leaving out a red-team finding such as a jailbreak that works thirty per cent of the time. Skipping hosted models because you do not own them. And treating the register as a finished project.

When an advisory arrives, go to the inventory and the register first. They tell you which models are affected and who owns them. Scanning every host will miss the AI assets.

## 5.4.2 Context and consequence prioritization

CVSS measures technical severity. It does not measure what a weakness means for your business or for people. And many AI weaknesses have no score at all. For those, use the severity found by the red team, plus context.

Five questions give you that context. How exposed is the system? Does it process untrusted input? What can it do by itself? Which data can it reach? Is anyone attacking it now?

Then look at the consequences, and look wider than confidentiality, integrity and availability. Safety, fundamental rights, discrimination and regulation count too. Tools such as SSVC, EPSS and the catalogue of known exploited vulnerabilities add information about exploitation. High-risk systems get shorter deadlines.

Some fixes take long, for example retraining. In that case, apply compensating controls first.

The traps: ranking by score alone, so that findings without a score disappear. Assuming an internal system is low priority, even when it makes decisions about people. Forgetting that retrieved documents and tool outputs are untrusted input. And deciding on priorities without the people who own the business risk.

With several findings on the table, weigh exposure, agency and consequence. A finding with a lower score on a reachable, high-impact system can come first. The highest score, the oldest finding and the cheapest fix have no automatic priority.

## 5.4.3 Patch management for AI pipelines, dependencies, and open-source components

Patching in AI covers more than software. The list includes pipelines, libraries, the serving stack, containers, GPU drivers, models, datasets and prompts.

Pin versions and hashes, and pull from internal mirrors that you curate. Verify signatures and origin, scan models before use, and prefer safetensors to pickle.

Acceptance is different as well. A patched library can change what a model outputs. So run evaluations and safety regression tests, not just functional tests. Roll out to a small share first, or in shadow mode, and keep the previous version ready.

For hosted models, you cannot patch, but you can track. Pin dated versions, and follow the provider's advisories and retirement notices.

The traps: assuming a library update cannot affect results. Pulling whatever is tagged latest from a public hub into production. Thinking that hosted models need no tracking. Leaving prompts and guardrail rules without version control. And believing that a guardrail update cures a backdoor inside the model.

If a library is vulnerable, or a model on a public hub turns out to be malicious, find the affected assets first, through the register or the bill of materials. Then pin, verify, test in stages, and keep a way back. Patching straight into production is risky, and banning all open source is not a solution.

## 5.4.4 Compensating controls and strict usage restrictions for legacy models

A legacy model is one you cannot fix in the normal way. Perhaps it is no longer supported, the training data or pipeline is gone, retraining costs too much, or a certification freezes it.

Then you need compensating controls. They must meet the intent of the original requirement, and you must show that they work. For a model, that means wrapping it: isolation, filters on input and output, fewer abilities to act, rate limits, monitoring and human review.

Add restrictions on use. Define who may use it, for what purpose and with which data, and freeze the scope. Enforce this technically wherever possible.

What remains is a risk that someone must accept: the accountable business owner, with an expiry date and a plan for retirement. If the remaining risk is too high, suspend or retire the model.

The traps: relying on a network firewall alone when the weakness is a jailbreak. Letting the data science team accept the risk. Granting an exception without an end date. Assuming human review works, without looking at workload and automation bias. And giving the old model new tasks because it already works.

So avoid both extremes. Carrying on unchanged is not acceptable, and shutting down a system the business needs is right only if the risk demands it. In between are isolation, restriction and an acceptance with a deadline.

## 5.4.5 Continuous AI security reviews and posture assurance metrics

The security of an AI system declines even if nobody touches the code. Data drifts, providers update models, new jailbreaks appear, and someone adds a tool.

So review continuously. Combine automated adversarial tests in the build pipeline, scheduled red teaming, posture management, run-time monitoring, and extra reviews triggered by events. The EU AI Act expects post-market monitoring for high-risk systems, and ISO/IEC 42001 expects performance evaluation and internal audit.

Useful metrics are the coverage of the inventory, the attack success rate, the time needed to fix AI findings, overdue exceptions, and the share of endpoints with authentication and rate limits. Performance indicators show how the programme is doing. Risk indicators warn that risk is rising. Each needs a threshold, an owner and an action. And every incident should become a new regression test.

The traps: believing a red team at launch proves security for the lifetime of a model. Reporting how many tests were run, not how many attacks succeeded. Looking only at infrastructure posture. Collecting figures nobody acts on. And letting the team that runs the model be the only one that checks its metrics.

So judge by outcomes: attack success rate, coverage of high-risk systems, overdue findings. And get independent assurance from internal audit, the third line.

## 5.5.1 AI-specific triage taxonomy

Good triage starts with the right name, because the name decides who is called and what is done.

Prompt injection overrides the application's instructions, either directly or through content the system processes. Jailbreaking bypasses the model's safety rules to obtain prohibited output. Data poisoning corrupts data for training, fine-tuning, feedback or retrieval, and may plant a backdoor. Model theft is either a copy of the weights, or extraction through the interface. Other classes are evasion, privacy attacks, supply-chain compromise, excessive agency and unbounded consumption.

MITRE ATLAS, the OWASP Top 10 for language models and NIST AI 100-2 give you a shared vocabulary. For each case, also record the lifecycle stage, the way in, the attacker's goal, the data involved, any actions taken by an agent, and possible reporting duties.

The traps: treating jailbreaking and injection as one thing, although they need different fixes. Calling every loss of accuracy drift. Filing everything under data breach, which hides what happened. Assuming that theft requires access to the weights. And forgetting that AI can fail without an attacker, and that this still needs handling.

Practise on descriptions. Hidden instructions in a document: indirect prompt injection. Safety rules bypassed: jailbreaking. Systematic queries in high volume: extraction. Misbehaviour whenever a certain phrase appears: poisoning or a backdoor.

## 5.5.2 Multi-disciplinary escalation paths

An AI incident needs several professions from the start.

Security operations coordinates. Machine learning operations can roll back, isolate, suspend pipelines and shut down agents. Data science judges the behaviour: is it an attack, drift or a bug? It also validates the fix. Legal looks at privilege, intellectual property, vendor contracts and liability. Compliance and the data protection officer watch the reporting clocks. The business owner decides whether to shut down a service.

There are several clocks. The General Data Protection Regulation gives seventy-two hours for a notifiable breach. NIS2 asks for an early warning within twenty-four hours. Under Article 73 of the EU AI Act, providers report serious incidents, generally within fifteen days.

Agree in advance which containment steps may be taken without asking. Name people on call outside the security team too, and practise with AI scenarios.

The traps: leaving data scientists out because they are not security. Letting them change models or logs before evidence is safe. Waiting for a committee while an agent does damage. Forgetting the provider of a hosted model, which has contractual duties to you. And thinking of data protection as the only deadline.

So bring in the right specialist early, keep one coordinator, preserve the evidence, and make sure everybody knows which action is theirs.

## 5.5.3 AI-specific containment actions

Containment has three goals: stop the harm, preserve the evidence, and keep essential services running.

You have several tools. Rolling back deploys an earlier, signed and trusted version. Isolating the endpoint restricts access to the model, or quarantines its host. Rate limits slow extraction, automated jailbreaks, denial of wallet and runaway agents. Reducing agency means disabling tools, switching to read-only, requiring approval or revoking tokens. You can also quarantine documents used for retrieval, and pause feedback loops and online learning.

Before you roll back or isolate, take a snapshot of the compromised state.

The traps: returning to the version just before this one, without checking whether it already contains the problem. Deleting the compromised model before it is preserved. Trusting limits per user when an attacker spreads queries over many accounts. Leaving online learning on, so that the system keeps learning from the attacker. And shutting down everything, when disabling one tool would be enough.

Match the action to the incident. For poisoning or a bad update, roll back to a version verified as clean. For extraction, use rate limits and authentication. For exploitation from outside, isolate the endpoint. For a misused agent, disable tools or require approval. Choose the action that works with the least disruption.

## 5.5.4 Pipeline suspension and agent termination

Sometimes you have to stop the machinery.

You suspend a pipeline so that poisoned data or malicious files do not spread into new models. Pause schedules and triggers, freeze the promotion of models, stop the suspicious ingestion, and rotate the pipeline's credentials. Keep its state and logs. And define what must be true before it starts again.

You terminate an agent with a kill switch outside the agent's control, at the level of orchestration. Stopping the process is only the beginning. Stop its tasks, sub-agents and schedules as well, revoke tokens and keys, isolate its memory, and review what it has already done. The EU AI Act requires that people overseeing a high-risk system can interrupt it.

Test this. Measure how long it takes to stop all instances, and whether revocation really works.

The traps: killing the process while tokens and scheduled tasks live on. Letting the agent decide whether to stop. Suspending every pipeline in the company when one is affected. Restarting as soon as the alert disappears, before the cause is known. And forgetting to undo the agent's actions.

If you find poisoning and a scheduled retraining is about to start, suspend the pipeline. Do not delete it, because you would lose evidence. And do not simply ask an agent to stop.

## 5.5.5 Preservation of investigative artifacts

The rule is short: preserve before you fix. Take a snapshot before you roll back, retrain, rebuild an index or delete.

What should you keep? The model's state and weights. The configuration, including prompts, guardrails and tools. Snapshots of datasets and vector stores. The agent's memory. And the logs. Begin with what disappears fastest, such as memory and running state, then move on to permanent storage.

Hash the weights and datasets, and compare them with signed versions known to be good. Keep a chain of custody, use storage that cannot be changed, put a legal hold in place, and make sure timestamps agree. If a provider hosts the model, ask for its logs early, because it may keep them only briefly. The logging rules of the EU AI Act for high-risk systems support this work.

The traps: retraining first. Keeping only infrastructure logs, and forgetting prompts, configurations and datasets. Assuming the model registry stores everything forever. And ignoring privacy when prompt logs with personal data are preserved.

Know which artefact answers which question. The dataset snapshot shows poisoning. The configuration shows changes to prompts and tools. The hash of the weights shows tampering. If someone wants to clean up quickly, the snapshot comes first.

## 5.6.1 Attack kill chain reconstruction

To clean up properly, you need to know the whole chain of the attack. MITRE ATLAS provides the vocabulary for it, as MITRE ATT&CK does for classic attacks.

A poisoning chain typically runs like this: reconnaissance, planting the poison, ingestion, training or indexing, deployment, and finally the trigger and its impact. Between the compromise and its visible effect, months can pass.

Another chain begins with a tool. The output of a tool, such as a web page or an email, contains instructions. They enter the context window and drive further tool calls.

Trace in both directions: backward from the impact to the entry point, and forward from the poisoned source to everything it reached. The evidence you need is prompts, retrieved chunks, tool calls, memory, model hashes and dataset lineage.

The traps: starting to clean up before the evidence is preserved. Taking the date of the alert for the date of the compromise. Stopping at the first poisoned document, without following every system that used the source. Treating tool output as trusted system data. And using only endpoint logs, which know nothing about data, training or prompts.

So preserve and hash the evidence, find the entry point, and connect the data, model and agent layers. Network forensics alone will not show the chain, and blaming the model explains nothing.

## 5.6.2 Root cause analysis, forensics, and timeline tracking

"The model hallucinated" is a description, not a root cause. The proximate cause is what happened last. The root cause is the control that was missing or failed.

Methods such as the five whys, fishbone diagrams and fault trees work well. For AI, look in six areas: data, model, context, permissions, supply chain and process. And keep causes with an attacker apart from causes without one.

For forensics, hash and version weights, adapters, datasets, snapshots of the vector store, and system prompts. Record the sampling parameters. Because outputs vary, replay an event many times in isolation, and work with frequencies.

The timeline starts early. It includes data ingestion, training, deployment, changes to configuration, exploitation, detection and response. Bring all clocks to universal time, including the provider's.

The traps: stopping at the proximate cause. Concluding from one failed replay that the reported behaviour never happened. Starting the timeline at the first alert. Letting automatic clean-up delete logs and checkpoints during the investigation. And assuming that every failure is an attack, when drift and pipeline bugs need a different remedy.

So put a legal hold in place, hash and pin everything relevant, and extend the timeline back to the data. End with corrective actions in the process, not with a complaint about the model.

## 5.6.3 Threat actor attribution

Attribution answers the question of who did it. It is an assessment with a stated level of confidence, never a certainty.

For most organisations, the purpose is practical: to block, to hunt and to anticipate. Naming a culprit in public is a matter for governments.

Structured methods help, such as the Diamond Model, the analysis of competing hypotheses, and mapping to MITRE ATLAS and ATT&CK. AI systems offer some special signals: accounts and keys, patterns of queries in an extraction, recurring features in prompts, and the history of contributors to a dataset. If a model was stolen, watermarks, fingerprints and planted canary data help to prove where it came from.

Be careful. Attack prompts are shared publicly, and AI can imitate any writing style, so false flags are easy.

The traps: attributing on the basis of a copied prompt or the language used. Delaying containment until the attacker is known. Presenting an assessment as a fact. Assuming that the user whose session triggered an injected instruction is the one who planted it. And contacting a suspect before legal counsel is involved and evidence is safe.

So give weight to account and infrastructure data, and little to copied payloads. State your confidence and the alternatives. And do not let clean-up wait for a name.

## 5.6.4 Threat eradication

Eradication removes every trace of the attack. The kill chain tells you where to look: data, labels, indexes, memory, model versions, derived models and credentials.

To clean data, use lineage together with outlier detection, spectral signatures and activation clustering. In a retrieval system, remove the poisoned documents and also their embeddings. Clear an agent's poisoned memory. If the weights are affected, retraining from a clean checkpoint on cleaned data gives the highest assurance, because backdoors can survive fine-tuning.

Then close the gap that let the attack in: libraries, file formats, prompts, guardrails, handling of output, and the agent's privileges.

Finally, verify. Test the trigger again and replay the attack chain.

The traps: fine-tuning a model with a backdoor and assuming it is gone. Deleting documents, but leaving their embeddings in the store. Forgetting derived models, caches and memories. Changing only the system prompt after an injection. And not rotating secrets that appeared in prompts or tool settings.

Match the measure to the compromise. For poisoned weights, retrain from a clean checkpoint. For retrieval poisoning, purge documents and embeddings. For an agent that keeps relapsing, clear the memory. For excessive agency, apply least privilege and approvals. And do not begin recovery before eradication is verified.

## 5.6.5 Safety regression testing prior to production reintroduction

Before a repaired model returns to production, three things must be tested: the fix, variants of the attack, and everything that worked before. Compare the results with a fixed baseline.

The third part is often forgotten. Fine-tuning and retraining can quietly weaken safety and fairness. So test safety, security, fairness and quality together. Measure harmful compliance, and also refusals of harmless requests.

Because outputs vary, run each test many times and compare rates. Set the pass criteria and the triggers for a rollback before you begin.

Then return in steps: staging, shadow mode, a small share of traffic, and only then everyone. Someone independent signs off. And the cases from this incident stay in the test suite for good.

The traps: testing only the exact input from the incident. Ignoring over-refusal and business functions. Running each test once. Letting the engineer who built the fix approve the release. And skipping the gradual return because the laboratory results look good.

The question to answer is not whether the original exploit still works. It is whether the system as a whole is at least as safe and as useful as before. A vendor's assurance does not answer that, and neither does a single successful test.

## 5.7.1 Recovery strategies

A restore point must be proven clean. You cannot assume it. In poisoning cases especially, the last few versions may all be affected.

Recover the whole bundle, because the parts depend on each other: weights, adapters, prompts, guardrails, index and tool permissions. That requires a registry with signed versions that cannot be changed. Checkpoints belong in immutable storage with hashes, and should be kept longer than an attacker is likely to stay unnoticed.

For a vector store, either restore a snapshot and bring it up to date, or rebuild it from the source. If you rebuild, use the same embedding model and the same chunking, or the results will differ.

Before the restored version goes live, run the safety regression tests. Meanwhile, offer a fallback service. And correct the decisions that the compromised model has already made.

The traps: taking the previous version without checking that it predates the poisoning. Restoring the weights without the matching prompt, guardrails and index. Keeping checkpoints for too short a time. And ignoring the people affected by wrong decisions.

Two facts guide the choice of strategy: how quickly you must be back, and when the compromise began. First verify that the target predates it and passes its integrity checks. Then restore a coherent bundle, test it, and only then bring it back.

## 5.7.2 AI circuit breakers and kill switches

A circuit breaker works automatically. When a threshold is passed, it opens and switches the system to a reduced mode. Later it tests carefully whether it can close again. A kill switch is deliberate and often pulled by a person. It halts the system, or removes its ability to act.

Both must work outside the model: at the gateway, through feature flags, by revoking an identity, or by cutting network access. Typical triggers are a surge of guardrail alerts, unusual tool calls, cost, falling quality, or a business limit.

Decide in advance what the safe state is, what happens to actions in progress, and how people take over by hand. Decide who may pull the switch, protect it against misuse, and test it. For high-risk systems, Article 14 of the EU AI Act asks for a stop button or similar procedure that brings the system to a halt in a safe state.

The traps: a kill switch that is only a sentence in the prompt. A breaker that stops everything, when only one tool, agent or customer is affected. No safe state, so that transactions are left half finished. An emergency that waits for an executive's approval. And a switch nobody has ever tested.

If an agent runs out of control, trip the breaker or pull the switch first. The investigation comes second.

## 5.7.3 Business continuity and disaster recovery plans and critical AI dependency mapping

Begin with the business impact analysis for each process that uses AI. Set the maximum tolerable downtime, the recovery time and recovery point objectives, and the minimum service. Then ask whether people could still do the work by hand.

Next, map the dependencies: models and versions, embedding models, GPUs, data stores, guardrail services, tools, people, and whoever uses the results. A bill of materials for AI is a good place to record them.

Some risks are specific to AI. One provider may serve everything. Providers retire models. Prompts and embeddings do not move easily from one model to another. And GPUs may be impossible to get at short notice.

So evaluate a second model for quality and safety before you need it. And monitor quality, not only uptime, because an AI system can fail silently while every light is green.

The traps: mapping servers and networks, and leaving out model versions and guardrail services. Assuming that any other model is a drop-in replacement. Losing the people and skills for manual work. And treating a retirement notice as routine, when it is a continuity event.

Test the plan with exercises, real failovers and restores, and include safety and quality in those tests. Update the map with every change. A contract, or an alternative nobody has tried, does not close the gap.

## 5.7.4 Post-incident reviews, lessons learned, and TTP register updates

Hold the review within about two weeks, while memories are fresh, and hold it without blame. Bring the kill chain, the root cause analysis and the timeline. NIST SP 800-61 and ISO/IEC 42001 both give a frame for learning and corrective action.

Ask four questions. Why was it not detected earlier? Which controls failed? How well did the response work? Were legal duties met?

The output is a list of actions, each with an owner, a date and a check that it was done. Add the incident to the regression and red-team suites. Update the risk register, impact assessments, model cards and monitoring plans.

Also update the register of attacker behaviour, known as tactics, techniques and procedures. A useful entry holds the ATLAS identifier, the procedure you actually saw, detections, mitigations, your confidence, and the gaps. Share what helps others, through your sector's information sharing group or as an ATLAS case study, and tell the providers concerned.

The traps: looking for someone to blame. Writing lessons without owners or deadlines. Updating the playbook, but not the tests and the model documentation. Recording a technique in general terms, without what was observed. And sharing raw incident data without removing personal and sensitive details.

The measure of a good review is simple. The actions are tracked until they are done.

## 5.7.5 Secure decommissioning, disposal, and remediation

A model can reach its end for several reasons: age, a compromise that cannot be repaired, a prohibition under Article 5 of the EU AI Act, unlawful data, an erasure request, or an order. In the US, the Federal Trade Commission has made companies delete models built on improperly obtained data.

Start with an inventory of every copy and descendant: adapters, quantised and distilled versions, backups, embeddings, and copies held by third parties. Then follow the order. Revoke access first. Archive what the law requires, such as technical documentation for ten years, and logs of high-risk systems for at least six months. Then sanitise the storage, in the cloud by destroying the keys.

If the model stays but certain data must go, unlearning is the question. Exact unlearning retrains without the data. Approximate methods give weaker guarantees and are hard to verify. An output filter only suppresses. And remediation also means correcting harmful decisions of the past.

The traps: deleting the training data and assuming the model has forgotten it. Overlooking derived models and embeddings. Destroying records you must keep. Presenting a filter as proof of unlearning. And wiping storage while a live endpoint still serves the model.

If unlearning cannot be verified, retrain or retire the model. And before anything is destroyed, know what must be kept.
