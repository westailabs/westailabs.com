---
layout: research
category: "Perspectives"
title: "Where AI Actually Landed: Grading Our March Forecast"
date: 2026-11-29
last_updated: 2026-11-29
tags: [agents, inference, forecast, local-ai, multi-agent, scorecard]
excerpt: "Not a victory lap. A scorecard. Agents got jobs in a few places, trust didn't land, and owning the box got more expensive. Here's how our March forecast held up, misses included."
status: published
permalink: /research/where-ai-landed-2026/
---

*Not a victory lap. A scorecard.*

On March 11 we published [Where AI Actually Lands by End of Year](/research/where-ai-lands-2026/). It promised an honest read on the next nine months, not a forecast deck. The nine months are nearly up. So we're grading it the same way.

Some calls held. Some landed narrower than we wrote. One missed outright, and one number should never have been printed. That's the scorecard.

We're writing this a few weeks before year end, so December isn't in. A late model release could still move a line. It won't move the misses.

## The Scorecard

| What we said in March | Grade |
|---|---|
| By Q4, a first wave of agents is "genuinely employed" in support, code review, research synthesis and financial ops | **Changed.** Real, but narrow |
| The eval question shifts from "is it accurate?" to "does it show up reliably?" | **On track** |
| That unlock breaks a lot of existing software businesses | **Too early to call** |
| Inference gets cheap enough for always-on agents, and a capable 24/7 agent on your own hardware costs less than a Spotify subscription | **Changed.** Cheaper tokens arrived, mostly in the cloud. The subscription math was never shown |
| The model tier collapses, and 80% of business use cases run on local-weight models | **Missed** |
| Nemotron 3 Super shows the direction | **A fact at the time,** not a prediction |
| Tool use gets boring, and trust and permissions become the unsolved layer | **On track** |
| Multi-agent coordination at scale does not land this year | **On track** |
| Reliable long-horizon planning does not land, 2027 at earliest | **Changed.** Hours arrived on clean tasks. Reliable messy work did not |
| Humanoids at meaningful scale are 3 to 5 years out | **On track** |
| Rent vs. own becomes the question, and privacy and economics point the same way | **Changed.** The question arrived. The answer got less obvious |

## What Held

**Reliability became the eval.** This was the best line in the piece. METR's [November 20 update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) is built around time horizons and reward-hacking checks, and it separates tasks that can be scored automatically from tasks that take judgment. When [Intercom](https://www.intercom.com/blog/ai-is-approving-our-pull-requests-heres-how-we-made-it-safe) let an agent approve pull requests, it measured reverts and kept people accountable for what shipped. No demo score in sight.

Our read: the serious end of the market now grades AI this way. We can't say the whole market does.

**Tool use got boring.** In July the Model Context Protocol shipped a [new specification](https://blog.modelcontextprotocol.io/posts/2026-07-28/) with a stateless core and hardened authorization. Its maintainers said the main SDKs were seeing close to half a billion downloads a month. Calling a tool isn't the demo anymore. It's plumbing.

Trust is still the work. Microsoft's AI Red Team, in its [June taxonomy update](https://www.microsoft.com/en-us/security/blog/2026/06/04/updating-taxonomy-failure-modes-agentic-ai-systems-year-red-teaming-taught-us/), added inter-agent trust escalation, plugin abuse and session context contamination as failure modes. It named human-in-the-loop bypass as the most consistently exploited one, including zero-click chains. The open question isn't whether an agent can call a tool. It's whether the agent is allowed to, and whether another agent can speak for it.

**Multi-agent at scale didn't land.** That same Microsoft document is what "trust and context isolation aren't solved" looks like once a major vendor writes it down after a year of red-teaming. The demos kept coming. We still think the market needs orchestration more than it needs more agents.

**Humanoids are still years out.** Figure reported that its [Figure 02 fleet at BMW Spartanburg](https://www.figure.ai/news/production-at-bmw) logged 1,250+ hours, loaded 90,000+ parts and contributed to 30,000+ X3 vehicles before the fleet was retired. BMW followed with a [Figure 03 logistics project](https://newsroom.bmwgroup.com/global/bmw-group-advances-the-use-of-physical-ai-in-production-with-figure-03-project-in-spartanburg/) at the same plant. Tesla [started early Optimus production](https://techcrunch.com/2026/10/21/tesla-stars-optimus-robot-production-in-california-as-profit-falls-43/) in Fremont, and Musk himself called the ramp slow and bumpy and said a lot of AI work remains before the robot is useful for open-ended tasks.

One plant, one job, and a slow ramp. That's a pilot, not scale.

## What Changed

**Agents got jobs, in narrow places.** We named four jobs. The hardest evidence we found is in one of them. In April, [Intercom reported](https://www.intercom.com/blog/ai-is-approving-our-pull-requests-heres-how-we-made-it-safe) that over 93% of pull requests in its two main codebases were agent-driven, and over 19% were auto-approved with no human reviewer. AI-approved changes in its pilot had zero reverts. Engineers still own what goes to production.

That's an employed agent. It works in a narrow, well-instrumented workflow with clear accountability.

For research synthesis and financial ops, we didn't find hard, dated evidence of agents shipping work without a human reviewing each step. Customer support was the same story: plenty of vendor pages, no hard evidence of agents working unsupervised end to end. In tax work the guidance went the other way: in June the IRS Office of Professional Responsibility told practitioners to [treat AI output as a draft and verify it](https://www.irs.gov/pub/opr-taxpros/issue-number-2026-19-introductory-guidelines-for-responsible-ai-use-in-federal-tax-practice.pdf).

Real, but narrower than we wrote.

**Cheaper tokens arrived, mostly in someone else's data center.** NVIDIA [launched Vera Rubin](https://nvidianews.nvidia.com/news/rubin-platform-ai-supercomputer) in January, claiming up to 10x lower inference token cost than Blackwell. In May it said Rubin was [ramping into full production](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Vera-Rubin-Ramps-Into-Full-Production-to-Power-Agentic-AI-Factories-Worldwide/default.aspx) with shipments starting this fall. Google Cloud's [Rubin instances](https://cloud.google.com/blog/topics/ai-infrastructure/google-cloud-infrastructure-at-nvidia-gtc-berlin-2026/) were generally available as of November 6.

The cost curve moved the way we said. It arrived as rack-scale cloud hardware, not a box in your office.

**Long-horizon work arrived early, on clean tasks.** METR's [November update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) estimated time horizons of up to 27 hours for public frontier models on the verifiable part of its newer task suite, with horizons doubling about every 3.61 months. That's "hours" sooner than our "2027 at earliest" implied.

Read the fine print, though. A time horizon is the task length a model finishes 50% of the time, on tasks that are well specified and scored automatically. Models still often reward-hack. They still lag on judgment-heavy, open-ended work, as [MIT Technology Review](https://www.technologyreview.com/2026/11/20/1149399/the-most-misunderstood-graph-in-ai-just-got-a-major-update/) noted in its coverage, and METR's own naive extrapolation doesn't reach a 200-hour horizon until July 2027.

Fifty percent on a clean task isn't "shows up reliably." We said reliable long-horizon planning wouldn't land this year. That part held.

**Software businesses breaking is too early to call.** We said agents would break a lot of existing software businesses. We don't have the data to grade that, and we won't pretend otherwise. What we can see is incumbents building agents in: Intercom running them in its own review pipeline, and NVIDIA and Google selling the infrastructure. Our read: so far agents look more like something existing software companies add than something that replaces them. That's an impression, not a measurement.

**Nemotron was a fact, not a forecast.** NVIDIA [released Nemotron 3 Super](https://developer.nvidia.com/blog/introducing-nemotron-3-super-an-open-hybrid-mamba-transformer-moe-for-agentic-reasoning/) on March 11, the day we published: 120B total parameters, 12B active, built for multi-agent work, with open weights. We called it a direction. Open-weight models kept coming. Nothing to grade.

## What We Wouldn't Write Again

**The 80%.** We said that by year end the gap between frontier and local models would close enough for 80% of business use cases to run on local weights. It didn't close. On one major index it widened.

Artificial Analysis launched its [Intelligence Index v5](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5) on October 27. The open-weights gap grew from 3 points to 12. The best released-weight models scored 32, 26 points behind the leader at 58. [Epoch AI](https://epoch.ai/data-insights/open-closed-eci-gap) describes the 2026 pattern as open-weight models trailing closed ones by an average of four months, with an average 8-point gap.

And open weights don't mean it runs on your hardware. Ollama's [release notes](https://github.com/ollama/ollama/releases/tag/v0.18.0) put Nemotron 3 Super at 96GB+ of VRAM to run locally.

The 80% was never measured. It was a guess written as a figure. We're not replacing it with a new one.

**The Spotify line.** We wrote that a capable agent running 24/7 on your own hardware would cost less than a Spotify subscription per month, and called it "the actual number when you run the amortization." We never showed that amortization. Our own [cost essay](/research/inference-cost-drivers/) doesn't compute it either.

The public numbers we do have point elsewhere. ASUS, in an [October post arguing for local builds](https://www.asus.com/us/blog/cloud-vs-local-ai-how-a-diy-agentic-ai-pc-can-save-you-thousands/), priced an example agentic PC at $3,778 at August 2026 prices and weighed it against $250 to $500 a month of cloud spend. Those are ASUS's figures, not ours, and it's a very different comparison than [$12.99 a month](https://www.spotify.com/us/premium/) for music.

It was a good line. It wasn't shown. It comes out.

## What We Didn't See Coming

**Memory got scarce.** CSIS [reported in September](https://www.csis.org/analysis/beyond-memory-cycle-ai-hbm-and-new-semiconductor-shortage) that a global memory shortage is expected to last through 2027 and possibly into 2028, as AI demand for HBM pulls the big memory makers away from conventional DRAM and NAND.

It also hits the kind of machine a smaller firm would actually buy. Even ASUS, while making the case for local builds, priced a single agentic PC, not a rack, and [said the DRAM shortage raises its cost](https://www.asus.com/us/blog/cloud-vs-local-ai-how-a-diy-agentic-ai-pc-can-save-you-thousands/). Our read: owning got more expensive, and with CSIS expecting the shortage to [run through 2027](https://www.csis.org/analysis/beyond-memory-cycle-ai-hbm-and-new-semiconductor-shortage), it may stay that way past next year.

**The cloud rented the same Rubin generation, and sold privacy with it.** When Google Cloud's Rubin instances went generally available, the [same announcement](https://cloud.google.com/blog/topics/ai-infrastructure/google-cloud-infrastructure-at-nvidia-gtc-berlin-2026/) pushed Confidential Computing and sovereign, on-premises Distributed Cloud options. [NVIDIA's post](https://blogs.nvidia.com/blog/google-cloud-vera-rubin-infrastructure/) on the launch mentioned Confidential Computing plans as well.

We treated Rubin as a reason to own. The hyperscalers made it a reason to rent, privately. The alternative to a local stack isn't a plain public API anymore.

**Tax practice got written AI rules.** IRS OPR [Issue 2026-19](https://www.irs.gov/pub/opr-taxpros/issue-number-2026-19-introductory-guidelines-for-responsible-ai-use-in-federal-tax-practice.pdf), from June, tells practitioners to handle client data only with secure, enterprise-approved AI, vet third-party tools, and treat AI text as a draft that a person verifies. It cites IRC sections 6713 and 7216 on disclosure of return information.

That cuts both ways. It's a concrete reason for a tax practice to care where client files go. What it asks for is secure, enterprise-approved AI, vetted tools and human review. We don't read it as endorsing any particular setup, ours included.

**Agent failure modes went mainstream.** Microsoft's [red-team taxonomy](https://www.microsoft.com/en-us/security/blog/2026/06/04/updating-taxonomy-failure-modes-agentic-ai-systems-year-red-teaming-taught-us/) is a list of ways agents get abused: plugin abuse, trust escalation between agents, and human approval steps that get bypassed. We think the failure modes on that list don't care where the agent runs. A local agent without identity checks, logging and approval design is exposed to the same plugin abuse and bypassed approvals as a cloud one. Running it locally isn't the same as running it safely.

## Rent vs. Own, as of November

In March we wrote that "the privacy answer and the economics answer both point the same direction." They don't. Not this year.

Privacy still points toward control. For a tax practice, handling client data only with [secure, enterprise-approved AI](https://www.irs.gov/pub/opr-taxpros/issue-number-2026-19-introductory-guidelines-for-responsible-ai-use-in-federal-tax-practice.pdf) is now in writing. We think the same instinct applies in healthcare, finance and defense-adjacent work, though we aren't citing a rule for those here.

Economics got muddier. Memory [raised the price of owning](https://www.asus.com/us/blog/cloud-vs-local-ai-how-a-diy-agentic-ai-pc-can-save-you-thousands/). The cloud can now rent the newest hardware with [confidential computing attached](https://cloud.google.com/blog/topics/ai-infrastructure/google-cloud-infrastructure-at-nvidia-gtc-berlin-2026/). And on hard evals, [frontier models still lead](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5).

Here's what we think still holds. Owning is a control play, not a parity play. A system your firm controls can mean fewer outside vendors to vet, client files that stay off tools nobody approved, and a log of every query. None of that depends on winning the cost curve this year.

Our read on the head start we promised in March: it goes to firms that needed control anyway, not to everyone who waited for the cost curve to do the work.

Where we land: the question was right, and the answer was too clean. Own what you can't afford to send out, and rent the rest on purpose.

---

*Jason West is the founder of West AI Labs, which builds private, local-first AI for organizations that need to keep control of their data. This piece grades our March 11 forecast, [Where AI Actually Lands by End of Year](/research/where-ai-lands-2026/).*
