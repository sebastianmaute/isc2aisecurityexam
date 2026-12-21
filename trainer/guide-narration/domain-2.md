# Guide narration, domain 2

## 2.1.1 Core AI regulations and standards

Four instruments matter most here, and each does a different job.

The EU AI Act is law. It sorts uses into prohibited, high-risk, limited risk with transparency duties, and minimal risk, and has separate rules for general-purpose models. After the amendment of twenty twenty-six, the key dates are these. Prohibitions and AI literacy have applied since February twenty twenty-five, general-purpose model rules since August twenty twenty-five, and transparency duties since August twenty twenty-six. Two prohibitions added later, on non-consensual intimate depictions and child sexual abuse material, followed in December twenty twenty-six. High-risk uses listed in Annex III follow in December twenty twenty-seven, and Annex I products in August twenty twenty-eight. The top fine is thirty-five million euros or seven per cent of worldwide annual turnover, whichever is higher.

The NIST AI Risk Management Framework is voluntary, with four functions: Govern, Map, Measure and Manage. ISO/IEC 42001 is a certifiable management system. Its relatives are 23894 for risk guidance, 42005 for impact assessment and 22989 for terminology. And the General Data Protection Regulation applies alongside the AI Act whenever personal data is involved.

The traps: there is no NIST certification. ISO certification does not prove compliance with the AI Act. The Act reaches providers and deployers outside the EU when their outputs are used there. And meeting the Act does not discharge data protection duties.

First determine your role and the risk class, then choose controls. A deployer that rebrands or substantially modifies a high-risk system becomes its provider. With personal data, plan the lawful basis and the data protection impact assessment in parallel.

## 2.1.2 Differences between AI governance and traditional IT governance

Traditional IT does what it was specified to do. AI behaviour is learned from data, and it is probabilistic. Most of the differences in governance follow from that.

AI can change without any change in code, through drift or a vendor's model update. So continuous monitoring becomes a governance requirement. Retraining, new data, a changed prompt or a new model version all count as governed changes.

The risks are wider too. Beyond confidentiality, integrity and availability, there are fairness, safety, rights, explainability and harm to society. The people affected may be outside the organisation, and never touch the system. Assurance shifts from pass or fail tests to statistical evaluation, red teaming and documentation.

There are precedents. ISO/IEC 38507 extends IT governance guidance to AI. And banking has long practised model risk management, under the US guidance SR 11-7, replaced by SR 26-2 in April twenty twenty-six.

The traps: assuming existing change management catches everything, when retraining and vendor updates often bypass it. Treating a passed acceptance test as lasting proof. Framing AI risk as security risk only, so that nobody owns fairness. Building a separate AI bureaucracy. And forgetting that most AI arrives through vendors and features inside existing software.

So extend the governance you have, with AI-specific roles and an inventory. More code review and stricter firewalls are good practice, but they miss what is new: data governance, monitoring, several disciplines at the table, and the people affected.

## 2.1.3 AI policies, standards, and procedures

Keep the document types apart. A policy states intent. Standards are mandatory and measurable. Procedures go step by step. Guidelines are optional.

ISO/IEC 42001 requires an AI policy that fits with your other policies and is reviewed. An acceptable use policy for AI covers approved tools, prohibited uses, rules for data, review of output, and disclosure. A procurement policy should address training on customer data, retention, notice of model changes, and indemnity. In the EU, Article 4 of the AI Act has required measures on AI literacy since February twenty twenty-five. Since the amendment of twenty twenty-six, the wording is measures that support its development.

People will use AI anyway. If you block tools without offering an approved alternative, shadow AI grows.

The traps: do not write model names and technical details into the policy, or you will need a new approval every few months. Do not issue an outright ban with nothing in its place. Do not stop at the acceptable use policy; data classification, privacy and incident response policies need updating too. An annual review is not enough, so define triggers as well. And do not confuse guidelines with standards.

In practice, keep the order: a policy approved by management first, then standards and procedures. Answer shadow AI with a sanctioned alternative, plus policy, plus technical enforcement. Training without enforcement will not carry it.

## 2.1.4 Centralized AI use-case inventories

The inventory is the foundation. Risk tiering, assessments, compliance and incident response all depend on knowing what you have.

Record use cases, not just models, because one model can serve many uses with different risk. For each, capture the owner, purpose, model version, data, risk tier, legal role, integrations, approvals and the date of the next reassessment. Each field earns its place. The version matters when a vulnerability is announced, the owner for accountability, and the tier for proportionate controls.

Discovery needs several sources: intake, procurement, network logs, code scanning and attestation. Self-declaration alone fails. The usual blind spots are AI features inside software you already use, and agents.

There are neighbours to keep apart. A model registry and a configuration management database are engineering records. The inventory is the governance register that links to them. A bill of materials for AI, in CycloneDX or SPDX format, lists the components.

The traps: taking the data scientists' registry for the inventory. Counting only models built in house. Relying on voluntary reports. Leaving out the exact version. And treating the inventory as a one-off project.

So when an AI governance programme starts, start here. Combine technical discovery with process to find shadow AI, and tie the register to change management so that it stays alive.

## 2.1.5 Organizational roles

Governance only works when people have clear duties and real authority.

The Chief AI Officer is the executive owner of AI strategy and governance. US federal agencies are required to have one. The AI Ethics Officer turns responsible AI principles into practice and reviews high-impact uses, and needs a way to escalate. AI Champions sit in business units. They promote, educate and help to register use cases, but they do not approve anything.

Each use case has a business owner, who is accountable for it and for its residual risk. Independent validation challenges the developers' work. The three lines model and a responsibility matrix, with one accountable party per decision, hold this together. And the EU AI Act asks that people who oversee high-risk systems have competence, training and authority.

The traps: a Chief AI Officer should not approve and validate high-risk AI alone, without independent challenge. Champions are no substitute for a governance review. Accountability belongs to a named person, not a committee. An ethics officer without any escalation or veto path is a title, not a role. And the chief information security officer should not own all AI governance just because AI is technology.

When you assign roles, ask who is accountable, who approves, and who promotes adoption. Look for conflicts of interest. In particular, developers do not validate their own models.

## 2.2.1 Core Responsible AI principles

The usual set has six parts: fairness, reliability and safety, privacy and security, inclusiveness, transparency, and accountability. The OECD AI Principles and the trustworthiness characteristics of the NIST AI Risk Management Framework say much the same in different words.

Two are often misread. Inclusiveness is about designing for and with diverse users, and that includes accessibility. It is not the same as fairness, which concerns how people are treated by outcomes. Accountability means that named humans remain answerable. It cannot be delegated to the model or the vendor.

Principles also conflict: fairness with privacy, transparency with security, privacy with accuracy. One example has its own rule. To detect bias, you may need sensitive data, and Article 4a of the EU AI Act permits that under strict safeguards.

The traps: responsible AI is not only about fairness. A published statement of principles achieves little without controls and metrics. And removing protected attributes from the data does not guarantee fair results.

In practice, take the problem in front of you and name the principle most at stake. Then make it operational, with a measurable control, a gate or a named owner. An accessibility problem, for example, belongs to inclusiveness. When principles compete, balance them and write down why, instead of dropping one.

## 2.2.2 Algorithmic bias mitigation and fairness across protected groups

Bias can enter at many points: history, representation, measurement and labels, proxies, aggregation, evaluation, deployment and its feedback loops, and the people who trust the output too much.

To spot it, compare groups. Under the four-fifths rule from US employment guidance, an impact ratio below zero point eight suggests possible adverse impact. Look at intersections of groups as well, and keep monitoring after deployment.

Fairness has several definitions. When base rates differ between groups, they conflict, so choose per context and document the choice. Mitigation can happen at three stages: before training, in the data; during training; or afterwards, on the outputs. To detect bias, Article 4a of the EU AI Act allows sensitive data to be processed under safeguards.

The traps: dropping the protected attribute and assuming the model is fair, when proxies still carry the information. Taking high overall accuracy as proof of fairness. Looking for one metric that satisfies everyone. Testing only before deployment. And leaving the choice of metrics and thresholds to data scientists, without legal and business approval.

When you find a disparity, follow an order. Measure by group and intersection. Identify the source: data, label or proxy. Then choose a mitigation at the right stage, with legal involved. A fix without a diagnosis does not work.

## 2.2.3 AI transparency and explainability

Transparency is information about the system and its use. Explainability gives the reasons for its behaviour or for a particular output.

For transparency, the main artefacts are model cards, datasheets and system cards. Article 50 of the EU AI Act requires that chatbots are disclosed, synthetic content is marked in machine-readable form, and deepfakes are labelled. Annex IV lists the technical documentation for high-risk systems.

For explainability, SHAP and LIME explain a model from the outside, after the fact. Counterfactuals show a person what would have changed the result. NIST describes four principles: give an explanation, make it meaningful, make it accurate, and state the limits of the system's knowledge. Duties to explain come from the General Data Protection Regulation, Article 86 of the AI Act, and US credit law.

The traps: a model's chain of thought is not a faithful account of how it reached its answer. Transparency does not mean publishing weights or source code. One format does not suit every audience. Explanations after the fact are approximations that can be unstable or manipulated. And explanation interfaces and confidence scores can help an attacker extract the model or infer its data.

So fit the explanation to the person. Someone affected needs local reasons and counterfactuals. An auditor needs documentation and overall behaviour. In high-stakes settings, prefer models that are interpretable by design, and protect the explanation endpoint.

## 2.2.4 Systemic impacts, sustainability, and societal tradeoffs

Some effects of AI go beyond a single system.

Start with energy. For widely used models, inference usually dominates lifetime energy use, not training. Water and the carbon embodied in hardware count too. The EU AI Act asks providers of general-purpose models to document energy consumption, and NIST lists environmental impact among generative AI risks. You can improve efficiency with smaller models, distillation, quantisation, caching and carbon-aware scheduling.

Next, concentration. If a whole sector depends on the same foundation model, failures become correlated. This is called algorithmic monoculture. Then information integrity: deepfakes, misinformation at scale, and the liar's dividend, where real evidence is dismissed as fake. And work: monitoring workers with AI is high-risk under the AI Act, and emotion recognition at work is prohibited, with narrow exceptions.

The traps: treating these topics as public relations, when they affect security and resilience. Assuming the biggest model is the responsible choice. Ignoring concentration risk. And deciding tradeoffs without asking those affected, or without documenting why.

When several options look good, choose the one that balances benefit and harm, with stakeholder input and a written rationale. Right-size the model before you buy carbon offsets. Plan a second provider and an exit instead of trusting the service level agreement. And where jobs are affected, combine consultation and reskilling with oversight.

## 2.3.1 AI-specific risk quantification and mapping

In AI, likelihood is not only about attackers. A model also has an error rate when nobody is attacking it, and that belongs in the calculation.

For attacks on language models, measure likelihood as the attack success rate over many attempts. One failed jailbreak proves nothing about a probabilistic system. Established methods still apply, such as FAIR, annual loss expectancy and Monte Carlo simulation. Use ranges and measured indicators, not single numbers.

For mapping, the Map function of the NIST AI Risk Management Framework covers context, categorisation, capabilities, third-party risks and impacts. Then map each component to a catalogue: MITRE ATLAS for adversary techniques, OWASP for application weaknesses such as prompt injection, excessive agency and vector weaknesses, and NIST AI 100-2 for attack terms.

Finally, link the risk register to monitoring through key risk indicators with thresholds, such as hallucination rate, attack success rate, or the population stability index for drift.

The traps: looking only at attacks. Mapping only the model, and ignoring retrieval stores, tools and whoever uses the output downstream. And assuming a risk score stays valid for the life of the model.

So break the system into components, prioritise from measured evidence, and include the impact on people. A vulnerability score alone, a single test or a vendor's assurance is not enough.

## 2.3.2 Impact assessments

Several assessments can apply to one AI system. A data protection impact assessment is required by the General Data Protection Regulation when processing is likely to be high-risk. A fundamental rights impact assessment is required of certain deployers under Article 27 of the EU AI Act. ISO/IEC 42001 and 42005 cover AI system impact assessments. Canada's federal directive uses four impact levels. Run them together, so that they do not contradict each other.

Look at three things. Algorithmic risk: how significant the decisions are, who is affected, what errors cost, bias, explainability and reversibility. Blast radius: permissions, reach into data, downstream consumers, scale, and how long detection would take. And autonomy: a human in the loop, on the loop, or out of the loop.

The combination to watch for is the lethal trifecta: private data, untrusted content and external communication.

The traps: measuring the blast radius by the model alone, not by the identities, data and tools it can reach. Assuming an agent is safe because its model is aligned or has guardrails. Treating monitoring by a human as if it were approval of each action. And assessing once, at launch.

For agents, assess the impact before you grant autonomy. Reduce the blast radius with least privilege, scoped identities and segmentation. Then require human approval for anything irreversible or of high value.

## 2.3.3 Use-case risk tiers based on human impact and technical complexity

A risk tier decides how much control a use case gets: depth of testing, approvals, oversight and how often you monitor. Two dimensions set it.

Human impact covers the kind of decision, severity, reversibility, scale, vulnerable people, the degree of automation, and sensitive data. Technical complexity covers opacity, provenance, autonomy, integrations, untrusted inputs, learning behaviour and novelty.

Do not average these scores. One critical factor should be enough to raise the tier, or a serious risk disappears among harmless ones. Map your internal tiers to the categories of the EU AI Act: prohibited, high, limited and minimal. And re-tier when the purpose, autonomy, data or regulation changes.

The traps: giving a low tier to a simple model that decides on people's credit or jobs. Tiering the model instead of the use case. Never re-tiering when a use case gains tools, users or purposes. And making the process for high tiers so slow that teams go around it.

If the two dimensions pull apart, human impact on rights, safety or livelihoods weighs more than technical sophistication. Cost, vendor reputation and model size do not set the tier. And the order matters: intake and tiering come first, choosing controls comes after.

## 2.3.4 Risk treatments for AI components

The four options are the familiar ones: mitigate, avoid, transfer and accept. Accountability is never transferred, and acceptance needs a named owner.

For mitigation, enforce security outside the model. Tool calls need deterministic authorisation and least privilege. Model output is untrusted input, so never execute it directly. For model files, use safetensors and signing, scan them, and keep a bill of materials. In retrieval systems, enforce user permissions at retrieval time and isolate tenants in the vector store.

Article 9 of the EU AI Act sets an order for high-risk systems. Eliminate risk by design first, then mitigate, then inform users. What remains must be acceptable.

Then prove it works. Test again after the control is in place, and measure both the attack success rate and the false positives.

The traps: relying on instructions such as "never reveal secrets" in the system prompt. Believing a vendor contract moves regulatory accountability. Deploying guardrails without measuring them. Loading untrusted pickle files. And counting on human review while ignoring automation bias and workload.

When you choose between treatments, prefer controls in the architecture that limit what the system can do, such as least privilege, human approval for irreversible actions and output validation. They hold better than instructions to the model, or user awareness on its own.

## 2.3.5 Reassessment triggers

A risk assessment describes one moment. Three events above all make it out of date: a model update, behavioural drift, and the disclosure of a vulnerability. Others are a new purpose, new data, new tools or more autonomy, an incident, new regulation, changed vendor terms, or growth in scale.

ISO/IEC 42001 asks for reassessment at planned intervals and on significant change. Under the EU AI Act, a substantial modification of a high-risk system requires a new conformity assessment, unless the change was determined in advance.

Drift comes in several forms: in the data, the concept, the outputs, or fairness. A population stability index above zero point two five is a common alert threshold.

The traps: relying only on annual or quarterly reviews. Assuming that no code change means no change in risk. Monitoring latency and uptime, but not behaviour. Letting vendor updates in automatically. And patching a library without asking whether it had already been exploited, or which other systems use it.

In practice, combine event triggers and thresholds with a periodic review as a backstop. Pin model versions, and run your evaluations again before accepting an update. When a vulnerability is disclosed, use the inventory and the bill of materials to find the affected systems first. And do not dismiss drift as an operations matter.

## 2.4.1 Regulated and sensitive data types

Different data brings different rules into an AI system.

Special categories under the General Data Protection Regulation, such as health data, need an extra legal condition. Biometric data belongs there when it is used to identify someone uniquely. Under HIPAA, an AI vendor that processes health information for a covered entity is a business associate, and needs an agreement. For payment cards, sensitive authentication data must never be stored after authorisation, and any path through a language model that handles card numbers is in scope of the PCI standard. For export-controlled data, releasing it to a foreign person or a foreign-hosted AI service can itself be an export.

AI adds a complication. Models memorise. Embeddings and weights can leak their source data and are not anonymous by default. OWASP covers this as Sensitive Information Disclosure. Differential privacy limits what is memorised, while redaction and tokenisation keep the data out entirely.

The traps: believing data used only for training is no longer regulated. Treating hashed identifiers as anonymous. Thinking a privacy notice makes it acceptable to paste patient data into a public chatbot. Filtering card numbers in the output instead of tokenising them upstream. And trusting transport encryption to settle an export question.

So act before ingestion: discover, classify, minimise, redact, tokenise. If export-controlled data is heading for a foreign-hosted service, stop the flow and involve export compliance first.

## 2.4.2 IP, copyright compliance, and fair use of training data

In the United States, fair use has four factors, and the effect on the market often weighs heavily in AI cases. Two rulings from twenty twenty-five show the range. In Thomson Reuters versus Ross, copying to build a competing, non-generative tool was not fair use. In Bartz versus Anthropic, training on lawfully acquired books was fair use, but keeping pirated copies was not.

The EU takes another route. Its copyright directive allows text and data mining, unless rights holders reserve their rights in machine-readable form. Under the AI Act, providers of general-purpose models need a copyright policy and a public summary of their training content.

On the output side, purely AI-generated work has no copyright protection in the US, because human authorship is required. On the model side, licences can restrict use, and a fine-tuned model inherits those obligations.

The traps: publicly accessible does not mean free to use for training, because access is not a licence. Fair use is not settled; it depends on the facts, and cases are pending. Open weights are not the same as open source, so read the licence. And your organisation does not automatically own what a model generates.

For any training source or use of output, document the provenance and the legal basis, honour opt-outs, and use licensing or indemnification. For confidential inputs, combine enterprise terms with technical data loss prevention.

## 2.4.3 Risks of data derivation and regulatory contamination

AI creates new data from old data, and the rules travel along.

An inference about an identifiable person is personal data. If a model infers health or religion, that counts as processing a special category. Derived artefacts such as embeddings, weights and synthetic data can leak their sources through inversion, membership inference and attribute inference.

So regulatory scope follows lineage. If health records, card numbers, export-controlled or classified data go into training, the model is contaminated by them. The rule of thumb is label inheritance: a derived artefact takes the highest classification of its inputs.

Regulators have acted on this. The European Data Protection Board said in Opinion 28 of twenty twenty-four that a model trained on personal data is not automatically anonymous, and that unlawful training can affect lawful deployment. In the US, the Federal Trade Commission has ordered companies to delete models built on improperly obtained data. That is called algorithmic disgorgement.

The traps: believing only raw data is regulated. Assuming synthetic data is free of obligations. Counting on machine unlearning, which is still immature. And pooling several customers' data in one model without checking the contracts.

Before restricted data enters a pipeline, put a gate or segregation in place. After contamination, handle everything derived at the higher classification, and assess retraining. Deleting the original files does not undo it.

## 2.4.4 Data retention and deletion management

Retention pulls in two directions. Some records must be kept. Under the EU AI Act, technical documentation for high-risk systems is kept for ten years, and automatic logs for at least six months. Personal data, on the other hand, must not be kept longer than needed, and people can ask for erasure. Both rules reach AI data stores, including logs and embeddings. A legal hold overrides routine deletion, also at your vendors.

Deletion has its tools. Crypto-shredding, which destroys the encryption key, works well for data scattered across backups and cloud storage. For vector stores, every chunk needs metadata about its source, or you will not find it again. For trained models, only exact unlearning gives a guarantee, which means retraining in full or in shards. Approximate unlearning does not. And prompt logs are easier to handle if sensitive content is redacted when it is written.

The traps: thinking the source table is the only copy. Keeping all prompts forever for security, which ignores storage limitation and makes a breach worse. Deleting training data straight after training, which destroys reproducibility and audit. And relying on a vendor's promise without asking about backups and legal holds.

When an erasure request arrives, list every derived store, cascade the deletion through the lineage, and document the limits for models already trained. Deleting only the source is wrong, and so is keeping everything.

## 2.4.5 Consent mechanisms for data collection and public data usage

Under the General Data Protection Regulation, consent must be freely given, specific, informed and unambiguous. You must be able to prove it, and people must be able to withdraw it easily. Special categories need explicit consent or another specific condition.

Consent is only one lawful basis. For training, legitimate interest is possible, but it needs the three-step test described by the European Data Protection Board, with strong safeguards such as an opt-out.

Public data is still protected. If you collect personal data from the web, transparency duties apply. Clearview AI was fined about twenty million euros in each of Italy, Greece and France, and thirty point five million in the Netherlands. In the US, the Federal Trade Commission warned in twenty twenty-four that quietly changing terms afterwards to allow AI training can be unfair or deceptive.

The traps: using public social media posts without any analysis. Bundling consent to AI training into the terms of service. Treating consent as the only basis, or always the best one. And recording consent in a user interface database that no pipeline ever checks.

So validate the lawful basis before collecting. Make choices granular and easy to withdraw. Store consent in machine-readable form, and have the data pipelines enforce it. For public data, add transparency, opt-outs, and the exclusion of sensitive content.

## 2.5.1 Third-party AI due diligence and provider security controls

When you assess an AI provider, ask questions a normal security questionnaire leaves out. Is our data used for training? How long are prompts and outputs kept? Which foundation model is behind the product, who runs it, and in which region? That provider is your fourth party.

Know what the evidence covers. ISO/IEC 42001 certifies an AI management system. SOC 2 and ISO 27001 cover general security. The AI Controls Matrix from the Cloud Security Alliance is a control framework made for AI. And in the NIST AI Risk Management Framework, the part called Govern 6 addresses third-party risk.

For models from public hubs, prefer the safetensors format and verified, signed publishers, because pickle files can run code.

Tier vendors by data sensitivity, criticality and autonomy, and keep monitoring them.

The traps: accepting a SOC 2 report as enough for AI-specific risk. Overlooking the foundation model provider behind an AI startup. Trusting a model because it is popular. And checking only at onboarding, so that later changes to models and features go unnoticed.

If a business unit wants a tool quickly, classify the use case and the data first. That tells you how deep to go. Then ask the AI-specific questions and request evidence. A blanket ban is not diligence either.

## 2.5.2 Procurement controls, security SLAs, and incident notification rights

Route every AI acquisition through intake. That includes free tools, and new AI features in software you already pay for.

In the contract, agree that your data is not used for training, that retention is limited, and that the vendor's staff do not review it. Ask for notice, and the right to object, when subprocessors or models change. A security service level agreement should state times for notification and remediation, not only uptime.

Tie the notification times to your own legal deadlines. Under the General Data Protection Regulation, a processor informs the controller without undue delay, and the controller informs the authority within seventy-two hours. Under NIS2, there is an early warning within twenty-four hours, a notification within seventy-two, and a final report after a month. Under Article 73 of the EU AI Act, serious incidents are reported within fifteen days, within ten if someone died, and within two if the incident is widespread or hits critical infrastructure.

The traps: skipping procurement because a tool costs nothing. Relying on availability targets and service credits. Accepting a definition of incident that leaves out AI events such as model poisoning. And forgetting exit terms for fine-tuned weights and embeddings made from your data.

All of this belongs in the contract before it is signed. Afterwards, you have little leverage.

## 2.5.3 AI component dependency tracking

A software bill of materials, or SBOM, lists software components. There are two main formats, SPDX and CycloneDX, and both can now describe AI. An AI bill of materials adds what software lists miss: models, adapters, datasets, lineage, training context, evaluations, and the AI services used at run time. A companion document called VEX states whether a listed vulnerability can actually be exploited in the product.

The threats are real. Pickle files have carried malware, weights can carry backdoors, and the torchtriton package showed dependency confusion. ShadowRay hit exposed Ray clusters. Slopsquatting exploits package names that models invent. OWASP and MITRE ATLAS both have entries for supply-chain compromise.

To keep control, pin models by hash, prefer safetensors, and sign with OpenSSF Model Signing. And track dynamic dependencies as well: hosted model APIs, agent tools and MCP servers.

The traps: believing an SBOM of the Python environment is enough, when it misses weights and datasets. Pinning by a name or tag that can change. Leaving out hosted services because they are not in the build. And writing the document once for compliance.

When a vulnerability in a model or library is announced, query the inventory first. That tells you which systems are affected, and a manual spreadsheet will not do that in time.

## 2.5.4 Shared responsibility models

The principle is simple. The more you build, host, fine-tune or extend with tools, the more you are responsible for.

Some duties are always yours: data governance, identity and access, accountability for the use case, and what you do with the output. If you call a model through an API, defending your application against prompt injection and setting tool permissions are your job. If you use a copilot in a software service, it can show users everything they have access to, so oversharing is your permission problem.

The EU AI Act draws its own lines. Article 26 gives deployers duties: human oversight, relevant input data, monitoring and keeping logs. Article 25 can turn you into a provider if you rebrand a high-risk system, substantially modify it, or repurpose a system into a high-risk use.

The traps: assuming the model provider handles prompt injection in your application. Believing accountability for decisions moves to the vendor. Missing the role change under Article 25. And applying the same split to software services, model APIs and self-hosted models.

After an incident, or when you look at an architecture, ask two questions. Who is responsible for this layer? And what must we do ourselves? Write the split down in a responsibility matrix, and revisit it when the architecture changes.

## 2.5.5 Data center security considerations

Encryption at rest and in transit leaves a gap: data in use. Confidential computing closes it, by processing data inside a hardware-based, attested trusted execution environment.

There are several types. Process enclaves, such as Intel SGX, protect part of an application. Confidential virtual machines, from AMD, Intel and Arm, protect a whole machine. Confidential GPUs, starting with NVIDIA's H100, extend this to accelerators.

Attestation is what makes it trustworthy. It verifies the state of the environment before any keys are released.

Know the limits. These environments can be attacked through side channels and by tampering with the hardware, so physical security still matters. And they protect the workload, not the application: they do not stop prompt injection or misuse of an API.

Model weights need protection of their own: central storage, least privilege, control of outgoing traffic and monitoring. The RAND report on securing weights defines five security levels. Shared GPUs need partitioning and memory clearing.

The traps: thinking ordinary encryption covers data while a model processes it, and running confidential workloads without checking attestation before releasing keys.

If data or model owners do not trust the infrastructure operator, or regulated data must be processed in the cloud, this is the fitting control. Contracts alone leave data in use exposed. And for GPU facilities, remember power, cooling and physical access.

## 2.6.1 Human-in-the-Loop and Human-on-the-Loop oversight

With a human in the loop, a person approves each decision. With a human on the loop, the AI acts, and a person monitors and can intervene. A third term, human in command, means people decide whether and how AI is used at all.

The law expects real oversight. Article 14 of the EU AI Act wants overseers to understand the system, monitor it, be aware of automation bias, interpret its output, override it and stop it. For remote biometric identification, two competent people must verify a match. And under Article 22 of the General Data Protection Regulation, human involvement must be meaningful, not a token gesture.

Choose the model by impact, reversibility, speed, volume and the maturity of the system.

The traps: a click somewhere in the workflow does not satisfy either law. More approval is not always better, because at high volume it becomes rubber-stamping. A person cannot step in on time when a system acts at machine speed. And frequent agreement with the AI may be automation bias, not proof of quality. Very low override rates combined with very fast reviews are the warning sign.

So use approval for decisions that are high-impact, irreversible or affect rights. Use monitoring for high volumes of reversible, time-critical ones. Where oversight exists only on paper, improve the reviewers' information, workload, authority and metrics, instead of simply adding more reviewers.

## 2.6.2 Intervention, override, and sign-off authorities

Three kinds of authority are easy to mix up. Intervention means pausing, restricting, rolling back or stopping the system. Override means changing or reversing a single output. Sign-off means approving a lifecycle gate, a risk acceptance, an exception or conformity.

These authorities should follow the risk tier, be documented in a responsibility matrix, and be separate from the developers. Define triggers in advance, so that an operator can stop the system without waiting for a committee.

A kill switch needs a partner: a safe fallback. Design it before you need it. Then test the switch, and log every override and sign-off.

The traps: assuming the chief executive or a committee must approve every intervention, so that in an emergency nobody acts. Building a kill switch without a fallback, which turns containment into an outage. Letting the data science team approve its own model for production. Treating changes to prompts, thresholds or guardrails as mere configuration, outside change control. And writing the authorities down once without ever testing or updating them.

If something goes wrong, ask who should have acted and what was missing. Usually it is one of four things: a competent role assigned and authorised in advance, separation between builders and approvers, documented triggers, or a tested fallback.

## 2.6.3 Shadow AI detection and management

Shadow AI is any AI tool, feature, model or agent used without approval or visibility. The main risk is that confidential and personal data leaves through prompts and uploads.

Some forms are well hidden. AI features appear inside approved software. Bots connect to mail and files through OAuth grants. People run models locally, and keys for AI services sit in source code.

Match the detection method to the form. Web gateways and cloud access security brokers show web tools. OAuth audits show connected apps. Code scanning finds API keys. Posture tools for software services find embedded features. Endpoint inventories and expense reports add more.

Finding it is half the job. Bans alone fail, so offer sanctioned alternatives and a fast intake process. Use data loss prevention with coaching pages, and restrict OAuth consent and browser extensions. Feed what you discover into the AI inventory, continuously.

The traps: believing that blocking a few well-known chatbot domains solves the problem. Overlooking features switched on in approved platforms. Ignoring OAuth grants, which give lasting access. Treating it purely as misconduct, when it usually shows an unmet need. And running discovery only once.

So answer unsanctioned use with discovery, an approved alternative and a policy. A blanket ban does not work, and neither does silence.

## 2.6.4 Governance artifacts

Each governance record answers a different question.

A model card says what a model is for, what data it used, how it performs for different subgroups, and where its limits are. A datasheet does the same for a dataset: why it was created, what it contains, how it was collected and how it may be used. The technical documentation in Annex IV of the EU AI Act is required for high-risk systems and kept for ten years. Those systems must also log events automatically, and the logs are kept for at least six months.

Decision logs come in two kinds: governance decisions with their rationale, and individual AI decisions with versions and overrides. An exception record needs an owner, a rationale, compensating controls and an expiry date.

All of these should be under version control, tamper-evident and easy to retrieve.

The traps: writing a model card like a marketing brochure. Logging only the output without model and prompt versions, so that a decision cannot be reproduced. Granting exceptions with no expiry or owner. Storing logs where administrators can silently edit them. And keeping full prompts with personal data forever in the name of auditability.

When you need an answer, go to the right record. And if a decision cannot be reconstructed, look for the log field that is missing.

## 2.6.5 AI interaction labeling

Article 50 of the EU AI Act sets the transparency rules, and it divides them between two parties. Providers build systems so that people know they are dealing with AI, unless that is obvious. Providers also mark synthetic audio, images, video and text in machine-readable form. Deployers disclose deepfakes. They also disclose AI-generated text on matters of public interest, unless a human takes editorial responsibility.

The article has applied since the second of August twenty twenty-six. Systems already on the market had until the second of December for the machine-readable marking.

On the technical side, C2PA content credentials are signed records of origin, but metadata can be stripped. Watermarks such as SynthID help, but can be removed. Detectors for AI-written text are unreliable. So layer them: visible labels, metadata, provenance and watermarks, and keep a procedure for verifying important content independently.

The traps: a content credential or watermark does not prove authenticity, and its absence proves nothing. Never accuse a person on the strength of a text detector. The deepfake duty is not only the model provider's. Satire and art are not fully exempt; a limited disclosure still applies. And voice agents must disclose too, at the first interaction.

For each case, ask which obligation applies, and who holds it.

## 2.6.6 Internal and external audits

Internal audit is the independent third line. Model validation belongs to the second line, however good it is, so it does not count as an audit.

External audits take several forms. ISO/IEC 42001 certification has two stages, then annual surveillance, in a three-year cycle. Conformity assessment under the EU AI Act is mostly internal control, with a notified body for some biometric systems. New York City's Local Law 144 requires an annual, independent bias audit of automated hiring tools.

An audit of drift checks data drift, concept drift and label drift, with measures such as the population stability index or the Kolmogorov-Smirnov test. An audit of business outcomes compares the benefits with a baseline and looks for unintended consequences.

The traps: accepting the development team's validation as an audit. Reading certification as proof that each system is fair and accurate, when it covers the management system. Testing bias only on the developer's data, not on real outcomes. Checking that drift monitoring exists, but not whether anyone acts on the alerts. And forgetting outcomes, since a system can be compliant and still useless.

Prefer competent, independent auditors who repeat the work themselves and use evidence generated by the system, over interviews. Then give every finding an owner and a date, and verify that it is closed.

## 2.7.1 Skills assessments and gap analyses for AI operator competence

Three sources ask for competence. Article 4 of the EU AI Act has applied since February twenty twenty-five. It requires providers and deployers to take measures that support the AI literacy of their staff, though not a guaranteed level per person. Article 26 has deployers of high-risk systems assign oversight to people with competence, training and authority. And ISO/IEC 42001 requires you to determine competence and keep evidence of it.

Start from the AI inventory and its risk classification, and derive target competences for each role. Then assess people against those targets. Self-assessment measures confidence, not competence, so prefer practical tests and observation.

Close the gaps in order of risk. Where training takes too long, use compensating controls in the meantime. And link risky privileges, such as overseeing, deploying or approving, to demonstrated competence.

The traps: treating a finished e-learning module as proof. Giving everyone the same generic course. Relying on surveys. Assuming that Article 4 applies only to high-risk systems, when it covers AI systems generally. And assessing once at launch, although models and threats keep changing.

So before you launch a training programme, define what each role must be able to do. Use objective, practical evidence, and document the results.

## 2.7.2 Role-based AI security and ethics training programs

Build training in two layers: a common core of AI literacy for everyone, and deeper tracks for each role, based on the gaps you found.

Developers need the OWASP Top 10 for large language models, threats to agents, MITRE ATLAS, the NIST taxonomy of attacks, and safe model formats. Overseers need to know the system's limits, automation bias, and how to override and stop it. Procurement needs supplier due diligence.

Ethics belongs inside this training. It covers the NIST trustworthiness characteristics, the OECD principles, the practices prohibited by Article 5 of the EU AI Act, and the rules on automated decisions. ISO/IEC 42001 also asks that people are aware of the AI policy.

For the format, hands-on labs, simulations and short prompts at the moment of use work better than an annual slide deck. Refresh the content often, and feed real incidents back into it.

The traps: treating ethics as a separate, optional seminar. Training only developers, and forgetting overseers, procurement and executives. Training once a year in a field that changes monthly. Teaching general principles without your own tools, policy and escalation channels. And leaving out contractors who operate AI systems.

To repair a generic or outdated programme, differentiate it by role and risk, make it practical, and require completion before anyone gets access to high-risk functions.

## 2.7.3 Metrics for training program effectiveness and risk-aware culture

The Kirkpatrick model has four levels: reaction, learning, behaviour and results. The last two say most about whether training works. A completion rate is a compliance figure, not a measure of effectiveness. Satisfaction scores and hours spent say little too.

For AI, useful measures are the share of shadow AI, data loss events involving AI tools, results of deepfake simulations, how overseers use their override, and reports of near misses.

Read reporting carefully. If reports of incidents and near misses rise early on, that usually shows a healthy culture. It means people feel safe to speak up.

Set a baseline first, then targets. Compare trained with untrained groups to isolate the effect. Report the key risk indicators to governance and to management review, as ISO/IEC 42001 expects.

The traps: presenting completion as success. Reading more reports as a worse culture. Measuring without a baseline, so that no change can be shown. Using metrics that punish people for reporting, which teaches them to hide things. And answering everything with more training, when a technical control would fix some behaviour better.

So start any new metric programme with a baseline linked to identified risks. Then use the results to adjust training, policy and technical controls together.
