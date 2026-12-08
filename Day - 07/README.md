# 🎄 Advent of Cyber 2026 – Day 07: The GET Bandits

<p align="center">
  <img src="assets/banner.svg" alt="Advent of Cyber 2026 Banner" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Advent%20of%20Cyber-2026-red?style=for-the-badge&logo=tryhackme" alt="Advent of Cyber">
  <img src="https://img.shields.io/badge/Day-07-green?style=for-the-badge" alt="Day 07">
  <img src="https://img.shields.io/badge/Topic-Web%20Fundamentals-blue?style=for-the-badge" alt="Web Fundamentals">
  <img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge" alt="Completed">
</p>

---

# 🎯 Objective

Investigate the suspicious URL used in the phishing email that tricked Wareville into leaving the town for the holidays.

The objective is to understand how websites work internally by examining their HTML structure, CSS styling, DNS resolution, HTTP requests, and server responses.

Through this investigation, we uncover how the attackers created a fake holiday gift portal to collect sensitive information from Wareville employees.

---

# 📖 Story – The GET Bandits

With Wareville completely empty, McSkidy isn't ready to panic.

On Day 6, she used an LLM to investigate the phishing email that convinced Wareville employees to take an unexpected holiday.

Today, the investigation moves one step further.

Instead of examining the email itself, McSkidy focuses on the suspicious URL hidden inside it:

`https://tbfc-holiday-2026.thm/confirm`

The attackers designed this website to look like a legitimate TBFC holiday gift portal. Employees were encouraged to confirm their details and claim their Christmas gifts.

However, the website had a hidden purpose.

It collected confidential information, including employee roles, the systems they used, security tools, and even their system passwords.

McSkidy managed to save a copy of the website before the attackers disabled access.

Now, it's time to investigate how the website works, understand the underlying web technologies, and uncover the attackers behind the operation.

Meet the GET Bandits – Echo and Techo!

---

# 📚 Learning Objectives

Throughout this challenge, I explored:

- **HTML:** Understanding the structure and elements of a web page.
- **CSS:** Understanding how web pages are styled and presented.
- **JavaScript:** Learning how websites implement dynamic behaviour and interactivity.
- **DNS Resolution:** Understanding how domain names are translated into IP addresses.
- **HTTP Protocol:** Understanding how browsers communicate with web servers.
- **HTTP Methods:** Learning the differences between GET, POST, and DELETE.
- **HTTP Headers:** Understanding the additional information exchanged between clients and servers.
- **HTTP Status Codes:** Understanding server responses such as 200 OK and 404 Not Found.
- **Phishing Analysis:** Identifying how malicious websites collect sensitive information.

---

# 🔍 Investigation Methodology

## 1. Investigating the Suspicious Website

The investigation begins with the suspicious URL found in the phishing email:

```text
https://tbfc-holiday-2026.thm/confirm
```

The website impersonates a legitimate TBFC holiday gift portal.

The landing page asks employees to confirm their personal and departmental information to claim their Christmas gifts.

However, several things immediately raise suspicion:

- The website requests sensitive employee information.
- It asks for the current system password.
- It claims that the password is required for account verification.
- It requests information about the security tools used by the employee's team.

A legitimate HR portal should never request an employee's system password to verify their identity.

This is a major phishing indicator.

---

## 2. Understanding the HTML Source Code

HTML (HyperText Markup Language) defines the structure and content of a web page.

By examining the website's source code, we can understand how the phishing page was constructed.

The website contains the following HTML structure:

```html
<!DOCTYPE html>
<html>
<head>
    <title>TBFC Holiday Gift Portal</title>
    <style>
        body {
            background: #fdf6e3;
            font-family: Arial;
        }

        h1 {
            color: #1a4731;
        }

        button {
            background: #c9a84c;
            color: #1a4731;
        }
    </style>
</head>

<body>

    <h1>🎄 TBFC Holiday Gift Portal</h1>

    <p>Please confirm your details below.</p>

    <form method="POST" action="/submit">

        <label>Full Name</label>
        <input type="text" value="Sarah" />

        <label>Department / Team</label>
        <input type="text" />

        <label>Which systems and applications do you use daily?</label>
        <textarea></textarea>

        <label>For account verification, please enter your current system password</label>
        <input type="password" />

        <label>What security tools does your team use?</label>
        <textarea></textarea>

        <button type="submit">Claim My Gift →</button>

    </form>

</body>
</html>
```

### Important Observations

| HTML Element | Purpose |
|---|---|
| `<!DOCTYPE html>` | Declares the document as HTML5 |
| `<html>` | Root element of the webpage |
| `<head>` | Contains page metadata and styling |
| `<title>` | Defines the browser tab title |
| `<style>` | Contains CSS rules |
| `<body>` | Contains visible webpage content |
| `<form>` | Creates a form for collecting user input |
| `<input>` | Accepts user-provided information |
| `<textarea>` | Accepts longer text input |
| `<button>` | Provides a submission action |

### The Critical Finding

The most suspicious element is:

```html
<input type="password" />
```

The website specifically asks employees to enter their current system password.

This is a clear indication that the portal is designed to harvest credentials.

The form also contains:

```html
<form method="POST" action="/submit">
```

This tells us that the collected information is submitted to the server using an HTTP POST request.

**Screenshot – HTML Source Code Analysis**

![HTML Source Code](assets/03-http-request-response.png)

---

## 3. Understanding CSS and JavaScript

### CSS – Cascading Style Sheets

CSS controls the visual presentation of HTML elements.

It defines:

- Colours
- Fonts
- Backgrounds
- Layouts
- Alignment
- Element dimensions

For example:

```css
body {
    background-color: #fdf6e3;
    font-family: Arial;
}

h1 {
    color: #1a4731;
}

button {
    background: #c9a84c;
    color: #1a4731;
}
```

The phishing website uses Christmas-themed colours and a professional-looking interface to make the portal appear legitimate.

This demonstrates how attackers can use visual design and brand impersonation to increase the credibility of phishing websites.

### JavaScript

JavaScript provides dynamic behaviour and interactivity to websites.

It enables functionality such as:

- Animations
- Pop-ups
- Form validation
- Notifications
- Interactive elements

Unlike HTML and CSS, which define structure and appearance, JavaScript controls how a website behaves.

A simple phishing page may not even require JavaScript to collect information.

---

## 4. Understanding the Purpose of the Phishing Website

After examining the website, its actual purpose becomes clear.

The attackers want to collect confidential information from Wareville employees.

The form collects:

| Information | Potential Impact |
|---|---|
| Full Name | Identifies employees |
| Department / Team | Reveals organizational structure |
| Systems Used Daily | Exposes the technology environment |
| System Password | Enables potential account compromise |
| Security Tools | Reveals defensive technologies |

This information could help attackers understand the organization's infrastructure and prepare further attacks.

The website is therefore not simply a fake holiday portal.

It is a credential-harvesting and information-gathering operation.

---

## 5. Identifying the Attackers – The GET Bandits

The investigation introduces the GET Bandits, a duo consisting of:

- **Echo:** The green member.
- **Techo:** The red member.

They are associated with web applications and cyber attacks.

According to the challenge storyline, they are suspected of being behind the phishing email and the malicious website.

Their operation involves tricking employees into visiting a malicious website and submitting confidential information.

---

## 6. Understanding DNS Resolution

Before a browser can communicate with a website, it needs to determine the server's IP address.

This process is called **DNS (Domain Name System) resolution**.

DNS translates human-readable domain names into IP addresses.

For this investigation:

**Domain Name:**

```text
tbfc-holiday-2026.thm
```

**Resolved IP Address:**

```text
10.10.87.42
```

### DNS Resolution Workflow

1. The browser receives the requested domain name.
2. It queries the DNS resolver.
3. The DNS resolver returns the corresponding IP address.
4. The browser connects to the resolved IP address.
5. The browser requests the required webpage from the web server.

### Investigation Evidence

The challenge demonstrates the DNS lookup process:

```text
Domain: tbfc-holiday-2026.thm

Resolved IP:
10.10.87.42

Requested URL:
https://10.10.87.42
```

**Screenshot – DNS Resolution**

![DNS Resolution](assets/02-dns-resolutionn.png)

---

## 7. Understanding HTTP Requests and Responses

Once the browser resolves the domain name, it establishes communication with the web server.

This communication follows the rules of **HTTP (Hypertext Transfer Protocol)**.

HTTP follows a request-response model.

- The client sends an HTTP request.
- The server processes the request.
- The server returns an HTTP response.

### HTTP Request

When the browser initially accesses the phishing website, it sends a GET request.

Example:

```http
GET /confirm HTTP/1.1
Host: tbfc-holiday-2026.thm
User-Agent: Mozilla/5.0
Accept: text/html
```

### HTTP Response

The server responds with the requested webpage.

Example:

```http
HTTP/1.1 200 OK
Content-Type: text/html
Content-Length: 1842
Set-Cookie: session=abc123; HttpOnly
```

### Important Observations

| Header / Status | Explanation |
|---|---|
| `GET /confirm` | Requests the confirmation page |
| `Host` | Identifies the requested domain |
| `User-Agent` | Identifies the browser and its environment |
| `Accept` | Specifies acceptable response formats |
| `200 OK` | Indicates that the request was successful |
| `Content-Type` | Identifies the response content type |
| `Content-Length` | Specifies the response body size |
| `Set-Cookie` | Instructs the browser to store a cookie |
| `HttpOnly` | Prevents JavaScript from directly accessing that cookie |

The server successfully returns the phishing page with a `200 OK` status code.

**Screenshot – HTTP Request and Response**

![HTTP Request and Response](assets/03-http-request-responsee.png)

---

## 8. Understanding HTTP Methods

HTTP methods specify the action a client wants to perform on a server.

The challenge introduces three important methods.

| HTTP Method | Purpose | Example |
|---|---|---|
| GET | Retrieves information from a server | Opening a webpage |
| POST | Sends information to a server | Submitting a form |
| DELETE | Requests deletion of a resource | Deleting a user or comment |

### GET Request

When an employee opens the phishing website, the browser sends:

```http
GET /confirm HTTP/1.1
```

This requests the confirmation page.

### POST Request

When the employee clicks the **Claim My Gift** button, the browser submits the collected information.

The form specifies:

```html
<form method="POST" action="/submit">
```

The browser sends a request similar to:

```http
POST /submit HTTP/1.1
Host: tbfc-holiday-2026.thm
Content-Type: application/x-www-form-urlencoded
```

The submitted form data is transmitted to the server.

The information includes:

- Employee name
- Department
- Systems used
- System password
- Security tools

This is how the attackers collect the information entered by employees.

**Screenshot – Sensitive Information Exfiltration**

![POST Request and Data Collection](assets/04-post-data-exfiltration.png)

---

### Screenshot 03 — TBFC Holiday Gift Portal

![Phishing Webiste](assets/01-html-source.png)
The phishing website impersonates a legitimate TBFC Holiday Gift Portal, asking employees to confirm their details to claim a holiday gift.

The form collects several pieces of information, including the employee's full name, department, systems used daily, current system password, and the security tools used by their team.

**Security Observation:**

The most suspicious element is the request for the employee's current system password under the pretext of account verification. A legitimate HR portal should never request an employee's existing system password.

The attackers use a convincing holiday-themed design to establish trust and encourage employees to submit sensitive information.

Clicking the **Claim My Gift** button submits the collected information to the `/submit` endpoint using an HTTP POST request.

This is a classic example of a phishing website designed to harvest credentials and gather sensitive organizational information.

---

## 9. Understanding HTTPS

HTTPS (Hypertext Transfer Protocol Secure) is the secure version of HTTP.

It uses encryption to protect communication between the browser and the web server.

Important characteristics:

- Encrypts data transmitted between the client and server.
- Helps prevent unauthorized interception of network traffic.
- Uses TLS to secure communication.

However, HTTPS does not guarantee that a website is legitimate.

A phishing website can also use HTTPS.

Therefore, seeing a padlock symbol in the browser does not automatically mean that a website is trustworthy.

---

# 🧠 Important Concepts Learned

| Concept | What I Learned |
|---|---|
| HTML | Defines the structure and content of webpages |
| CSS | Controls the appearance and styling of webpages |
| JavaScript | Adds dynamic behaviour and interactivity |
| DNS | Translates domain names into IP addresses |
| HTTP | Defines communication between browsers and web servers |
| HTTPS | Secures HTTP communication through encryption |
| GET | Retrieves resources from a server |
| POST | Submits information to a server |
| DELETE | Requests removal of a resource |
| HTTP Headers | Provide additional information about requests and responses |
| HTTP Status Codes | Indicate the result of an HTTP request |
| Phishing | Uses deceptive communication and websites to steal information |
| Credential Harvesting | Collects usernames, passwords, and other authentication information |

---

# 🛡️ Security Recommendations

Based on the investigation, the following security practices can help prevent similar attacks:

1. **Verify URLs:** Always inspect domain names before entering sensitive information.
2. **Never Share System Passwords:** Legitimate HR portals should never request existing system passwords.
3. **Use Multi-Factor Authentication:** MFA adds another layer of protection if credentials are compromised.
4. **Implement Email Security:** Use phishing detection, spam filtering, and email authentication mechanisms.
5. **Inspect Suspicious Forms:** Be cautious when websites request unnecessary personal or organizational information.
6. **Monitor HTTP Traffic:** Analyze suspicious requests and unusual data submissions.
7. **User Awareness Training:** Educate employees about phishing emails, malicious links, and credential-harvesting websites.
8. **Verify HTTPS Certificates:** Check the website's identity rather than relying only on the padlock symbol.

---

# 🏆 Challenge Completion

**Advent of Cyber 2026 – Day 07: The GET Bandits**

Status: **Completed**

This challenge demonstrated how a malicious website can impersonate a legitimate portal to collect sensitive organizational information.

By examining the HTML source, understanding DNS resolution, and analyzing HTTP requests and responses, I learned how a browser communicates with web servers and how attackers can abuse these mechanisms.

---

# 💡 Key Takeaways

- HTML, CSS, and JavaScript are the fundamental building blocks of modern websites.
- DNS translates human-readable domain names into IP addresses.
- HTTP follows a request-response communication model.
- GET retrieves resources, while POST submits information.
- HTTP headers provide important details about client-server communication.
- HTTPS encrypts communication but does not guarantee website legitimacy.
- Phishing websites can look professional while secretly collecting sensitive information.
- Examining the source code and network requests can reveal the actual purpose of a suspicious website.

**The biggest lesson:** Never trust a website just because it looks legitimate. Always investigate the URL, inspect what information it requests, and understand where your data is going.

---

<p align="center">
  <b>🎄 Another day, another investigation!</b>
  <br>
  <i>One vulnerability at a time. One step closer to securing Wareville.</i>
  <br><br>
  <b>Advent of Cyber 2026 | Day 07 Completed</b>
</p>
