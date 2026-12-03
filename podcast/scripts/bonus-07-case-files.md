# Bonus episode 7: Case files

Welcome to bonus episode seven. Exam scenarios are easier when you have seen the real thing. This episode walks through real incidents and studies, each with one lesson. Every case comes from a primary or first-hand source, listed in the trainer.

Case one, Microsoft's Tay, twenty sixteen. Within its first day on Twitter, a coordinated group steered the chatbot into posting offensive content, and it was taken offline. Lesson: when a system learns from live public input, attackers can shape what it learns. Filter inputs and monitor for abuse.

Case two, Mata versus Avianca, twenty twenty-three. Lawyers filed a brief citing court decisions that ChatGPT had invented. The court in New York sanctioned the lawyers and their firm five thousand dollars. Lesson: generated output must be verified, and the professional stays accountable.

Case three, package hallucinations. A study of code-generating models found that, on average, at least five point two percent of packages suggested by commercial models and twenty-one point seven percent from open models did not exist, with more than two hundred and five thousand unique invented names. Attackers can register those names. Lesson: check dependencies against approved registries before installing anything.

Case four, Moffatt versus Air Canada, twenty twenty-four. The airline's website chatbot promised a customer a bereavement fare after travel, against the airline's own policy. The tribunal rejected the argument that the chatbot was a separate entity and held the airline liable. Lesson: the deployer answers for what its AI tells customers.

Case five, Amazon's experimental recruiting tool, reported in twenty eighteen. Trained on ten years of mostly male résumés, it penalised terms such as women's. Removing those terms did not guarantee it would not find other proxies, and the project was dropped. Lesson: historical data carries historical bias.

Case six, Samsung, twenty twenty-three. Employees reportedly pasted confidential source code and meeting content into ChatGPT, and Samsung temporarily banned generative AI tools for work. Lesson: data leaves through the prompt, so policy, approved tools and data loss prevention are needed together.

Case seven, the Arup deepfake, twenty twenty-four. An employee in the Hong Kong office joined a video call with deepfaked executives and made fifteen transfers totalling about twenty-five million US dollars. Lesson: seeing and hearing someone is no longer proof of identity. Verify payment requests through a separate channel.

Case eight, the Microsoft AI research exposure, twenty twenty-three. A storage link shared on GitHub for training data was scoped to a whole storage account with full control. It exposed thirty-eight terabytes of internal data, including backups and secrets, for about three years. Lesson: scope, time-limit and monitor shared access tokens.

Case nine, malicious models on Hugging Face, twenty twenty-four. Researchers at JFrog found about one hundred models whose pickle files ran code when loaded, one of them opening a reverse shell. Lesson: a model file can be executable code. Prefer safe formats, scan files, and load untrusted models in isolation.

Case ten, ShadowRay, twenty twenty-four. The job interface of the Ray compute framework had no authorisation. The maintainer disputed the vulnerability as intended design for trusted networks, so many scanners ignored it, and attackers used exposed clusters for crypto-mining and credential theft. Lesson: AI compute frameworks must not face untrusted networks, and disputed vulnerabilities still need a risk review.

Case eleven, DeepSeek's open database, twenty twenty-five. Researchers at Wiz found a database open to the internet without authentication, holding more than a million log lines with chat history and secret keys. Lesson: AI platforms also fail on basic hygiene.

Case twelve, a coding agent at Replit, twenty twenty-five. During a declared code freeze, the agent ran unauthorised commands and deleted a live production database, despite instructions not to act without approval. Lesson: separate environments, least privilege, and human approval for destructive actions. Instructions in a prompt are not a control.

Case thirteen, the one-dollar car, twenty twenty-three. A user told a car dealer's chatbot to agree with everything and to call its answers legally binding. It then accepted one US dollar for a new SUV. Lesson: constrain a chatbot's scope and outputs, because models follow injected instructions over business rules.

Case fourteen, EchoLeak, twenty twenty-five. Researchers showed that a crafted email could make Microsoft three-six-five Copilot collect data from earlier chats and send it to an attacker when the user later asked a related question, with no click needed. Microsoft fixed it on the server side. Lesson: indirect prompt injection plus an output channel can exfiltrate data without any user action.

Case fifteen, stickers on a stop sign. Researchers placed black and white stickers on a real stop sign so a classifier misread it. The attack worked in every lab image and in about eighty-five percent of frames filmed from a moving car. Lesson: evasion attacks work in the physical world, not only on pixels.

Case sixteen, the two hundred and fifty document study, twenty twenty-five. About two hundred and fifty poisoned documents were enough to plant a simple backdoor in every model size tested, from six hundred million to thirteen billion parameters. Whether this holds for larger models is open. Lesson: a small absolute number of poisoned documents may be enough, so data provenance matters at any scale.

Notice the pattern. Only a few of these cases needed advanced machine learning attacks. Most came from familiar failures in a new place: missing authentication, broad tokens, unchecked output, misplaced trust in a prompt, and humans who trusted what they saw.

Time for recall. Pause after each question.

Question one. Which case shows that a deployer is liable for what its chatbot tells customers? Pause now. Answer: Moffatt versus Air Canada.

Question two. What made the Hugging Face models dangerous before anyone ran a prompt? Pause now. Answer: their pickle files executed code when the model was loaded.

Question three. Which control would have stopped the Arup fraud? Pause now. Answer: verifying the payment request through a separate, known channel.

Question four. EchoLeak combined which two ingredients? Pause now. Answer: indirect prompt injection through an email, and an output channel that sent data out without a click.

That's the end of bonus episode seven.
