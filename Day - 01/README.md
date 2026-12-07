# Day 01: Operating Systems — Windows Security Investigation 🎄

<div align="center">

<img src="../assets/banner.svg" alt="Advent of Cyber 2026" width="100%">

### 🎅 Advent of Cyber 2026 | Day 01

**Theme:** Operating Systems  
**Platform:** TryHackMe  
**Focus:** Windows User Account Investigation & Security Event Logs  
**Status:** 🟢 Completed

</div>

---

## 🎯 Objective

Investigate a suspicious user account on a Windows machine in Wareville, identify the account that does not belong, and disable it before it can cause further damage.

The investigation involves analysing Windows user accounts, administrator group membership, Security Event Logs, login activity, and internal company communications to distinguish legitimate users from suspicious accounts.

---

## 📖 1. The Story — Something Isn't Right in Wareville

Christmas is approaching, and the employees of Wareville have started preparing for their holidays.

Everything appeared normal until **November 30**, when suspicious activity began to emerge.

With employees preparing to leave town, an unusual account activity raised concerns about the security of the company's Windows environment.

My task was to investigate the machine, identify the suspicious account, and disable it.

The challenge required more than simply looking at the list of users. I needed to understand who created the accounts, when they were created, which accounts had administrative privileges, and whether their login activity was legitimate.

Time to investigate! 🔍

---

## 🧠 2. Concepts Covered

Before starting the investigation, here are the important Windows security concepts involved.

### Windows User Accounts

Windows maintains local user accounts that allow individuals and services to authenticate and access system resources.

Some common accounts include:

- **Administrator:** Built-in account with administrative privileges.
- **Guest:** Account intended for guest access.
- **Standard Users:** Accounts with limited system permissions.
- **Service Accounts:** Accounts used by background services and automated processes.

### Local Groups

Windows uses groups to assign permissions to multiple users.

The most important group in this investigation was:

**Administrators**

Members of this group have extensive privileges over the Windows machine, including the ability to make system-wide changes.

An unexpected account in this group can represent a serious security risk.

### Windows Event Viewer

Event Viewer is a Windows administrative utility that records system, application, and security events.

For this investigation, I focused on the Windows Security log.

Two important Event IDs were:

| Event ID | Description | Purpose |
|:---:|---|---|
| `4720` | A user account was created | Identify newly created accounts and their creators |
| `4624` | An account was successfully logged on | Investigate successful authentication activity |

Another important detail was **Logon Type 10**, which represents a Remote Interactive logon, typically associated with Remote Desktop.

---

## 🔍 3. Investigation Methodology

### Step 01 — Inspecting Local Users and Groups

I started by opening:

`Local Users and Groups → Groups → Administrators`

My objective was to identify all accounts that had administrative privileges.

I discovered four members:

1. `Administrator`
2. `betti_user`
3. `McSkidy_Admin`
4. `vihari`

This immediately caught my attention.

Why did these accounts have administrative privileges?

I needed to establish which accounts were legitimate and which ones were suspicious.

**Initial observation:**

The presence of `betti_user` in the Administrators group required further investigation.

I didn't disable anything immediately because administrative membership alone wasn't sufficient evidence.

**Screenshot:**

![Administrators Group](assets/day-01/01-administrators-group.png)

---

### Step 02 — Investigating Account Creation Events

Next, I opened:

`Event Viewer → Windows Logs → Security`

I focused on **Event ID 4720**, which records successful creation of a user account.

This event was particularly useful because it contains two important pieces of information:

- **Subject:** The account responsible for creating the new account.
- **New Account:** The account that was created.

By examining these fields, I could establish relationships between existing accounts and newly created accounts.

I discovered three important account creation events.

#### Finding 1: betti_user

- **Created by:** Administrator
- **Account created:** `betti_user`
- **Date:** November 29

The account was created before the suspicious activity became apparent.

However, its presence in the Administrators group made it important to investigate further.

![Betti User Account Creation](assets/day-01/02-betti-account-created.png)

#### Finding 2: buzz

- **Created by:** `vihari`
- **Account created:** `buzz`
- **Date:** November 30

Initially, this account also appeared suspicious because it was newly created.

However, I needed additional context before making that determination.

![Buzz Account Creation](assets/day-01/03-buzz-account-created.png)

#### Finding 3: holly

- **Created by:** `vihari`
- **Account created:** `holly`
- **Date:** November 18

This was another account created by Vihari.

I kept this information for correlation with the other evidence.

**Important observation:**

Not every newly created account is malicious. The creator, creation date, purpose, and surrounding activity all matter.

---

### Step 03 — Investigating Successful Logins

After identifying the newly created accounts, I moved to **Event ID 4624**.

This event records successful logons to the Windows machine.

I examined the login activity to understand which accounts had accessed the system and when.

One particularly important finding was a successful login associated with `betti_user`.

The event contained:

```text
Event ID: 4624

Logon Information:
    Logon Type: 10 (Remote)

New Logon:
    Account Name: betti_user
```

This indicated that `betti_user` had successfully authenticated through a remote interactive session.

The login activity on December 1 was suspicious because it involved an account that had recently been created and had administrative privileges.

I also observed:

- Vihari had remote login activity on November 30.
- McSkidy's administrative account had legitimate activity.
- The suspicious `betti_user` account had remote login activity on December 1.

However, I didn't want to make a decision based on login events alone.

I needed to understand the employees and their responsibilities.

![Windows Security Event Viewer](assets/day-01/04-security-event-viewer.png)

---

### Step 04 — Investigating the Notice Board

I opened the company's Notice Board to look for information that could help establish whether the accounts were legitimate.

I discovered several useful notices.

**Notice 1: New Intern**

The notice welcomed a new intern named Buzz.

This provided context for the newly created `buzz` account.

It was a legitimate account associated with a new employee.

![New Intern Notice](assets/day-01/05-new-intern-notice.png)

**Notice 2: Backup Schedule**

Another notice stated:

> Backups run every night at 2am. Please don't switch the workstation off! – IT

This helped explain the scheduled backup activity around 2 AM.

It was important not to mistake expected scheduled activity for malicious behaviour without additional evidence.

![Backup Schedule Notice](assets/day-01/06-backup-notice.png)

**Notice 3: Administrator Account**

Another notice contained an important reminder:

> The built-in Administrator account is for emergencies ONLY.

This provided additional context when assessing administrative account activity.

**Notice 4: Holly's Absence**

The notice board also mentioned that Holly was away until January 2.

This was useful contextual information when evaluating the `holly` account.

---

### Step 05 — Checking Internal Emails

I then opened the company's internal mailbox and examined the employee announcements.

I found an email titled:

**Employee of the Month: Vihari!**

The email confirmed that Vihari was the company's IT Lead.

It also mentioned that Vihari would be logging in remotely over the holidays to monitor the company's systems.

This was an important discovery.

Previously, Vihari's remote login activity looked unusual.

However, the internal email provided a legitimate explanation for it.

It also helped explain why Vihari had created the Buzz and Holly accounts.

![Employee of the Month Email](assets/day-01/07-vihari-employee-email.png)

---

## 🧩 4. Evidence Correlation

At this stage, I had gathered enough information to compare the accounts and their activity.

Rather than treating every unusual event as malicious, I correlated the technical evidence with the company's internal information.

| Account | Evidence | Assessment |
|---|---|---|
| `Administrator` | Built-in administrative account | Legitimate account |
| `McSkidy_Admin` | Company's SOC Lead account | Legitimate account |
| `vihari` | IT Lead; employee announcement confirmed remote monitoring responsibilities | Legitimate account |
| `buzz` | Created by Vihari; notice board confirmed a new intern | Legitimate account |
| `holly` | Created by Vihari; notice board mentioned Holly's absence | Contextually explained |
| `betti_user` | Created by Administrator on November 29; member of Administrators group; remote login on December 1 | Suspicious |

### 🚩 The Suspicious Account

The account that stood out was:

**`betti_user`**

The evidence against this account included:

1. It was created on November 29.
2. Its creation was recorded under the built-in Administrator account.
3. It was a member of the highly privileged Administrators group.
4. It successfully logged in remotely on December 1.
5. Unlike the other investigated accounts, I couldn't establish a legitimate business explanation for its presence and activity.

The other suspicious-looking accounts had explanations supported by the notice board and internal emails.

The `betti_user` account did not.

This made it the primary account requiring remediation.

---

## 🛡️ 5. Remediation — Disabling the Suspicious Account

After correlating the available evidence, I identified `betti_user` as the suspicious account.

I returned to:

`Local Users and Groups → Users`

I located `betti_user` and disabled the account.

This prevented the account from being used for further authentication.

The challenge confirmed that the account had been successfully locked out.

![User Account Investigation](assets/day-01/08-local-users.png)

---

## 🏆 6. Challenge Completion

Successfully identified and disabled the suspicious account.

The challenge returned the following flag:

```text
THM{b3tt1_d4ngs_l0ck3d_0ut}
```

**Status: 🟢 LAB SOLVED**

![Day 01 Completion](assets/day-01/09-challenge-completed.png)

---

## 💡 7. Key Takeaways

This challenge helped me understand how Windows security information can be used to investigate suspicious account activity.

Some important lessons:

- **Event ID 4720:** Useful for identifying newly created user accounts and the accounts responsible for creating them.
- **Event ID 4624:** Useful for investigating successful authentication activity.
- **Logon Type 10:** Indicates a Remote Interactive logon, typically associated with Remote Desktop.
- **Administrator Group:** Unexpected membership can indicate privilege abuse or an unauthorised account.
- **Evidence Correlation:** Security logs become much more useful when correlated with other sources of information.
- **Context Matters:** A remote login isn't automatically malicious. Legitimate responsibilities and scheduled activities must also be considered.

Most importantly, I learned not to jump to conclusions based on a single event. Investigating the timeline and correlating multiple sources of evidence is essential.

---

## 📚 8. References & Further Learning

- [TryHackMe – Advent of Cyber 2026](https://tryhackme.com/adventofcyber26)
- [Microsoft – Windows Security Auditing](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/basic-audit-user-account-management)
- [Microsoft – Event ID 4720](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4720)
- [Microsoft – Event ID 4624](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4624)

---

<div align="center">

### 🎄 DAY 01 — COMPLETED! 🎄

**One challenge down. Twenty-three more to go.**

❄️ 🎅 🎁 ☃️ 🎄 ☃️ 🎁 🎅 ❄️

*The investigation in Wareville continues...*

**Next Stop: Day 02**

</div>
