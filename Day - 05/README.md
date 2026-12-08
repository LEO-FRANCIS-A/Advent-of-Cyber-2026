<p align="center">
  <img src="../assets/banner.png" alt="Advent of Cyber 2026 Banner" width="100%">
</p>

<h1 align="center">🎄 Advent of Cyber 2026 – Day 05: Open Source Intelligence (OSINT) 🔎</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Advent%20of%20Cyber-2026-red?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Day-05-brightgreen?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Topic-OSINT-blue?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge" />
</p>

<p align="center">
  <b>Challenge Platform:</b> TryHackMe <br>
  <b>Challenge:</b> Advent of Cyber 2026 <br>
  <b>Focus:</b> Open Source Intelligence (OSINT), Information Gathering, Website Reconnaissance & Metadata Analysis
</p>

---

# 🎯 Objective

Investigate how attackers collected publicly available information about the residents and employees of Wareville to create highly personalized phishing emails.

The objective was to perform OSINT against the Wareville Gazette website and uncover information that could help identify an individual behind the suspicious activity.

During this investigation, I explored:

- Publicly available information on websites.
- Website reconnaissance using `robots.txt`.
- Discovering unlinked website directories.
- Extracting metadata from PDF documents using ExifTool.
- Identifying usernames from document metadata.
- Correlating usernames with publicly available profiles.
- Understanding how seemingly harmless information can be combined to facilitate targeted phishing attacks.

---

# 📖 Story – Nothing Was Stolen

Something about the phishing campaign has been bothering McSkidy.

Every resident of Wareville received a different phishing email. These weren't generic scam messages. Each email contained personal information about its recipient.

The baker received an email mentioning her bakery by name. The harbourmaster received one referencing his boat.

The attackers appeared to know the residents personally.

However, nobody had reported a direct breach of their personal accounts or systems.

McSkidy suspected that the attackers didn't actually steal this information. Instead, they gathered it from publicly available sources, one page and one document at a time.

She decided to investigate Wareville from an attacker's perspective.

Her investigation began with the Wareville Gazette, the town's local newspaper.

---

# 📚 Learning Objectives

By completing this challenge, I learned:

1. Understand what Open Source Intelligence (OSINT) is and why attackers use it.
2. Discover website directories that are not linked from public pages.
3. Understand the purpose and security limitations of `robots.txt`.
4. Extract hidden information from document metadata.
5. Identify usernames and correlate them with publicly available information.
6. Understand how attackers combine OSINT findings to construct targeted phishing campaigns.

---

# 🔍 Investigation Methodology

## 1. Exploring the Wareville Gazette

The investigation started by accessing the Wareville Gazette website using the AttackBox browser.

**Target URL:**

```text
http://MACHINE_IP
```

The website appeared to be a normal local newspaper containing articles, navigation links, and information about the town.

I explored the available pages to understand what information was publicly exposed.

The homepage contained several articles, including:

- Entire Town Reports Same Holiday Offer
- Harbour Redevelopment Enters Eleventh Week
- Subscriber Portal Moves In House

The first article was particularly interesting because it described how residents across Wareville received identical holiday offers through phishing emails.

### Screenshot – Wareville Gazette Homepage

![Wareville Gazette Homepage](../assets/day-05/01-gazette-homepage.png)

### Security Observation

Public websites can unintentionally expose information that attackers can use for reconnaissance.

Even ordinary newspaper articles, employee information, and organizational details can become valuable intelligence when combined with other sources.

---

## 2. Discovering Employee Information – Our Team Page

Next, I navigated to the **Our Team** page.

The page contained a table listing the newspaper's employees, their job roles, and their email addresses.

The information included:

| Employee | Role | Email |
|---|---|---|
| Marguerite Holloway | Editor | marguerite.holloway@gazette.thm |
| Jamie Frostwood | Features Editor | jamie.frostwood@gazette.thm |
| Priya Danniston | Harbour Correspondent | priya.danniston@gazette.thm |
| Ade Marchetti | Business Desk | ade.marchetti@gazette.thm |
| Tomas Bell | Photography | tomas.bell@gazette.thm |
| Nell Okonkwo | Subscriptions | nell.okonkwo@gazette.thm |

### Screenshot – Gazette Employee Directory

![Gazette Employee Directory](../assets/day-05/02-staff-directory.png)

### Findings

From this page, I identified:

- Employee names.
- Job titles and responsibilities.
- Official email addresses.
- The organization's email naming convention.

The email format followed:

```text
firstname.lastname@gazette.thm
```

### Security Observation

An employee directory is useful for legitimate communication, but attackers can also use it to identify potential targets.

Knowing someone's name, role, and email address makes it easier to construct convincing spear-phishing emails.

---

## 3. Discovering Hidden Directories Using robots.txt

After exploring the publicly linked pages, I moved on to identifying directories that were not directly accessible through the website's navigation.

I accessed:

```text
http://MACHINE_IP/robots.txt
```

The file contained:

```text
User-agent: *
Allow: /
Disallow: /archive/
```

### Screenshot – robots.txt

![robots.txt](../assets/day-05/03-robots-txt.png)

### Understanding robots.txt

`robots.txt` is a file used by websites to communicate crawling instructions to search engine bots.

The directives mean:

- `User-agent: *` – Applies to all web crawlers.
- `Allow: /` – Allows crawling of the website's root path.
- `Disallow: /archive/` – Requests crawlers not to access or index the archive directory.

However, an important security concept here is that **robots.txt is not an access control mechanism.**

It does not prevent users or attackers from accessing the specified directory.

It simply communicates crawling preferences.

### Accessing the Unlinked Directory

Based on the information discovered in `robots.txt`, I navigated directly to:

```text
http://MACHINE_IP/archive/
```

The directory was accessible even though it was not linked from the public website.

This revealed the Gazette's internal Contributor Archive.

---

## 4. Exploring the Contributor Archive

The Contributor Archive contained information about the newspaper's contributors.

The page included usernames, employee names, professional responsibilities, and personal biographies.

One of the contributors was particularly interesting:

```text
Username: jfrostwood
Name: Jamie Frostwood
Role: Features Editor
```

The profile also contained a short biography mentioning Jamie's work at the Gazette since 2019 and responsibilities involving the town council, harbour redevelopment, and winter markets.

### Screenshot – Contributor Archive

![Contributor Archive](../assets/day-05/04-contributor-archive.png)

### Security Observation

The archive exposed additional information that wasn't available through the main navigation.

Combining the employee directory with the contributor archive provided a much clearer picture of the newspaper's employees.

At this stage, I had identified a potentially important username:

```text
jfrostwood
```

The next step was to determine where this username came from and what additional information could be extracted from it.

---

## 5. Extracting PDF Metadata Using ExifTool

While exploring the Contributor Archive, I discovered a downloadable document:

```text
Annual Report 2025 (PDF)
```

The document was named:

```text
WarevilleGazetteAnnualReport2025.pdf
```

Instead of only reading the visible contents of the PDF, I decided to inspect its metadata.

### What is Metadata?

Metadata is information stored inside a file that describes characteristics of that file.

Documents and images can contain information such as:

- Author or creator username.
- Creation date and modification date.
- Software used to create the document.
- Document title.
- File format and other properties.

This information may not be visible when simply opening a document.

### Tool Used: ExifTool

ExifTool is a command-line utility used to read, write, and edit metadata in various file formats.

I navigated to the Downloads directory:

```bash
cd Downloads/
```

Then executed:

```bash
exiftool WarevilleGazetteAnnualReport2025.pdf
```

### Screenshot – PDF Metadata Analysis

![ExifTool PDF Metadata](../assets/day-05/05-exiftool-metadata.png)

### Important Findings

The metadata revealed the following information:

| Metadata Field | Extracted Information |
|---|---|
| File Name | WarevilleGazetteAnnualReport2025.pdf |
| File Type | PDF |
| File Size | 2.4 KB |
| Author | jfrostwood |
| Creator | Microsoft Word |
| Producer | Microsoft Word |
| Title | The Wareville Gazette - Annual Report 2025 |
| Create Date | 2025-11-14 |

The most important discovery was the **Author** field.

```text
Author: jfrostwood
```

This username matched the contributor account discovered earlier in the archive.

### Why Was This Important?

The document's visible contents did not necessarily reveal who created it.

However, its metadata exposed the author's username.

This provided another intelligence source that could be correlated with publicly available information.

---

## 6. Connecting the Username to a Real Person

After extracting the username from the PDF metadata, I returned to the Contributor Archive.

I searched for:

```text
jfrostwood
```

The search identified a matching contributor profile.

The username was associated with:

```text
Username: jfrostwood
Name: Jamie Frostwood
Position: Features Editor
```

The biography provided additional information about Jamie's professional background and responsibilities.

### Screenshot – Username Identification

![Username Identification in Contributor Archive](../assets/day-05/06-username-identification.png)

### Intelligence Correlation

At this point, I could correlate information gathered from three different sources:

| Information Source | Information Discovered |
|---|---|
| Gazette Staff Page | Jamie Frostwood's name, role and email address |
| PDF Metadata | Author username: jfrostwood |
| Contributor Archive | Username linked to Jamie Frostwood's biography |

This demonstrated how information collected from separate public sources can be combined to build a more complete profile of an individual.

### The OSINT Connection

The investigation followed this sequence:

```text
Public Website
      |
      v
Employee Directory
      |
      v
robots.txt
      |
      v
Unlinked Contributor Archive
      |
      v
Annual Report PDF
      |
      v
ExifTool Metadata Extraction
      |
      v
Author Username: jfrostwood
      |
      v
Contributor Profile
      |
      v
Jamie Frostwood Identified
```

No passwords were stolen, no accounts were compromised, and no exploitation was necessary.

All the information came from publicly accessible resources.

---

# 🧠 Important Concepts Learned

## 1. Open Source Intelligence (OSINT)

OSINT stands for Open Source Intelligence.

It refers to the process of collecting, analyzing, and correlating information from publicly available sources.

Examples include:

- Public websites.
- Social media profiles.
- Employee directories.
- Public documents.
- Search engines.
- Online forums.
- Publicly available databases.

OSINT does not necessarily involve exploiting a system or accessing unauthorized information.

Its value comes from combining information that is already publicly available.

## 2. Website Reconnaissance

Website reconnaissance involves examining a website to identify useful information about its structure, content, and publicly accessible resources.

In this challenge, I used:

- Website navigation.
- Employee directories.
- `robots.txt`.
- Unlinked directories.

## 3. robots.txt

`robots.txt` communicates crawling instructions to search engine bots.

It is important to remember:

**Disallowing a directory in robots.txt does not protect it from unauthorized access.**

Sensitive resources should be protected using proper authentication and authorization mechanisms.

## 4. File Metadata

Metadata contains information about a file beyond its visible contents.

For example, a PDF may reveal:

- Author username.
- Creation timestamp.
- Document title.
- Software used to create it.

Tools such as ExifTool help security professionals inspect this information.

## 5. Username Enumeration and Correlation

Users frequently reuse the same usernames across different platforms.

Finding a username in one document or website can provide a starting point for identifying other publicly available profiles associated with that username.

Tools such as Sherlock and WhatsMyName can automate username searches across multiple platforms.

## 6. Targeted Phishing and Social Engineering

Attackers can use collected OSINT to make phishing emails appear legitimate.

Instead of sending generic messages, they can incorporate:

- Employee names.
- Job responsibilities.
- Personal interests.
- Organizational information.
- Familiar terminology.

This makes spear-phishing attacks more convincing.

---

# 🛡️ Security Recommendations

The investigation demonstrates why organizations should carefully manage their publicly exposed information.

Some important security practices include:

1. **Review Public Information:** Regularly audit employee directories, public profiles, and organizational websites.

2. **Secure Sensitive Directories:** Never rely on `robots.txt` to protect confidential resources. Implement authentication and authorization.

3. **Remove Sensitive Metadata:** Inspect documents before publishing them and remove unnecessary author information, usernames, and other sensitive metadata.

4. **Maintain Username Hygiene:** Avoid reusing organizational usernames across unrelated public platforms.

5. **Conduct OSINT Assessments:** Periodically evaluate what an external attacker can discover about an organization using publicly available information.

6. **Improve Phishing Awareness:** Train employees to recognize personalized phishing attempts, suspicious links, and unexpected requests.

7. **Verify Unexpected Communications:** Confirm unusual requests through an independent and trusted communication channel.

---

# 🏆 Challenge Completion

The investigation successfully demonstrated how attackers could gather information about Wareville residents and employees without directly compromising their systems.

The most important discovery was the connection between the PDF's author metadata and the contributor profile.

The username:

```text
jfrostwood
```

was linked to:

```text
Jamie Frostwood
```

This investigation demonstrated how publicly available information can be combined to create detailed intelligence about an individual.

---

# 💡 Key Takeaways

- OSINT is often the first stage of an attack.
- Publicly available information can reveal more than organizations expect.
- `robots.txt` is not a security mechanism.
- Unlinked directories may still be accessible.
- PDF metadata can expose usernames and author information.
- Reused usernames make cross-platform identity correlation easier.
- Personalized phishing becomes more convincing when attackers understand their targets.

**The biggest lesson from Day 05:**

> You don't always need to hack someone to learn about them. Sometimes, all you need to do is look carefully at what they've already published.

---

<p align="center">
  <b>🎄 Advent of Cyber 2026 – Day 05 Completed!</b>
  <br>
  <i>Learning how attackers think, one investigation at a time.</i>
</p>
