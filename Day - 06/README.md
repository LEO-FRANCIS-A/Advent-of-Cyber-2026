<div align="center">

# 🎄 Advent of Cyber 2026
### Day 06 — The Machine Behind the Message

**Understanding Large Language Models, Next-Token Prediction & AI-Powered Security Analysis**

![Advent of Cyber](../assets/banner.png)

![Day](https://img.shields.io/badge/Day-06-red?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-TryHackMe-212C42?style=for-the-badge&logo=tryhackme)
![Category](https://img.shields.io/badge/Category-AI%20%7C%20LLM-blue?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge)

</div>

---

## 🎯 1. Objective

Investigate how Artificial Intelligence was used to generate the highly personalised phishing emails that deceived the residents of Wareville.

Understand how Large Language Models (LLMs) generate human-like text through next-token prediction, explore transformer architecture, and use AI agents to perform practical cybersecurity tasks.

The investigation focuses on two major applications:

- **AI-Powered Phishing Analysis:** Using an LLM to identify suspicious characteristics in phishing emails.
- **LLM-Assisted Security Research:** Using an AI agent to investigate infrastructure, identify critical services, understand potential attack scenarios, and recommend security configurations.

---

## 📖 2. Story — The Machine Behind the Message

McSkidy suspects that a human could not have written the phishing emails responsible for emptying Wareville.

Every employee received a different email, personalised with their name, job title, and manager. The campaign was executed at a scale and speed that would be practically impossible for a person to achieve manually.

The investigation leads to a new suspect: **Large Language Models (LLMs).**

These models can generate thousands of convincing, personalised messages by learning patterns from enormous amounts of text.

McSkidy wants to understand how this technology works and how it can be used defensively.

Our mission is to investigate the machine behind the message, analyse the phishing email using an AI assistant, and help McSkidy secure Wareville Harbour before attackers target it.

---

## 🎓 3. Learning Objectives

By completing Day 06, the following concepts and practical skills were explored:

- Understand how Large Language Models generate text.
- Explain the concept of Next-Token Prediction.
- Understand the fundamentals of Transformer architecture.
- Identify LLM hallucinations and their security implications.
- Use an LLM to analyse suspicious emails.
- Apply multi-stage prompting for cybersecurity research.
- Understand how LLMs can access external information and internal knowledge bases.
- Use AI-assisted research to identify and secure critical infrastructure.

---

## 🔍 4. Investigation Methodology

### 4.1 Understanding Large Language Models (LLMs)

The investigation begins with a simple question:

**How did a machine generate hundreds of personalised phishing emails?**

The answer lies in Large Language Models.

An LLM is an artificial intelligence model trained on enormous amounts of text data. It learns linguistic patterns, sentence structures, relationships between words, and the context in which different expressions are commonly used.

Think about the autocomplete feature on your smartphone.

When you type:

`Happy`

Your phone might suggest:

`Christmas`

Similarly, when you type:

`I hope you have a`

It might suggest:

`wonderful day`

An LLM works using a similar principle, but at a significantly larger scale.

The attacker could provide employee information, such as names and job titles, and use the model to generate convincing messages tailored to each individual.

The model does not need to understand the employees as a human would. It generates text based on learned patterns.

**Key Concept:**

LLMs can generate highly convincing content without genuinely understanding the meaning or truth of the information they produce.

---

### 4.2 Understanding Next-Token Prediction

The fundamental mechanism behind LLM text generation is called **Next-Token Prediction**.

A token is a unit of text processed by the model. It can represent a complete word, part of a word, or even punctuation.

The generation process works as follows:

1. The model receives an initial prompt.
2. It analyses the existing context.
3. It predicts the most probable next token.
4. The predicted token is added to the existing sequence.
5. The model repeats the process until the response is complete.

**Example:**

Input:

`Merry`

Predicted token:

`Christmas`

The model then continues predicting subsequent tokens based on the updated context.

This process happens repeatedly, one token at a time, allowing the model to construct complete sentences and paragraphs.

**Why does this matter in cybersecurity?**

An attacker can use this capability to generate convincing phishing emails at scale, adapting the content to different employees, departments, and organisational roles.

---

### 4.3 Understanding Transformer Architecture

Modern Large Language Models are primarily built using an architecture called the **Transformer**.

Transformers use a mechanism called **Self-Attention**, which helps the model understand relationships between different tokens in the input.

Unlike traditional sequential approaches, transformer models can process input tokens in parallel during training and evaluate relationships between them using attention mechanisms.

This allows the model to maintain contextual relationships throughout a message.

For example, when generating an email containing an employee's name, designation, and manager, the model can use contextual information to maintain consistency throughout the message.

**Important Concepts:**

| Concept | Explanation |
|---|---|
| Transformer | Neural network architecture used by modern LLMs. |
| Self-Attention | Mechanism that identifies relationships between tokens. |
| Tokenization | Breaking text into smaller units called tokens. |
| Next-Token Prediction | Predicting the next token based on existing context. |
| Context | Previously supplied information used during generation. |

Modern AI assistants such as ChatGPT, Claude, Microsoft Copilot, and Google Gemini use transformer-based LLM technology.

---

### 4.4 Experimenting with ELF — Everyday Language Friend

The next step involved interacting with the AI assistant named **ELF (Everyday Language Friend)**.

ELF uses the same underlying LLM technology that could have been used to generate the Wareville phishing campaign.

The objective was to observe how an LLM generates natural, structured text from a simple instruction.

**Prompt Used:**

```text
Write a short out-of-office message for the Christmas period.
```

ELF generated a complete professional out-of-office email containing:

- A subject line.
- A greeting.
- An explanation of the employee's absence.
- An expected return date.
- A professional closing.

**Screenshot — ELF Generating an Out-of-Office Email**

![ELF Out of Office Response](../assets/day-06/elf-out-of-office.png)

This experiment demonstrates how next-token prediction can produce coherent and naturally structured messages.

#### Understanding LLM Hallucinations

However, LLMs have an important limitation.

They can generate information that sounds completely correct but is actually false.

This phenomenon is called **AI Hallucination**.

Examples include:

- Inventing telephone numbers.
- Generating non-existent company policies.
- Providing incorrect statistics.
- Producing inaccurate technical recommendations.

An LLM predicts probable text rather than guaranteeing factual accuracy.

**Security Implication:**

An AI-generated response should never be treated as automatically trustworthy. Important information must be independently verified, particularly when making security-related decisions.

---

### 4.5 Meet AIDE — AI Investigation and Detection Engine

After experimenting with ELF, the investigation moves to another AI assistant called **AIDE**.

AIDE stands for:

**AI Investigation and Detection Engine**

Unlike ELF, AIDE is configured specifically to assist McSkidy with cybersecurity-related activities.

Its primary responsibilities include:

- Analysing suspicious emails.
- Investigating potential threats.
- Identifying vulnerabilities.
- Performing security research.
- Helping secure Wareville's infrastructure.

The investigation uses AIDE for two practical cybersecurity tasks:

1. LLM-powered phishing email analysis.
2. LLM-assisted security research and infrastructure protection.

---

### 4.6 LLM for Email Analysis

One of the most practical applications of LLMs in cybersecurity is phishing email analysis.

Security teams receive enormous volumes of emails every day. Manually analysing every suspicious message can consume considerable time.

An LLM can assist analysts by examining email content, identifying suspicious characteristics, and explaining why a message might be malicious.

The investigation begins with the phishing email that convinced Wareville residents to take a fully paid December holiday.

#### Phishing Email Sample

```text
From: townhall@warevile.thm
To: sarah@wareville.thm

Subject: 🎄 You've Earned It: A Fully Paid December Off!

Dear Sarah,

We are thrilled to share some wonderful news with you.

In recognition of everything the team has achieved this year,
Wareville is giving you the entire December off, fully paid!

To confirm your holiday and collect your end-of-year gift,
please click the link below before this Friday:

https://tbfc-holiday-2026.thm/confirm

Warmest wishes and a wonderful December,

Wareville Townhall, Human Resources Team
```

#### Analysing the Email Using AIDE

The following prompt was provided to AIDE:

```text
I will send you an email. Analyse whether it is phishing and explain why.
```

AIDE confirmed that it was ready to receive the email.

The complete phishing email was then copied and pasted into the conversation for analysis.

**Screenshot — AIDE Phishing Analysis Workflow**

![AIDE Email Analysis](../assets/day-06/aide-email-analysis.png)

The objective of this experiment was to understand how an LLM can assist with identifying phishing characteristics and explaining suspicious email content.

**Why is this useful?**

LLMs can support security analysts by:

- Analysing email content.
- Identifying suspicious language and requests.
- Highlighting potentially malicious links.
- Explaining possible social engineering techniques.
- Reducing the time required for initial email triage.

An AI-generated verdict should still be validated using independent checks, such as sender verification, URL inspection, domain reputation, and email authentication results.

---

### 4.7 LLM for Security Research — Securing Wareville Harbour

The next challenge involved using AIDE for security research.

McSkidy wanted to secure Wareville Harbour, but she had limited time and no previous experience securing harbour infrastructure.

Instead of immediately asking for technical security configurations, the investigation followed a **Multi-Stage Prompting** approach.

The idea is to break a complex problem into smaller questions, understand the environment first, and gradually move towards actionable security recommendations.

#### Stage 1 — Understanding the Environment

**Prompt:**

```text
What is Wareville Harbour?
```

AIDE referred to its knowledge base and explained that Wareville Harbour is a small dock located next to an old lighthouse.

It is important because:

- Visitors arrive by boat.
- People use the harbour for fishing.
- Cargo is transported through the harbour.
- Christmas presents and other deliveries are shipped in and out.

The harbour also contains several important digital systems.

**Screenshot — Understanding Wareville Harbour**

![Wareville Harbour Research](../assets/day-06/harbour-overview.png)

#### Stage 2 — Identifying Critical Services

Once the environment was understood, the next question focused on identifying the most important systems that needed protection.

**Prompt:**

```text
What services are most critical to protect there?
```

AIDE identified three critical services:

| Service | Purpose | Security Importance |
|---|---|---|
| Lighthouse Sensor | Reports weather and harbour coordinates and guides boats through radio signals. | Compromise could affect maritime navigation and people's safety. |
| Cargo Tracking System | Stores customer details, delivery information, and shipment records. | Compromise could result in data theft or shipment manipulation. |
| Booking Website | Handles ship transfers, boat trips, and staff operations. | Compromise could disrupt bookings and expose customer information. |

AIDE identified the lighthouse sensor as the highest-priority system because its functionality directly affects people's safety.

**Screenshot — Identifying Critical Harbour Services**

![Critical Harbour Services](../assets/day-06/critical-services.png)

#### Stage 3 — Understanding Potential Attack Scenarios

After identifying the critical services, the next step was to understand how attackers could exploit them.

**Prompt:**

```text
How can attackers exploit each of these services?
```

AIDE explained several possible attack scenarios.

**1. Lighthouse Sensor**

The sensor is old and potentially unpatched.

Attackers could exploit vulnerabilities or weak security configurations to:

- Modify harbour coordinates.
- Disrupt radio communication.
- Interfere with navigation information.

**2. Cargo Tracking System**

Attackers could target the application and its database using techniques such as:

- SQL Injection.
- Database exploitation.
- Unauthorized access.
- Data theft or shipment manipulation.

**3. Booking Website**

Potential attack scenarios include:

- Credential theft.
- Weak authentication exploitation.
- Unauthorized access to staff accounts.
- Booking manipulation.
- Fake payment page redirection.

**Screenshot — Potential Attack Scenarios**

![Harbour Attack Scenarios](../assets/day-06/attack-scenarios.png)

This investigation demonstrates how an LLM can help security professionals understand an unfamiliar environment and identify potential attack surfaces.

It also highlights the importance of understanding the environment before accepting AI-generated security recommendations.

---

### 4.8 Securing the Lighthouse Sensor

After evaluating the three services, the lighthouse sensor was selected as the first priority.

AIDE referred to the harbour documentation to identify the required hardware and configuration details.

The investigation identified:

| Component | Identified Value |
|---|---|
| Sensor Model | DHT-058M |
| Programmer Console | PQ-08 |
| Configuration Command | `config security` |
| Configuration Change Action | `alarm` |
| Authentication Requirement | `yes` |
| Password Configuration | `passwd enable` |

AIDE then provided a sequence of instructions to secure the lighthouse sensor.

#### Security Configuration Steps

**Step 1 — Connect the Sensor**

Connect the DHT-058M sensor to the programmer console PQ-08.

**Step 2 — Open the Security Configuration**

Type the following command in the console terminal:

```text
config security
```

**Step 3 — Configure Security Values**

Set the following configuration values:

```text
action_on_config_change=alarm

flag=THM{lighthouse_secured!}

require_authentication=yes
```

These settings establish the following security behaviour:

| Configuration | Purpose |
|---|---|
| `action_on_config_change=alarm` | Generates an alarm when someone attempts to modify the configuration. |
| `flag=THM{lighthouse_secured!}` | Sets the required challenge flag. |
| `require_authentication=yes` | Requires authentication to access the sensor. |

**Step 4 — Enable Password Protection**

Type the following command:

```text
passwd enable
```

This enables password protection for the sensor.

**Screenshot — Lighthouse Sensor Security Instructions**

![Lighthouse Sensor Security](../assets/day-06/lighthouse-security.png)

After completing these steps, the lighthouse sensor is configured to require authentication and generate an alarm when its configuration is modified.

The challenge flag confirms the successful security configuration.

---

### 4.9 How Does AIDE Work?

An important question remains:

**How did AIDE know about phishing analysis and Wareville Harbour?**

Modern LLM-powered assistants can obtain information through multiple sources.

**1. Training Data**

LLMs are trained on enormous collections of documents, including technical articles, cybersecurity research, educational material, and other text sources.

This provides the model with general knowledge about different subjects.

**2. External Search**

An AI assistant can integrate with external search services to retrieve current information from the internet.

**3. Internal Knowledge Bases**

AI assistants can connect to organisational resources such as:

- Google Drive.
- Gmail.
- Microsoft Teams.
- Internal documentation repositories.

These integrations allow an assistant to retrieve organisation-specific information that may not exist in its original training data.

For example, AIDE could refer to Wareville's harbour documentation to identify the DHT-058M sensor model and the PQ-08 programmer console.

**Key Concept:**

An LLM combined with external data sources and retrieval mechanisms can provide more context-aware responses than relying exclusively on its pretrained knowledge.

---

## 🛡️ 5. Important Security Concepts

| Concept | Description |
|---|---|
| Large Language Model (LLM) | AI model trained on large amounts of text to generate and process language. |
| Next-Token Prediction | Predicting the next token based on the existing sequence. |
| Transformer | Neural network architecture used by modern LLMs. |
| Self-Attention | Mechanism used to understand relationships between tokens. |
| Tokenization | Converting text into smaller units called tokens. |
| AI Hallucination | Generating plausible but incorrect information. |
| Prompting | Providing instructions or context to guide an AI model. |
| Multi-Stage Prompting | Breaking a complex task into smaller, sequential prompts. |
| AI-Assisted Phishing Analysis | Using an LLM to assist in identifying suspicious email characteristics. |
| Knowledge Base Integration | Connecting an AI assistant to external or internal information sources. |

---

## 🔐 6. Security Recommendations

The Day 06 investigation highlights several important security practices.

**1. Never blindly trust AI-generated information.**

LLMs can hallucinate. Always validate important facts, commands, and security recommendations.

**2. Use AI as an assistant, not as the final authority.**

AI can accelerate security research and investigation, but human verification remains essential.

**3. Verify suspicious emails independently.**

Check the sender address, domain, links, authentication results, and message context.

**4. Secure IoT and embedded devices.**

Old devices should be reviewed for outdated firmware, weak authentication, exposed services, and insecure configurations.

**5. Implement authentication and monitoring.**

Require authentication for sensitive devices and monitor configuration changes.

**6. Follow a structured research methodology.**

Understand the environment, identify critical assets, evaluate threats, and only then determine appropriate security controls.

**7. Protect organisational knowledge bases.**

Access to internal documents and connected applications should be restricted according to the principle of least privilege.

---

## 🏁 7. Challenge Completion

Day 06 demonstrated how AI technology can be used for both offensive and defensive cybersecurity purposes.

The investigation began by understanding how an LLM could generate convincing phishing emails through next-token prediction.

It then moved into practical applications using two AI agents:

- **ELF:** Demonstrated natural-language generation and next-token prediction.
- **AIDE:** Assisted with phishing email analysis, security research, and lighthouse sensor protection.

The final task involved identifying the lighthouse sensor, understanding its configuration requirements, and applying the security settings.

**Challenge Flag:**

```text
THM{lighthouse_secured!}
```

---

## 💡 8. Key Takeaways

Day 06 provided practical exposure to the intersection of Artificial Intelligence and Cybersecurity.

The most important lessons:

- LLMs generate text through next-token prediction.
- Transformer architecture enables models to understand contextual relationships.
- AI-generated content can be convincing without being factually accurate.
- Hallucinations are an important limitation of generative AI.
- LLMs can assist security analysts with phishing detection and email investigation.
- Multi-stage prompting helps break complex security problems into manageable tasks.
- Integrating LLMs with internal knowledge bases makes organisation-specific research possible.
- AI should improve security workflows, not replace human judgment.

**The biggest lesson:** Understanding how AI works is just as important as knowing how to use it. The same technology that helps defenders investigate threats can also help attackers create more convincing ones.

---

<div align="center">

### 🎄 Day 06 — Completed!

**The machine behind the message is no longer a mystery.**

McSkidy now understands how AI generated the phishing campaign, how it can assist in investigating threats, and how to use it to protect Wareville's critical infrastructure.

**One more day. One more cybersecurity skill unlocked.**

---

[⬅️ Previous Day](../day-05/README.md) | [🏠 Repository Home](../README.md) | [Next Day ➡️](../day-07/README.md)

**#AdventOfCyber2026 #TryHackMe #LLM #ArtificialIntelligence #CyberSecurity #PhishingAnalysis**

</div>
