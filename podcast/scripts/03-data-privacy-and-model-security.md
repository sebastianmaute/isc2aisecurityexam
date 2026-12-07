# Episode 3: Data, privacy and model security

Welcome to episode three. This episode covers domain three: AI data management, privacy and model security. At nineteen percent, it is one of the two largest domains. The central idea is simple. In AI, data and model weights are crown-jewel assets. If you control the data, you control the model.

Start with data governance roles. The data owner is accountable for the data and decides its classification. The data steward manages quality and day-to-day use. The custodian operates the systems that store it. Under the GDPR, the controller decides why and how personal data is processed, and the processor acts on the controller's behalf.

Two terms are often confused. Provenance is where data came from and how it was obtained. Lineage is every transformation and system the data passed through afterwards. Together with chain of custody, they let you prove that a training set is what you think it is. The outline describes the data lifecycle as collect, validate, transform, retain, archive and delete.

Two more terms belong together. Data residency is where data is stored and processed. Data sovereignty is whose laws can reach it. A European cloud region run by a provider headquartered elsewhere may meet residency rules and still leave the sovereignty question open.

Now privacy controls. Privacy by design means privacy is built in from the start and is the default setting, not an add-on. Core principles are purpose limitation, data minimisation, a lawful basis, and consent where needed.

Know the privacy techniques and how they differ. Tokenisation replaces a value with a token, and the original can be recovered from a secure vault. Masking hides part of a value. Pseudonymisation replaces identifiers, but the data can be re-linked with additional information, so under the GDPR it is still personal data. Anonymisation is irreversible, and truly anonymised data falls outside the GDPR. Differential privacy adds carefully calibrated noise, so that the presence or absence of any single record has only a bounded effect on the result. A parameter called epsilon sets the privacy budget.

The outline names three privacy regimes. Under the GDPR, every processing needs one of six lawful bases. A data protection impact assessment is required when processing is likely to be high risk, for example automated decisions with significant effects. Transfers outside the European Economic Area need an adequacy decision or safeguards such as standard contractual clauses. The highest fines reach twenty million euros or four percent of worldwide turnover. And people subject to a fully automated significant decision can ask for human intervention, express their view and contest it. Under HIPAA in the United States, a vendor that handles protected health information for a covered entity needs a business associate agreement, and data counts as de-identified only through safe harbor, which removes eighteen identifiers, or through expert determination. Under PCI DSS, sensitive authentication data such as the card verification code must never be stored after authorisation, not even encrypted.

Here is a classic exam point. A person exercises the right to erasure. You delete their record from the dataset. Is the job done? No. The trained model may still have learned from that record. Your options are retraining from a clean dataset, or machine unlearning, which tries to remove the influence of specific data from a trained model.

Next, attacks on training data. NIST's adversarial machine learning taxonomy, AI one hundred dash two, describes several kinds of poisoning. Availability poisoning degrades the model across the board. Targeted poisoning changes predictions only for a few chosen samples. In clean-label poisoning, the attacker can only control the training examples, not their labels, which makes the attack harder to spot. Backdoor poisoning teaches the model to misbehave whenever a specific trigger appears, while it behaves normally otherwise. Model poisoning modifies the trained model directly, and in supply chain scenarios a supplier's model or component arrives already poisoned.

Defences against poisoning include sanitising training data, for example by detecting outliers, robust training methods, and dataset integrity controls: hashes, signed datasets and version control. The outline also flags recursive training and trust in synthetic data. If you train on model-generated data, verify its quality and origin.

Now cryptography and data protection. Data security posture management, or DSPM, discovers and classifies sensitive data across cloud stores, including AI training data and RAG sources. Data loss prevention needs semantic filtering on prompts and outputs, because sensitive information in natural language does not match simple patterns. Protect data at rest, in transit and in use. Protection in use relies on trusted execution environments and confidential computing. Manage keys properly, with key management services, bring-your-own-key where required, a secrets manager, and rotation. For high-density AI storage, the outline names two sanitisation methods: cryptographic erase, which destroys the keys, and physical destruction such as micro-shredding. NIST's revised media sanitisation guide, SP eight hundred dash eighty-eight revision two, advises against shredding sensitive solid-state media and prefers incineration or melting. For the exam, the outline's two examples still apply.

Now the model itself, through the lens of confidentiality, integrity and availability. Confidentiality means protecting the weights, the algorithms and the intellectual property they represent. Model extraction is the main threat. Defend with rate limits and quotas, monitoring of query patterns, returning only labels instead of full confidence scores, and strong API authentication. NIST notes that differential privacy does not help against model extraction, because extraction targets the model, not individual records.

Watermarking and fingerprinting help you prove ownership. Watermarking embeds a deliberate, verifiable signal in the model or its output. Fingerprinting identifies a model from its natural behaviour, without changing it.

Integrity means proving the model has not been tampered with. The outline names model signing, hashing and version control, and an approved model registry. Availability means rate limiting, quotas and graceful degradation when demand spikes.

The model lifecycle needs governance too. Assign an owner, classify the risk, and route the model through an approval workflow. Document it in a model card that records intended use, training data, evaluation results and limitations. Secure the pipeline from validation through packaging to serving, and handle credentials carefully. Monitor for drift, bias and anomalies, and keep audit trails that preserve privacy.

Finally, the supply chain for data and models. Assess third-party, open and public datasets before use. Verify the provenance and authenticity of vendor models. Pre-trained and foundation models bring specific risks: unknown training data, possible hidden backdoors, licence restrictions, and unsafe file formats. Some serialisation formats, such as Python pickle, can execute code when the model file is loaded.

One framework note. The Cloud Security Alliance AI Controls Matrix has eighteen control domains. Seventeen extend its Cloud Controls Matrix. The one new, AI-specific domain is Model Security.

Time for recall. Pause after each question.

Question one. Is pseudonymised data still personal data under the GDPR? Pause now. Answer: yes. Only truly anonymised data falls outside the GDPR.

Question two. A user invokes the right to erasure. Why is deleting their record from the dataset not enough? Pause now. Answer: the trained model may still carry what it learned from the record. You need retraining or machine unlearning.

Question three. Which defence does NIST say does not help against model extraction? Pause now. Answer: differential privacy.

Question four. Name the two sanitisation methods the outline gives for high-density AI storage. Pause now. Answer: cryptographic erase and micro-shredding.

Question five. A US hospital wants an AI vendor to summarise patient records. What must be in place before the vendor receives them? Pause now. Answer: a business associate agreement under HIPAA.

That's the end of episode three. Next time: secure architecture and identity for AI systems.
