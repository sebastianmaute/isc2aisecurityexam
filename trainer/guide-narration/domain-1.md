# Guide narration, domain 1

## 1.1.1 AI types, evolution, and the broader AI ecosystem

Every AI system in production today is narrow AI, and that includes the most capable large language models. Artificial general intelligence and artificial super intelligence are still hypothetical. The fields nest inside each other: AI contains machine learning, machine learning contains deep learning, and deep learning contains generative AI. There are also two schools. Symbolic AI follows written rules, so it is transparent but brittle. Statistical machine learning learns from data, so it adapts but is opaque.

The milestones run from the Dartmouth workshop in nineteen fifty-six, through the AI winters, to AlexNet in twenty twelve, the transformer in twenty seventeen, ChatGPT in twenty twenty-two, and agentic AI from twenty twenty-four onwards.

An AI system is a supply chain: data, compute, frameworks, model hubs, foundation models, orchestration and applications. The OWASP Top 10 for large language models has an entry for this, Supply Chain, which covers poisoned or tampered models, datasets and plug-ins. The EU AI Act names the operators: provider, deployer, importer, distributor, authorised representative and product manufacturer.

Watch for three traps. A capable language model is not general intelligence, and nothing guarantees that it reasons or understands. The vendor is not solely responsible, because deployers keep duties for data, access, integration and use. And open weights are not safe just because you can inspect them: people cannot read weights, and the files can carry malicious code.

In practice, start with an inventory of AI components and dependencies. For each system, say what type it is and which actor holds which responsibility, and treat third-party models and datasets as supply-chain risk.

## 1.1.2 ML paradigms

Supervised learning uses labelled data. Classification predicts classes, and regression predicts continuous values. Unsupervised learning has no labels, and is used for clustering, dimensionality reduction and anomaly detection. Reinforcement learning has an agent that acts in an environment and learns a policy from rewards. Its typical risk is reward hacking.

Self-supervised learning pre-trains foundation models on unlabelled text. Reinforcement learning from human feedback then aligns them with human preferences. Direct preference optimisation and reinforcement learning from AI feedback are alternatives.

Each paradigm has its own weak point. Online learning and federated learning give attackers more places to poison. And with baseline poisoning, an attacker who is already present while the baseline is recorded is learned as normal.

Several mix-ups are common. Anomaly detection is usually not supervised, because it has no attack labels. Human feedback does not make a model safe or truthful; it shapes preferences, and can be bypassed. Unsupervised models can be poisoned, even though there are no labels to flip. High accuracy means little on imbalanced security data. And self-supervised learning is not clustering: it predicts parts of the data from other parts.

To work out the paradigm, look at the facts. Are there labels? Are rewards sequential? Are you looking for outliers? Then pair it with its attack: label flipping for supervised learning, baseline poisoning for unsupervised, reward hacking for reinforcement, and malicious updates for federated learning. Protect that specific point of trust, with clean baselines or reward audits, instead of adding generic perimeter controls.

## 1.1.3 Deep learning and evolutionary computation

Deep learning uses many layers that learn features automatically, from simple to complex, without anyone designing those features by hand. Training needs a loss function to measure error, backpropagation to work out each weight's share of it, an optimiser to adjust the weights, and a learning rate to set the step size. The weights are the parameters, and they are learned. Hyperparameters, such as the learning rate, are chosen before training.

Overfitting means the model memorises instead of generalising. That hurts performance on new data, and it also enables membership inference, where an attacker finds out whether a record was in the training set.

Evolutionary computation works differently. It keeps a population of candidates, scores them with a fitness function, and improves them through selection, crossover and mutation. It is an optimisation method that needs no gradients, not a type of neural network. That makes it useful to attackers: a genetic algorithm can search for inputs that evade a model using only query access, with no view of its internals. The same idea powers coverage-guided fuzzers. And remember that any fitness or reward function gets optimised literally, loopholes included.

Two more traps. High training accuracy does not prove a good model, so check validation and test results. And reviewing the code of the inference service does not secure the model itself.

In practice, limit the feedback a query returns, and monitor query patterns. Counter memorisation and privacy leakage with regularisation or differential privacy.

## 1.1.4 Neural networks

Three architectures matter most. Convolutional neural networks slide shared filters over the input, which suits images and other spatial data. Recurrent neural networks carry a hidden state from step to step, and variants called LSTM and GRU add gates that reduce the vanishing gradient problem. Transformers use self-attention, built on queries, keys and values. They process a whole sequence in parallel, but their cost grows with the square of its length.

Transformers come in three forms. Encoder-only models such as BERT are for understanding. Decoder-only models in the GPT style are for generation. Encoder-decoder models such as T5 suit translation. For images, diffusion models dominate generation today, while generative adversarial networks are behind many deepfakes.

Architecture shapes the threat. Adversarial examples were first demonstrated on image classifiers. Prompt injection comes from the transformer reading instructions and data in one stream of tokens.

Avoid these mistakes. Transformers are not only for text; they also handle images, audio and video. Recurrent networks do not process sequences in parallel; that is the transformer's advantage. Adversarial examples are not malformed inputs that validation will catch. And pooling is not attention: pooling summarises a local region, while attention relates all positions to each other.

So match the architecture to the shape of the data, whether images, time series or language. Then choose the control that addresses its characteristic weakness.

## 1.1.5 AI hardware infrastructure

Graphics processing units, or GPUs, have thousands of parallel cores and are the default AI accelerator. Tensor processing units, or TPUs, are Google's own chips for tensor operations, offered as cloud pods. Neural processing units and other edge accelerators run AI on the device itself, which exposes it to physical attack.

Memory is often the real limit. Its capacity and bandwidth restrict model size and speed more than raw compute does. As a rule of thumb, a model's weights need the number of parameters times the bytes per parameter. Quantisation lowers the bytes, and so the memory.

On the security side, data left behind in GPU memory can leak between tenants or processes. The LeftoverLocals flaw showed this, and it is the classic object reuse problem. On the regulatory side, the EU AI Act presumes systemic risk for general-purpose models trained with more than ten to the power of twenty-five floating point operations.

The traps: more compute does not always help, because inference is often held back by memory bandwidth. Cloud GPUs are not automatically isolated and wiped between tenants. The driver and container toolkit layer needs patching too. A cost spike can be an attack or a runaway agent, not just a finance problem. And a TPU is not the generic neural chip in a consumer laptop.

In practice, match hardware to workload, and apply the controls you already know: isolation, patching, capacity management and object reuse protection. Consider denial of wallet and export controls as well.

## 1.2.1 Generative AI, language, and multi-modal models

Generative models learn the distribution of their data and sample new content from it. Discriminative models classify. A large language model goes through pre-training, instruction tuning and alignment, and then runs inference with decoding settings. Temperature, top-p and top-k control how random the output is, but even a low temperature does not guarantee identical answers. For images and video, diffusion models dominate, and generative adversarial networks remain relevant for deepfakes.

Every type of input is a possible injection channel: images, audio and documents as well as text. NIST's generative AI profile, AI 600-1, lists twelve risks, and uses the word confabulation for what most people call hallucination. In the EU, Article 50 of the AI Act sets transparency duties: tell people they are dealing with AI, mark synthetic content in machine-readable form, and disclose deepfakes.

Some beliefs to drop. A well-written system prompt does not stop misuse; it is guidance, not enforcement. Images and audio are not safe inputs. Watermarks and content credentials are not proof of authenticity, because both can be removed. Temperature zero makes a model neither fully deterministic nor reliable. And generative AI risk is not only about privacy; integrity, intellectual property and misinformation count too.

For any deployment, name the risk category first, then the control. Treat all inputs as untrusted, validate or constrain outputs outside the model, and keep humans accountable for decisions with real consequences.

## 1.2.2 Prompt engineering concepts

A conversation with a model has roles: system or developer, user, assistant and tool. The model learns to rank them, but nothing enforces that ranking.

Know the main techniques. Few-shot prompting puts examples in the prompt, and changes no weights. Chain-of-thought prompting improves reasoning over several steps. ReAct alternates between reasoning and using tools. Delimiters and spotlighting mark off untrusted text; they reduce prompt injection, but do not prevent it.

Know the jailbreak families too: role-play, obfuscation, many-shot, the multi-turn method called Crescendo, and automatically optimised suffixes.

Never put secrets or access-control logic in a system prompt. System Prompt Leakage has its own entry in the twenty twenty-five edition of the OWASP Top 10 for large language models. The edition of twenty twenty-six widens it and calls it Hidden Context Exposure.

The traps follow from that. Writing "never reveal this" does not protect confidentiality. Delimiters and strong wording do not solve injection. Jailbreaking and prompt injection are different: jailbreaking bypasses the model's safety training, while injection hijacks the application's instructions through its input. Few-shot prompting does not retrain anything. And a production prompt is not "only text" that you can edit without testing.

When a prompt is being used as a security control, move the enforcement into code, access control or human approval. Put prompts under version control, test every change, and be sceptical of any claim that a prompt prevents an attack.

## 1.2.3 Retrieval-Augmented Generation

Retrieval-augmented generation, or RAG, fetches relevant pieces of text at query time and adds them to the prompt. Nothing is retrained. The pipeline has eight steps: ingest, chunk, embed, index, retrieve, rerank, augment and generate. Use RAG for knowledge that changes or must be cited. Use fine-tuning for style, format and behaviour.

The most important control is to enforce source permissions at retrieval time, before any content reaches the model. The second concern is who can write to the sources, because anyone who can may attempt indirect prompt injection. Research called PoisonedRAG showed that a few poisoned passages can steer the answers to targeted questions. OWASP covers these risks under Vector and Embedding Weaknesses.

Where do people go wrong? They assume RAG ends hallucination. It reduces it, but a model can still misread or ignore its context. They rely on the model to withhold what a user should not see. They filter sensitive content after generation instead of before retrieval. They trust indexed documents because they are internal. And they delete a document but forget its chunks and embeddings.

In practice, begin with a data inventory, classification and an access model, before anything is indexed. If a RAG assistant leaks data, the answer is permission-aware retrieval enforced outside the model. If a document carries instructions, that is indirect prompt injection, so treat all retrieved content as untrusted.

## 1.2.4 Model fine-tuning techniques

Fine-tuning changes how a model behaves: its format and its style. RAG, or retrieval-augmented generation, is the better choice for knowledge that changes.

Full fine-tuning updates every weight. It is expensive, and can cause catastrophic forgetting, where the model loses earlier abilities. Parameter-efficient fine-tuning freezes the base model and trains only a small fraction of parameters. The best-known method is low-rank adaptation, or LoRA. It adds small trainable matrices, and the resulting adapters are only megabytes in size and can be swapped. QLoRA does the same on top of a base model quantised to four bits.

There are two security points. Fine-tuning can wear away safety alignment, even when nobody intends it. And poisoned training data can plant a backdoor that persists.

So do not assume a method is less risky because fewer parameters change. A small adapter can still remove safety behaviour or contain a backdoor. Do not use fine-tuning to keep facts up to date. Do not measure only task accuracy afterwards. Do not assume that de-identified training data can never be regurgitated or linked back to someone. And do not download community adapters without checking where they came from.

In practice, decide first which kind of customisation you need. Then, before deployment, check the integrity and origin of the dataset, run the safety and security evaluations again after every fine-tune, and version the result in a model registry.

## 1.2.5 Autonomous systems, agents, and agentic AI

An agent is a model plus tools, a planning loop, memory, and an identity with permissions. Two protocols matter. The Model Context Protocol, MCP, connects agents to tools and data. The agent-to-agent protocol, A2A, connects agents to each other.

The central risk is what OWASP calls Excessive Agency: too much functionality, too many permissions or too much autonomy. A second idea is the lethal trifecta. An agent with private data, exposure to untrusted content, and a way to communicate externally can be turned into an exfiltration tool. A third is memory poisoning, where injected instructions survive from one session to the next.

The basic controls are short-lived, scoped and revocable tokens, isolation between users, and human approval for irreversible or high-impact actions.

The traps: do not trust another agent just because it presents a familiar name or agent card. Do not give an agent the user's full permissions for convenience. Memory is not harmless storage; it is an injection channel and a store of personal data. Do not rely on the model to refuse dangerous actions, but enforce limits in the tool layer. And do not demand approval for every trivial step, because tired reviewers end up approving everything.

For an agent with broad tools, limit its agency before you add detection. Apply least privilege to tools and tokens, isolate sessions and memory, and require authentication and per-task authorisation between agents.

## 1.2.6 Natural Language Processing building blocks

Before a language model sees text, a tokeniser splits it into subwords. GPT models use byte pair encoding, BERT uses WordPiece, and T5 and earlier Llama models use SentencePiece.

Some classic terms are easily confused. Stemming chops off word endings, while lemmatisation returns the dictionary form. Bag-of-words and TF-IDF count words and ignore their order, while embeddings capture meaning. Word2vec and GloVe give each word one fixed vector. Transformers such as BERT give a vector that depends on the context. Encoder-only models are for understanding, decoder-only models for generation, and encoder-decoder models for translation and summarising.

These older building blocks still do security work. Named entity recognition is the basis for finding personal data and for data loss prevention, and classifiers are the basis for guardrails. So it is wrong to think that large language models have made them obsolete.

The practical lesson is about filters. A keyword blocklist is not an effective input filter for a language model. Attackers get around it with encodings, look-alike characters, invisible characters or another language. The order matters as well: if you validate text before normalising it, those bypasses stay open.

So bring the text into the same normal form the model will see, and only then filter it, using classifiers that look at meaning instead of keyword lists.

## 1.2.7 Embeddings and context windows

An embedding is a fixed-length list of numbers that represents meaning. Similar content ends up close together, usually measured by cosine similarity. Vectors from different embedding models or versions do not fit together, so if you change the model, you must embed everything again.

Embeddings are not anonymous, and they are not one-way hashes. Research such as Vec2Text in twenty twenty-three reconstructed text from them. Treat them as being as sensitive as their source.

The context window is the total number of tokens in one call, input plus output. Attention cost grows roughly with the square of the length, and models tend to overlook material in the middle of a long context. More important for security, there is no privilege separation inside the window. Anything in it can leak, and anything in it can inject instructions. The OWASP list of twenty twenty-five has entries for both sides: Vector and Embedding Weaknesses, and System Prompt Leakage.

The traps: a window of a million tokens does not mean the model uses all of it reliably. Keys and access rules do not belong in the system prompt, even if users cannot see it. Vectors from different model versions must not share an index. And a model does not remember earlier conversations by itself.

In practice, minimise what enters the context, authorise before retrieval, and keep secrets out of prompts. A larger window does not solve a security problem.

## 1.2.8 Token management

In English, a token is about four characters, or three quarters of a word. Other languages often need more tokens for the same text, so they cost more. Input and output together must fit in the context window, and that includes hidden reasoning tokens. Output tokens usually cost more than input tokens.

This is a security topic because consumption can be attacked. OWASP lists it as Unbounded Consumption, which includes denial of wallet: running up a bill until the service hurts its owner.

The controls are caps on input, a maximum output length, limits per user on requests and tokens per minute, budgets, and step limits for agents. When you encode user text, disable special tokens, so that nobody can forge a system or assistant role. Protect AI keys like any other secret, and monitor usage to detect LLMjacking, where someone uses your account for their own workload.

The mistakes to avoid: treating tokens as if they were words or characters when setting limits. Relying only on the provider's rate limits, instead of your own limits per user. Letting truncation silently drop the system prompt. Forgetting reasoning tokens when estimating cost. And confusing language model tokens with authentication tokens. When you hear the word token, check which one is meant.

If costs run away, or an agent loops, the answer is limits per identity, caps, budgets and monitoring, not a bigger model or more capacity.

## 1.2.9 Vector databases

A vector database stores vectors, together with the text or a pointer to it, and metadata. A query returns the nearest neighbours by similarity. To be fast, it uses approximate indexes, such as graphs, clusters or compressed vectors. Hybrid search adds classic keyword ranking. Note that FAISS is a library, while Pinecone, Weaviate, Milvus, Qdrant and Chroma are databases, and pgvector is a database extension.

Three controls matter most. Carry the access rights of the source into the metadata, and filter before results reach the language model. Control what is ingested, because a few crafted documents can steer targeted answers. And when you erase something, remove the vectors, the stored text, the caches and the backups, and verify that compaction has really happened.

The traps mirror those controls. The database does not inherit permissions from the source system automatically. A prompt cannot hide documents from a user. A successful deletion call does not prove the data has left the index and the backups. Developer mode without authentication has no place in production. And indexing every document for completeness goes against data minimisation.

So if a user sees data they should not, or poisoned content steers answers, enforce authorisation in the retrieval layer, with metadata filters or separate indexes. If a database is exposed, start with the classics: restrict network access and turn on authentication, before tuning anything specific to AI.

## 1.3.1 Model reliability limitations

A hallucination is output that sounds fluent but is false or unsupported. NIST calls it confabulation. An intrinsic hallucination contradicts the source. An extrinsic one adds something that cannot be verified from it.

Models are also non-deterministic. Even temperature zero does not guarantee identical outputs. So a test result should be a rate over many runs, not one attempt.

Uncertainty has two kinds. Aleatoric uncertainty is noise in the data that cannot be reduced. Epistemic uncertainty is a lack of knowledge, which more data can reduce. A model is well calibrated when its confidence matches its accuracy, and expected calibration error measures the gap.

These are security issues, not just quality issues. OWASP has an entry called Misinformation. And in slopsquatting, attackers register package names that models tend to invent, and wait for someone to install them.

The common mistakes: assuming retrieval removes hallucinations, when a model can still misread its sources. Treating the confidence a model states as a calibrated probability. Concluding that a jailbreak is fixed because one retry failed. And overlooking the legal and supply-chain consequences.

When AI output is wrong or inconsistent, combine several measures: ground answers in sources, verify them, validate outputs, have humans review high-impact uses, and test statistically. Retraining, or setting the temperature to zero, is not a complete fix.

## 1.3.2 Lifecycle degradation

Models get worse over time, even when nobody touches them. The terms describe what changed. In data drift, the inputs change. In concept drift, the relationship between input and correct answer changes. In label shift, the base rate changes. Model drift, or decay, is the loss of performance that results. Behavioural drift means the system starts to act differently.

Security models face a special case, adversarial drift, because attackers adapt on purpose.

To detect drift, monitor inputs and outputs. The true labels often arrive late, so these are your leading indicators. A common measure is the population stability index, and a value above about zero point two five is usually treated as a significant shift. In regulation, Article 72 of the EU AI Act requires post-market monitoring for high-risk systems, and clause nine of ISO/IEC 42001 covers performance evaluation.

The traps: a model validated at launch does not stay valid. Watching only the inputs misses concept drift. A "latest" model alias in production can change under you without a regression test. Automatic retraining on recent data can pull in poisoned data. And a provider's model update belongs in change management.

In practice, name the drift from its description first. Then respond with monitoring against thresholds, pinned model versions, and golden and safety tests after every change. Investigate before you retrain.

## 1.3.3 Model collapse

Model collapse is the degradation that sets in when models are trained, generation after generation, on data produced by other models. Shumailov and colleagues described it in Nature in twenty twenty-four. In early collapse, the model loses the tails of the distribution, the rare cases. In late collapse, the output converges to something with very little variety.

That matters for security, because rare events are exactly what detectors must recognise, and they vanish first.

Keep the term apart from its neighbours. Mode collapse belongs to generative adversarial networks. Catastrophic forgetting is the loss of old skills during new training. Drift is a change in the world. Poisoning is an attack. Model collapse needs no adversary at all.

The way out is to accumulate. If synthetic data is added to real data, collapse is avoided. If it replaces real data, collapse follows. Human data from before generative AI is therefore scarce and valuable.

The traps: more synthetic data does not always help when real data is scarce. Watermark detection cannot reliably filter out all generated content. And internal feedback loops are easy to overlook, for example when a model labels the data it will later be trained on.

So when AI outputs flow back into training, preserve human or ground-truth data, track where all data came from, label synthetic data as synthetic, and use independent labels.

## 1.3.4 Standard evaluation metrics and benchmarks

Precision asks: of everything flagged, how much was right? It is true positives divided by true and false positives. Recall asks: of everything that should have been flagged, how much was found? It is true positives divided by true positives and false negatives. The F1 score is their harmonic mean.

Accuracy misleads when classes are imbalanced. For rare positives, use the area under the precision-recall curve.

Language tasks have their own metrics: BLEU for translation, ROUGE for summaries, perplexity for language modelling, and pass-at-k for code. Among benchmarks, MMLU, GPQA, HumanEval, SWE-bench and TruthfulQA measure capability. HarmBench, CyberSecEval and AILuminate measure safety and security.

Be careful with scores. Contamination, meaning test data that leaked into training, inflates them. Saturation flattens them, because every model does well. And a language model used as a judge is biased by position and length, so its verdicts need validation.

The mistakes: reporting accuracy for a rare-event detector, choosing a model by its leaderboard rank alone, treating a model judge as the truth, and running an evaluation once on a non-deterministic model as if the score were exact.

In practice, choose the metric by the cost of the error. Favour recall when a missed case hurts, and precision when a false alarm hurts. Build your own task-specific evaluation sets, use them as release gates, include safety as well as capability, and measure repeatedly.

## 1.3.5 Operational modes

There are three modes. With a human in the loop, a person approves before the system acts. With a human on the loop, the system acts while a person monitors and can step in. Out of the loop, it runs fully automated. The choice depends on impact, reversibility, confidence, speed and legal requirements.

The law has a say. Article 14 of the EU AI Act requires effective oversight of high-risk systems: people must be aware of automation bias, and be able to override and stop the system. For remote biometric identification, at least two people must verify a match. Article 22 of the General Data Protection Regulation gives people the right not to be subject to significant decisions made solely by automated means.

Oversight can fail quietly. Reviewers who are overloaded approve everything, so measure how often they override. And automated execution needs its own limits: circuit breakers, a kill switch and logging.

The traps: not every human touch satisfies those articles. Demanding approval for every trivial action causes fatigue. Automating irreversible actions because the model is usually right is reckless. On the loop means can intervene, while in the loop means must approve. And a kill switch that was never tested is not a control.

So match oversight to risk. Automate actions that are fast, reversible and low in impact, and monitor them. Require approval for irreversible or legally significant ones, and give reviewers the authority, information and time to do the job.

## 1.4.1 Data types and collection parameters

Structured data has a fixed schema, like a database table. Semi-structured data has tags or keys, like JSON, XML or logs. Unstructured data is text, images, audio and video. Generative AI runs mostly on unstructured data, and that is where personal data, secrets and hidden instructions can sit unnoticed. So inspect the content when it is ingested.

Collection parameters should be set before collecting and documented in a datasheet. They include purpose, legal basis, sources, volume, sampling, velocity, variety, minimisation, retention and labelling. The purpose limitation and minimisation rules of the General Data Protection Regulation apply to training data too, and Article 10 of the EU AI Act covers data governance for high-risk systems.

Two security points. Embeddings and model weights inherit the classification of their source data. And streaming or user-contributed data carries the highest risk of poisoning.

The traps: column masking and other database controls do not protect free-form documents. Data lawfully collected for one purpose is not automatically available for training. More data is not always better, because volume without representativeness amplifies bias. Metadata such as location tags and author names is easily forgotten. And embeddings are not anonymous just because they are numbers.

If a team says it already has the data, ask whether purpose and legal basis were ever defined, because that is the step usually missed. Then combine minimisation with content inspection, since network and database controls do not see what is inside a document.

## 1.4.2 Data lifecycle stages

Data for AI passes through acquisition, extraction, cleaning, transformation and labelling. After that come storage and versioning, use, monitoring, archiving and disposal.

Each stage has its own risk. At acquisition, check the legal right to use the data, trust in the source, and provenance, and scan what arrives. Extraction can expose hidden content, and it can drop access permissions, so carry them along with every chunk. Cleaning reduces memorisation and poisoning, but if the outliers you remove are a minority group, it introduces bias. Labelling is a prime target for poisoning, so use known gold items, consensus, and agreement between annotators. And keep test sets isolated, or your metrics will look better than the model is.

The traps: the lifecycle does not end when training ends. Data preparation scripts are not low-risk. Outsourced labelling still needs minimised data and quality checks. And deleting a record from the training set does not delete it from a model already trained, so on its own it does not settle an erasure request.

To diagnose a problem, link the symptom to the stage. Lost permissions point to extraction. Flipped labels point to labelling. Bias after outlier removal points to cleaning. A difference between training and serving points to transformation. Put the control at the earliest stage where the problem enters, and keep integrity checks and lineage across all of them.

## 1.4.3 Data quality standards

The core dimensions of data quality are accuracy, completeness and relevance. Consistency, timeliness, validity, uniqueness and representativeness join them.

Completeness is more than having no empty fields. It includes covering the whole population and the scenarios the system will meet. Relevance is tied to minimisation: irrelevant features create spurious correlations and proxy bias.

Several standards apply. Article 10 of the EU AI Act asks that data for high-risk systems be relevant, sufficiently representative, as free of errors and as complete as possible, and examined for bias. ISO/IEC 5259 and 25012 define data quality models, and Annex A of ISO/IEC 42001 covers data for AI systems.

Quality checks should be automated gates with thresholds, and a batch that fails should go into quarantine. That way, they also help to detect poisoning.

The traps: a larger dataset does not make up for wrong or irrelevant data. A one-time check is not enough. Keeping extra features in case they help harms both relevance and minimisation. And data quality is not only a data science concern; it is a security and compliance concern too.

In practice, name the dimension that is violated. Wrong values mean accuracy. A missing group means completeness or representativeness. Unrelated attributes mean relevance. Old data means timeliness. Define requirements before training, then set measurable thresholds and gates, with a data steward who owns them.

## 1.4.4 Data provenance

Provenance records where data comes from: its origin, creator, method and rights. Lineage is the path from there, through every transformation, to the models that used it. You need both. The reference model for provenance is W3C PROV, and datasheets and data cards summarise it for people.

The technical side is hashing, versioning and signing, for datasets and for models, with verification before training and before deployment. A bill of materials for AI, in the CycloneDX or SPDX format, lists the datasets and models in your supply chain. For generated media, C2PA content credentials and watermarks carry provenance, and Article 50 of the EU AI Act requires synthetic content to be marked.

The records need protection themselves. Use immutable logs with controlled access. If the engineers who run the pipeline can edit the lineage logs, the logs prove little.

Other traps: relying on spreadsheets maintained by hand, ignoring the origin of pre-trained base models and open datasets, and assuming that content without a manifest or watermark must be authentic or made by a human. Its absence proves nothing.

When a model misbehaves, trace the lineage back to the responsible data first. Provenance is what lets you roll back after poisoning, reproduce a result for an audit, settle a licence dispute, or check a suspected deepfake. Encryption and access control do not answer those questions on their own.

## 1.4.5 Privacy preservation techniques

Each technique solves a different problem. Data tokenisation replaces a value with a surrogate, and a vault can reverse it. That is pseudonymisation, so under the General Data Protection Regulation the result is still personal data. Masking hides values, either statically in copies for development and training, or dynamically at query time. For unstructured text, you must first detect the personal data.

K-anonymity makes each record look like at least k minus one others on the attributes that could identify someone. It has a weakness: if everyone in the group shares the same sensitive value, that value is revealed. L-diversity and t-closeness address this.

Synthetic data is artificial, but it can memorise real records and carry over bias, so validate it. Differential privacy gives a formal, mathematical bound on what can leak about one individual. Federated learning keeps data where it is, but needs secure aggregation and differential privacy on top.

Two confusions to avoid. Splitting text into tokens for a language model is not a privacy control. And reversible methods never give anonymity; neither does encryption at rest.

To choose, start from the need. For stable joins without real identifiers, use tokenisation. For realistic test data, use masking or synthetic data. For published tables, use k-anonymity with l-diversity, or differential privacy. For a formal guarantee against membership inference, use differential privacy. And if data cannot leave its site, use federated learning.

## 1.5.1 Zero Trust principles in AI

Zero trust means no implicit trust. In NIST's Special Publication 800-207, a policy decision point decides, a policy enforcement point enforces, and access is granted per session under dynamic policy with continuous monitoring. The Zero Trust Maturity Model from the US agency CISA adds five pillars.

Applied to AI, this means treating prompts, retrieved content, tool results and model outputs as untrusted. The key sentence is this: the model is not a policy enforcement point. Authorisation belongs in deterministic code outside it.

Agents are non-human identities. Give each its own identity, short-lived scoped tokens and authorisation per tool. Pass on the identity of the end user, so an agent never exceeds that user's rights. Permission-aware retrieval stops a RAG system from acting as a confused deputy. And assume breach: limit the damage with sandboxing, control of outgoing traffic, and human approval for high-impact actions.

The traps: relying on the system prompt to keep data secret. Giving all agents one shared, long-lived, powerful account. Trusting content because it came from an internal repository. Thinking zero trust for AI is only network segmentation around the GPU cluster. And checking user input while passing model output on unchecked.

Better prompts, stronger alignment or perimeter firewalls do not replace enforcement outside the model. If you are starting out, inventory your AI assets, identities and data flows before you design policies.

## 1.5.2 Adversarial threats

Four terms need to be clear. Prompt injection subverts the application's instructions. It is direct when the user does it, and indirect when it is planted in content the model reads, such as a web page. It is the first entry in the OWASP Top 10 for large language models. Jailbreaking bypasses the model's own safety alignment. Evasion feeds crafted inputs to a model so that it misclassifies them, while the model itself stays unchanged. Exfiltration gets data out, through rendered links and images, tool calls, a leaked system prompt, extracted training data, or a copy of the model.

Keep the lethal trifecta in mind: private data, untrusted content and external communication in one system.

There is no complete fix for prompt injection. You reduce the risk with least privilege, isolation, classifiers, human approval and careful handling of output.

The traps: injection and jailbreaking are not the same. A strong system prompt or a keyword filter does not solve injection. Evasion does not require the model's weights, because black-box and transfer attacks work. And a trusted user does not protect you from indirect injection.

Practise naming the attack from its description. Instructions in a retrieved web page: indirect prompt injection. Stickers on a stop sign: evasion. Role-play to obtain harmful instructions: jailbreaking. Data hidden in an image address: exfiltration. Then mitigate in layers and in the architecture.

## 1.5.3 Model inversion and data poisoning

Start with attacks on privacy. Model inversion reconstructs features of the training data from a model's outputs. Membership inference reveals whether a particular record was used in training. Both are helped by overfitting, memorised duplicates, detailed confidence scores and unlimited queries. The defences are training with differential privacy, regularisation, removing duplicates, returning only labels or rounded scores, rate limiting and query monitoring.

Poisoning attacks integrity. It can reduce overall availability, hit a specific target, plant a backdoor, or use samples whose labels look correct. Attackers can also poison a model directly. Research from twenty twenty-five found that around two hundred and fifty poisoned documents can backdoor a language model regardless of its size, and backdoors can survive safety training. The main defences are provenance, access control on data sources, and the ability to roll back.

The traps: inversion does not require stolen weights; query access is often enough. High accuracy does not prove a clean model, because targeted and backdoor poisoning leave accuracy high. A large dataset does not dilute poison reliably. And extraction, which steals functionality, is not inversion, which recovers data.

Read the symptom. A model that behaves correctly except when a certain phrase appears has a backdoor. Reconstructed faces point to inversion. Confirming that a person was in a dataset is membership inference. Encryption at rest and more training data solve none of them.

## 1.5.4 Common AI threat frameworks

These frameworks complement each other, and each has a purpose.

OWASP publishes lists of vulnerabilities for builders. The Top 10 for large language model applications starts with Prompt Injection. This guide uses the names from the edition of twenty twenty-five. A newer edition followed in August twenty twenty-six, with a different order and one renamed entry. There are also lists for agentic applications and for machine learning.

NIST contributes two different kinds of document. The AI Risk Management Framework is voluntary and has four functions: Govern, Map, Measure and Manage. Its generative AI profile, AI 600-1, describes twelve risks. AI 100-2 is something else, a taxonomy of adversarial machine learning. It sorts attacks into evasion, poisoning, privacy and misuse, by stage, goal, knowledge and capability.

MITRE ATLAS is a knowledge base of adversary behaviour against AI, organised in tactics and techniques like MITRE ATT&CK, with case studies.

The traps are category errors. The OWASP list is not a governance framework. ATLAS is not a compliance standard. And the NIST risk framework is not the NIST attack taxonomy.

So pick by purpose. For red team planning and mapping detections in the security operations centre, use ATLAS. For secure design and testing of applications, use OWASP. For enterprise risk governance, use the NIST risk framework, and for certification, ISO/IEC 42001. For precise attack terms, use AI 100-2. Then map them to each other, and practise linking real incidents to an OWASP entry.

## 1.6.1 Large Language Model guardrails

Guardrails are runtime controls outside the model. Alignment is trained into the model. That difference matters, because a system prompt is neither: it is guidance the model may ignore.

Guardrails can sit in five places: on the input, on the dialogue, on retrieved content, on the execution of tools, and on the output. Before filtering, normalise the text, otherwise encodings, look-alike letters and invisible characters slip past.

Treat model output as untrusted. Validate it against a schema, encode it for its destination, and check it for leaked data and for grounding in sources. Toxicity classifiers score text by category, with a threshold for each. Strip external links and markdown images, or allow only known ones, because they are a common way to smuggle data out.

Guardrails can be evaded. So pair them with least privilege, authorisation outside the model, and monitoring.

The traps: filtering only the user's prompt, and forgetting retrieved documents, tool outputs and images. Assuming guardrails make a model safe enough for high privileges. Filtering raw text. And treating toxicity classifiers as neutral, when they can over-flag certain dialects and groups.

If a chatbot leaks data, produces harmful content or carries out an injected action, use layers. Filter retrieved content against indirect injection, and validate output against downstream exploits such as cross-site scripting. A better system prompt or retraining alone will not do it.

## 1.6.2 Responsible AI principles

The NIST AI Risk Management Framework lists the characteristics of trustworthy AI: valid and reliable; safe; secure and resilient; accountable and transparent; explainable and interpretable; privacy-enhanced; and fair, with harmful bias managed.

Three words are easy to mix up. Transparency tells you what happened. Explainability tells you how. Interpretability tells you why, and what it means to the person concerned. SHAP and LIME explain single predictions after the fact. Counterfactuals tell people what would have changed the outcome.

On fairness, know the four-fifths rule: a selection rate below eighty per cent of the highest group's rate is a sign of adverse impact. Fairness metrics conflict when base rates differ, so choose one and document why. NIST groups bias into systemic, statistical and computational, and human-cognitive.

The traps: removing gender or ethnicity does not make a model fair, because other attributes act as proxies. No single metric satisfies every definition of fairness. Explanations after the fact, including a model's written chain of thought, are not exact accounts of its reasoning. Transparency does not mean publishing the weights. And responsible AI is not a one-time review before launch.

When outcomes are unequal or decisions are opaque, measure across subgroups, investigate data and proxies, choose and document a metric, involve accountable humans, and offer an explanation or a way to appeal. Good overall accuracy is not an answer.

## 1.6.3 Model verification techniques

Verification asks whether the model was built right and is intact. Validation asks whether it is the right model for the purpose.

Start with integrity. Check hashes and signatures, for example with OpenSSF Model Signing and Sigstore, and pin the exact revision. Then the file format. Pickle files can run code when they are loaded, so prefer safetensors, scan the files, and open unknown ones in a sandbox.

Know what scanning can do. It finds malicious code in the file. It does not find a backdoor that was trained into the weights. For that there are methods such as Neural Cleanse, STRIP and activation clustering, and testing for triggers. Formal verification can prove bounded properties, but only for smaller networks. It cannot prove the overall safety of a large language model.

The traps: popularity on a model hub is not evidence of safety. High test accuracy does not rule out a backdoor, because triggered behaviour is rare by design. And a model is not the same model after fine-tuning or quantisation, so verify it again. The same goes for new versions and changes to the environment.

When a model is downloaded, comes in a suspicious format, or passes its tests but misbehaves on certain inputs, think supply chain. Check integrity and origin before use, load it in isolation, prefer safe formats, and add behavioural and adversarial tests, all before it touches production.

## 1.6.4 Isolation techniques for AI environments

Separate development, training, staging and production, each with its own credentials and data. Tools for training and orchestration, such as Ray, MLflow and Kubeflow, must not be reachable from the internet.

Isolation comes in strengths. An ordinary container is the weakest. Hardened runtimes such as gVisor or Kata are stronger, then micro virtual machines, then a dedicated host, and finally an air gap. For GPUs, the multi-instance feature partitions the hardware, while time-slicing does not isolate memory. Confidential computing protects data and weights while in use, and attestation proves the environment is genuine.

Outgoing traffic deserves as much attention as incoming. An allow-list stops an injected agent from sending data to any address it likes. Agents that run code should do so in disposable sandboxes, with no standing secrets.

The traps: treating a standard container as a strong boundary for code a model has written. Leaving notebooks or dashboards open because they are only for research. Forgetting outgoing traffic. Believing time-slicing separates tenants. And copying personal data from production into an experiment for convenience.

For an agent that runs code, a shared GPU cluster, an exposed tool or a chatbot that leaks between tenants, reduce the blast radius. Sandbox untrusted execution, remove standing credentials, restrict outgoing traffic, and separate environments and tenants. Choose the strongest isolation that is proportionate, and prefer separation in the architecture to detection alone.

## 1.7.1 AI deployments in business workflows and software development

An office copilot sees whatever its user may see. So fix over-shared files before you switch it on. Respecting existing permissions is not enough, because the copilot makes forgotten access easy to exploit. Every document, email or web page an AI reads can also carry an injection.

Customer chatbots create liability. In Moffatt versus Air Canada, the airline was held responsible for what its chatbot had told a customer.

In software development, treat AI-generated code as untrusted. It goes through review, static analysis, dependency checks and secret scanning like any other code. Models sometimes invent package names, and attackers register them. This is slopsquatting, and allow-lists or a private registry counter it. NIST's Special Publication 800-218A adapts the Secure Software Development Framework to generative AI. Coding agents need a sandbox, scoped tokens, and approval for risky commands.

The traps: trusting code because it compiles and passes tests the AI wrote itself. Believing a disclaimer removes liability for wrong answers. Watching only what users type, and ignoring what the AI reads. And letting coding agents approve their own actions on machines that hold production credentials.

Before a rollout, assess data flows and permissions, keep AI code inside your normal secure development gates, constrain what agents may do, and keep humans accountable. Banning AI, trusting vendor defaults, or relying only on user training leaves the risk unmanaged.

## 1.7.2 Industry-specific use cases

Under the EU AI Act, the use case and the sector decide the risk tier, not the algorithm. There are two routes to high risk. Annex I covers AI that is a safety component of regulated products, such as medical devices. Annex III lists areas: biometrics, critical infrastructure, education, employment, essential services, law enforcement, migration and justice.

Two details are worth knowing. Credit scoring is high-risk, but detecting financial fraud is excluded from that category. And real-time remote biometric identification for law enforcement is prohibited, except in narrow, authorised cases.

Sectors add their own rules. Finance has model risk management, where the US guidance SR 11-7 was replaced by SR 26-2 in April twenty twenty-six. It also has reasons for adverse decisions, and the EU's Digital Operational Resilience Act. Healthcare has patient safety, health data under the General Data Protection Regulation, medical device law, and predetermined change control plans for updates.

The traps: a CE mark or a vendor's certificate does not remove the deployer's duty to validate locally. Facial recognition does not become lawful because a judge is told afterwards. And the AI Act does not replace sector regulation; both apply.

Take a case step by step. Is the use prohibited, high-risk or limited risk? What obligation follows? Which control fits? In healthcare that means clinical validation and oversight by clinicians; in finance, explainable adverse decisions; in law enforcement, legal authorisation, strict necessity and human verification.

## 1.7.3 AI for security operations

Security teams have used machine learning for years, in behaviour analytics and anomaly detection. Copilots and agents are the generative additions.

For vulnerabilities, combine sources. The Exploit Prediction Scoring System, EPSS, estimates the probability of exploitation in the next thirty days. Read it together with the severity score, CVSS, the catalogue of known exploited vulnerabilities, and what you know about the asset.

For response, use graduated autonomy. Automate actions that are reversible and low in impact, and require approval for the rest. Measure the benefit with the mean time to detect and the mean time to respond. And validate the AI's conclusions against evidence: track precision, recall, and how often analysts overturn it.

One risk is easy to miss. Logs, alerts and emails contain text that attackers control. If a copilot reads them, it can be prompt-injected through them. Attackers use AI as well, for phishing, deepfakes, reconnaissance and malware development.

The traps: good results on historical alerts do not prove reliable triage. Severity alone is a poor way to prioritise. A response agent should not have broad administrative rights for convenience. And AI changes the work of analysts; it does not replace them.

So keep human approval for high-impact response, check outputs against evidence, treat telemetry as untrusted, and be wary when a vendor promises full autonomy or quotes accuracy figures.
