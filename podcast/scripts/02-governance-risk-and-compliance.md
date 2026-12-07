# Episode 2: Governance, risk and compliance

Welcome to episode two. This episode covers domain two: AI governance, ethics, risk and compliance, worth seventeen percent of the exam. If you know CISSP domain one, much of this will feel familiar. The difference is that AI systems learn from data, behave probabilistically, and can change without anyone changing the code.

The exam outline names four anchors for AI governance: the EU AI Act, the NIST AI Risk Management Framework, ISO/IEC 42001, and the GDPR. Keep their nature apart. The EU AI Act is binding law. The NIST framework is voluntary guidance. ISO 42001 is a management system standard that you can certify against. The GDPR is binding data protection law that applies whenever personal data is involved.

Start with NIST. The AI Risk Management Framework, published as NIST AI one hundred dash one, has four functions: Govern, Map, Measure and Manage. Govern is cross-cutting. It sets culture, policies and accountability, and it informs the other three. Map establishes context and identifies risks. Measure analyses, assesses and tracks them. Manage prioritises and acts on them.

NIST also defines seven characteristics of trustworthy AI. Valid and reliable. Safe. Secure and resilient. Accountable and transparent. Explainable and interpretable. Privacy-enhanced. And fair, with harmful bias managed. Valid and reliable is the base that the others build on. NIST defines risk as a combination of the probability of an event and the magnitude of its consequences.

For generative AI, NIST published a companion profile, AI six hundred dash one. It lists twelve risks. They are: chemical, biological, radiological and nuclear information; confabulation, which is NIST's word for hallucination; dangerous, violent or hateful content; data privacy; environmental impacts; harmful bias and homogenisation; human-AI configuration, meaning over-reliance and automation bias; information integrity; information security; intellectual property; obscene, degrading or abusive content; and value chain and component integration.

Now the EU AI Act. It is risk-based, with four levels. Prohibited practices are banned outright. High-risk systems, either safety components of regulated products or systems used in sensitive areas such as employment or credit, carry the heaviest obligations. Some systems have transparency obligations, for example disclosing that content is AI-generated. Everything else is minimal risk. General-purpose AI models have their own separate obligations.

Know the timeline. The prohibitions and the AI literacy duty have applied since the second of February twenty twenty-five. Obligations for general-purpose AI models since the second of August twenty twenty-five. In twenty twenty-six, the Digital Omnibus moved the high-risk deadlines: high-risk systems in the sensitive use areas now apply from the second of December twenty twenty-seven, and high-risk product components from the second of August twenty twenty-eight. Exam questions may still reflect the original dates, so read each question carefully.

The Omnibus, Regulation (EU) twenty twenty-six slash seventeen forty-four, changed more than dates. It added two prohibited practices, which apply from the second of December twenty twenty-six: AI systems that create non-consensual intimate images of identifiable people, and AI systems that generate child sexual abuse material. It reworded the AI literacy duty: providers and deployers must now take measures to support AI literacy, rather than ensure a sufficient level of it. And the transparency duties in article fifty apply from the second of August twenty twenty-six. Generative systems already on the market by then had until the second of December twenty twenty-six to mark their output as AI-generated.

ISO/IEC 42001, published in December twenty twenty-three, is the first certifiable AI management system standard. It uses the same high-level structure as ISO 27001, with clauses four to ten. What is new is the AI system impact assessment, plus an annex of AI-specific controls. If you already run an ISO 27001 information security management system, you extend it rather than build from scratch.

Now governance in practice. The first step of any AI governance programme is a central inventory of AI use cases. You cannot govern, assess or audit what you cannot see. Each use case is then classified. The exam outline says risk tiers depend on two things: human impact and technical complexity. A chatbot that summarises public news is low tier. A model that decides on loan applications is high tier.

The outline also names three roles. A Chief AI Officer, or an equivalent executive, owns the AI strategy within the risk appetite the board sets. An AI Ethics Officer leads responsible-AI review. AI Champions in the business units spread good practice and spot new use cases early. And keep building and approving apart: the team that builds a model should not be the one that validates it.

AI risk management uses familiar treatments: avoid, mitigate, transfer or accept. What is AI-specific is the list of reassessment triggers. Reassess when the model is updated or retrained, when behaviour drifts, when a new vulnerability is disclosed, or when the system is used in a new context. Also consider blast radius: how much damage an autonomous action can do before a human notices.

Responsible AI principles named in the outline are fairness, reliability, safety, privacy, inclusiveness and transparency. On bias, remember that bias can enter through historical data, through unrepresentative samples, or through how outcomes are measured.

Privacy and intellectual property bring two terms worth knowing. Data derivation risk means a model learns or infers sensitive information it was never directly given. Regulatory contamination means regulated data, such as health or payment data, enters training, so the model and its outputs inherit the obligations of that data.

Third-party AI is the norm, so supplier governance matters. Do due diligence on the provider's security controls. Put security service levels and incident notification rights in the contract. Clarify whether the provider may use your data for training. Track components with a software bill of materials, extended to an AI bill of materials that also lists models, datasets and adapters. And understand the shared responsibility model: who secures what, depending on whether you consume a model as a service, host it on a platform, or run it yourself.

Accountability and oversight close the domain. Human-in-the-loop means a human approves each decision before it takes effect. Human-on-the-loop means the system acts, and a human monitors and can intervene. Use human-in-the-loop for high-impact, irreversible decisions. Detect shadow AI through proxy and DNS logs, data loss prevention on uploads, and procurement review, then steer users to approved tools. And keep the artefacts the outline names: model documentation, decision logs and exception records. One more principle: accountability stays with the organisation that deploys the AI, even when the model comes from a vendor.

Three more outline topics complete the domain. First, labelling: tell people when they are interacting with AI, and disclose deepfakes and synthetic content. Second, audits: the outline names audits for compliance, bias, drift and business outcomes, run internally or by an independent party. Third, competence. Run a skills gap analysis, train by role, and measure behaviour, not course completion. If staff still paste confidential data into public chatbots after training, the training has not worked, whatever the completion rate says.

Time for recall. Pause after each question.

Question one. Which of the four NIST AI RMF functions is cross-cutting? Pause now. Answer: Govern.

Question two. Name the two factors that determine an AI risk tier according to the exam outline. Pause now. Answer: human impact and technical complexity.

Question three. What is the first step in an AI governance programme? Pause now. Answer: build and classify a central inventory of AI use cases.

Question four. Which part of ISO 42001 has no equivalent in ISO 27001? Pause now. Answer: the AI system impact assessment.

Question five. Which two practices did the Digital Omnibus add to the EU AI Act's prohibited list? Pause now. Answer: AI systems that create non-consensual intimate images of identifiable people, and AI systems that generate child sexual abuse material.

That's the end of episode two. Next time: data, privacy and model security.
