<div align="center">

<img src="../assets/banner.png" alt="Advent of Cyber 2026 Banner" width="100%">

# 🎄 Advent of Cyber 2026 — Day 08
## Directory Brute-Forcing: Finding Hidden Pages

![Advent of Cyber](https://img.shields.io/badge/Advent%20of%20Cyber-2026-red?style=for-the-badge)
![Day](https://img.shields.io/badge/Day-08-blue?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge)
![Tool](https://img.shields.io/badge/Tool-Gobuster-orange?style=for-the-badge)

**Room:** Advent of Cyber 2026 — Day 08  
**Target:** The Wareville Gazette  
**Focus:** Directory and file enumeration using Gobuster

</div>

---

## 🎯 Objective

Investigate The Wareville Gazette website, discover pages and files that are not linked from its homepage, identify an exposed configuration file, and use the credentials found in that file to access the staff administration panel.

This exercise demonstrates why obscurity is not access control: an unlinked endpoint can still be discovered by systematically requesting likely directory and file names.

## 📖 Story

McSkidy has been monitoring the GET Bandits. Their targets have one thing in common: a website. Rather than physically breaking into a location, the attackers explore websites and look for pages or files that developers have left exposed.

Their next target is The Wareville Gazette, the town's local newspaper. McSkidy asks us to inspect the website before the bandits find something useful.

The task introduces directory brute-forcing: using a wordlist and an automated tool to discover web resources that are not advertised through the site's navigation.

## 🧠 Learning Objectives

By completing this room, I learned how to:

- Explain what hidden web pages and directories are.
- Understand directory brute-forcing and dictionary-based enumeration.
- Use Gobuster to discover directories and files on a web server.
- Use file-extension enumeration to search for files such as `.env`.
- Recognize the security impact of publicly exposed configuration files.
- Understand why sensitive administrative functionality must be protected by authentication and authorization.

---

## 🔎 Investigation Methodology

### 1. Initial Website Reconnaissance

I started by visiting the target website:

```text
http://10.48.164.139
```

The homepage displayed the Wareville Gazette, including its news articles, navigation bar, and search field. There was no visible link to a staff login page or administration panel.

This did not prove that an admin page was absent. A web resource can exist on the server without being linked from the public homepage.

![The Wareville Gazette homepage](../assets/day-08/06-gazette-homepage.png)

### 2. Directory Enumeration with Gobuster

I used Gobuster in directory enumeration mode with the commonly available DIRB wordlist:

```bash
gobuster dir -u http://10.48.164.139 -w /usr/share/wordlists/dirb/common.txt
```

**Command breakdown:**

| Argument | Purpose |
|---|---|
| `gobuster` | Starts the Gobuster tool. |
| `dir` | Selects directory and file enumeration mode. |
| `-u` | Specifies the target URL. |
| `-w` | Specifies the wordlist containing candidate names. |

Gobuster requests each candidate path and reports responses that differ from the configured negative status code.

The scan identified `/admin` and returned **301**, indicating a redirect to `/admin/`. This revealed a staff-facing endpoint that was not linked from the homepage.

![Gobuster directory enumeration results](../assets/day-08/05-gobuster-directory-enumeration.png)

### 3. Discovering the Admin Login Page

I opened the discovered endpoint:

```text
http://10.48.164.139/admin/
```

The page presented The Wareville Gazette Staff Portal login form. Finding the endpoint exposed the login page, but it did not by itself grant access to the administrative functionality.

![The Gazette staff login page](../assets/day-08/04-admin-login-page.png)

### 4. Searching for Exposed Configuration Files

The next step was to look for configuration files. Developers sometimes use `.env` files to store application settings, and these files should not be publicly accessible.

I reran Gobuster with the `-x env` option:

```bash
gobuster dir -u http://10.48.164.139 -w /usr/share/wordlists/dirb/common.txt -x env
```

The `-x env` option tells Gobuster to append the `.env` extension to candidate names. This allows it to test paths such as `config.env` in addition to ordinary directory names.

The scan discovered:

```text
/config.env    (Status: 200)
```

A **200 OK** response indicated that the file was accessible through the web server.

![Gobuster enumeration with the env extension](../assets/day-08/03-gobuster-env-enumeration.png)

### 5. Inspecting the Exposed Configuration File

I opened the discovered file directly:

```text
http://10.48.164.139/config.env
```

The server returned the configuration contents as plain text. The file exposed the CMS login details:

```env
APP_NAME=Wareville Gazette CMS
CMS_USERNAME=admin
CMS_PASSWORD=Gazette2026!
```

This was the critical security issue in the exercise: sensitive application credentials were stored in a file that could be requested without authentication.

![Exposed config.env file](../assets/day-08/02-exposed-config-env.png)

### 6. Accessing the Staff Dashboard

Using the credentials disclosed in `config.env`, I returned to the staff login page and authenticated with:

| Field | Value |
|---|---|
| Username | `admin` |
| Password | `Gazette2026!` |

After successful authentication, I reached the Gazette's staff dashboard. The page displayed the CMS administration interface, including dashboard statistics and draft articles.

The dashboard also displayed the room's completion flag:

```text
THM{WEBSITE_HACKED001}
```

![Authenticated Gazette admin dashboard and captured flag](../assets/day-08/01-gazette-admin-dashboard.png)

---

## 🧩 Key Concepts Learned

### Directory Brute-Forcing

Directory brute-forcing is a web content discovery technique that automatically tests a list of likely resource names against a target web server.

Instead of manually guessing paths one by one, a tool such as Gobuster uses a wordlist to test many candidate paths efficiently.

### Dictionary Attack vs. Pure Brute-Force

- **Dictionary attack:** Tests likely values from a prepared wordlist. Gobuster's wordlist-based directory discovery follows this approach.
- **Pure brute-force:** Systematically tests every possible value in a defined character set or search space. This is generally more exhaustive but can be significantly slower.

### HTTP Status Codes Observed

| Status Code | Meaning | Observation |
|---|---|---|
| `200 OK` | The requested resource was found and returned successfully. | `/config.env` and `/index.html` |
| `301 Moved Permanently` | The requested path redirects to another location. | `/admin` redirected to `/admin/` |
| `403 Forbidden` | The server understood the request but refused access. | Several restricted server files |

A `403` response can still reveal that a resource or path exists, even though its contents are not accessible.

### Exposed Configuration Files

Configuration files can contain sensitive information, including application credentials and other environment-specific settings. Leaving such files inside a publicly served web directory can expose secrets to unauthenticated visitors.

---

## 🛡️ Security Recommendations

1. **Do not rely on hidden URLs:** An unlinked admin page is still discoverable. Enforce authentication and authorization on every sensitive endpoint.
2. **Keep secrets outside the web root:** Environment files and configuration files should not be directly retrievable by web clients.
3. **Apply least privilege:** Administrative accounts should have only the permissions required for their roles.
4. **Protect credentials:** Store secrets securely, restrict file permissions, and rotate credentials if they are exposed.
5. **Monitor enumeration activity:** Repeated requests for many paths in a short period can indicate automated content discovery and should be monitored.
6. **Review deployment artifacts:** Remove backup files, development files, and configuration artifacts before deploying an application.

---

## ✅ Challenge Completion

<div align="center">

### 🎉 Day 08 — Completed!

**Discovered the admin endpoint → Found the exposed `config.env` file → Retrieved the CMS credentials → Accessed the staff dashboard.**

```text
THM{WEBSITE_HACKED001}
```

</div>

## 💡 Key Takeaways

- A page does not need to be linked from the homepage to be accessible.
- Gobuster can automate directory and file discovery using wordlists.
- The `-x` option helps enumerate files with specific extensions.
- A publicly accessible `.env` file can disclose sensitive credentials.
- Hiding an administrative URL is not a substitute for proper access control.
- Sensitive configuration files must never be exposed through the public web root.

---

<div align="center">

**Advent of Cyber 2026 · Day 08**

*Learning one security concept at a time. Finding what should not be exposed.*

</div>
