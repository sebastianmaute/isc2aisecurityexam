# Bonus episode 9: Supply chain and vendor assurance

Welcome to bonus episode nine. Most organisations do not train their foundation models. They download, buy or call them. This episode is about trusting what you did not build: model files, datasets, vendors and their paperwork.

Part one, model artefacts. A model file can be code. Python's pickle format can run instructions when a file is loaded, which is why researchers found about one hundred malicious models on a public hub in twenty twenty-four. Weights-only formats such as safetensors prevent code from running on load. But neither a safe format nor a clean malware scan detects a backdoor learned in the weights. Also check the files beside the weights: loader code, tokenizer and configuration files, and custom code that a library runs when you allow remote code.

Take in an outside model like a delivery from an unknown supplier. Choose a trusted source. Verify its integrity and signature. Review the licence and documentation. Scan the files. Test the model in isolation for unexpected behaviour. Only then register an approved version, and deploy that exact artefact by its hash. Verify again each time the model is loaded, because files in shared storage can be swapped after download.

Three traps deserve names. A checksum published next to the file proves little: whoever can replace the file can replace the checksum. Get the reference value through a separate channel, or use a signature, and check who signed it. Namespace reuse: when a publisher's account is deleted, an attacker can register the same name and serve a malicious model at the path your pipeline still pulls. And compression: a quantised copy of a model can behave differently from the version you tested, so test the artefact you actually deploy.

Part two, data supply chains. Pin datasets to an assessed version instead of pulling the latest. Ask who created a dataset, how and when it was collected, under what licence and consent, and how its integrity is assured. A licence shown on a hosting site is set by the uploader, so check the original sources. And remember that reuse concentrates risk: when many systems build on one base model or dataset, one compromise reaches all of them.

Part three, bills of materials and provenance. A software bill of materials lists components with supplier, version and dependencies. It shows what is inside; it does not prove the parts are secure or that the list is complete. CycloneDX added machine learning bill of materials support in version one point five, in June twenty twenty-three, so models and datasets can be listed alongside software. The exam outline asks for an AI bill of materials that covers hardware too. Without accelerator and firmware entries, you cannot tell which AI systems an advisory about a GPU driver affects. For how an artefact was built, use signed provenance attestations, such as those in the SLSA framework, which record what went in and which build system made it.

Part four, vendor assurance. Read every certificate and report for its scope. An ISO certificate or a SOC two report covers only the services, locations and period it names. A SOC two type one report checks whether controls are designed and in place on one date. A type two report also tests whether they worked over a period, typically three to twelve months. An ISO forty-two thousand and one certificate shows a certified AI management system; it does not prove that a given model is secure or unbiased. For AI services, the Cloud Security Alliance launched STAR for AI in October twenty twenty-five, building on its AI Controls Matrix.

Then the contract. Settle who owns inputs, outputs and fine-tuned weights. State whether the provider may train on your data. Fix where data is stored, how it is deleted or returned at exit, and how quickly the provider must report incidents. That deadline must let you meet your own legal duties, such as the seventy-two hours the GDPR gives a controller to notify the authority. Ask for notice of model changes, because a silent model update can change your system's behaviour. And remember fourth parties: the cloud and model providers behind your vendor.

US banking regulators describe the third-party life cycle in five stages: planning, due diligence and selection, contract negotiation, ongoing monitoring, and termination. Termination is part of the plan from the start: how data is returned or destroyed, and how the activity moves elsewhere.

Time for recall. Pause after each question.

Question one. A vendor ships a model in safetensors format with a clean malware scan. Which risk remains? Pause now. Answer: a backdoor or harmful behaviour learned in the weights.

Question two. What does a SOC two type two report add over type one? Pause now. Answer: testing of whether controls operated effectively over a period, not only their design at one date.

Question three. Why should an AI bill of materials include hardware? Pause now. Answer: so you can trace which AI systems a firmware or accelerator advisory affects.

Question four. Name the five stages of the third-party life cycle. Pause now. Answer: planning, due diligence and selection, contract negotiation, ongoing monitoring, and termination.

That's the end of bonus episode nine.
