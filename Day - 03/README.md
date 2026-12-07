<p align="center">
  <img src="../assets/banner.png" alt="Advent of Cyber 2026 Banner" width="100%">
</p>

<h1 align="center">🎄 Advent of Cyber 2026 – Day 03</h1>

<h3 align="center">🎣 Phishing – The Human Firewall</h3>

<p align="center">
  <b>Platform:</b> TryHackMe |
  <b>Category:</b> Phishing & Social Engineering |
  <b>Status:</b> ✅ Completed
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Advent%20of%20Cyber-2026-green?style=for-the-badge&logo=tryhackme" alt="Advent of Cyber 2026">
  <img src="https://img.shields.io/badge/Day-03-blue?style=for-the-badge" alt="Day 03">
  <img src="https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge" alt="Completed">
</p>

---

# 🎯 Objective

Investigate a phishing campaign that caused the entire town of Wareville to disappear by exploiting human trust.

Understand how attackers use social engineering, psychological manipulation, impersonation, and deceptive links to trick victims into performing actions that compromise their security.

The challenge focuses on three major areas:

1. **Understanding Phishing** – Learning how phishing attacks exploit human psychology through social engineering.
2. **Identifying Phishing Indicators** – Recognising suspicious senders, lookalike domains, masked links, urgency, and misleading greetings.
3. **Phishing Detection in Practice** – Analysing emails in Wareville's inbox and distinguishing legitimate messages from phishing attempts.

---

# 📖 The Story – A Deserted Town

McSkidy wakes up on December 1st, pours her coffee, and looks outside her window.

Something is wrong.

The streets of Wareville are completely empty. There are no cars, no neighbours, and no lights in the surrounding houses.

The entire town appears to have disappeared overnight.

Then the SOC dashboard starts generating alerts.

McSkidy runs the Security Operations Center for TBFC, whose headquarters are hosted on `wareville.thm`. She is now the only person left in the town, responsible for investigating the suspicious activity affecting Wareville's systems.

But the biggest question remains:

**Where did everyone go?**

The answer was hidden in everyone's inbox.

The previous day, residents had received an email claiming that their employer was offering them a fully paid December holiday.

The offer sounded too good to refuse.

Every resident believed the message and packed their bags to leave town.

Everyone except McSkidy.

There was no firewall breach, no password cracking, and no sophisticated technical exploitation involved in convincing the residents to leave.

There was simply an email designed to manipulate human behaviour.

This was a phishing attack.

---

# 📚 Concepts Covered

## 1. Phishing

Phishing is a type of social engineering attack in which an attacker sends deceptive messages, usually through email, to trick victims into performing actions that benefit the attacker.

These actions may include:

- Clicking malicious links.
- Entering credentials into fake login pages.
- Downloading malicious attachments.
- Approving fraudulent payments.
- Sharing confidential information.

Phishing primarily targets human judgement rather than directly exploiting technical vulnerabilities.

## 2. Social Engineering

Social engineering is the psychological manipulation of people into revealing confidential information or performing actions that compromise security.

Instead of breaking through technical security controls, attackers manipulate trust, emotions, and decision-making.

Phishing is one of the most common forms of social engineering.

## 3. Psychological Manipulation Techniques

The Wareville phishing campaign used three major psychological triggers.

| Technique | Description |
|---|---|
| Authority | The email appeared to originate from the victim's employer or an authoritative source. |
| Tempting Offer | A fully paid December holiday encouraged victims to trust the message. |
| Urgency | Victims were pressured to act before the offer expired. |

Combining these techniques makes phishing messages significantly more convincing.

## 4. AI-Powered Phishing

Traditionally, phishing emails were often identifiable through poor grammar, spelling mistakes, and generic greetings.

However, modern attackers can use Artificial Intelligence to generate highly personalised and grammatically correct phishing messages.

AI can help attackers:

- Generate personalised emails at scale.
- Impersonate organisations.
- Create convincing messages.
- Adapt messages to individual targets.
- Remove traditional spelling and grammar indicators.

Therefore, a professionally written email should never automatically be considered legitimate.

---

# 🔍 Investigation Methodology

## Task 01 – Understanding the Phishing Incident

### How One Email Emptied an Entire Town

The investigation began with McSkidy discovering that the entire town of Wareville had disappeared.

The residents had received a personalised email offering a fully paid December holiday.

The email exploited the trust people had in their employer.

Instead of questioning the unexpected offer, residents believed the message and followed its instructions.

This demonstrated how a carefully designed phishing campaign can influence an entire organisation or community.

### Screenshot – Phishing Challenge Introduction

<p align="center">
  <img src="../assets/day-03/01-phishing-challenge-intro.png" alt="Wareville Security Phishing Challenge Introduction" width="100%">
  <br>
  <i>Introduction to the Wareville phishing investigation.</i>
</p>

### Real-World Example – Business Email Compromise

The story also highlighted a real-world incident involving Google and Facebook.

Between 2013 and 2015, a Lithuanian fraudster impersonated a legitimate hardware supplier by registering a company with a similar name.

He sent fraudulent invoices supported by forged contracts and corporate documents.

The organisations ultimately transferred more than $120 million.

This demonstrated that even major technology companies can fall victim to social engineering when fraudulent requests appear legitimate.

The important lesson is that phishing and business email compromise do not always require sophisticated technical exploitation.

Sometimes, manipulating trust is enough.

---

## Task 02 – Understanding How Phishing Works

### Phishing Is Persuasion, Not Hacking

The next part of the investigation focused on understanding why phishing attacks are successful.

Phishing works because attackers exploit human behaviour.

Rather than directly attacking a computer system, they persuade someone to perform an action that compromises security.

For example:

1. An attacker identifies a target.
2. A convincing phishing message is created.
3. The message is delivered to the victim.
4. The victim is persuaded to click a link or provide information.
5. The attacker exploits the victim's response.

### The Phishing Attack Lifecycle

| Stage | Description |
|---|---|
| Target Selection | Identifying potential victims. |
| Lure Creation | Preparing a convincing phishing message. |
| Delivery | Sending the message to the target. |
| Exploitation | Convincing the victim to click, download, or provide information. |
| Monetisation | Using the obtained access or information for malicious purposes. |

### Why Phishing Works

The Wareville attack relied on three psychological triggers:

**1. Authority**

The email appeared to originate from the victim's employer.

People are more likely to follow instructions when they believe they come from someone in authority.

**2. Tempting Offers**

The promise of an entire month of paid leave made the message attractive.

Unexpected rewards can reduce suspicion because victims want the offer to be genuine.

**3. Urgency**

The message pressured recipients to act before a deadline.

Urgency discourages careful investigation and encourages impulsive decisions.

### Key Observation

Phishing attacks are effective because they exploit human emotions and trust.

Even technically knowledgeable individuals can become victims when they fail to verify unexpected requests.

---

## Task 03 – Identifying Phishing Red Flags

### Five Indicators Every Security Analyst Should Know

The next task focused on identifying suspicious characteristics in phishing emails.

McSkidy relied on five important checks to distinguish legitimate messages from fraudulent ones.

### 1. Real Sender vs Display Name

The display name shown in an email does not necessarily represent the actual sender.

An attacker can configure an email to display a trusted name such as:

`TBFC Human Resources`

However, the actual sender address could belong to an entirely different domain.

Therefore, always inspect the real sender address rather than trusting the display name.

### 2. Lookalike Domains

Attackers frequently register domains that closely resemble legitimate websites.

For example:

| Legitimate Domain | Suspicious Lookalike |
|---|---|
| `wareville.thm` | `wareviIle.thm` |
| `wareville.thm` | `wareville-hr.thm` |
| `wareville.thm` | `warevile.thm` |

The first example replaces the lowercase letter `l` with an uppercase `I`.

These small differences can easily go unnoticed during a quick inspection.

Always verify the actual domain before trusting an email.

### 3. Masked Links

The text displayed in a hyperlink does not necessarily match its actual destination.

For example:

`Confirm My Holiday`

The visible text might look legitimate, but the underlying hyperlink could redirect the victim to a malicious website.

**How to investigate:**

- On desktop, hover over the link.
- Inspect the destination displayed in the browser.
- On mobile, long-press the link to preview its destination.
- Compare the actual URL with the expected organisation's domain.

Never click a suspicious link simply because its displayed text looks trustworthy.

### 4. Urgency and Pressure

Phishing emails frequently create artificial deadlines.

Examples include:

- Your account will be suspended immediately.
- Claim your reward before the deadline.
- Verify your account within five minutes.
- Your payment will be cancelled unless you respond.

Attackers use urgency to prevent victims from thinking carefully.

Unexpected urgency should be treated as a reason to slow down and investigate.

### 5. Generic Greetings

A suspicious email may use generic greetings such as:

- Dear Customer
- Dear User
- Dear Account Holder

These greetings can indicate that the same message was distributed to a large number of recipients.

However, personalised greetings do not automatically prove that an email is legitimate.

### Important Observation – Grammar Is No Longer Enough

Traditional phishing detection often relied on identifying spelling mistakes and grammatical errors.

However, AI-generated phishing messages can be professionally written and highly personalised.

Therefore, grammar should not be treated as proof of authenticity.

The sender, domain, link destination, and legitimacy of the request are much stronger indicators.

---

## Task 04 – Investigating Suspicious Links

### Verify the Destination Before Clicking

One of the most important habits demonstrated in this challenge was inspecting a hyperlink before opening it.

A phishing email may contain a button that appears to belong to a legitimate organisation.

However, the actual destination may point to a completely different domain.

The investigation established the following verification process:

1. Inspect the sender's actual email address.
2. Verify the domain.
3. Preview the hyperlink destination.
4. Examine the greeting and message context.
5. Evaluate whether the request is legitimate.

If something appears suspicious, do not interact with the link.

Instead, contact the organisation through a separate, trusted communication channel.

### Real-World Example – 2016 Google Phishing Incident

The challenge also discussed a phishing incident involving a senior staff member associated with a US presidential campaign.

An email appeared to be a Google security notification and encouraged the recipient to change their password.

The message was initially checked with the campaign's help desk, but it was mistakenly considered legitimate.

The recipient eventually clicked the link and entered credentials into a fraudulent login page.

The attackers obtained access to private Gmail messages.

The important lesson was that even when an email appears convincing, the actual destination of its links must be independently verified.

---

## Task 05 – Sit in McSkidy's Chair

### Practical Phishing Detection – Wareville Inbox

This was the main practical exercise of Day 03.

I was given access to Wareville's email inbox and had to investigate the messages one by one.

The objective was to determine whether each email was:

- **Phishing:** A fraudulent message designed to manipulate the recipient.
- **Legitimate:** A genuine communication from a trusted source.

The challenge provided two lives, meaning incorrect decisions could reduce the available attempts.

I had to carefully examine each message before making a decision.

### Investigation Process

For every email, I followed the five verification checks.

| Check | Investigation |
|---|---|
| Sender Verification | Expanded the sender information and inspected the actual email address. |
| Domain Verification | Checked whether the sender's domain matched the legitimate organisation. |
| Link Verification | Inspected the actual destination of hyperlinks before interacting with them. |
| Urgency Analysis | Looked for artificial deadlines and pressure tactics. |
| Greeting Analysis | Examined whether the greeting and message context appeared suspicious. |

### Analysing the Wareville Inbox

The inbox contained different types of messages, including communications related to:

- Wareville Parcel Post.
- TBFC Rewards and Perks.
- Social media and employment opportunities.
- Cloud storage services.
- Human Resources.
- IT Security.
- Wareville Townhall.

Each message needed to be evaluated independently.

An important lesson from this exercise was that not every urgent or unusual email is necessarily phishing.

Likewise, a professionally written email is not automatically legitimate.

The decision must be based on the sender, domain, link destination, and context.

### Screenshot – Wareville Inbox Investigation

<p align="center">
  <img src="../assets/day-03/02-wareville-inbox-email-11.png" alt="Wareville Inbox Email Investigation" width="100%">
  <br>
  <i>Analysing the Wareville inbox. The screenshot captures the final email in the 11-message sequence.</i>
</p>

### Important Observation

One of the most interesting aspects of the challenge was that the attacker did not need to compromise every resident's computer individually.

A single convincing email was enough to influence the entire town.

The exercise demonstrated why email security awareness is an important part of an organisation's overall security strategy.

### Result

✅ Successfully completed the Wareville phishing email investigation and obtained the final challenge flag.

---

# 🛡️ Evidence Correlation

The investigation demonstrated how phishing attacks exploit human behaviour and how simple verification techniques can prevent them.

| Area | Observation | Security Implication |
|---|---|---|
| Social Engineering | Attackers exploited trust in employers. | People can be manipulated into performing unsafe actions. |
| Authority | Messages appeared to come from trusted organisations. | Sender impersonation increases credibility. |
| Tempting Offers | Unexpected rewards encouraged victims to trust the message. | Emotional manipulation can reduce suspicion. |
| Urgency | Artificial deadlines pressured recipients. | Time pressure discourages verification. |
| Lookalike Domains | Similar-looking domains concealed malicious destinations. | Domain verification is essential. |
| Masked Links | Displayed text did not guarantee a legitimate destination. | Links must be inspected before clicking. |
| AI-Generated Phishing | Messages can be grammatically correct and personalised. | Spelling and grammar are no longer reliable indicators. |

---

# 🔧 Remediation and Security Best Practices

Based on the investigation, the following practices can help organisations reduce phishing-related risks.

### 1. Verify the Sender

- Never trust an email based only on its display name.
- Inspect the actual sender address.
- Verify unexpected requests through another communication channel.

### 2. Inspect Domains Carefully

- Check the spelling of the domain.
- Look for additional characters or missing letters.
- Be cautious of domains that imitate trusted organisations.

### 3. Verify Links Before Clicking

- Hover over hyperlinks on desktop.
- Long-press links on mobile devices.
- Inspect the actual destination.
- Avoid shortened or suspicious URLs in unexpected messages.

### 4. Be Careful With Urgent Requests

- Treat unexpected rewards and offers with suspicion.
- Do not rush into clicking links.
- Independently verify requests involving payments, credentials, or confidential information.

### 5. Implement Email Security Controls

Organisations should implement:

- Spam and phishing filters.
- Sender Policy Framework (SPF).
- DomainKeys Identified Mail (DKIM).
- Domain-based Message Authentication, Reporting and Conformance (DMARC).
- Security awareness training.
- Email reporting mechanisms.

### 6. Report Suspicious Emails

Employees should report suspicious messages to their security teams rather than interacting with potentially malicious links or attachments.

The earlier a phishing campaign is identified, the easier it is to prevent further compromise.

---

# 🏁 Challenge Completion

The Day 03 phishing investigation was successfully completed.

### 🚩 Final Flag

```text
THM{wareville_mcskidy_last_line_of_defense}
```

### Screenshot – Challenge Completion

<p align="center">
  <img src="../assets/day-03/03-day-03-completion-flag.png" alt="Day 03 Final Challenge Flag" width="100%">
  <br>
  <i>Successful completion of the Day 03 challenge.</i>
</p>

---

# 💡 Key Takeaways

Day 03 provided a practical understanding of phishing attacks and the importance of human awareness in cybersecurity.

The investigation covered:

- **Phishing:** Understanding how attackers deceive victims through fraudulent messages.
- **Social Engineering:** Learning how authority, tempting offers, and urgency influence human behaviour.
- **Email Analysis:** Identifying suspicious sender addresses, lookalike domains, and masked links.
- **AI-Powered Phishing:** Understanding why modern phishing emails can appear professionally written and personalised.
- **Practical Detection:** Analysing emails and distinguishing legitimate communications from phishing attempts.

One of the most important lessons from this challenge is that technical security controls alone cannot prevent every phishing attack.

Spam filters and email security mechanisms provide protection, but users remain an important part of an organisation's defence.

**Always verify the source, verify the destination, and verify the request before taking action.**

---

# 📖 References

- [TryHackMe – Advent of Cyber 2026](https://tryhackme.com/)
- [OWASP – Phishing](https://owasp.org/www-community/attacks/Phishing)
- [CISA – Recognize and Report Phishing](https://www.cisa.gov/secure-our-world/recognize-and-report-phishing)
- [Google – Phishing Protection](https://safety.google/security/security-tips/)
- [DMARC – Email Authentication](https://dmarc.org/)

---

<p align="center">
  🎄 <b>Day 03 Successfully Completed!</b> 🎄
  <br><br>
  <i>Every message classified. Every trick caught. McSkidy held the line.</i>
  <br><br>
  <b>On to Day 04! 🚀</b>
</p>
