# Bonus episode 8: Measuring models and people

Welcome to bonus episode eight. Many exam scenarios hide a measurement question: is the model good enough, is it fair, can anyone explain it, and are the humans around it really in control? This episode gives you the tools to answer them.

Part one, model metrics. Take a security operations centre whose detection model flags four hundred logins a day. Analysts find that three hundred and ninety-two are harmless. Only eight of four hundred are real, so precision is two percent. Low precision means alert fatigue, and analysts start ignoring the tool. Now take a fraud model whose flags are almost always right, yet losses keep rising. Its precision is high, but its recall is low: recall is the share of real fraud it catches, and the losses come from what it misses. Accuracy alone hides both problems when real cases are rare. And calibration asks whether confidence is honest. A model that says ninety-five percent but is right only seventy percent of the time misleads every threshold and every reviewer who trusts its score.

When labels arrive late, for example fraud confirmed after sixty days, watch proxies in real time: shifts in the input distributions and in the scores the model produces, compared with a baseline. And when inputs look the same but accuracy slowly falls, suspect concept drift: what counts as the right answer has changed.

Part two, fairness. Three criteria come up often. Demographic parity asks whether groups receive positive decisions at the same rate. Equal opportunity, defined by Hardt, Price and Srebro in twenty sixteen, asks whether qualified people in each group are accepted at the same rate, which means equal true positive rates. Calibration across groups asks whether a given score means the same risk for everyone. When base rates differ between groups, these criteria generally cannot all hold at once. Choosing one is a value decision, so document it.

Two traps. First, removing a protected attribute such as ethnicity does not remove bias. Postcode, name or purchase history can act as proxies. Test outcomes instead. Second, to test outcomes you may need to keep the protected attribute, securely and for that purpose only. Without it, you cannot measure whether a group is disadvantaged.

Privacy can interact with fairness too. Bagdasaryan and colleagues showed in twenty nineteen that training with differential privacy lowers accuracy much more for under-represented groups. So a privacy control can make an already unfair model more unfair, and both must be tested together.

Part three, explanations. A global explanation describes how the model behaves overall, such as which features matter most. A local explanation covers one decision. For a rejected applicant, the most useful local explanation is often a counterfactual: what would have had to be different for a yes. For images, saliency maps such as Grad-CAM show which regions drove a prediction. They can reveal shortcuts, such as a model that recognises a hospital's watermark instead of the disease. But saliency maps can be unstable, so treat them as evidence to check, not as proof.

Part four, humans in the loop. Under the EU AI Act, people who oversee a high-risk system must be able to understand its capabilities and limits, monitor it, stay aware of automation bias, interpret its output correctly, decide not to use it or override it, and stop it safely. Ask whether oversight is real. Reviewers who approve each case in four seconds and never overturn one are rubber-stamping. Oversight needs time, information, competence and the authority to disagree. Two tests give direct evidence. In a planted-error test, you insert known errors and see whether reviewers catch them. In a blind review, reviewers decide without seeing the model's recommendation, and you compare the results.

Part five, measuring training. Course completion is the weakest metric: it shows attendance, not learning or behaviour. Measure behaviour instead, for example data loss prevention events or practical tests. When a metric becomes a target, people optimise the number, which is Goodhart's law. If incident reports rise after a campaign, that is often good news: people recognise and report more. Watch severity over time before you conclude anything. And when people are trained but still fail because they have two minutes per case, the gap is structural. More training will not fix it; the process must change.

Time for recall. Pause after each question.

Question one. A fraud model's flags are almost always correct, but losses keep rising. Which metric is low? Pause now. Answer: recall.

Question two. Qualified women are rejected more often than qualified men. Which fairness criterion is violated? Pause now. Answer: equal opportunity, meaning equal true positive rates.

Question three. Which test gives the most direct evidence that reviewers really check AI outputs? Pause now. Answer: a planted-error test.

Question four. Ninety-eight percent of staff completed AI training, but data still goes into public chatbots. What does this show? Pause now. Answer: completion does not measure behaviour.

That's the end of bonus episode eight.
