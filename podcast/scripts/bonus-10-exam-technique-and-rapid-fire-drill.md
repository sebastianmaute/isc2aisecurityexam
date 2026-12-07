# Bonus episode 10: Exam technique and rapid-fire drill

Welcome to the last bonus episode. The first half is exam technique. It is study advice, not an ISC2 rule, so take what works for you. The second half is a rapid-fire drill of twenty-five questions across all six domains.

Start with the clock. One hundred and sixty questions in three hours gives you about sixty-seven seconds each. The exam is linear, so you cannot flag a question and return. Decide, commit, move on. If a question stalls you, eliminate what you can, pick the best remaining answer, and let it go.

Next, read the qualifier. Questions that ask for the best, first or most appropriate action often have several answers that are true. Only one fits the qualifier. First usually points to what must happen before anything else: contain active harm, preserve evidence, or build the inventory you cannot govern without. Best usually points to the control that works at the right layer, at the root cause, with the least side effects.

Four patterns help you eliminate. One: a control in the wrong place. A sentence in a system prompt is never the answer when the question asks for a reliable control. Enforcement belongs in code, permissions and the tool layer. Two: law versus guidance versus standard. The EU AI Act and the GDPR are binding law. The NIST frameworks are voluntary guidance. ISO forty-two thousand and one is a certifiable standard. Answers that mix these up are wrong. Three: limitation versus vulnerability. A hallucination or a wrong fact is a model limitation until someone can use it to breach a security property. Four: absolute words. Always, never and fully are rarely right about probabilistic systems.

Finally, translate the scenario into a domain. Ask yourself whether the question is about governance, data, architecture, operations or testing. That often tells you which kind of answer the examiner wants: a policy, a technical control, a response step or a test.

Now the drill. Answer each question out loud before the answer comes. Pause after each one.

One. Which NIST AI RMF function is cross-cutting? Pause now. Answer: Govern.

Two. Prompt injection or jailbreak: an attacker hides instructions in a document the assistant summarises. Pause now. Answer: indirect prompt injection.

Three. An attacker queries an API thousands of times and trains a copy of the model. Which attack? Pause now. Answer: model extraction.

Four. Which data protection principle does a request for full customer histories, just in case, violate? Pause now. Answer: data minimisation, together with purpose limitation.

Five. Is pseudonymised data personal data under the GDPR? Pause now. Answer: yes.

Six. Which ISO 42001 activity has no direct equivalent in ISO 27001? Pause now. Answer: the AI system impact assessment.

Seven. What are the two factors for an AI risk tier in the outline? Pause now. Answer: human impact and technical complexity.

Eight. Where must authorisation for an agent's actions be enforced? Pause now. Answer: outside the model, at the tool or API layer.

Nine. A token issued for a calendar API is accepted by the payroll API. Which token property is missing? Pause now. Answer: audience restriction.

Ten. An agent needs write access only during a nightly import. How should it be granted? Pause now. Answer: just-in-time access that expires after the job.

Eleven. Name the three root causes of excessive agency. Pause now. Answer: excessive functionality, permissions and autonomy.

Twelve. Which control best limits resource-exhaustion attacks on an inference endpoint? Pause now. Answer: rate limiting and compute throttling.

Thirteen. Evidence or rollback first, when no one is being harmed right now? Pause now. Answer: preserve the evidence first.

Fourteen. What must a remediated model pass before it returns to production? Pause now. Answer: safety regression testing.

Fifteen. A circuit breaker or a kill switch: which one trips automatically at a threshold? Pause now. Answer: the circuit breaker.

Sixteen. Poisoned documents were removed from a knowledge base, but bad answers continue. What was missed? Pause now. Answer: their embeddings and caches.

Seventeen. Which OWASP LLM entry covers model output inserted directly into a SQL query? Pause now. Answer: number five, improper output handling.

Eighteen. Which OWASP LLM entry covers model extraction in the twenty twenty-five list? Pause now. Answer: number ten, unbounded consumption.

Nineteen. Name the two AI-specific MITRE ATLAS tactics. Pause now. Answer: AI model access and AI attack adaptation.

Twenty. Which MAESTRO layer covers vector stores and RAG pipelines? Pause now. Answer: layer two, data operations.

Twenty-one. Why report a success rate for an AI red-team finding? Pause now. Answer: outputs are non-deterministic, so one run proves nothing either way.

Twenty-two. A canary or blue-green release: which one moves a small share of traffic first? Pause now. Answer: a canary release.

Twenty-three. A vendor's SOC two report covers its billing platform, but you will use its model hosting. What does the report tell you about that service? Pause now. Answer: nothing directly. The service is outside its scope.

Twenty-four. Which EU AI Act tier applies to an AI system that ranks job applicants? Pause now. Answer: high-risk, under the employment area in annex three.

Twenty-five. A caller sounds exactly like your chief financial officer and asks for an urgent transfer. What do you do first? Pause now. Answer: verify through a known, separate channel before acting.

That completes the bonus episodes and the course. Replay the episodes where you missed the most questions, use the trainer's weak-spot mode for the rest, and good luck with the exam.
