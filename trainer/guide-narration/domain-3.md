# Guide narration, domain 3

## 3.1.1 Data ownership roles

Three roles are easy to confuse. The information owner is accountable. The owner sets the classification, approves access, and approves uses in AI, such as training or retrieval. The steward looks after quality, metadata and definitions. The custodian, usually IT or the machine learning operations team, implements the technical controls.

Privacy law adds two more. The controller decides why and how personal data is processed, and the processor acts on instructions under a contract. What counts is behaviour. If an AI vendor trains its own models on your customers' data, it becomes a controller for that purpose. The EU AI Act adds its own roles, provider and deployer.

AI also creates new assets: embeddings, fine-tuned weights and synthetic data. They need a named owner, and they inherit the classification of their source.

The traps: custodians implement, they do not decide who may use data for training. Calling a vendor a processor in the contract does not settle the matter. Embeddings and weights are not ownerless by-products. The data protection officer advises and monitors, but does not own the data. And the steward's work on quality is not the owner's accountability.

In practice, separate who approves, who is accountable and who implements. A new AI use of data goes to the information owner, informed by privacy and legal. If there is no owner, assign one before you build controls.

## 3.1.2 Data sovereignty and cross-border residency requirements

Residency is where data is stored and processed. Sovereignty is whose laws and authorities can reach it. They are not the same. Under the CLOUD Act, US authorities can demand data that US providers hold abroad, so choosing an EU region does not guarantee sovereignty.

To transfer personal data out of the EU, you need an adequacy decision, such as the one for the EU-US Data Privacy Framework, or standard contractual clauses or binding corporate rules with a transfer impact assessment, or a narrow exception. Remote access from another country is a transfer too.

AI adds flows that are easy to miss: inference routed to another region, prompts kept for abuse monitoring, logs, fine-tuning, subprocessors and agent tools. Fine-tuned weights can carry the data, so exporting a model can be exporting data.

You gain control with regional endpoints, keys you manage yourself, a sovereign cloud, or an open-weight model you host yourself.

The traps: relying on the region alone. Checking storage, but not where inference, logging and human review happen. Forgetting support staff abroad. And using contractual clauses without an assessment and extra measures.

So before you sign up for an AI service, map the full data flow, including inference location, retention and subprocessors. Then choose the architecture that meets the requirement. Encryption in transit does not settle it.

## 3.1.3 Data classification, tagging, and sensitive data impact assessments

Classify data by the impact if it is compromised, and then define for each level what AI may do with it.

Tags make the classification machine-readable. They can hold sensitivity, owner, category, permitted purposes, retention and residency. Labels then drive other controls: data loss prevention, permission-aware retrieval, exclusion from training, and labelling of output.

Everything derived inherits the highest label of its inputs. That covers chunks, embeddings, synthetic data and fine-tuned models. Combining data into a training set can even raise its sensitivity.

Impact assessments belong here too. A data protection impact assessment is required where processing is likely to be high-risk, and it comes before the processing starts. The EU AI Act requires a fundamental rights impact assessment from certain deployers, and ISO/IEC 42005 gives guidance on AI impact assessment.

The traps: labels do not move to chunks and embeddings by themselves. An assessment is not optional for sensitive data at scale. A fine-tuned model is not less sensitive because it contains no records. Classifying everything as top secret drives people to unapproved tools. And automated classifiers are necessary at scale, but their accuracy must be checked by sampling.

When a copilot or a retrieval system leaks, look at label propagation and permission-aware retrieval. Prefer tags that systems can enforce over markings that only people can read.

## 3.1.4 Data provenance, lineage, and sourcing

Provenance is where data comes from: origin, rights and authenticity. Lineage is the path it takes, from the source through every transformation to a model and its output. They are not synonyms, and you need both.

Lineage lets you find affected models, roll back, reproduce results and show evidence to a regulator. The EU AI Act asks for documentation of data origin and preparation for high-risk systems.

Synthetic data needs provenance of its own: which generator, which version, which seed, which source data, and how it was validated. Flag every record as real or synthetic, and evaluate models on real data that was held back.

There are tools for this, such as data catalogues, OpenLineage, MLflow, DVC, datasheets, content credentials and AI bills of materials. For web data, record a hash at the moment of collection, because the content behind an address can change.

The traps: treating synthetic data as if it needed no provenance. Mixing synthetic and real records without a flag, and then testing on synthetic data. Relying on documentation that nobody updates. And trusting a web address as proof of origin.

If a source turns out to be poisoned, unlicensed or subject to deletion, use the lineage first to find which models it reached. And when a vendor simply says the data is fine, remember that this is not verifiable provenance.

## 3.1.5 Chain-of-custody controls

Chain of custody records who handled something, what they did, when, where and why, and it proves integrity at every handover. Most people think of court evidence. It applies just as much to datasets, model weights and evidence from AI incidents.

For data, use signed manifests with a hash for each file. The recipient verifies them on arrival, and anything that does not match goes into quarantine. For models, sign after training and verify before deployment. Frameworks such as in-toto, SLSA and Sigstore automate this in a pipeline.

For AI incidents, preserve the prompts, the retrieved context, the versions of the model and system prompt, the tool calls and the outputs. If the chain breaks, integrity can no longer be proven.

The traps: hashing data at the source and never checking on receipt. Keeping a log of transfers without verifying integrity, because a log does not show that the content is unchanged. Forgetting that a model update or a new index destroys evidence unless you take a snapshot. And letting one person modify, approve and verify a dataset.

So whenever data passes to or from a vendor, or a model moves to production, verify hashes or signatures at that point. During an incident, preserve first and repair second. Encryption and access logs are useful, but alone they do not prove integrity.

## 3.1.6 AI data lifecycle

Data moves through collection, validation, transformation, use, retention, archiving and deletion. Each phase has its control.

At collection, make sure there is a lawful basis or licence, minimise, and record provenance straight away. At validation, check schema, distributions, personal data, bias and integrity, and quarantine what fails. That makes validation a security control against poisoning, not just good housekeeping. Transformations should be versioned and reviewed, and must preserve labels.

Retention covers every copy, including feature stores, vector indexes, logs and backups. Under the EU AI Act, technical documentation for high-risk systems is kept for ten years, and logs for at least six months.

Deletion is the hard part. Removing source data does not remove what a model has learned. The options are retraining in full, retraining only the affected shards, unlearning methods, or suppressing the output.

The traps: thinking that deleting the source table finishes the job. Treating embeddings as anonymised. Applying retention rules to raw data, but not to prompt logs and snapshots. And assuming archived data is out of scope.

When someone asks for deletion, use lineage to find all copies first. Then plan for the models that learned from the data. Unproven unlearning is no guarantee, so be honest about what has been achieved.

## 3.2.1 Privacy by Design principles

Privacy by design comes from Ann Cavoukian's seven principles, and Article 25 of the General Data Protection Regulation made it law, together with privacy by default.

Start with the basis. All processing of personal data needs a legal basis, and special categories need a further condition. According to the European Data Protection Board, legitimate interest can support AI development if a three-step test is passed. Consent must be freely given, specific, informed and unambiguous, and as easy to withdraw as to give.

Purpose limitation matters most for AI. Using existing data for training is a new purpose, and needs a compatibility assessment or a new basis.

Then minimise: fewer features, identifiers and duplicates, and shorter log retention. Retrieval with access control is often better than fine-tuning on personal data. To find privacy threats, use LINDDUN, the privacy counterpart to STRIDE.

The traps: consent is not always the best basis, because it is fragile. Existing customer data is not covered by its original purpose without a check. Minimisation does apply to AI. An impact assessment after the model is built comes too late. And privacy by default is more than a settings page.

So at design time, define the purpose, run the impact assessment and the privacy threat model, and only then build. Useful design choices are pseudonymisation, federated learning and opt-in training.

## 3.2.2 Data protection techniques

These techniques differ in whether they can be reversed, and in what they guarantee.

Masking hides values, either in a copy or at query time, but attributes that identify people in combination may remain. Tokenisation replaces values with surrogates, using a vault or format-preserving encryption. Authorised systems can reverse it, and it can reduce the scope of payment card rules.

Under the General Data Protection Regulation, pseudonymised data is still personal data. Anonymised data falls outside, but only if it is truly irreversible. The test has three parts: it must not be possible to single someone out, link records, or infer facts about a person.

Differential privacy adds calibrated noise and gives a formal guarantee. Its measure is epsilon, and lower means more private. The privacy budget adds up over queries and training epochs, so track it. Noise that is not calibrated offers only rough protection.

The traps: tokenised data is not anonymous. Removing names does not anonymise text or location data. Random noise is not differential privacy. A higher epsilon means weaker privacy, not stronger. And splitting text for a language model has nothing to do with security tokenisation.

Match the technique to the need. If you must reverse it, tokenise. To share outside the regulation, use verified anonymisation or differential privacy. To limit leakage from training, use differentially private training. Strongest of all is keeping the data out of the flow.

## 3.2.3 Global privacy regulations

Three regimes deserve a close look.

The General Data Protection Regulation can reach companies outside the EU. A breach goes to the authority within seventy-two hours, and fines reach twenty million euros or four per cent of turnover, whichever is higher. Article 22 restricts decisions based solely on automated processing, and the SCHUFA ruling of twenty twenty-three applied it to credit scoring.

HIPAA covers covered entities and their business associates, not all health data everywhere. It requires a business associate agreement and the minimum necessary data, and individuals are notified of a breach within sixty days.

PCI DSS is a contract standard, not a law. Anything that stores, processes or transmits card numbers, or can affect their security, is in scope. Sensitive authentication data is never stored after authorisation.

Beyond these are the laws of California, China, Brazil, Canada, India and Japan, and US sector laws. In the US, the Federal Trade Commission can order models to be deleted if they were trained on unlawfully obtained data.

The traps: the EU AI Act does not replace data protection duties. A chatbot is in scope for card rules even if numbers appear only in its logs. And do not mix up seventy-two hours with sixty days.

For a deployment across countries, work through four points: which law applies, your role, the right or obligation triggered, and the deadline. Apply the strictest applicable rule, and involve counsel.

## 3.2.4 AI-specific privacy challenges

Two problems are hard to solve in AI: bias nobody intended, and erasure.

Bias creeps in through history, representation, measurement and proxy variables. Removing protected attributes does not remove it. The proxies stay, and the bias becomes harder to measure. That is why Article 4a of the EU AI Act allows limited processing of sensitive data to detect bias, under safeguards.

Erasure and rectification are rights, but data inside model weights is hard to reach. You can retrain in full, retrain by shards, try unlearning, or suppress the output. The risk is concrete: memorised data can be extracted, and membership inference can itself reveal something sensitive, for example that a person was in a patient dataset.

Two points often surprise people. A hallucinated statement about a real person engages the rules on accuracy and rectification, even though the model made it up. And personal data scraped from the public web is still personal data. It needs a lawful basis and transparency.

The traps: believing that deleting the source record fully honours a request when a model was trained on it, and assuming that machine unlearning is reliable and verifiable today.

When a request concerns a trained model, delete everywhere you can, suppress outputs, and retrain or use shards. Better still, design so that personal data never enters the weights.

## 3.3.1 Training data integrity

If training data is corrupted, the model's behaviour is corrupted, and usually only retraining fixes it. That is why integrity comes before training.

Hash and sign datasets when they come in, and verify them before every training run. Keep content snapshots with their hashes, not just web addresses. In split-view poisoning, an attacker changes what sits behind an address after the dataset was compiled.

Limit write access, approve snapshots that cannot be changed, and review every modification. Automate the checks for schema, distribution, duplicates, consistent labels, and overlap between training and test data. Document everything in a datasheet and a bill of materials. For high-risk systems, Article 10 of the EU AI Act sets requirements on data governance, origin, preparation, bias and representativeness.

The traps: encryption at rest protects confidentiality, not integrity. A dataset's name or address proves nothing. Integrity is not only about attackers, because pipeline bugs and leakage corrupt models too. Deleting bad records does not repair a trained model. And the team that can modify data should not approve its release alone.

If you suspect corruption, stop training and deployment from the affected data. Then identify the last version known to be good. And keep the two families of control apart: hashes, signatures and lineage for integrity, encryption and masking for confidentiality.

## 3.3.2 Mitigation of data poisoning, backdoors, and extraction threats

Poisoning comes in three types. Availability attacks degrade the whole model. Targeted attacks change specific results. Backdoors wait for a trigger. In clean-label attacks, the labels are even correct, so checking labels does not help.

Small amounts are enough. Research from twenty twenty-five planted a backdoor with about two hundred and fifty documents, regardless of model size. And the Sleeper Agents study showed that backdoors can survive safety training. Model files are another route, because the pickle format can run code when loaded.

Extraction goes the other way, from the model outwards. It covers training data extraction, membership inference, inversion of models or embeddings, and stealing the model. Removing duplicates and using differential privacy reduce memorisation. Rate limits, query monitoring and less detailed output make stealing harder.

The traps: thinking an attacker needs a large share of the data. Expecting safety fine-tuning to remove a backdoor. Treating model files as passive data. Returning full confidence scores as if they were harmless. And hoping that encrypted training data stops extraction from the deployed model.

Match the attack to the control. Against poisoning, use provenance and sanitisation. Against backdoors, trusted sources and model scanning before loading. Against extraction, rate limits, minimal output, deduplication and differential privacy. A confidentiality control does not stop an integrity attack, and the reverse is true as well.

## 3.3.3 Protection against unauthorized label modification and malicious datasets

Labels tell a model what is right. Whoever changes them changes what it learns. That applies to flipped labels, and equally to poisoned preference data used to align language models.

To protect labelling, use several annotators per item, measure their agreement, and hide control questions with known answers. Separate annotator, reviewer and approver, and secure the platform with multi-factor authentication and audit logs. If user feedback feeds training, authenticate it, limit its rate and review it.

Datasets from outside can be malicious in several ways: poisoned samples, loading scripts that run code, malware or false provenance. So check the publisher and the licence, pin the revision and hash, prefer safe formats, block remote code, and load in isolation. A bill of materials tells you which models used which dataset.

The traps: trusting a single annotator. Leaving labels outside change control because they look like low-value data. Fine-tuning directly on raw user feedback. Trusting a dataset because it is popular. And running its loader with high privileges.

If a model behaves oddly on one class only, suspect the labels. Freeze the data, stop training, and then investigate with logs and lineage. Freezing comes first, so that the evidence stays intact and the damage does not spread.

## 3.3.4 Dataset tampering and versioning

Train only from dataset versions that are pinned and cannot change, identified by a hash or a commit. Then you always know what a model learned from.

Tools such as DVC, lakeFS, Delta Lake and Iceberg make this practical. Changes go through branches and reviewed merges, as with code. Approved versions sit under object lock, so that nobody can overwrite them, and unexpected writes raise an alert.

The value lies in the chain: dataset version, training run, model version. With it, you can find affected models and roll back. Attestations from SLSA or in-toto can secure the pipeline itself.

Understand what versioning does. It detects tampering and lets you recover. It does not prevent it; access control does that.

The traps: training from a folder called latest that anyone can change. Versioning code but not data, so that no model can be reproduced. Forgetting that evaluation sets and retrieval stores need versions too. And keeping every version forever, without a plan for retention and erasure under data protection law.

If a dataset has been tampered with, contain first: revoke access, freeze the data and stop training. Then use differences between versions to see what changed, use lineage to find the models concerned, and return to the last version known to be good.

## 3.3.5 Recursive training data security and synthetic data trustworthiness

When models are trained on the output of models, generation after generation, quality breaks down. This is model collapse. The rare cases at the edges of the distribution disappear first, then everything degrades.

The remedy is to add, not to replace. Keep the real data, add synthetic data next to it, label it, track where it came from, and cap its share.

Validate synthetic data on four points. Fidelity: does it resemble the real data? Utility: does a model trained on it perform well on real data? Privacy: does it leak training records? And bias. Always evaluate the final model on real data that was held back.

The traps: synthetic data is not automatically anonymous, and not automatically outside data protection law, because a generator can reproduce the records it learned from. Testing only on synthetic data tells you little. Detectors for AI-generated text are not reliable filters. And automatic retraining on a model's own outputs, or on cases the model itself selected, closes a dangerous loop.

When someone proposes synthetic data or automatic retraining, ask four things. Is the real data kept? Is the origin tracked? Is validation done on real data? Has privacy been tested? More synthetic data does not always help.

## 3.4.1 Data Security Posture Management

Data security posture management, or DSPM, finds data, classifies it, maps who can reach it, and tracks where it moves. It reports risk. It does not block traffic.

Its neighbours have different jobs. Cloud security posture management checks how infrastructure is configured. DSPM knows what is inside the store. AI security posture management lists models, endpoints, agents and AI services. They complement each other.

In AI projects, the usual blind spots are vector stores, fine-tuning sets, prompt logs and notebooks. Embeddings made from sensitive text are as sensitive as that text, because they can be inverted. The findings also support data governance under the EU AI Act, and the records of processing that data protection law requires.

The traps: expecting DSPM to stop anything. Enforcement comes from data loss prevention, access management and encryption. Assuming that embeddings or model files are harmless because people cannot read them. Mixing up the two posture tools, since a correctly configured private bucket can still hold data that should not be there. And scanning only production, when the risk in AI collects in sandboxes, development and research accounts.

So if a data science team has made many copies, gain visibility first. Discover and classify, and only then choose encryption, masking or data loss prevention. Tie each finding to an owner and a workflow that fixes it.

## 3.4.2 Data Loss Prevention and semantic filtering on AI inputs and outputs

Data loss prevention for AI works in both directions. Inward, it inspects prompts, uploads and retrieved context. Outward, it inspects answers and tool calls.

Classic methods match patterns or known documents. They fail when text is paraphrased, translated, encoded, or split over several turns. Semantic filtering looks at meaning, using entity recognition, embedding similarity, topic classifiers and guard models. Before inspecting, bring the text into a normal form: decode it, normalise it, and translate it if needed.

An AI gateway is a good central place for this, and it can reuse the sensitivity labels you already have. In the OWASP list of twenty twenty-five, the entries on sensitive information disclosure and system prompt leakage show why output needs control as well.

Remember that filters are compensating controls. The primary measure is to limit what the model can reach in the first place.

The traps: expecting a regular expression to catch a paraphrase. Filtering only the input and trusting the output because the model is internal. Using an output filter in place of access control on the sources. And ignoring delays and false alarms, which drive people to tools you cannot see.

If leaks are paraphrased or encoded, a stronger pattern will not help; use semantic checks. If a retrieval system shows data a user is not entitled to, fix access control at retrieval first, and keep the filter as a second layer.

## 3.4.3 Encryption for data states

Data has three states, and AI needs protection in each.

At rest, encrypt datasets, checkpoints, weights, embeddings, logs and backups, with envelope encryption and keys in a key management service or hardware module. In transit, use TLS one point three, and mutual TLS for interfaces and agent tool calls. If the training network is not isolated, encrypt that as well.

In use is the hard one. Trusted execution environments keep data encrypted while it is processed, on processors and on newer GPUs. Remote attestation proves the environment is genuine, and keys are released only after that check. Fully homomorphic encryption and secure multi-party computation avoid trusting the hardware, but at a heavy cost in performance.

The traps: disk and transport encryption do not protect data while a model processes it. Federated learning is not encryption, because gradients leak without secure aggregation and differential privacy. Checkpoints, scratch disks and vector stores are easily forgotten. And confidential computing does not stop leaks through a model's answers, or prompt injection.

Work from the threat. If the cloud operator, the hypervisor or an insider on the host is the concern, data in use is exposed, and a trusted environment with attestation fits. If no hardware vendor may be trusted, consider the cryptographic methods. Stronger encryption at rest does not solve that problem.

## 3.4.4 Key management lifecycle

Keys have a lifecycle, described in NIST's Special Publication 800-57, with a defined period of use.

Envelope encryption makes rotation cheap. A data key encrypts the data, and a key encryption key encrypts the data key. In routine rotation, you change only the outer key. You encrypt the data again only if a data key was compromised.

Know the ownership models. With a customer-managed key, you control the key inside the provider's service. With bring your own key, you generate the key and import it. With an external or hold your own key model, it never leaves you.

What does this protect? Stored data. It does not stop the provider from processing your prompts in plain text during inference.

Separate key administrators from key users, and use separate keys for each purpose and tenant. Keep secrets out of prompts and the model's context. Agents should use tools that hold short-lived, scoped credentials.

The traps are the reverse: believing your own key hides prompts, encrypting whole datasets again at every rotation, putting keys in notebooks or system prompts, and giving one role both administration and use.

If an AI key leaks, revoke and rotate it, then investigate how it was used. If you must keep exclusive control and a kill switch, external key management fits. And for models, release the decryption key only to an attested environment.

## 3.4.5 Purpose-based and restricted data access controls

Classic access control asks who wants what. Purpose-based access control adds the question why. That is how purpose limitation from data protection law becomes a technical control.

Restricted access can take several forms: security by row and column, dynamic masking, tokenisation, clean rooms, or aggregates only.

For AI agents, data catalogues can broker both discovery and access. An agent then sees only assets that match its entitlements and its purpose. It acts on behalf of a user, and never exceeds that user's rights. Tags and restrictions must travel through the lineage to derived datasets and embeddings, and retrieval must enforce the access rights of the source.

Decide the purpose before training. Once a model has learned the data, you can no longer restrict it by purpose.

The traps: assuming roles alone enforce purpose, when someone with read access can still use the data for something else. Giving agents broad service accounts of their own. Relying on the system prompt to keep a model away from data it can technically reach. And forgetting that embeddings inherit restrictions.

If data is to be reused for a new AI purpose, check compatibility and the legal basis first. Then enforce least privilege and purpose through a policy engine or catalogue. Training users, or filtering output afterwards, is not the primary control.

## 3.4.6 Media sanitization on high-density AI storage

NIST's Special Publication 800-88 has three levels: clear, purge and destroy. The revision of twenty twenty-five refers to IEEE 2883 for the methods.

The type of medium matters. AI storage is mostly flash. Overwriting is unreliable there, because the drive spreads writes over spare cells you cannot reach. Degaussing has no effect on flash at all. What works is cryptographic erasure and, at the end of life, physical destruction. Fine shredding, often called micro-shredding, has long been used for that. But modern chips store data so densely that current NIST guidance accepts shredding only for the least sensitive data. For anything more sensitive, it recommends melting or incineration.

Cryptographic erasure destroys the key and leaves unreadable data. It takes seconds, and it also works in the cloud, by deleting the key in the key management service. It has two conditions: the data must have been encrypted from the start, and every copy of the key must be destroyed. Separate keys per dataset or tenant let you erase selectively.

The traps: running several overwrite passes on a solid-state drive. Degaussing it. Trusting cryptographic erasure when data was written before encryption was switched on, or a key backup survives. And believing that deleting training data removes it from the trained model.

To choose, ask three questions. What type of medium is it? Where is it, in the cloud or on site? And where does it go next: reuse, back to the lessor, or disposal? If a drive goes back to a lessor, purge it. If flash reaches the end of its life and leaves your control, purge it and then destroy it. Verify the result and document it.

## 3.5.1 Model governance

Every model needs an accountable business owner and a technical owner. The higher the risk, the more it needs independent validation. Banking set the pattern with model risk management. In the US this was SR 11-7, replaced by SR 26-2 in April twenty twenty-six. The UK has the supervisory statement SS1/23, which names AI explicitly.

Classify each use by its tier under the EU AI Act, and by your own criteria: impact, autonomy, data sensitivity and scale. Know your role under the Act as well, because a substantial modification can turn a deployer into a provider.

Approval then follows a series of gates: intake, classification and impact assessment, design review, validation, go-live, periodic review and retirement. Retraining, a new base model or new tools for an agent are material changes, and need approval again.

The traps: letting the data science team develop and also be the only approver. Classifying by technical complexity and not by impact on people. Treating retraining as routine. Approving once at launch. And leaving third-party and embedded models out of the inventory.

So for any new use case, register and classify it first. Scale the depth of approval with the risk. Separate development from validation. And enforce the gates in the deployment pipeline, because a technical control holds better than a promise.

## 3.5.2 Model documentation and approved model registries

A model card describes one model: its intended use, uses that are out of scope, metrics broken down by group, evaluation and training data, ethical considerations and caveats. A datasheet describes one dataset. A system card describes a whole system.

For high-risk systems, the EU AI Act adds technical documentation under Article 11 and Annex IV, and instructions for use under Article 13. Providers of general-purpose models have their own duties under Article 53.

The model registry holds the approved versions. For each one, it stores the digest, signature, lineage, model card, risk tier, approval and stage. Only approved entries may be deployed, and the pipeline and the serving layer enforce that by checking the digest. A bill of materials lists the components and datasets.

The traps: writing the card once and not updating it after retraining. Using the registry as a file store, without approval status or access control. Registering only what you built yourself, when third-party and open-weight models need the same record, with source, licence and scan results. Mixing up the types of card. And assuming that being in the registry means being approved.

So make documentation part of the pipeline: generate it there, and version it with the model. To learn what a model may be used for, and where its limits are, go to the model card and the instructions for use.

## 3.5.3 Model deployment pipeline security

Take the pipeline stage by stage.

Validation comes first. Gates check performance, robustness, bias, safety, resistance to injection, regressions, and the model file itself.

Then packaging. Use safetensors or ONNX, because pickle files can run code on loading. Sign the model and its container image, and verify both at deployment.

Then serving. Never expose the management interface of a model server on the network, and authenticate every inference call.

Credentials run through all stages. Use short-lived workload identities instead of static keys, with the least privilege for each stage. Keep secrets out of images, notebooks and system prompts. For the development process as a whole, NIST's Special Publication 800-218A extends the Secure Software Development Framework to AI models.

The traps: loading an untrusted pickle file just to test it, outside a sandbox. Leaving management ports open. Keeping long-lived cloud keys in the build system. Putting keys into the prompt so that the model can use a tool. And letting the training job's identity deploy to production as well.

If a model comes from outside, scan and verify it before it is loaded for the first time. And keep three duties apart: training, validation and deployment. No single identity should be able to do all three.

## 3.5.4 Input and output sanitization, updates, and rollback procedures

Two sentences cover the first half. Every input channel is untrusted, including retrieved content and tool results. And every model output is untrusted input to the next system.

For input, normalise encodings, strip hidden content, use injection classifiers and redact personal data. For output, encode it for its destination, validate it against a schema, and use parameterised calls.

The second half is about change. Pin the provider's model version. Run security and safety regression tests at every update. Deploy step by step: first in shadow mode, then to a small share of users, with thresholds on your metrics. Version the model, prompts, guardrails and indexes together, because they belong together. Define in advance what triggers a rollback, who decides, and what the fallback is if no safe version exists.

The traps: believing an input filter alone stops prompt injection. Passing output straight into a database query, a shell or a web page. Letting an alias called latest change the model silently. Rolling back the model, but not the prompts and index it depends on. And having no fallback at all.

If an update causes harm in production, roll back or contain according to the runbook first. Investigate afterwards. That works only if you kept the earlier signed versions and their configuration.

## 3.5.5 Security lifecycle monitoring

Watch how the model behaves, not only whether it is running.

Four kinds of drift can occur: in the inputs, in the relationship between input and result, in the labels, and in the predictions. A population stability index above zero point two five is commonly treated as significant. Other statistical tests, such as Kolmogorov-Smirnov or chi-square, serve the same purpose.

For bias, track error rates and fairness metrics for each group over time. The four-fifths rule is a guide to disparate impact.

For security, look for anomalies: inputs far from the training data, query patterns that suggest extraction, spikes in tokens, personal data in outputs, and unexpected tool calls by an agent.

The EU AI Act has rules on this for high-risk systems. Providers run post-market monitoring, deployers monitor operation, and serious incidents are reported.

The traps: monitoring uptime and latency alone. Treating drift purely as a loss of accuracy, when it can be a sign of attack. Measuring fairness once. Relying on true labels that arrive weeks later. And keeping AI telemetry with the data scientists, where the security team cannot see it.

So send the telemetry to your security monitoring, and link alerts to playbooks. When a drift alert fires, find the cause before retraining. It may be a pipeline fault, a change in the world, or an attacker.

## 3.5.6 Privacy-preserving audit trails for AI data events

AI needs audit trails, and audit trails contain personal data. The task is to keep one without abusing the other.

Log training data events, inference, tool calls by agents, human overrides, and changes to models and configuration. For high-risk systems, the EU AI Act requires automatic logging, and logs are kept for at least six months. Data protection law applies to the same logs: minimise, limit storage and secure them.

Several techniques combine both. Pseudonymise with a key, redact personal data, store a hash or a reference instead of the content, encrypt, and give different kinds of log different retention. For integrity, use tamper-evident storage, signed or chained entries, synchronised time and separation of duties. Crypto-shredding is a neat solution to erasure: destroy the key for one person's entries, and the log stays intact.

The traps: logging full prompts and answers forever, just in case. Switching logging off for the sake of privacy. Treating pseudonymised logs as anonymous. Letting administrators delete the record of their own actions. And forgetting the logs your AI vendor keeps.

So neither everything nor nothing. Define the purposes and the fields you need first, often through a data protection impact assessment, and build the trail from there.

## 3.6.1 Model confidentiality

Model weights are not just data. They are a capability. Whoever steals them has the trained model without paying for the training.

The RAND report on securing model weights, from twenty twenty-four, lists thirty-eight attack vectors and defines five security levels. The core measures are to encrypt weights at rest, with keys in a hardware module or key service, and to release the keys only to an attested serving environment. Confidential computing protects weights and prompts while they are in use. And if you return less detail, such as no full probability scores, extraction and inversion become harder.

System prompts leak. Never store secrets in them, and never make them the only place where a rule is enforced.

There is a legal side too. A trade secret is protected only if you can show that you took reasonable steps to keep it secret.

The traps: guarding the training data, but not the weights that embody it. Being satisfied with encryption at rest while the weights sit decrypted on a shared GPU host. Assuming adapters are not sensitive because the base model is open. And relying on confidentiality agreements without technical measures.

So classify the model as a high-value asset, and find out where copies exist, before you buy tools. Then restrict who may download it, bind the keys to attested environments, and keep output detail low.

## 3.6.2 Model extraction prevention

Model extraction copies a model, or recovers its parameters, using nothing but queries. In twenty sixteen, Tramèr and colleagues copied models from prediction services with the help of returned confidence scores. In twenty twenty-four, Carlini and colleagues recovered one layer of production language models for less than twenty dollars.

MITRE ATLAS lists this as exfiltration through an AI inference interface, and OWASP mentions it under Unbounded Consumption.

The defence has several parts. Return only the top result or coarse scores, and limit token probabilities. Authenticate callers and limit their rate. Watch for query patterns that systematically explore the model. And add deterrence, through terms of service and watermarking.

Prevention is never complete. The realistic goal is to raise the cost, detect the attempt, and have legal recourse.

The traps: believing that secret weights prevent theft, when the attacker needs only the interface. Limiting each key, while the attacker spreads queries over many accounts. Thinking that only small, classic models are affected. And confusing extraction, which steals the model, with inversion, which recovers training data.

If you see systematic querying of a public interface, reduce the output detail, enforce quotas tied to verified identities, and monitor. Encrypting the weights does not help here, because the attacker never touches them.

## 3.6.3 Model watermarking and fingerprinting

Three things need to be kept apart. A model watermark is a secret signal placed in the model, either in the weights or in its behaviour on special trigger inputs. An output watermark is a statistical signal in generated text, images, audio or video. A fingerprint is passive: it identifies a model by properties it already has, and changes nothing.

A good watermark does not hurt quality, survives changes, rarely raises false alarms, and cannot be forged.

Under Article 50 of the EU AI Act, synthetic content must be marked in machine-readable form. This has applied since the second of August twenty twenty-six, and systems already on the market had until the second of December.

Watermarks detect and prove. They do not prevent theft. Paraphrasing, fine-tuning, pruning and distillation can all weaken them.

The traps: using a file hash to recognise a copy that has been fine-tuned or quantised, since any change alters the hash. Trusting a text watermark after translation. And leaving the trigger set or watermark key unprotected, which allows removal or false claims.

To choose: if you can only query the suspect model, use a trigger-set watermark. If your model is already deployed and cannot be changed, use fingerprinting. For the origin of content, combine an output watermark with content credentials.

## 3.6.4 Model integrity

Hash every part of a model: weights, tokeniser, configuration, adapters and container image. Then deploy by that digest, not by a name.

A signature goes further. It ties the hash to an accountable identity. When you verify, check that the signer is the one you expect. OpenSSF Model Signing builds on Sigstore, and cosign signs container images and other artefacts. A registry with versions that cannot change lets you roll back, reproduce results and scope an incident.

File formats matter here as well. Pickle can run code when loaded, so prefer safetensors, and scan first.

A demonstration called PoisonGPT showed why this matters. By editing the weights, researchers made a model repeat a specific falsehood, and benchmarks hardly noticed.

The traps: a valid signature proves origin and integrity. It does not prove that a model is safe or unbiased. Checking the hash at download is not enough; check again when the server loads it. The tag latest can point to something new tomorrow. And benchmarks will not reveal tampered weights.

So verify the signature against an expected identity, pin to the digest, and let the system enforce both at deployment or loading. An encrypted connection protects only the transfer, and a hash published on the same compromised page as the file proves nothing.

## 3.6.5 Model availability controls

OWASP calls the risk Unbounded Consumption. It covers denial of service, denial of wallet, and extraction through excessive use.

A request count is a poor measure, because one long prompt can cost as much as a thousand short ones. So limit tokens per minute as well. Cap input length, output length, time, concurrency, and the number of steps an agent may take. Quotas are longer-term budgets per user, tenant or application. Enforce them on the server, with alerts.

Plan graceful degradation: a smaller fallback model, cached answers, fewer features, a queue, or a human. The service gets simpler, but it stays up.

Attackers can also send sponge examples, inputs built to use as much energy and time as possible. MITRE ATLAS has entries for denial of service and for driving up costs.

The traps: scaling without a limit, which turns an outage into a bill. Fallback models that skip guardrails or logging. Ignoring agent loops, which exhaust resources from the inside. And leaving availability to the infrastructure team, when input and output limits matter just as much.

If costs explode, limit or block the abusive identity and enforce caps first. Redesign later. More GPUs or limits set in the client do not help.

## 3.7.1 Supply chain risk assessments for datasets

A dataset is a dependency, like a software library. OWASP's entries on supply chain and on data poisoning both cover it.

Know two attacks by name. In split-view poisoning, a dataset is only a list of web addresses. The attacker buys expired domains and changes the content behind them. In frontrunning, the attacker edits a source such as a wiki just before a scheduled snapshot is taken.

Quantity is no protection. About two hundred and fifty poisoned documents were enough to plant a backdoor in language models of any size tested. And popularity is no guarantee either. LAION-5B, a widely used image dataset, was withdrawn in twenty twenty-three after child sexual abuse material was found in it, and later released again in cleaned form.

So assess the source, licence, legal basis, content, bias and integrity. Then pin and hash a snapshot, and use that. In the EU, data governance rules apply to high-risk systems, and copyright duties to general-purpose models.

The traps: downloading the data afresh from its addresses at training time. Judging the risk by percentage alone. Skipping the licence because the data is public. And forgetting that loading scripts and pickled files can run code.

The order is what counts: assess first, pin a verified snapshot, then train. Not train first and test later.

## 3.7.2 Provenance and authenticity verification for third-party vendors

Two questions about anything you receive. Provenance: where and how was it produced? Authenticity: does it really come from the claimed source, unchanged?

For authenticity, verify the signature against the identity you expect, and get hashes through an independent channel. For provenance, ask for attestations under SLSA or in-toto, and a bill of materials for AI. On model hubs, beware of lookalike names and names that were given up and registered again by someone else. Pin the exact revision by its hash.

The law helps you to ask. Providers of general-purpose models must give information to those who build on them, and the EU AI Act has rules along the value chain. Your contract should add warranties on data, disclosure of subprocessors and base models, notice of changes, and audit rights.

The traps: accepting any valid signature without checking whose it is. Trusting a hash shown on the same page as the download. Pulling a model by name only. Verifying a vendor once, at onboarding. And assessing the vendor, but not the base model and data sources behind it.

So combine three things: cryptographic verification, documented provenance and contractual rights. Request the evidence before you integrate. Reputation and marketing claims are not proof.

## 3.7.3 Risks associated with foundation and pre-trained models

Treat a foundation model like any untrusted third-party component. The difference is that you cannot read what is inside.

Research shows two risks clearly. The Sleeper Agents study found that a backdoor can survive supervised fine-tuning, reinforcement learning and adversarial training. And Qi and colleagues showed that fine-tuning with a handful of examples can undo safety alignment. Even harmless data can weaken it. There is also the file itself: models in pickle format can run code, so prefer safetensors and scan first.

The EU AI Act presumes systemic risk above ten to the power of twenty-five floating point operations of training, and puts extra duties on those providers. If you modify a model substantially, you may become a provider yourself.

The traps: believing safety training has removed any hidden backdoor. Expecting the original alignment to survive your fine-tuning. Reading an open-weight licence as unrestricted open source. Relying on the provider's benchmarks. And forgetting that a model behind an interface can change without notice.

When you adopt or fine-tune such a model, verify the artefact, read the licence, and evaluate and red-team it for your own use. Then repeat the safety and security tests after every fine-tune or version change.
