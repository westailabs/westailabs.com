---
layout: research
category: "Perspectives"
title: "Who Is Responsible for AI Output?"
date: 2026-12-27
last_updated: 2026-12-27
tags: [accountability, governance, approvals, ai-output]
excerpt: "An AI model cannot be sued, disciplined, or embarrassed. Responsibility lands in three layers: the vendor that makes the claims, the company that sets the controls, and the person who puts their name on the work."
status: published
published: true
permalink: /research/who-is-responsible-for-ai-output/
---

An AI model cannot be sued, disciplined, or embarrassed. Responsibility lands in three layers: the vendor that makes the claims, the company that sets the controls, and the person who puts their name on the work.

*Draft by Jason West · West AI Labs · December 2026*

---

When an AI tool gets something wrong in public, the argument usually starts with the model. Did it hallucinate? Was it poorly trained? Should the vendor have caught it?

Those are fair engineering questions. They are the wrong accountability questions.

A model is software. It cannot be sued, lose its job, or sit across from a client and explain why a number was wrong. When AI output causes real damage, the bill goes to people and organizations. The useful question is not whether the model is to blame, but how responsibility divides across the people around it.

In practice, accountability lands in three layers.

## Layer one: the person who approves, pastes, or shares it

If you copy an AI draft into an email, a ticket, a brief, or a change plan and send it out, your name is on it. The tool did the typing. You vouched for the result.

Courts have not needed new AI laws to reach that conclusion. In *Mata v. Avianca, Inc.* (S.D.N.Y. 2023), two New York lawyers and their firm filed a federal brief containing six nonexistent judicial opinions fabricated by ChatGPT, complete with fake citations and quotes. When one of the lawyers asked the chatbot whether the cases were real, it assured him they were and could be found on Westlaw and LexisNexis.

On June 22, 2023, Judge P. Kevin Castel sanctioned the lawyers and their firm under Rule 11 with a $5,000 penalty and ordered them to mail letters attaching the sanctions order to their client and to each judge falsely named as an author. The court did not punish the use of AI itself. It sanctioned the lawyers for abandoning their responsibilities—submitting fake authorities and continuing to stand by them after the court questioned whether the cases existed.

That principle applies well beyond law. In enterprise IT, finance, or any office that ships written work, pasting unverified output is no different from sending a colleague's rough notes without reading them. Speed does not transfer ownership.

## Layer two: the organization that deploys the system

Sometimes no individual employee pastes the answer. The company puts an AI system in front of customers or wires it into an operational workflow. When that system invents a policy or makes a bad call, the organization owns it.

In *Moffatt v. Air Canada* (2024 BCCRT 149), a passenger booking travel after his grandmother's death asked Air Canada's website chatbot about bereavement fares. The chatbot told him he could buy a full-price ticket and apply for a retroactive refund within 90 days. Air Canada's actual policy did not allow retroactive applications.

Air Canada argued before the British Columbia Civil Resolution Tribunal that it was not responsible for what its chatbot said, effectively treating it as a separate entity. On February 14, 2024, Tribunal Member Christopher C. Rivers rejected that defense and held Air Canada liable for negligent misrepresentation, awarding C$812.02 in damages, interest, and fees. The airline was responsible for all information on its website, static page or chatbot, and had not taken reasonable care to ensure the chatbot was accurate.

That was a small-claims tribunal decision, not binding precedent everywhere, and none of this is legal advice. The operational lesson still holds: software between your company and your customer is not a liability shield. Deploy a system without grounding and guardrails, and you own the failure.

## Layer three: the vendor that builds and markets it

Vendors are not off the hook either. Responsibility starts with what a vendor claims a system can do, how honestly it states the limits, and what controls it builds into the product.

Regulators have started writing that split into law. The European Union's AI Act (Regulation (EU) 2024/1689) divides duties for high-risk systems between the **provider** (who develops and places the system on the market) and the **deployer** (who uses it in operation).

Under Article 16, providers carry the design and compliance duties: meeting technical and risk-management requirements, keeping documentation and quality systems, running conformity assessments, and supplying clear instructions for use. Under Article 26, deployers carry the operational duties: following those instructions, assigning oversight to people with the competence, training, authority, and support to do it, monitoring operation, and keeping logs.

You do not need to operate in Europe to see the logic. Vendors own honest claims and safe defaults. Deploying organizations own the controls around the tool. The person at the keyboard owns what goes out under their name.

## The counterpoint: approval fatigue breaks the last layer

Here is the honest objection to putting final responsibility on the reviewer: if a company expects one person to approve 200 AI outputs a day, that person is not reviewing anything. They are rubber-stamping.

Anyone who has worked in enterprise IT has seen alert fatigue and change-ticket fatigue up close. When a queue moves faster than a person can read, "a person approves it" becomes theater. The reviewer clicks yes to keep work moving, and the company keeps a name on file to blame when something breaks.

In that setup, responsibility shifts back up the stack. If leadership designs a workflow that makes real inspection impossible—or buys a tool marketed as autonomous and bolts a token sign-off screen onto the end—the failure belongs to the system design as much as to the person who clicked approve.

The fix is not removing people from the decision. It is designing approvals so someone who knows the work can actually read what they are signing off on:

- **Fewer gates, higher stakes.** Save approval gates for actions that leave the building, touch live systems, or commit money or policy.
- **Batch approvals into one review list.** Group pending actions into a single queue with clear scope, diffs, and rollback notes so each item gets a real look instead of twenty pop-up interruptions an hour.
- **Make the AI follow the team's existing process.** No parallel shadow workflow. If a change normally needs a ticket, a peer check, or a staged rollout, the AI's draft goes through the same path.

## How I run this in practice

Running a crew of AI agents on hardware I own, the boundary is simple: the AI reads, investigates, and drafts. Nothing changes in a live environment, and nothing goes out to another person, until I review and approve it.

I batch those approval gates into one list instead of letting agents pepper me with one-off prompts all day. When proposed changes sit together with exact scopes, I can inspect each one properly, reject what looks thin, and approve what holds up.

The rule I come back to is short:

**The AI writes the plan. I run the change.**

Models will keep getting faster and more fluent, which makes fluent mistakes easier to miss, not easier to excuse. Build the controls, keep the review queue small enough to read, and never ship an output you would not put your own name on.

---

*Jason West is an AI Platform Engineer and the founder of West AI Labs in Springfield, Missouri.*

## Sources

- *Mata v. Avianca, Inc.*, 678 F. Supp. 3d 443 (S.D.N.Y. 2023), No. 22-cv-1461 (PKC), Opinion and Order on Sanctions (Judge P. Kevin Castel, June 22, 2023): [Justia Court Opinion PDF](https://cases.justia.com/static/pdf-js/web/?file=/federal/district-courts/new-york/nysdce/1:2022cv01461/575368/54/0.pdf?ts=1687525481)
- *Moffatt v. Air Canada*, 2024 BCCRT 149 (Civil Resolution Tribunal of British Columbia, February 14, 2024): [CanLII Decision](https://www.canlii.org/en/bc/bccrt/doc/2024/2024bccrt149/2024bccrt149.html)
- European Commission AI Act Service Desk, *Article 16: Obligations of providers of high-risk AI systems* (Regulation (EU) 2024/1689): [EU AI Act Article 16](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-16)
- European Commission AI Act Service Desk, *Article 26: Obligations of deployers of high-risk AI systems* (Regulation (EU) 2024/1689): [EU AI Act Article 26](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-26)
