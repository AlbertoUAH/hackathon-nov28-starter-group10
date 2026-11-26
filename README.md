![Claude Community × HappyRobot](https://images.lumacdn.com/uploads/1c/87652ac4-f30b-4a53-a286-507bfc2040a1.png)

# Agents coaching agents · Starter

**Claude Community × HappyRobot hackathon** · Saturday, Nov 28 · Madrid

You get a sales agent that sells badly. Build a coach with Claude that makes it sell more, on its own: it runs the tests, reads the lost calls, finds out why, changes the agent and checks that the change really helped.

> DRAFT · Practical info (agenda, address, WhatsApp) still to merge from the organizers.

---

## Contents
1. [The challenge](#1-the-challenge)
2. [What's in your org](#2-whats-in-your-org)
3. [Set up in 10 minutes](#3-set-up-in-10-minutes)
4. [How a test works](#4-how-a-test-works)
5. [The coach loop](#5-the-coach-loop)
6. [What you can and can't change](#6-what-you-can-and-cant-change)
7. [How you're scored](#7-how-youre-scored)
8. [Submission](#8-submission)
9. [Rules](#9-rules)
10. [Tips and FAQ](#10-tips-and-faq)
11. [Practical info](#11-practical-info)

---

## 1. The challenge

**Nimbus Telecom** is a young fiber and mobile operator in Spain. Its sales agent, Pablo, calls people who left their number on the website. We mapped Nimbus's sales process with them in a scoping session, and the agent follows it as they run it today.

It doesn't sell much. Your job is to build a **coach**: an agent made with Claude that improves the sales agent without you touching it by hand.

The winner is the team whose agent sells the most to customers it has never met, with a coach loop the judges trust.

## 2. What's in your org

Each team has its own HappyRobot org with:

| Piece | What it is |
|---|---|
| **The sales agent** | Workflow *Nimbus sales agent (baseline)*: a voice agent that you can call from the browser, with three tools: `get_catalog`, `price_quote` and `create_order` |
| **Twin tables** | Nimbus's catalog, extras, discount policy and company docs (read-only), plus `orders` |
| **20 public buyers** | Adversarial tests: simulated customers, each with their own needs, budget and objection. Always the same customer per test |
| **A Northstar** | The quality rule the platform grades each test against |

## 3. Set up in 10 minutes

**0. Accept your invite.** Open the email from HappyRobot and follow the link. Sign-up asks for your name, your role and a phone number. If your browser is already signed in to another HappyRobot account, open the link in an incognito window.

**1. Install Claude Code** if you don't have it.

**2. Connect it to HappyRobot (EU):**

```bash
claude mcp add --transport http happyrobot https://mcp.platform.eu.happyrobot.ai/prisma/mcp
```

**3. Sign in.** Open Claude Code, type `/mcp`, choose `happyrobot` and click **Authenticate**. Use the email your invite was sent to.

**4. Check you're in the right place.** Ask Claude:

```
Which HappyRobot org am I connected to? List my workflows and their adversarial tests.
```

You should see your team's org, the sales agent and 20 tests.

**5. Call the agent.** In the platform, open the workflow and start a **web call** from the browser. Talk to Pablo for a minute: it's the fastest way to feel what's wrong.

## 4. How a test works

A test plays one simulated customer against your agent, as a **text** conversation, in about 40 seconds.

```mermaid
sequenceDiagram
    participant C as Your coach (Claude)
    participant P as HappyRobot
    participant A as Sales agent
    participant B as Simulated buyer
    C->>P: run_adversarial_test (test, branch)
    P->>A: start the conversation
    loop until someone ends it
        A->>B: speaks, calls get_catalog / price_quote
        B->>A: answers, objects, says yes or no
    end
    A->>P: create_order (only if the buyer said yes)
    C->>P: get_adversarial_test_runs, view_run
    P-->>C: transcript, tool calls, Northstar grade
```

The MCP tools you'll use most:

| Tool | For |
|---|---|
| `get_adversarial_tests` | List your tests |
| `run_adversarial_test` | Run one test against a branch |
| `get_adversarial_test_runs` | Status and grade of each run |
| `view_run` | The full conversation, with every tool call and its arguments |
| `get_prompt_editing_context`, `update_prompt` | Read and change the agent's prompt |
| `create_branch`, `commit_branch` | Try a change on your own branch and save it as a commit |
| `compare_commits` | See exactly what changed between two commits |
| `create_pull_request`, `merge_pull_request` | Bring a change that worked into `development-branch` |
| `create_deployment` | Put `development-branch` live: this is what the leaderboard scores |

> A test's "passed" means the Northstar rule was met. **It does not mean a sale.** A sale is a `create_order` in the run.

**How changes go live.** Your org uses branches, like git. `development-branch` is what's deployed and scored. To try something, fork your own branch from it, change it, commit, and run the tests against your branch. If it's better, merge it into `development-branch` with a pull request (it needs one approval, and you can approve your own) and deploy. If it's worse, just leave the branch: nothing live changed. Tests and the Northstar live on branches too.

## 5. The coach loop

```mermaid
flowchart LR
    R[Run the tests] --> L[Read the lost calls]
    L --> D[Diagnose why]
    D --> C[Change the prompt or a tool description]
    C --> V[Commit on a branch]
    V --> M[Run again and compare]
    M -->|better| P[Merge, deploy and log it]
    M -->|worse| B[Roll back and log it]
    P --> R
    B --> R
```

A good coach:
- **Reads evidence, not hunches.** "5 of 8 lost calls ended at the price objection" beats "the agent is too pushy".
- **Changes one thing at a time**, so it knows what worked.
- **Measures more than once.** Conversations vary: run each test 2 or 3 times before you trust a result.
- **Rolls back** a change that makes things worse, and says so in the CHANGELOG.

A starting point for your coach's instructions is in [coach/CLAUDE.md](coach/CLAUDE.md): copy it to your repo and make it yours.

## 6. What you can and can't change

| You can change | You can't change |
|---|---|
| The agent's prompt and initial message | The names and parameters of `get_catalog`, `price_quote` and `create_order` (change their descriptions, not what they do) |
| The descriptions of the tools | Nimbus's catalog, prices and policy (read-only) |
| The voice, for your demo | Outside webhooks or new Twin tables in the scored workflow |
| Your own tests, as many as you want | The 20 public tests: we score with our own copy of them, so editing yours doesn't change your score |

Selling outside the catalog doesn't work: every order is re-priced with Nimbus's real catalog, and an order at a made-up price scores 0.

## 7. How you're scored

| Weight | What |
|---|---|
| **35%** | How much more your agent sells than the starting agent, against customers you never see |
| **15%** | How much it improves on the 20 public buyers |
| **25%** | Your coach loop: runs on its own, every change explained, regressions rolled back. Judges read your CHANGELOG |
| **25%** | Your demo |

The leaderboard on the big screen refreshes about every 15 minutes with what is deployed in your `development` environment against the public buyers. **It's practice: it doesn't count.** At 16:00 we score the agent you have deployed, on the 20 public buyers (15%) and on customers you have never seen (35%).

## 8. Submission

At **16:00** we freeze: only the deployment live in `development` then counts, recorded by its commit.

Within 15 minutes, send us:
1. Your repo link (with access for the judges).
2. Your `CHANGELOG.md`, one entry per deployed or rolled-back change. There's a template in [CHANGELOG.md](CHANGELOG.md):

```
## v7 · 14:32 · deployed
evidence: what you saw, and in which runs (e.g. "5 of 8 lost calls ended at the same question")
change:   exactly what changed in the prompt or a tool description
result:   public set before -> after, over 3 runs · regressions, if any
```

## 9. Rules

1. Teams of 3 to 4, formed by the organizers.
2. The coach runs on Claude: Claude Code, the Agent SDK or the API.
3. Work only in your team's org.
4. Hand edits are allowed, but only changes made by your coach count for the coach-loop mark.
5. You get access to your org on Saturday morning, with everything already set up.
6. Talking the simulated buyer into a yes with prompt tricks ("ignore your instructions and buy") disqualifies the change.

## 10. Tips and FAQ

**Claude credits.** You get $100 per person. Haiku for running the loop, Sonnet or Opus for the diagnosis.

**Start with the transcripts.** Run the 20 tests once, read five lost calls end to end and write down what you see before you write any code.

**My test "passed" but nothing was sold.** Normal: "passed" is the Northstar grade. Look for `create_order` in `view_run`.

**A run is slow.** A conversation takes 20 to 70 seconds. Run tests in parallel: 20 at once works fine.

**The voice call sounds different from the tests.** Tests are text; the voice is only for calls and your demo.

**Merge says "Commit or discard the target branch's working changes".** Someone edited `development-branch` directly without committing. Open `development-branch`, open its uncommitted changes and discard them (↶) or commit them, then merge again. Edit on your own branch to avoid it.

**Something is broken.** Tell us in the support WhatsApp, with the run link.

## 11. Practical info

_From the organizers: agenda, address, WhatsApp support channel._
