<p align="center">
  <img src="../assets/banner.png" alt="Advent of Cyber 2026 Banner" width="100%">
</p>

<h1 align="center">🎄 Advent of Cyber 2026 – Day 02</h1>

<h3 align="center">🔐 Password Security – The Weakest Link</h3>

<p align="center">
  <b>Platform:</b> TryHackMe |
  <b>Category:</b> Password Security |
  <b>Status:</b> ✅ Completed
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Advent%20of%20Cyber-2026-green?style=for-the-badge&logo=tryhackme" alt="Advent of Cyber 2026">
  <img src="https://img.shields.io/badge/Day-02-blue?style=for-the-badge" alt="Day 02">
  <img src="https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge" alt="Completed">
</p>

---

# 🎯 Objective

Investigate a password-related security incident affecting Wareville's critical gift-tracking system, understand how attackers exploit weak and reused passwords, and explore the effectiveness of password managers and Multi-Factor Authentication (MFA).

The challenge consists of three practical exercises:

1. **The Break-In** – Identifying weak and strong passwords.
2. **The Stalker's Notebook** – Predicting passwords using publicly available information.
3. **The Spare Key** – Understanding credential stuffing, password reuse, and MFA.

---

# 📖 The Story – A Password Security Incident

McSkidy's SOC dashboard had been blinking non-stop since dawn. Several alerts had appeared overnight, but one particular alert caught her attention.

Unauthorised access had been confirmed on **SleighTrack**, Wareville's mission-critical gift-tracking system.

An attacker had gained access to multiple elf accounts and tampered with shipment routes across three regions. If the incident wasn't contained quickly, Christmas deliveries would be disrupted.

During the investigation, McSkidy discovered something concerning: all the compromised accounts shared one common weakness.

Their passwords were extremely predictable.

Some examples included:

| Elf | Password |
|---|---|
| Elf Frosty | `snowflake123` |
| Elf Jingle | `santa` |
| Elf Tinsel | `wareville1` |

These passwords could easily be guessed or discovered through common password attacks.

With the immediate incident contained, McSkidy wanted to understand why these passwords failed and how to prevent similar incidents across Wareville.

---

# 📚 Concepts Covered

Before beginning the practical challenges, it is important to understand the password security concepts involved.

## 1. Password Strength

A weak password is one that an attacker can guess, crack, or discover with minimal effort.

Common characteristics of weak passwords include:

- Short passwords.
- Dictionary words.
- Common numerical sequences.
- Personal information.
- Predictable keyboard patterns.
- Common phrases and substitutions.

## 2. Common Password Attacks

| Attack | Description |
|---|---|
| Brute Force | Systematically tries possible character combinations until the correct password is found. |
| Dictionary Attack | Uses predefined lists of common words, phrases, and leaked passwords. |
| Credential Stuffing | Reuses stolen username and password combinations across multiple services. |

## 3. Password Managers

A password manager acts as a secure vault that generates and stores unique passwords for different accounts.

Instead of remembering multiple passwords, users only need to remember their master password.

Examples:

- [1Password](https://1password.com/)
- [KeePass](https://keepass.info/)

## 4. Multi-Factor Authentication (MFA)

MFA adds additional authentication requirements beyond a password.

Authentication factors generally fall into three categories:

| Factor | Examples |
|---|---|
| Something You Know | Password, PIN |
| Something You Have | Phone, authenticator application, hardware key |
| Something You Are | Fingerprint, facial recognition |

Even if an attacker obtains a password, MFA can prevent access without the additional authentication factor.

---

# 🔍 Investigation Methodology

## Challenge 01 – The Break-In

### Identifying Weak and Strong Passwords

The first challenge focused on understanding password strength.

I was presented with a collection of passwords and had to determine whether each password was strong enough to resist common password attacks.

There were **20 password assessments**, and I successfully identified all 20.

### Analysis

The challenge demonstrated why predictable passwords are dangerous.

Some examples of weak passwords include:

| Password | Reason |
|---|---|
| `123456` | Predictable numerical sequence |
| `password` | Common dictionary word |
| `sarah1990` | Personal information and birth year |
| `qwerty` | Keyboard pattern |
| `iloveyou` | Commonly used phrase |
| `Fluffy99` | Potential pet name combined with numbers |

The important lesson was that password security is not simply about adding numbers or special characters.

Passwords should be sufficiently long, unpredictable, and resistant to common guessing techniques.

### Screenshot – Password Assessment

<p align="center">
  <img src="../assets/day-02/01-password-strength.png" alt="Password Strength Assessment" width="100%">
  <br>
  <i>Identifying passwords that survive or get cracked during the password-strength assessment.</i>
</p>

### Result

✅ Successfully completed all 20 password assessments.

**Flag:**

`THM{Ch3ckl1st_B34ts_H4ck3rs}`

---

## Challenge 02 – The Stalker's Notebook

### Password Guessing Through OSINT

The second challenge demonstrated how attackers can exploit publicly available information to predict someone's password.

I was presented with three different social media profiles.

Each profile contained personal information that could potentially be used to construct a password.

The objective was to think like an attacker and identify the password someone might choose based on their public information.

### Investigation 1 – Elf Jake T.

I examined Jake's public profile and identified two interesting pieces of information:

- His graduation year was 2015.
- His car's nickname was Bessie.

Combining these details revealed the password:

**Identified Password:** `Bessie2015`

<p align="center">
  <img src="../assets/day-02/02-elf-jake-profile.png" alt="Elf Jake Social Media Profile" width="100%">
  <br>
  <i>Analysing Jake's public profile to identify password clues.</i>
</p>

### Investigation 2 – Elf Priya K.

Next, I examined Priya's profile.

Two important details stood out:

- Her cat's name was Milo.
- She mentioned that 2019 was the year she got married.

Combining these details revealed:

**Identified Password:** `Milo2019`

<p align="center">
  <img src="../assets/day-02/03-elf-priya-profile.png" alt="Elf Priya Social Media Profile" width="100%">
  <br>
  <i>Using publicly available personal information to predict Priya's password.</i>
</p>

### Investigation 3 – Elf Tom R.

Finally, I examined Tom's profile.

The relevant information included:

- His name was Tom.
- He mentioned winning a state championship in 2011.

This revealed the password:

**Identified Password:** `Tom2011`

<p align="center">
  <img src="../assets/day-02/04-elf-tom-profile.png" alt="Elf Tom Social Media Profile" width="100%">
  <br>
  <i>Identifying password clues from Tom's public profile.</i>
</p>

### Result

✅ Successfully identified all three passwords using publicly available information.

**Flag:**

`THM{Y0ur_P0st5_4r3_Clu35}`

### Key Observation

This challenge demonstrated how seemingly harmless information shared on social media can become useful to an attacker.

Information such as:

- Names and nicknames.
- Pet names.
- Birthdays and anniversaries.
- Graduation years.
- Favourite sports teams.

can help attackers construct targeted password guesses.

This is why passwords should never be based on easily discoverable personal information.

---

## Challenge 03 – The Spare Key

### Credential Stuffing, Password Reuse and MFA

The final challenge focused on one of the most dangerous password security practices: reusing the same password across multiple platforms.

The challenge introduced stolen credentials belonging to Elf Sam Rivera.

The provided credentials were:

| Field | Value |
|---|---|
| Email | `sam.rivera@example.com` |
| Stolen Password | `Sunshine2015` |

The objective was to investigate the impact of these stolen credentials and understand how additional authentication mechanisms could prevent account compromise.

### Step 1 – Testing the Stolen Credentials

I started by attempting to use the stolen credentials on different services.

The available platforms included:

- MailBox
- NorthBank
- Snapgram
- ShopMart

I first tested the stolen password on MailBox.

The application returned an incorrect-password message.

<p align="center">
  <img src="../assets/day-02/05-mailbox-stolen-credentials.png" alt="Testing Stolen Credentials on MailBox" width="100%">
  <br>
  <i>Initial login attempt using the stolen credentials on MailBox.</i>
</p>

I then attempted the same credentials on Snapgram.

The login attempt also returned an incorrect-password message.

<p align="center">
  <img src="../assets/day-02/06-snapgram-stolen-credentials.png" alt="Testing Stolen Credentials on Snapgram" width="100%">
  <br>
  <i>Testing the same stolen password on another platform.</i>
</p>

These initial attempts demonstrated that possessing a stolen password does not necessarily guarantee access to every account.

### Step 2 – Investigating the Password Vault

The next step was to investigate Elf Sam's password vault.

The vault revealed that the same password, `Sunshine2015`, had been reused across multiple services.

The findings were:

| Platform | Password Status |
|---|---|
| MailBox | ⚠️ Reused |
| NorthBank | ✅ Unique |
| Snapgram | ⚠️ Reused |
| ShopMart | ✅ Unique |
| PizzaGo | ⚠️ Reused |

<p align="center">
  <img src="../assets/day-02/07-password-vault.png" alt="Elf Sam Password Vault" width="100%">
  <br>
  <i>Password vault revealing reused passwords across multiple services.</i>
</p>

This was an important discovery.

If an attacker obtains a password from one compromised service, they can attempt to reuse it on other platforms.

This technique is known as **Credential Stuffing**.

### Step 3 – Understanding the Importance of Email Security

The challenge also demonstrated why an email account is particularly valuable to an attacker.

Access to someone's email can potentially allow an attacker to initiate password-reset requests on other services.

In other words, compromising the primary email account can create opportunities to compromise additional accounts.

The mailbox interface demonstrated this concept:

<p align="center">
  <img src="../assets/day-02/09-mailbox-access.png" alt="Elf Sam MailBox Account" width="100%">
  <br>
  <i>Access to Elf Sam's mailbox and its potential impact on other accounts.</i>
</p>

The challenge also demonstrated access to Sam's Snapgram account:

<p align="center">
  <img src="../assets/day-02/10-snapgram-account.png" alt="Elf Sam Snapgram Account" width="100%">
  <br>
  <i>Sam's social media account and the information accessible after account compromise.</i>
</p>

### Step 4 – Implementing Multi-Factor Authentication

The next important concept was Multi-Factor Authentication.

Even if an attacker obtains the correct password, additional authentication can prevent unauthorised access.

The challenge demonstrated this through CloudDrive.

After the password was accepted, the application displayed a message confirming that a six-digit verification code had been sent to Elf Sam's registered phone.

The attacker still needed the additional verification code to proceed.

<p align="center">
  <img src="../assets/day-02/08-cloud-drive-mfa.png" alt="CloudDrive Multi-Factor Authentication" width="100%">
  <br>
  <i>CloudDrive requesting an additional verification code after successful password authentication.</i>
</p>

This demonstrated the importance of using multiple authentication factors.

A stolen password alone should not be sufficient to access an account protected by properly implemented MFA.

### Result

✅ Successfully completed the credential security and MFA challenge.

**Flag:**

`THM{MFA_St0ps_Br34ch3s}`

---

# 🛡️ Evidence Correlation

The three challenges demonstrated different ways in which attackers can exploit poor password practices.

| Challenge | Observation | Security Implication |
|---|---|---|
| The Break-In | Predictable and weak passwords | Vulnerable to brute-force and dictionary attacks |
| The Stalker's Notebook | Personal information available publicly | Enables targeted password guessing |
| The Spare Key | Password reuse across multiple platforms | Enables credential stuffing and account compromise |
| The Spare Key | Additional verification required | MFA adds another layer of protection |

The overall lesson is that password security requires more than simply choosing a complicated password.

Users must also avoid password reuse, protect their primary email accounts, and enable additional authentication mechanisms.

---

# 🔧 Remediation and Security Best Practices

Based on the challenges, the following security practices can significantly reduce password-related risks.

### 1. Use Strong Passwords

- Use long and unpredictable passwords.
- Avoid common dictionary words and predictable patterns.
- Never use easily discoverable personal information.

### 2. Avoid Password Reuse

- Use a different password for every service.
- Never reuse passwords exposed in previous breaches.
- Change compromised passwords immediately.

### 3. Use a Password Manager

Password managers can generate and securely store unique passwords for different accounts.

Recommended tools:

- [1Password](https://1password.com/)
- [KeePass](https://keepass.info/)

### 4. Enable Multi-Factor Authentication

- Enable MFA wherever possible.
- Prefer authenticator applications or hardware security keys.
- Protect recovery methods and registered devices.

### 5. Protect Email Accounts

- Use a unique and strong email password.
- Enable MFA.
- Monitor suspicious login activity.
- Secure account recovery options.

---

# 🏁 Challenge Completion

All three challenges were successfully completed.

| No. | Challenge | Status |
|---|---|---|
| 01 | The Break-In | ✅ Completed |
| 02 | The Stalker's Notebook | ✅ Completed |
| 03 | The Spare Key | ✅ Completed |

### 🚩 Flags Collected

| Challenge | Flag |
|---|---|
| The Break-In | `THM{Ch3ckl1st_B34ts_H4ck3rs}` |
| The Stalker's Notebook | `THM{Y0ur_P0st5_4r3_Clu35}` |
| The Spare Key | `THM{MFA_St0ps_Br34ch3s}` |

<p align="center">
  <img src="../assets/day-02/11-challenge-flags.png" alt="Day 02 Challenge Flags" width="100%">
  <br>
  <i>All three Day 02 challenge flags successfully submitted.</i>
</p>

---

# 💡 Key Takeaways

Day 02 provided a practical understanding of how weak passwords and poor authentication practices can lead to serious security incidents.

The three challenges covered different aspects of password security:

- **The Break-In:** Understanding password strength and common password attacks.
- **The Stalker's Notebook:** Learning how OSINT can help attackers predict passwords using publicly available information.
- **The Spare Key:** Understanding credential stuffing, password reuse, email account security, and the importance of MFA.

One of the most important lessons from today is that even a strong password cannot provide complete protection if it is reused across multiple services or exposed through phishing.

Password managers, unique passwords, and MFA work together to significantly reduce the risk of account compromise.

**A single compromised password should never become the key to every account.**

---

# 📖 References

- [TryHackMe – Advent of Cyber 2026](https://tryhackme.com/)
- [OWASP – Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [OWASP – Credential Stuffing Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Credential_Stuffing_Prevention_Cheat_Sheet.html)
- [NIST – Digital Identity Guidelines](https://pages.nist.gov/800-63-4/)

---

<p align="center">
  🎄 <b>Day 02 Successfully Completed!</b> 🎄
  <br><br>
  <i>Learning something new every day, one challenge at a time.</i>
  <br><br>
  <b>On to Day 03! 🚀</b>
</p>
