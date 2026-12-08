# 🎄 Advent of Cyber 2026 — Day 8
## Directory Brute-Forcing | Discovering Hidden Web Directories

![Advent of Cyber](https://img.shields.io/badge/Advent%20of%20Cyber-2026-red?style=for-the-badge&logo=tryhackme)
![Day](https://img.shields.io/badge/Day-08-blue?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)
![Category](https://img.shields.io/badge/Category-Web%20Security-orange?style=for-the-badge)

---

## 📌 Overview

On Day 8 of Advent of Cyber 2026, we investigate **The Wareville Gazette**, a local newspaper website that might be the next target of the GET Bandits.

McSkidy suspects that the attackers are exploiting forgotten or poorly secured web resources to gain unauthorized access to websites.

Our objective is to investigate the website, discover hidden directories and files, identify exposed configuration information, and gain access to the administrative panel.

This challenge introduces **Directory Brute-Forcing**, a web reconnaissance technique used to discover resources that are not publicly linked but are still accessible through direct HTTP requests.

Throughout this challenge, we use **Gobuster** to enumerate directories and files, identify an exposed `.env` configuration file, recover administrative credentials, and access the Gazette's CMS dashboard.

## 🎯 Learning Objectives

By completing this challenge, we learn how to:

- Understand how websites organize directories and files.
- Explain directory brute-forcing and dictionary-based attacks.
- Use Gobuster for web directory enumeration.
- Interpret HTTP response status codes during enumeration.
- Discover hidden administrative panels.
- Identify exposed configuration files.
- Understand the security risks of storing sensitive credentials in publicly accessible files.

---

## 🧠 1. Understanding Directory Brute-Forcing

Websites contain more resources than what we see on their homepages.

Behind the scenes, a website may contain:

- Administrative login pages.
- Configuration files.
- Backup directories.
- Internal application resources.
- Development and testing endpoints.

Some of these resources are not linked anywhere on the website. However, they may still be accessible if someone knows or guesses their URL.

This is where **Directory Brute-Forcing** comes into play.

Directory brute-forcing is a reconnaissance technique that automatically tests a list of commonly used directory and file names against a web server to identify existing resources.

### Dictionary Attack vs Pure Brute-Force

| Technique | Description |
|---|---|
| Dictionary Attack | Uses a predefined wordlist containing commonly used directory and file names. |
| Pure Brute-Force | Systematically tries every possible combination until a valid resource is discovered. |

In this challenge, we use a dictionary-based approach with Gobuster.

---

## 🔍 2. Initial Website Reconnaissance

We begin by accessing the target website:

**Target:** `http://10.48.164.139`

The website displays The Wareville Gazette, a local newspaper containing articles, categories, and a search feature.

At first glance, there is nothing unusual. However, there is no visible administrative login page.

Since websites typically require an administrative interface for managing articles and publishing content, we suspect that an admin panel exists somewhere on the server.

Instead of manually guessing URLs, we use Gobuster to discover hidden resources.

---

## ⚙️ 3. Directory Enumeration Using Gobuster

### What is Gobuster?

Gobuster is an open-source command-line tool written in Go that helps security professionals discover hidden directories, files, DNS subdomains, and other resources.

For this challenge, we use its directory enumeration mode.

### Initial Enumeration

We execute the following command:

```bash
gobuster dir -u http://10.48.164.139 -w /usr/share/wordlists/dirb/common.txt
```

### Command Breakdown

| Parameter | Description |
|---|---|
| `gobuster` | Launches Gobuster. |
| `dir` | Enables directory and file enumeration mode. |
| `-u` | Specifies the target URL. |
| `-w` | Specifies the wordlist used for enumeration. |
| `common.txt` | Contains commonly used directory and file names. |

### Enumeration Results

Gobuster discovers several resources:

| Discovered Resource | HTTP Status | Interpretation |
|---|---|---|
| `/.hta` | 403 | Forbidden |
| `/.htpasswd` | 403 | Forbidden |
| `/.htaccess` | 403 | Forbidden |
| `/admin` | 301 | Redirect |
| `/index.html` | 200 | Accessible |
| `/server-status` | 403 | Forbidden |

### Understanding HTTP Status Codes

| Status Code | Meaning |
|---|---|
| `200 OK` | The requested resource exists and is accessible. |
| `301 Moved Permanently` | The resource redirects to another location. |
| `403 Forbidden` | The server refuses access to the resource. |
| `404 Not Found` | The requested resource does not exist or is not available. |

### Important Discovery: `/admin`

One result immediately catches our attention:

```text
/admin    (Status: 301)
```

A `301` response indicates that the requested resource redirects to another location.

Gobuster reveals the redirect destination:

```text
http://10.48.164.139/admin/
```

This suggests that an administrative interface exists on the website.

We visit the discovered endpoint in our browser and find The Wareville Gazette Staff Portal login page.

However, we still need valid credentials to access it.

---

## 🔐 4. Discovering Exposed Configuration Files

Finding the administrative login page is only half the job.

We now need to identify whether the website exposes any sensitive files that could reveal administrative credentials.

Developers sometimes leave configuration files in publicly accessible directories. These files may contain sensitive information such as:

- Database credentials.
- Application usernames.
- Application passwords.
- API keys.
- Environment-specific settings.

One commonly used configuration file format is `.env`.

### Extending Gobuster Enumeration

Our initial scan focused on common directory and file names.

This time, we extend the enumeration to include files with the `.env` extension.

We execute:

```bash
gobuster dir -u http://10.48.164.139 -w /usr/share/wordlists/dirb/common.txt -x env
```

### Understanding the `-x` Parameter

The `-x` parameter tells Gobuster to append the specified extension to each word in the wordlist.

For example:

```text
config  → config.env
backup  → backup.env
admin   → admin.env
```

This allows us to discover configuration files that might otherwise go unnoticed.

### Enumeration Results

The second scan reveals an important discovery:

```text
/admin                (Status: 301)
/config.env           (Status: 200)
/index.html           (Status: 200)
```

### Important Discovery: `/config.env`

We have successfully discovered:

```text
/config.env    (Status: 200)
```

Unlike the previous results, this resource returns HTTP `200 OK`, meaning that the file is accessible.

This is a serious security misconfiguration because configuration files should never be publicly accessible.

---

## 🗝️ 5. Extracting Administrative Credentials

We navigate directly to the discovered configuration file:

```text
http://10.48.164.139/config.env
```

The browser displays the file contents in plain text.

### Exposed Configuration

```env
APP_NAME=Wareville Gazette CMS
CMS_USERNAME=admin
CMS_PASSWORD=Gazette2026!
```

The configuration file exposes the administrative credentials required to access the CMS.

We have now identified:

| Parameter | Discovered Value |
|---|---|
| Application | Wareville Gazette CMS |
| Username | `admin` |
| Password | `Gazette2026!` |

This demonstrates the risks associated with leaving sensitive configuration files inside publicly accessible web directories.

---

## 🖥️ 6. Accessing the Administrative Panel

Now that we have recovered the credentials, we return to the administrative login page:

```text
http://10.48.164.139/admin/
```

We enter the discovered credentials:

```text
Username: admin
Password: Gazette2026!
```

After successfully authenticating, we gain access to The Wareville Gazette CMS administrative dashboard.

### Staff Dashboard

The dashboard provides access to:

- Dashboard overview.
- Article management.
- Staff management.
- Application settings.
- Draft and published article statistics.

We have successfully accessed the administrative interface.

---

## 🚩 7. Capturing the Flag

After successfully logging into the administrative panel, the application displays the following flag:

```text
THM{WEBSITE_HACKED001}
```

### 🏁 Captured Flag

**`THM{WEBSITE_HACKED001}`**

This confirms that we successfully completed the challenge.

---

## 🛡️ 8. Security Analysis & Mitigation

The vulnerability in this challenge is primarily caused by improper exposure of sensitive application resources.

The GET Bandits could potentially compromise the Gazette because the website exposed information that should have remained private.

### Identified Security Issues

| Security Issue | Description | Potential Impact |
|---|---|---|
| Exposed Administrative Endpoint | The `/admin` endpoint was discoverable through enumeration. | Reveals the administrative attack surface. |
| Directory Enumeration | Common directory and file names could be discovered. | Helps attackers identify hidden resources. |
| Exposed Configuration File | The `config.env` file was publicly accessible. | Discloses sensitive application information. |
| Hardcoded Credentials | Administrative credentials were stored in an exposed configuration file. | Enables unauthorized administrative access. |

### Recommended Mitigations

**1. Protect Configuration Files**

Sensitive files such as `.env`, backups, and configuration files must never be served directly by the web server.

Store them outside the publicly accessible web root.

**2. Implement Proper Access Controls**

Administrative endpoints must enforce authentication and authorization on the server side.

Simply hiding an administrative URL is not an effective security measure.

**3. Secure Credential Storage**

Never expose plaintext credentials through publicly accessible files.

Use appropriate secret management solutions and secure password hashing for user authentication.

**4. Restrict Web Server Access**

Configure the web server to deny access to sensitive files and directories.

**5. Monitor Directory Enumeration Activity**

Monitor unusual patterns of repeated HTTP requests, especially requests targeting common administrative paths and configuration filenames.

Rate limiting and appropriate detection rules can help identify automated reconnaissance.

---

## 📚 9. Key Takeaways

Day 8 demonstrates how seemingly harmless web application misconfigurations can expose an entire administrative interface.

The most important lessons from this challenge are:

- Hidden directories are not necessarily protected directories.
- Directory brute-forcing helps discover resources that are not linked on a website.
- Gobuster automates directory and file enumeration using wordlists.
- HTTP status codes provide useful information during web reconnaissance.
- The `-x` parameter helps discover files with specific extensions.
- Exposed `.env` files can disclose sensitive application credentials.
- Administrative interfaces must rely on proper authentication and authorization, not obscurity.

**The key lesson: A resource that is not linked on a website is not necessarily inaccessible.**

---

## 🧰 Tools & Technologies Used

| Tool / Technology | Purpose |
|---|---|
| Gobuster | Directory and file enumeration. |
| DIRB Common Wordlist | Dictionary used for resource discovery. |
| Web Browser | Accessing the target website and discovered resources. |
| HTTP | Understanding server requests, responses, and status codes. |
| Linux Terminal | Executing reconnaissance commands. |

---

## 🏆 Challenge Completion

| Detail | Information |
|---|---|
| Event | Advent of Cyber 2026 |
| Day | 08 |
| Target | The Wareville Gazette |
| Category | Web Security |
| Technique | Directory Brute-Forcing |
| Primary Tool | Gobuster |
| Key Discovery | `/config.env` |
| Admin Endpoint | `/admin/` |
| Final Result | Successfully accessed the CMS |
| Flag | `THM{WEBSITE_HACKED001}` |
| Status | ✅ Solved |

---

*Another day, another vulnerability uncovered. Day 8 complete! 🎄*

**Next Stop:** Day 9 — Continuing the investigation into the GET Bandits.
