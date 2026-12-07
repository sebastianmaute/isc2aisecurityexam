# Bonus episode 6: Privacy law and the EU AI Act in practice

Welcome to bonus episode six. Episodes two and three named the laws. This episode shows how they work in the situations exam questions like to describe. We cover the GDPR, three United States rules, and the EU AI Act duties that matter most for the people who build and use AI.

Part one, the GDPR, the European Union's General Data Protection Regulation. Every processing of personal data needs one of six lawful bases in article six: consent, a contract, a legal obligation, vital interests, a task in the public interest, or legitimate interests. Training a model on personal data is processing, so it needs a basis too. Public posts are still personal data. Being visible online does not remove the need for a lawful basis.

If consent is the basis, article seven adds two duties. The controller must be able to prove that consent was given. And withdrawing consent must be as easy as giving it.

Article nine lists special categories that need extra protection: racial or ethnic origin, political opinions, religious or philosophical beliefs, trade union membership, genetic data, biometric data used to identify a person, health data, and data about sex life or sexual orientation. A model trained on such data inherits these duties.

A data protection impact assessment, required by article thirty-five, is needed before processing that is likely to be high risk. Three cases are named. A systematic and extensive evaluation of people based on automated processing, with legal or similarly significant effects. Large-scale processing of special categories or criminal data. And large-scale monitoring of publicly accessible areas. Many AI projects meet the first case.

Article twenty-two protects people from decisions based solely on automated processing that significantly affect them. Where such a decision is allowed, people can obtain human intervention, express their point of view and contest the decision. Their right to meaningful information about the logic involved comes from the transparency and access rights, not from article twenty-two itself.

The right to erasure in article seventeen is not absolute. Exceptions include freedom of expression, a legal obligation or public task, public health, archiving and research, and legal claims. Data protection by design, in article twenty-five, applies twice: when you decide how processing will work, and during the processing itself.

Two more numbers. A personal data breach must be reported to the supervisory authority without undue delay and, where feasible, within seventy-two hours. And fines come in two tiers. Up to ten million euros or two percent of worldwide turnover covers duties such as security and data protection by design. Up to twenty million euros or four percent covers the principles, lawful bases, data subject rights and international transfers. In each tier the higher figure applies.

Transfers outside the European Economic Area need a basis under chapter five: an adequacy decision, appropriate safeguards such as standard contractual clauses or binding corporate rules, or a narrow derogation. For the United States, the Commission adopted an adequacy decision on the tenth of July twenty twenty-three, covering companies certified under the EU-US Data Privacy Framework. And remember recital twenty-six. Anonymous data is outside the GDPR, but only if people cannot be identified by means reasonably likely to be used. Replacing names with codes is pseudonymisation, and pseudonymised data is still personal data.

Part two, three United States rules. Under HIPAA, the health privacy law, a vendor that handles protected health information for a hospital or insurer is a business associate. A written business associate agreement must be in place before the vendor receives the data. Data counts as de-identified in two ways only: safe harbor, which removes eighteen listed identifiers, or expert determination, where a qualified expert finds the risk of re-identification very small. Encryption protects data, but it does not de-identify it. In the HIPAA security rule, addressable does not mean optional. You implement the specification where reasonable, or document why not and use an equivalent. A large update of the security rule is pending; the final rule is now projected for July twenty twenty-seven.

PCI DSS, the payment card standard, defines the cardholder data environment as the people, processes and technology that store, process or transmit card data, plus components with unrestricted connectivity to them. Sensitive authentication data, such as the card verification code, must not be stored after authorisation, even encrypted. So a chatbot transcript that captures a card verification code is a compliance problem the moment it is logged.

The Gramm-Leach-Bliley Act protects nonpublic personal information that financial institutions collect, such as account numbers and payment history. And export control adds one trap. Releasing controlled technology to a foreign person inside the United States is a deemed export. It can need a licence even though nothing leaves the country.

Part three, the EU AI Act in practice. A system becomes high-risk in two ways. Either it is, or is a safety component of, a product under the harmonisation laws in annex one that needs third-party conformity assessment. Or it is used in an area listed in annex three, such as education, employment, creditworthiness, or pricing of life and health insurance.

Roles can change. A distributor, importer or deployer that puts its own name or trademark on a high-risk system becomes its provider, with the provider's duties. A substantial modification, meaning an unplanned change that affects compliance or the intended purpose, has the same effect.

Deployers of high-risk systems must use them according to the instructions, assign human oversight to competent people, make sure the input data they control is relevant and representative, monitor operation, and keep the logs under their control for at least six months. Employers must inform workers before such a system is used at work. And people affected by decisions from annex three systems must be told that the system is being used.

Public bodies, private bodies providing public services, and deployers who use AI for creditworthiness or for life and health insurance pricing must also carry out a fundamental rights impact assessment before first use. After the Digital Omnibus, these annex three duties apply from the second of December twenty twenty-seven.

Transparency splits between roles. Providers must design chatbots so that people know they are talking to an AI. Deployers must disclose deepfakes, with a lighter duty for evidently artistic or satirical work. Providers of high-risk systems must report serious incidents within fifteen days at most, within ten days if a person died, and within two days for a widespread infringement. And fines for prohibited practices reach thirty-five million euros or seven percent of worldwide turnover, whichever is higher. For small and medium enterprises, the lower of the two applies.

Time for recall. Pause after each question.

Question one. A company replaces customer names with random codes and says the data is now outside the GDPR. Is it right? Pause now. Answer: usually not. Coded data is pseudonymised and stays personal data unless re-identification is not reasonably likely.

Question two. Which document must a US hospital sign before its AI vendor receives patient records? Pause now. Answer: a business associate agreement.

Question three. A bank sells a vendor's high-risk credit model under its own brand. What is its role under the EU AI Act? Pause now. Answer: provider.

Question four. How long must deployers keep the logs of a high-risk system, at minimum? Pause now. Answer: six months, unless other law sets a different period.

That's the end of bonus episode six.
