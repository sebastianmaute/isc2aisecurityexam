# Bonus episode 5: MCP, zero trust, model risk and accountability frameworks

Welcome to bonus episode five. This episode adds topics from a second set of references, the reading list in the Cloud Security Alliance's prep kit for its own AI safety certificate. We cover five things: the Model Context Protocol and its security pitfalls, zero trust as NIST defines it, how to document model risk, three accountability frameworks from the United States, and a handful of concepts that often appear in AI exam questions.

Part one, the Model Context Protocol, or MCP. The exam outline names it in domain four. MCP is an open standard for connecting AI applications to external systems. There are three participants. The host is the AI application, such as a coding assistant. The host creates one client for each server it connects to, and each client keeps a dedicated connection. The server is the program that provides context. It can run locally or remotely.

MCP has two layers. The data layer uses JSON-RPC two point oh and defines discovery and the primitives. The transport layer handles connections and authorisation. There are two transports. Standard input and output, called stdio, connects local processes on the same machine. Streamable HTTP connects to remote servers, and here MCP recommends OAuth to obtain tokens.

Servers expose three primitives. Tools are functions the AI can execute, such as API calls or database queries. Resources are data that gives context, such as file contents. Prompts are reusable templates. On the client side, elicitation lets a server ask the user for more information or for confirmation.

Now the security pitfalls, taken from MCP's own security best practices. Token passthrough is an anti-pattern. A server accepts a token that was not issued to it, and forwards it to a downstream API. That bypasses controls tied to the token's audience, breaks the audit trail, and creates a confused deputy. The rule is simple: an MCP server must not accept tokens that were not explicitly issued for it. If you know OAuth, this is audience validation.

The confused deputy attack targets MCP proxy servers that use one static client ID towards a third-party authorisation server. If that server sets a consent cookie, an attacker can register a client with a malicious redirect address, send the user a link, and receive the authorisation code without the user ever seeing a consent screen. The fix is per-client consent at the MCP server, exact matching of redirect addresses, and a single-use, validated state parameter.

Server-side request forgery is the next risk. A malicious server returns OAuth addresses that point inside your network, for example to the cloud metadata service. Defend by enforcing HTTPS, blocking private and link-local address ranges, validating redirects, and routing requests through an egress proxy.

Three more. Scope minimisation: start with minimal scopes and step up only when a privileged operation needs it. Avoid wildcard scopes, because a stolen broad token has a large blast radius. Local server compromise: before a client launches a local server through one-click setup, it must show the exact command and get explicit consent, and it should run the server in a sandbox. And state handle hijacking: MCP is stateless, so servers pass handles such as workflow IDs. Never treat possession of a handle as authentication. Bind it to the verified user.

Part two, zero trust. NIST Special Publication eight hundred dash two oh seven, from twenty twenty, defines seven tenets. All data sources and computing services are resources. All communication is secured, whatever the network location. Access is granted per session, with least privilege. Access is decided by dynamic policy, using identity, the state of the asset, and behavioural and environmental attributes. The organisation monitors the integrity and security posture of every asset, and trusts none by default. Authentication and authorisation are dynamic and strictly enforced before access. And the organisation collects as much information as it can to improve its security posture.

Three logical components make decisions. The policy engine decides to grant, deny or revoke access. The policy administrator opens or closes the path and issues session credentials. The policy enforcement point enables, monitors and terminates the connection. For an AI inference service, the zero trust answer is dynamic, per-session policy that checks identity, context and risk before access, never a static API key that never expires.

The Cloud Security Alliance adds the term shadow access: unintended, unauthorised access to systems and data. AI makes it worse, because models and agents reach data through new paths that existing access reviews do not see.

Part three, model risk and documentation. The Cloud Security Alliance's AI model risk management framework rests on four pillars. Model cards describe a model's purpose, training data, capabilities, limitations and performance. Data sheets describe the dataset: how it was created, what it contains, and its biases. Risk cards list each risk with its impact, severity, likelihood and mitigation. Scenario planning explores how the model might be misused or fail. The four form a loop: scenario results update the risk cards and the model cards.

Datasheets for datasets, by Timnit Gebru and colleagues, group their questions into seven sections: motivation, composition, collection process, preprocessing with cleaning and labelling, uses, distribution, and maintenance. A useful exam angle: if a regulator asks for proof that sensitive features were removed before training, the evidence comes from metadata management with sensitive-field tagging and lineage records.

The Alliance's machine learning operations overview describes four stages: design, model development, operations, and continuous feedback. MLSecOps embeds security across all of them. And its paper on core security responsibilities covers data protection, model security and vulnerability management, assigning roles with a RACI matrix: responsible, accountable, consulted and informed.

Part four, three accountability frameworks. The United States Government Accountability Office published an AI accountability framework in twenty twenty-one with four principles: governance, data, performance and monitoring. The Department of Homeland Security's twenty twenty-four framework for AI in critical infrastructure names five roles: cloud and compute providers, AI developers, critical infrastructure owners and operators, civil society, and the public sector. It defines five areas of responsibility: secure environments, responsible model and system design, data governance, safe and secure deployment, and monitoring performance and impact. And the New York financial regulator, in October twenty twenty-four, named four AI cyber risks: AI-enabled social engineering including deepfakes, AI-enhanced attacks, exposure of nonpublic information, and third-party dependencies. It advises against multi-factor methods based on SMS, voice or video, because deepfakes can defeat them.

One standards note. ISO/IEC twenty-three eight ninety-four gives guidance on AI risk management and is not certifiable. ISO/IEC forty-two thousand and one is the certifiable management system. Do not mix them up.

Part five, quick concepts. Discriminative models separate classes; generative models create new data. In attention, the query is what a token looks for, the key is what a token offers, and the value is the content returned. Transformers train faster than recurrent networks because they process tokens in parallel. Prediction drift means the model's outputs shift compared with history. Catastrophic forgetting means a retrained model loses earlier knowledge. Federated learning trains a shared model without centralising raw data. And individual fairness treats similar people similarly, while group fairness balances outcomes across groups.

Time for recall. Pause after each question.

Question one. Name the three MCP server primitives. Pause now. Answer: tools, resources and prompts.

Question two. An MCP server forwards a user's token, issued for another service, to a downstream API. What is this anti-pattern? Pause now. Answer: token passthrough.

Question three. Which zero trust component decides whether access is granted? Pause now. Answer: the policy engine.

Question four. Name the four pillars of the CSA model risk management framework. Pause now. Answer: model cards, data sheets, risk cards and scenario planning.

Question five. Is ISO/IEC twenty-three eight ninety-four certifiable? Pause now. Answer: no. It is guidance. ISO/IEC forty-two thousand and one is the certifiable standard.

That's the end of bonus episode five.
