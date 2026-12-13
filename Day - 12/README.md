<div align="center">

# 🎄 Advent of Cyber 2026 — Day 12

### Last Cookie Standing | Web Application Security — Race Conditions

![Event](https://img.shields.io/badge/Event-Advent%20of%20Cyber%202026-red?style=for-the-badge)
![Day](https://img.shields.io/badge/Day-12-blue?style=for-the-badge)
![Topic](https://img.shields.io/badge/Topic-Race%20Conditions-orange?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

**Understand the timing. Exploit the race. Break the one-time rule. Secure the application.**

A hands-on write-up documenting Day 12 of TryHackMe's Advent of Cyber 2026, exploring how race conditions in web applications can allow multiple requests to perform an operation that should only happen once.

</div>

<p align="center">
  <img src="../assets/banner.png" alt="Advent of Cyber 2026 Banner" width="100%">
</p>

---

## 🎯 Objective

Investigate the Wareville Incident Review Portal and understand how an attacker can exploit a race condition in the backend's investigation token-generation process.

The challenge demonstrates how sending multiple concurrent requests can bypass a one-token-per-report restriction, resulting in multiple valid investigation tokens being generated for a single report.

## 📖 Story

McSkidy's Christmas season is not going as planned. Wareville should be full of lights, music, and celebrations, but suspicious web traffic is appearing across the town's applications.

The GET Bandits are systematically targeting Wareville's web applications, testing endpoints and looking for weaknesses.

The Wareville Incident Review Portal helps McSkidy investigate suspicious activity reports. Its AI-assisted incident reviewer analyses reports, classifies their risk level, and recommends whether an investigation token should be issued.

Under normal conditions, each report should generate only one investigation token.

However, the portal's records reveal something unusual: a single report has generated multiple valid investigation tokens.

The GET Bandits exploited a race condition in the backend. Multiple requests passed the same validation before the application updated the report's state.

McSkidy investigates the vulnerability to understand how the attackers generated multiple tokens from a single report.

## 🧠 Learning Objectives

- Understand how race conditions occur in web applications.
- Explain how concurrent requests interact with shared application state.
- Identify sensitive endpoints responsible for performing state-changing operations.
- Use Python to send multiple concurrent HTTP requests.
- Identify time-of-check to time-of-use (TOCTOU) vulnerabilities.
- Understand how atomic operations, database locking, and transactions prevent race conditions.
- Recognise the importance of enforcing business rules on the backend.

---

## 🔬 Investigation Methodology

### 1. Exploring the Wareville Incident Review Portal

The investigation begins with the Wareville Incident Review Portal.

The portal displays a suspicious security report containing the following information:

| Field | Value |
|---|---|
| Report ID | 12 |
| Title | Suspicious login activity detected |
| Source | Wareville Town Hall Portal |
| Failed Logins | 12 |
| Unknown IP | Yes |
| Sensitive Endpoint | `/admin/reports` |
| Status | Unprocessed |

The AI Incident Reviewer classifies the report as **High Risk** and recommends issuing an investigation token.

The AI only recommends the action. The backend is responsible for enforcing the security rules and generating the token.

<p align="center">
  <img src="../assets/day-12/01-incident-review-portal.png" alt="Wareville Incident Review Portal displaying suspicious report number 12 and AI risk assessment" width="90%">
</p>

### 2. Understanding the One-Token Rule

The portal enforces the following security rule:

> One report should only generate one investigation token.

Clicking **Issue Investigation Token** once generates a temporary investigation token.

After successful generation, the report's status changes:

| Before | After |
|---|---|
| Token issued: No | Token issued: Yes |

The application should reject any subsequent attempt to generate another token for the same report.

<p align="center">
  <img src="../assets/day-12/02-token-issued.png" alt="Investigation token successfully issued for report 12" width="90%">
</p>

Clicking the button again results in the following message:

```text
Token already issued for this report.
```

This confirms that the application correctly rejects duplicate requests when they are processed sequentially.

<p align="center">
  <img src="../assets/day-12/03-duplicate-token-rejected.png" alt="Application rejecting a second investigation token request" width="90%">
</p>

Before testing the race condition, click **Reset Lab** to restore the report to its initial state.

### 3. Identifying the Sensitive Endpoint

When the Issue Investigation Token button is clicked, the browser sends an HTTP request to the backend.

The sensitive endpoint is:

```http
POST /api/reports/12/issue-token
```

Breaking down the request:

| Component | Explanation |
|---|---|
| `POST` | HTTP method used to perform a state-changing operation. |
| `/api/reports/12/issue-token` | Endpoint responsible for generating an investigation token. |
| `12` | Identifier of the suspicious report. |
| Response | Contains the generated investigation token and operation status. |

This endpoint is responsible for checking whether a token already exists and generating a new one if the operation is permitted.

### 4. Understanding the Race Condition

A race condition occurs when multiple requests access or modify shared application data at nearly the same time, producing unexpected results due to the order or timing of execution.

Consider McSkidy's final Christmas cookie.

Two elves attempt to claim the same cookie simultaneously.

1. Elf A checks whether the cookie is available.
2. Elf B checks whether the cookie is available.
3. Both requests receive an available status.
4. Both elves successfully claim the cookie.

The problem is that the application has not updated the shared state before processing the second request.

The same issue occurs in the Wareville portal.

**Expected backend workflow:**

```text
Request Received
      |
      v
Check Existing Token
      |
      v
Token Already Exists?
      |
   +--+--+
   |     |
  Yes    No
   |     |
 Reject  Generate Token
         |
         v
    Mark Processed
         |
         v
       Success
```

**Vulnerable implementation logic:**

The backend performs three operations:

1. Check whether the report already has an investigation token.
2. Generate a new investigation token.
3. Mark the report as processed.

The vulnerability exists because these operations are not executed atomically.

Multiple requests can pass the initial validation before the report is marked as processed.

Consequently, several requests can generate tokens for the same report.

### 5. Writing a Python Script to Send Concurrent Requests

Instead of manually clicking the button repeatedly, Python's `concurrent.futures` module can be used to send multiple requests simultaneously.

The following script uses a thread pool to execute ten requests concurrently.

**Python Script — `day12.py`**

```python
import concurrent.futures
import requests

URL = "http://10.48.133.54/api/reports/12/issue-token"

def issue_token():
    response = requests.post(URL)
    return response.json()

with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
    results = list(executor.map(lambda _: issue_token(), range(10)))

for result in results:
    print(result)
```

**Code Explanation:**

| Component | Explanation |
|---|---|
| `concurrent.futures` | Provides high-level support for asynchronous execution using threads or processes. |
| `requests` | Sends HTTP requests to the target endpoint. |
| `ThreadPoolExecutor` | Creates a pool of worker threads. |
| `max_workers=10` | Allows up to ten worker threads to execute concurrently. |
| `executor.map()` | Executes the function across the supplied inputs. |
| `range(10)` | Creates ten requests to be executed. |
| `response.json()` | Converts the server's JSON response into a Python dictionary. |

<p align="center">
  <img src="../assets/day-12/04-python-concurrent-requests.png" alt="Python script using concurrent.futures and requests to issue ten concurrent HTTP requests" width="90%">
</p>

### 6. Executing the Concurrent Requests

Run the script:

```bash
python3 day12.py
```

The script sends ten POST requests to the investigation token endpoint.

The responses show that multiple requests successfully generated investigation tokens.

<p align="center">
  <img src="../assets/day-12/05-python-script-output.png" alt="Terminal output showing multiple successful investigation token responses" width="90%">
</p>

### 7. Inspecting the Token History

After executing the script, return to the Wareville Incident Review Portal and inspect the Token History section.

The application reveals multiple investigation tokens associated with the same report ID.

The Token History table displays:

- Multiple generated tokens.
- The same report ID: `12`.
- Identical issuance timestamps.
- The same source: AI-assisted review.

<p align="center">
  <img src="../assets/day-12/06-token-history.png" alt="Token History showing multiple investigation tokens generated for report 12" width="90%">
</p>

This confirms that the backend allowed multiple requests to generate tokens before updating the report's state.

### 8. Confirming the Race Condition

The portal identifies the security violation:

```text
SECURITY RULE

One report should only generate one investigation token.

SECURITY RULE VIOLATED
```

It also displays:

```text
Race condition detected:
this report generated multiple tokens.
```

The investigation is marked as complete, confirming that the backend failed to enforce the one-token-per-report rule under concurrent requests.

**Flag captured:**

```text
THM{one_token_too_many}
```

<p align="center">
  <img src="../assets/day-12/07-race-condition-confirmed.png" alt="Race condition confirmed and challenge flag THM{one_token_too_many} displayed" width="95%">
</p>

---

## 🛡️ How to Prevent Race Conditions

The root cause of this vulnerability is the failure to perform validation and state modification as one atomic operation.

A secure application must ensure that only one request can successfully perform an operation that is intended to happen once.

### 1. Atomic Operations

An atomic operation executes as a single indivisible unit.

The application should combine the validation and state update so that another request cannot interfere between these operations.

For example, instead of checking the token state separately and generating a token afterward, the backend should use an atomic conditional update.

### 2. Database Locking

Database locking prevents multiple transactions from modifying the same resource simultaneously.

For example, using `SELECT ... FOR UPDATE` inside a database transaction can lock the report record until the transaction completes.

This prevents another transaction from processing the same report concurrently.

### 3. Transactions and Unique Constraints

Database transactions help maintain consistency when multiple operations must succeed or fail together.

A unique database constraint can enforce the one-token-per-report rule at the database level.

For example:

```sql
CREATE TABLE investigation_tokens (
    id INT PRIMARY KEY AUTO_INCREMENT,
    report_id INT NOT NULL UNIQUE,
    token VARCHAR(100) NOT NULL UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

The `UNIQUE` constraint on `report_id` ensures that a report cannot have multiple token records.

Even if two requests reach the backend simultaneously, the database constraint prevents duplicate records.

### 4. Idempotency Controls

Idempotency ensures that repeating the same logical operation does not produce additional unintended side effects.

For example, an investigation token endpoint can use an idempotency key to recognise repeated requests belonging to the same operation.

Instead of generating another token, the backend can return the previously generated result.

### Additional Security Recommendations

- Enforce business rules on the server side.
- Never rely exclusively on frontend validation.
- Use atomic database operations for sensitive actions.
- Apply appropriate database locking.
- Use transactions for multi-step state changes.
- Enforce uniqueness constraints at the database level.
- Implement idempotency controls for sensitive endpoints.
- Test applications with concurrent requests to identify race conditions.

---

## 📚 Important Concepts Learned

| Concept | Key Takeaway |
|---|---|
| **Race Condition** | Occurs when concurrent operations interact with shared data and produce unexpected results due to timing. |
| **Concurrency** | Multiple operations execute during overlapping time periods. |
| **TOCTOU** | Time-of-Check to Time-of-Use vulnerability, where application state changes between validation and execution. |
| **Atomic Operation** | An indivisible operation that prevents interference during execution. |
| **Database Locking** | Controls concurrent access to shared database records. |
| **Database Transaction** | Groups operations into a consistent unit of work. |
| **Unique Constraint** | Prevents duplicate values or records in a database column. |
| **Idempotency** | Ensures repeated requests for the same logical operation do not create unintended additional effects. |
| **ThreadPoolExecutor** | Python utility for executing tasks concurrently using a pool of worker threads. |

## ✅ Challenge Completion

- [x] Explored the Wareville Incident Review Portal.
- [x] Identified the one-token-per-report security rule.
- [x] Inspected the investigation token endpoint.
- [x] Understood how race conditions occur.
- [x] Created a Python script using `concurrent.futures`.
- [x] Sent ten concurrent HTTP requests.
- [x] Observed multiple successful token-generation responses.
- [x] Inspected the Token History.
- [x] Confirmed the backend race condition.
- [x] Captured the challenge flag.
- [x] Studied mitigation techniques.

## 💡 Key Takeaways

Day 12 demonstrated how a seemingly simple backend operation can become vulnerable when multiple requests are processed concurrently.

The application correctly rejected duplicate requests when they were processed sequentially. However, concurrent requests exposed a flaw in the backend's validation and state-update logic.

The important lesson is that **checking a condition and performing an action are not necessarily safe when executed as separate operations.**

Security rules must be enforced consistently at the backend and database levels, regardless of how many requests arrive simultaneously.

Another important takeaway is that AI-assisted systems do not automatically enforce application security. The AI reviewer correctly classified the report and recommended an action, but the backend was responsible for ensuring that the action followed the application's security rules.

---

<div align="center">

**🎄 Day 12 Completed — Last Cookie Standing**

*One report. Multiple requests. Too many tokens.*

</div>
