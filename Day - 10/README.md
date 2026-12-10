<div align="center">

# 🎄 Advent of Cyber 2026 — Day 10

### Let Myself In | Web Application Security — SQL Injection

![Event](https://img.shields.io/badge/Event-Advent%20of%20Cyber%202026-red?style=for-the-badge)
![Day](https://img.shields.io/badge/Day-10-blue?style=for-the-badge)
![Topic](https://img.shields.io/badge/Topic-SQL%20Injection-orange?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

**Understand the vulnerability. Follow the query. Break the logic. Secure the application.**

A hands-on write-up documenting Day 10 of TryHackMe's Advent of Cyber 2026, where I explored how SQL injection can be used to bypass an application's authentication mechanism.

</div>

<p align="center">
  <img src="../assets/banner.png" alt="Advent of Cyber 2026 Banner" width="100%">
</p>

---

## 🎯 Objective

Investigate the Bank of Wareville Admin Portal and understand how an attacker can exploit an SQL injection vulnerability in a login form to bypass authentication without valid credentials.

The challenge demonstrates how unsafe handling of user input can alter the logic of a SQL query and grant access to a protected dashboard.

## 📖 Story

Wareville has been left deserted after a suspicious holiday giveaway email sent the town's residents away. McSkidy remains behind, monitoring the town's systems from the SOC hall.

An alert reveals that the GET Bandits have targeted the Bank of Wareville Admin Portal. They used an authentication bypass to get through the login page and left operational files on the dashboard.

McSkidy decides to reproduce the same technique to investigate the attackers' activity. The task is to identify the SQL injection flaw, bypass the login, and retrieve the information left behind.

## 🧠 Learning Objectives

- Understand authentication bypass vulnerabilities.
- Explain how SQL injection affects database queries.
- Identify how unsanitised user input can change SQL query logic.
- Understand tautologies and SQL comments in the context of a login bypass.
- Recognise the risks of exposing SQL query construction to users.
- Understand how parameterised queries prevent SQL injection.

---

## 🔬 Investigation Methodology

### 1. Inspecting the Bank Login Portal

The Bank of Wareville portal presents a username field and a password field. It also exposes a **Query Preview** panel that displays the SQL query being constructed as input is entered.

This panel makes it possible to observe how the application's input is incorporated into the query.

<p align="center">
  <img src="../assets/day-10/01-bank-login-portal.png" alt="Bank of Wareville admin login portal with SQL query preview" width="85%">
</p>

### 2. Understanding the Vulnerable Query

A typical login query checks whether the supplied username and password match a record in the database:

```sql
SELECT * FROM users
WHERE username = 'mcskidy'
AND password = 'letmein';
```

The vulnerability occurs when the application directly concatenates user input into the SQL statement instead of treating it strictly as data.

For this challenge, the authentication logic can be bypassed with the following input in the username field:

```sql
' OR 1=1 --
```

The resulting query becomes:

```sql
SELECT * FROM users
WHERE username = '' OR 1=1 -- ' AND password = '';
```

**Breaking down the payload:**

| Component | Explanation |
|---|---|
| `'` | Closes the original string value in the username condition. |
| `OR` | Adds an alternative condition to the SQL expression. |
| `1=1` | A tautology: this condition is always true. |
| `--` | Starts a SQL comment, causing the remainder of the query to be ignored in the applicable SQL syntax. |

Because `1=1` is always true, the condition no longer depends on a valid username. The comment also prevents the remaining password condition from being evaluated as part of the query.

### 3. Bypassing Authentication

By using the SQL injection flaw in the login form, the authentication check can be bypassed without supplying a valid password.

The portal grants access to the Bank of Wareville admin dashboard, confirming that the login logic was successfully manipulated.

<p align="center">
  <img src="../assets/day-10/02-authentication-bypass-dashboard.png" alt="Successful authentication bypass and Bank of Wareville admin dashboard" width="90%">
</p>

### 4. Capturing the Flag

After gaining access, the dashboard displays the challenge flag and the GET Bandits' operation files. The files contain information about the targets and endpoints the attackers have been probing across Wareville.

**Flag captured:**

```text
THM{SN34K3D_P45T_TH3_FRONT_DOOR}
```

---

## 🛡️ How to Prevent SQL Injection

The root cause is the direct concatenation of untrusted user input into a SQL query. The recommended approach is to use **parameterised queries**, also known as prepared statements.

### ❌ Vulnerable Approach

```python
query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"
cursor.execute(query)
```

In this implementation, user input becomes part of the SQL statement itself. An attacker can therefore change the structure and logic of the query.

### ✅ Secure Approach

```python
query = "SELECT * FROM users WHERE username = %s AND password = %s"
cursor.execute(query, (username, password))
```

With parameterised queries, the database treats the supplied values as data rather than executable SQL code. An input such as `' OR 1=1 --` is handled as a value instead of being interpreted as part of the query structure.

<p align="center">
  <img src="../assets/day-10/03-sql-injection-prevention.png" alt="Comparison of vulnerable SQL query construction and secure parameterised query" width="90%">
</p>

### Additional Security Recommendations

- Use parameterised queries or prepared statements for all database operations.
- Avoid building SQL statements through string concatenation.
- Apply least-privilege permissions to database accounts.
- Do not expose internal SQL query previews or debugging information in production.
- Implement secure authentication and server-side validation.
- Handle database errors safely without revealing sensitive implementation details.
- Review application code and test input-handling paths for injection vulnerabilities.

---

## 📚 Important Concepts Learned

| Concept | Key takeaway |
|---|---|
| **Authentication** | Verifies the identity of a user attempting to access an application. |
| **Authentication Bypass** | A flaw that allows access without valid authentication credentials. |
| **SQL Injection (SQLi)** | An injection vulnerability in which untrusted input changes the structure or logic of a SQL query. |
| **Tautology** | A condition that is always true, such as `1=1`. |
| **SQL Comment** | A comment marker such as `--` can make the database ignore the remainder of a query, depending on the SQL dialect and syntax. |
| **Parameterised Query** | Separates SQL code from user-supplied values, preventing those values from changing the query structure. |

## ✅ Challenge Completion

- [x] Inspected the Bank of Wareville login portal.
- [x] Analysed the SQL query generated by the login form.
- [x] Identified the SQL injection point.
- [x] Bypassed authentication in the lab.
- [x] Accessed the admin dashboard.
- [x] Retrieved the challenge flag.
- [x] Reviewed the vulnerable and secure query implementations.

## 💡 Key Takeaways

Day 10 demonstrated how a small mistake in query construction can undermine an application's entire authentication mechanism.

The important lesson is that user input must never be allowed to become part of executable SQL logic. Parameterised queries provide a reliable way to separate query structure from user-supplied data.

Understanding why the injection works is just as important as knowing the payload. The same reasoning helps identify insecure database interactions and implement effective remediation.

---

<div align="center">

**🎄 Day 10 Completed — Let Myself In**

*One input. One vulnerable query. An authentication bypass.*

</div>
