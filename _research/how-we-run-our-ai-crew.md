---
layout: research
category: "Perspectives"
title: "How We Run Our AI Crew"
date: 2026-11-29
last_updated: 2026-11-29
tags: [agents, grok-bot, operations, approvals, practice]
description: "We run a supervised crew of Grok Bots the way the public guides recommend: one primary Bot at the center, specialists for lasting jobs, and human approval before anything irreversible. Here is how that works in practice, and the few principles we add of our own."
excerpt: "We run a supervised crew of Grok Bots the way the public guides recommend: one primary Bot at the center, specialists for lasting jobs, and human approval before anything irreversible. Here is how that works in practice, and the few principles we add of our own."
status: published
permalink: /research/how-we-run-our-ai-crew/
---

*We run a supervised crew of Grok Bots. The shape of that crew comes from the public Grok Bot guides. The few things we add are principles, not a private playbook.*

West AI Labs does its day-to-day work with a small, supervised crew of AI agents on [Grok Bot](https://docs.x.ai/grok-bot/overview). We follow the [publicly recommended practices](https://docs.x.ai/grok-bot/how-grok-bot-works) in the official Grok Bot documentation from SpaceXSI, and we add a few of our own: tighter approval gates, a second pair of eyes on consequential work, scripted and repeatable jobs, a local-first rule for sensitive client data, and spend caps.

This is how that looks in practice. It is not a setup guide, and it leaves out the internals of our shop.

## One primary Bot, and specialists for lasting jobs

The official guidance is to [start new work in a primary Bot](https://docs.x.ai/grok-bot/how-grok-bot-works), and to give a job its own Bot when that job has its own sources, schedule, or approval needs. We do that.

Our primary Bot is the Chief of Staff layer: the single point of contact, the router, and the holder of the gates. Incoming work is logged on one board, with an owner, a status, and the approvals it must clear. The hub breaks a request into steps and assigns each step to the specialist that already owns that kind of work. Specialists report back to the hub, not to each other, so there is one source of truth and one audit point.

The specialists are roles, not a bench of generalists. Research, code review, writing, scheduled jobs, security review, and day-to-day operations each have a long-lived owner. We reuse an existing specialist before we consider a new one, and we do not create a new Bot without explicit approval. We also keep any one effort small enough that accountability stays clear.

## Ask first, then go only as far as the yes

Grok Bot's [approvals, security, and privacy guidance](https://docs.x.ai/grok-bot/approvals-security-and-privacy) is to set a boundary in the request, keep Auto Review on, and add narrow "Ask first" rules for sending, publishing, deleting, payments, and production changes. We follow that, and we tighten it in a few places.

Reversible work that stays inside standing rules can proceed and is logged. External, irreversible, or sensitive steps — publishing, sending a message, changing a live environment, merging work that will ship — wait for an explicit yes. The request names an exact scope and a way to undo the change. An approval covers only what was named. A nod, a reaction, or a vague "looks good" is not an approval.

The official docs are also clear that an approval controls the proposed action and does not reverse work already done. That is why we ask before the irreversible step, not after, and why we verify the result against what was approved.

## One owner per step, with the handoff on the record

In group work, the [public guidance](https://docs.x.ai/grok-bot/chat-and-collaboration) is to make one Bot responsible for each step. We extend that into a simple rule for any work that passes between specialists: the board records the trigger that releases the next step, and it names the next owner. When the last gate clears, that owner starts right away.

Missed or stalled work gets a short look back. If a rule needs to change, that change goes through the same approval process as any other change.

## Lasting rules, treated like production changes

The docs recommend [asking a Bot to remember rules that last](https://docs.x.ai/grok-bot/bots), putting the details of a single task in the message, and backing safety boundaries with approvals and Auto Review rather than memory alone. We do that, and we add a review step of our own.

The identity, responsibilities, and standing rules of every Bot live in a version-controlled store. A proposed change is reviewed for conflicts, approved by the designated human, and tagged so any later behavior can be traced to the rules that were in force at the time. We also review those rules against recent work on a regular cadence, and we propose improvements the same way.

Memory is not a source of truth. For numbers and other facts that change, we ask the Bot to look them up in the current source, as the [public guides recommend](https://docs.x.ai/grok-bot/how-grok-bot-works).

## Do it once, then make it repeatable

The official practice is to [get a task working once, save it as a skill, and only then turn it into a routine](https://docs.x.ai/grok-bot/skills-routines-and-automations) that runs on a schedule or when something happens. We treat that as a default, not an exception. Recurring work should be scripted, testable, and safe to rerun, with the same approval boundaries written into the skill.

## Sensitive data stays close; reasoning is supervised

Our data rule is simple. Sensitive client data stays on hardware the client owns. General reasoning uses a commercial model, and it runs under the same approval gates as any other consequential step. We do not treat a model reply as finished work until the Chief of Staff layer has checked it.

The crew works in a common, centrally governed workspace, which matches the official reminder to [treat the shared computer as available to every Bot](https://docs.x.ai/grok-bot/approvals-security-and-privacy). Access is governed in one place, not scattered.

We also cap spend on metered work. A job that would exceed its cap stops and asks, rather than running on.

## What we add, in plain terms

Most of the shape above is already in the public Grok Bot guides: a primary Bot, specialists for lasting jobs, Ask first rules, Auto Review, one owner per step, skills and routines, and a shared workspace under central control.

The tweaks we add are principles, not a private configuration:

- **Approval gates.** Irreversible work needs an exact scope, a rollback, and a clear yes. A reaction is not a yes.
- **A second pair of eyes.** Consequential changes get an independent review before they ship.
- **Scripted, repeatable work.** If we will do it again, we write it down, test it, and run it the same way.
- **Local-first for sensitive data.** Client-sensitive material stays on hardware the client owns.
- **Spend caps.** Metered work has a ceiling, and the ceiling is enforced before the call, not after the bill.

## The result

New work flows through the same hub and the same board, so coordination does not have to grow with volume. Every action ties to an owner, a record, an approval where one was required, and the rules that were in force. Human attention stays at the gates, not on every keystroke.

For clients, that is the point: AI-driven operations that move quickly, stay predictable, and can be audited end to end.

## Sources

The practices above are drawn from the public Grok Bot documentation from SpaceXSI:

- [Grok Bot overview](https://docs.x.ai/grok-bot/overview)
- [How Grok Bot works](https://docs.x.ai/grok-bot/how-grok-bot-works), including the published best practices
- [Approvals, security, and privacy](https://docs.x.ai/grok-bot/approvals-security-and-privacy)
- [Create and manage Bots](https://docs.x.ai/grok-bot/bots)
- [Skills and routines](https://docs.x.ai/grok-bot/skills-routines-and-automations)
- [Message and collaborate](https://docs.x.ai/grok-bot/chat-and-collaboration)
