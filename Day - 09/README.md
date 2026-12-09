<div align="center">

<img src="../assets/banner.png" alt="Advent of Cyber 2026 Banner" width="100%">

# 🎄 Advent of Cyber 2026

### Day 09 – Next Door Neighbour

**Room:** Next Door Neighbour – IDOR  
**Platform:** TryHackMe  
**Category:** Web Security  
**Difficulty:** Beginner

![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)
![Category](https://img.shields.io/badge/Category-Web%20Security-blue?style=for-the-badge)
![Topic](https://img.shields.io/badge/Topic-IDOR-red?style=for-the-badge)
![Advent of Cyber](https://img.shields.io/badge/TryHackMe-Advent%20of%20Cyber%202026-green?style=for-the-badge)

</div>

---

# 🎯 Objective

Investigate a vulnerability in Wareville Gazette's subscriber portal and exploit an **Insecure Direct Object Reference (IDOR)** vulnerability to access another subscriber's private account information.

The primary objectives were:

- Understand what IDOR vulnerabilities are and why they occur.
- Identify user-controlled parameters in URLs.
- Modify object references to access another user's information.
- Understand the difference between authentication and authorization.
- Retrieve sensitive information from another user's account.
- Learn why hiding or encoding object identifiers does not fix IDOR vulnerabilities.

---

# 📖 Story

McSkidy has identified the GET Bandits as the attackers responsible for targeting websites across Wareville.

Now, she is concerned about the Gazette's subscriber portal, which stores sensitive information belonging to thousands of residents, including names, addresses, and payment details.

Rather than waiting to discover how much damage the attackers have caused, McSkidy decides to investigate the portal herself.

She logs in using her own subscriber credentials and examines how the application retrieves account information.

What she discovers is a serious security flaw: the website trusts a number supplied in the URL without checking whether the authenticated user is authorized to access the corresponding account.

By changing a single number, McSkidy can access another subscriber's private information.

This vulnerability is known as **Insecure Direct Object Reference (IDOR)**.

---

# 📚 Learning Objectives

1. Understand what an IDOR vulnerability is.
2. Identify object references in URLs.
3. Manipulate URL parameters to access unauthorized resources.
4. Understand how account enumeration works.
5. Differentiate authentication from authorization.
6. Understand why Base64 encoding and unpredictable identifiers are not sufficient security measures.
7. Learn how proper server-side authorization prevents IDOR.

---

# 🔍 Investigation Methodology

## 1. Accessing the Subscriber Portal

The first step was to access the Wareville Gazette subscriber portal.

The application provided a sign-in page where subscribers could authenticate and manage their accounts.

The credentials provided in the challenge were:

```text
Username: mcskidy
Password: h0meAl0ne2026
```

After successfully logging in, we were redirected to McSkidy's subscriber account page.

**Screenshot – Subscriber Login Page**

![Subscriber Login](../assets/day-09/03-subscriber-login.png)

---

## 2. Examining the Account Information

After authentication, the application displayed McSkidy's subscriber information.

The account page contained:

- Subscriber name
- Subscriber reference number
- Subscription details
- Email address
- Delivery address
- Membership date
- Private account notes

The important observation was the URL in the browser's address bar.

The URL followed this structure:

```text
http://10.48.133.160/account.php?user_id=54
```

Here:

| Component | Description |
|---|---|
| `account.php` | Account page |
| `user_id` | URL parameter |
| `54` | Subscriber's account identifier |

The application was using the `user_id` parameter to determine which subscriber's information should be displayed.

This indicated that the application might be trusting user-controlled input without performing proper authorization checks.

**Screenshot – McSkidy's Subscriber Account**

![McSkidy Account](../assets/day-09/02-mcskidy-account.png)

---

## 3. Identifying the IDOR Vulnerability

The next step was to test whether changing the `user_id` parameter would allow access to another subscriber's account.

The original URL was:

```text
http://10.48.133.160/account.php?user_id=54
```

I changed the account identifier from `54` to another value.

For example:

```text
http://10.48.133.160/account.php?user_id=1
```

After submitting the modified URL, the application displayed another subscriber's account information.

This confirmed that the application was not properly verifying whether the authenticated user had permission to access the requested account.

The vulnerability was an **Insecure Direct Object Reference (IDOR)**.

---

## 4. Understanding Account Enumeration

After confirming the vulnerability, we explored how different account identifiers returned different subscriber records.

The application appeared to assign sequential numeric identifiers to subscriber accounts.

By changing the `user_id` value, we could retrieve information associated with different accounts.

This process is known as **enumeration**.

For example:

| User ID | Result |
|---|---|
| `54` | McSkidy's account |
| `1` | Gazette Head of Security's account |

The challenge specifically directed us to investigate the account associated with:

```text
user_id=1
```

This account belonged to the Gazette's Head of Security.

---

## 5. Retrieving the Sensitive Information

Accessing the account with `user_id=1` revealed the subscriber's private account information.

The account belonged to **Wendell Barlowe**, who was identified as the Gazette's Head of Security.

The private account notes contained information about the suspicious activity occurring across Wareville.

Most importantly, the notes also contained the challenge flag.

**Screenshot – Head of Security's Account and Captured Flag**

![Flag Captured](../assets/day-09/01-flag-captured.png)

### 🏁 Flag Captured

```text
THM{n3v3r_ch3ck3d_th3_t1ck3t}
```

---

# 🧠 Important Concepts Learned

## 1. What is IDOR?

IDOR stands for **Insecure Direct Object Reference**.

It is an access control vulnerability that occurs when an application uses user-controlled input to directly reference internal objects, such as:

- User accounts
- Customer records
- Documents
- Orders
- Invoices
- Database records

If the application does not verify whether the authenticated user is authorized to access the requested object, an attacker may access another user's private information.

### Example

```text
/account.php?user_id=54
```

Changing the parameter:

```text
/account.php?user_id=1
```

If the application displays another user's account without checking permissions, an IDOR vulnerability exists.

## 2. Authentication vs Authorization

One of the most important concepts from this challenge was understanding the difference between authentication and authorization.

| Authentication | Authorization |
|---|---|
| Determines who you are. | Determines what you are allowed to access. |
| Usually performed through login credentials. | Performed through access control checks. |
| Verifies user identity. | Verifies user permissions. |
| Example: Logging in as McSkidy. | Example: Checking whether McSkidy can access account 1. |

The Gazette portal successfully authenticated McSkidy but failed to authorize her access to other subscribers' accounts.

**Being authenticated does not mean you are authorized to access every resource.**

## 3. Parameter Manipulation

Applications frequently use URL parameters to identify resources.

For example:

```text
/profile.php?id=10
```

An attacker may attempt to modify the parameter:

```text
/profile.php?id=11
```

If the application does not enforce proper authorization, this can expose another user's information.

## 4. Enumeration

Enumeration involves systematically testing different identifiers to discover valid resources or records.

In this challenge, subscriber accounts were associated with sequential numeric identifiers.

An attacker could potentially enumerate these identifiers and retrieve multiple subscriber records.

## 5. Why Base64 Encoding Does Not Fix IDOR

One possible mistake developers make is attempting to hide object identifiers using Base64 encoding.

For example:

```text
54
```

Encoded in Base64:

```text
NTQ=
```

However, Base64 is an encoding mechanism, not encryption.

It can easily be decoded:

```bash
echo "NTQ=" | base64 -d
```

Output:

```text
54
```

An attacker can decode the identifier, modify it, and encode it again.

Therefore, Base64 encoding does not provide access control.

## 6. Why Random Identifiers Are Not Enough

Replacing sequential identifiers with unpredictable identifiers can make enumeration more difficult.

However, this is not a complete solution.

If an attacker obtains a valid identifier through a shared link, forwarded email, or another source, the application may still expose the corresponding resource.

The actual solution is proper server-side authorization.

---

# 🛡️ Security Recommendations

To prevent IDOR vulnerabilities, developers should implement the following security measures:

| Security Measure | Description |
|---|---|
| Server-side authorization | Verify permissions for every resource request. |
| Object ownership validation | Ensure users can only access resources they are authorized to view. |
| Access control checks | Enforce authorization independently of authentication. |
| Indirect object references | Avoid exposing direct internal database identifiers where practical. |
| Random identifiers | Use unpredictable identifiers as an additional defense, not as the primary solution. |
| Security testing | Test endpoints for unauthorized access using different user accounts. |
| Logging and monitoring | Monitor suspicious attempts to access multiple account identifiers. |

**Important:** Authorization must be enforced on the server. Security checks implemented only in the browser can be bypassed.

---

# 🏆 Challenge Completion

Successfully completed **Day 09 – Next Door Neighbour (IDOR)** of TryHackMe Advent of Cyber 2026.

During this challenge, I:

- Authenticated to the subscriber portal.
- Examined the account URL and identified the `user_id` parameter.
- Modified the parameter to access another subscriber's account.
- Confirmed the presence of an IDOR vulnerability.
- Retrieved the Gazette Head of Security's private account information.
- Captured the challenge flag.

### Final Flag

```text
THM{n3v3r_ch3ck3d_th3_t1ck3t}
```

**Status: COMPLETED ✅**

---

# 💡 Key Takeaways

Day 09 demonstrated how a seemingly harmless URL parameter can expose sensitive information when an application fails to implement proper authorization.

The most important lesson is that authentication and authorization are two separate security mechanisms.

A user successfully logging in does not mean they should be able to access every resource within the application.

IDOR vulnerabilities can expose personal information, financial records, private documents, and entire databases.

**Never trust a user-controlled object reference without verifying authorization on the server.**

---

<div align="center">

### 🎄 Another Day, Another Vulnerability Discovered!

**09 / 24 Days Completed**

Keep learning. Keep hacking. Stay curious. 🔐

*Advent of Cyber 2026 – TryHackMe*

</div>
