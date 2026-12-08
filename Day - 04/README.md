<p align="center">
  <img src="screenshots/banner.svg" alt="Advent of Cyber 2026 Banner" width="100%">
</p>

# 🎄 Advent of Cyber 2026 – Day 04

## 🐧 /home Alone – Linux Command Line Fundamentals

[![TryHackMe](https://img.shields.io/badge/TryHackMe-Advent%20of%20Cyber%202026-red?style=for-the-badge&logo=tryhackme)](https://tryhackme.com/adventofcyber26)
[![Day](https://img.shields.io/badge/Day-04-brightgreen?style=for-the-badge)]()
[![Category](https://img.shields.io/badge/Category-Linux-blue?style=for-the-badge)]()
[![Difficulty](https://img.shields.io/badge/Difficulty-Easy-success?style=for-the-badge)]()

> **Discover the secrets of Christmas past by learning the basics of the Linux CLI.**

Welcome to Day 04 of TryHackMe's Advent of Cyber 2026!

Today, we step into the world of Linux command-line fundamentals. During a routine inventory of Wareville's Data Centre, McSkidy discovers an old test machine that she had completely forgotten about.

The machine has been running unattended for over a year, and an old web service is still active.

Our mission is to investigate this forgotten machine, understand its environment, inspect its files and running services, and uncover the secret hidden inside an old Bash script.

---

## 📌 Challenge Information

| Field | Details |
|---|---|
| Event | Advent of Cyber 2026 |
| Day | Day 04 |
| Room | /home Alone |
| Platform | TryHackMe |
| Category | Linux |
| Difficulty | Easy |
| Target Machine | ECTO1-WEB |
| Username | mcskidy |
| Main Objective | Investigate a forgotten Linux machine and uncover a hidden secret |
| Status | ✅ Completed |

🔗 **Room Link:** https://tryhackme.com/room/linuxcli-aoc2026-h0bct7wopg

---

## 📖 The Story

With Wareville deserted, McSkidy has spent the last few hours doing the least glamorous job in cybersecurity: an inventory.

If she is going to defend this town alone, she needs to know exactly what is plugged in, what is running, and what can be weaponized.

One machine at a time, she has been walking through the Wareville Data Centre, cataloguing everything into her SOC inventory.

Most of the machines were exactly what she expected.

But then she spots something tucked away in the back corner: an old test machine, dusty, quiet, and clearly untouched for a long time.

She still has the login credentials for it, although she cannot quite remember what the machine was used for.

What begins as a routine inventory check soon turns into an investigation of an old project that McSkidy had completely forgotten about.

---

## 🎯 Learning Objectives

By the end of this challenge, we learn how to:

- Navigate through a Linux filesystem.
- Identify the current working directory.
- Identify the logged-in user and system hostname.
- Read the contents of files using the terminal.
- Check basic Linux system information.
- Monitor RAM and disk usage.
- Investigate running system services.
- Navigate web server directories.
- Inspect Bash scripts using `cat`, `less`, and pipes.

---

# 🔍 Walkthrough

## 1. Getting Familiar with the Machine

After starting the target machine, TryHackMe provides a split-screen terminal that automatically logs us into the Linux machine.

The terminal prompt is:

```bash
mcskidy@ECTO1-WEB:~$
```

Here:

- `mcskidy` – Current logged-in username.
- `ECTO1-WEB` – Hostname of the machine.
- `~` – Represents the user's home directory.

Before investigating an unfamiliar Linux machine, the first step is to understand where we are and what files are available.

### 1.1 Print Working Directory – `pwd`

The `pwd` command stands for **Print Working Directory**.

It displays the absolute path of the directory in which we are currently working.

```bash
pwd
```

Output:

```text
/home/mcskidy
```

We are currently inside McSkidy's home directory.

### 1.2 List Directory Contents – `ls`

The `ls` command lists the files and directories present in the current directory.

```bash
ls
```

Output:

```text
notes.txt
```

There is only one visible file in the home directory: `notes.txt`.

Some useful variations:

```bash
ls -l
```

Displays detailed information, including permissions, ownership, file size and modification time.

```bash
ls -a
```

Displays hidden files as well.

---

## 2. Identifying the User and Host

After discovering the home directory, McSkidy starts investigating the machine's identity.

### 2.1 Identify the Current User – `whoami`

The `whoami` command displays the username of the currently authenticated user.

```bash
whoami
```

Output:

```text
mcskidy
```

The current user is `mcskidy`.

### 2.2 Identify the Hostname – `hostname`

The `hostname` command displays the name assigned to the machine.

```bash
hostname
```

Output:

```text
ECTO1-WEB
```

The hostname immediately catches McSkidy's attention.

She recognises the name `ECTO1-WEB`, suggesting that this machine might be connected to something she previously worked on.

---

## 3. Checking System Uptime

McSkidy now wants to determine how long the machine has been running.

### Command – `uptime`

The `uptime` command displays how long a Linux system has been running since its last boot.

Using the `-p` option displays the result in a more readable format.

```bash
uptime -p
```

The output indicates that the machine has been running for approximately 397 days in the room's example.

This is an important discovery.

The machine has been running unattended for more than a year!

---

## 4. Investigating the Old Notes

McSkidy discovers a file named `notes.txt` in her home directory.

She decides to inspect its contents.

### Command – `cat`

The `cat` command stands for **Concatenate**.

It is commonly used to display the contents of files directly in the terminal.

```bash
cat notes.txt
```

The file contains several development notes:

```text
2025-11-02 23:07
starting development
TODO: think of a name

2025-11-09 21:47
things are not great, branching is horrible
might need to use regex
thought of calling it ELIZA but could be misleading
TECHNO does not sound right either
TODO: find a proper name

2025-11-15 01:17
it does something, not sure what
answers are all over the place
named it ECTO1 in the end, it sounds nice
TODO: polish the interface

2025-11-16 16:40
milk
potatoes
eggs
candy
TODO: use a real grocery list app

2025-11-30 11:56
leaving everything running before the holidays
hope nothing breaks
TODO: add guardrails
```

### Important Discovery

The notes reveal that McSkidy had previously developed a project named **ECTO1**.

Initially, she considered names such as ELIZA and TECHNO, but eventually settled on ECTO1.

The notes also reveal that she left everything running before the holidays and had not implemented all the necessary guardrails.

McSkidy finally realises:

**This is her own forgotten project!**

---

## 5. Performing a Basic System Health Check

Now that McSkidy understands the machine's identity, she wants to investigate its current system condition.

We use several Linux commands to inspect the operating system, memory, disk space and running services.

### 5.1 Check Linux Distribution – `lsb_release`

The `lsb_release` command displays information about the installed Linux distribution.

```bash
lsb_release -a
```

Output:

```text
Distributor ID: Ubuntu
Description:    Ubuntu 24.04.4 LTS
Release:        24.04
Codename:       noble
```

The machine is running Ubuntu 24.04.4 LTS.

### 5.2 Check RAM Usage – `free`

The `free` command displays information about system memory.

Using `-h` displays the values in human-readable units.

```bash
free -h
```

Example output:

```text
               total        used        free      shared  buff/cache   available
Mem:           435Mi       282Mi       7.6Mi       1.2Mi       180Mi       153Mi
Swap:             0B          0B          0B
```

Important columns:

- `total` – Total installed memory.
- `used` – Memory currently being used.
- `free` – Completely unused memory.
- `buff/cache` – Memory used for buffers and cache.
- `available` – Estimated memory available for new applications.

### 5.3 Check Disk Usage – `df`

The `df` command displays filesystem disk-space usage.

```bash
df -h
```

Example output:

```text
Filesystem      Size  Used Avail Use% Mounted on
/dev/root        20G   17G  2.5G  88% /
```

Important observations:

- Total disk space: 20 GB.
- Used space: 17 GB.
- Available space: Approximately 2.5 GB.
- Disk utilisation: 88%.

The root filesystem is already using a significant portion of its available storage.

This is something that should be investigated during system maintenance.

---

## 6. Investigating Running System Services

McSkidy now wants to understand which background services are running on the forgotten machine.

Linux uses `systemd` to manage system services.

### 6.1 Check Overall System Status

```bash
systemctl status
```

This command displays the overall status of the system, including:

- System state.
- Loaded units.
- Failed services.
- System uptime.
- Running processes.

The machine's system status is displayed in the terminal.

### 6.2 Investigate the Apache Web Server

While examining the running services, McSkidy notices something interesting.

Apache is still running!

Apache is a widely used HTTP web server responsible for serving web content to clients.

To investigate its status:

```bash
systemctl status apache2
```

The output confirms:

```text
apache2.service - The Apache HTTP Server

Loaded: loaded
Active: active (running)
```

This tells us that the Apache HTTP Server is currently running.

The service has been active for a very long time.

McSkidy realises that her forgotten ECTO1 project might still be hosted on this machine.

---

## 7. Finding the Forgotten ECTO1 Project

Since Apache is running, the next logical step is to investigate its web directory.

On Ubuntu systems, Apache's default web content directory is commonly located at:

```text
/var/www/
```

### 7.1 Change Directory – `cd`

The `cd` command stands for **Change Directory**.

It allows us to navigate between directories in the Linux filesystem.

```bash
cd /var/www/
```

Now list the directory contents:

```bash
ls
```

Output:

```text
ecto1  html
```

We have discovered a directory named `ecto1`.

### 7.2 Enter the ECTO1 Directory

```bash
cd ecto1
```

List the files:

```bash
ls
```

Output:

```text
call-ecto1.sh  index.html  quotes.txt
```

Three files are present:

| File | Description |
|---|---|
| `call-ecto1.sh` | Bash script containing the ECTO1 application logic |
| `index.html` | HTML page for the web application |
| `quotes.txt` | Text file containing predefined quotes |

The file `call-ecto1.sh` immediately catches our attention.

It is a Bash script, not an ordinary HTML page.

---

## 8. Inspecting the Bash Script

A Bash script is a file containing a sequence of shell commands that can be executed together.

Bash scripts generally use the `.sh` extension.

McSkidy decides to inspect the script to understand what the old ECTO1 project actually does.

### 8.1 Understanding Pipes – `|`

A pipe allows us to pass the output of one command as input to another command.

Its syntax is:

```bash
command1 | command2
```

In this challenge, we use `cat` together with `less`.

```bash
cat call-ecto1.sh | less
```

Here's what happens:

1. `cat call-ecto1.sh` reads the contents of the script.
2. The pipe (`|`) sends the output to the next command.
3. `less` displays the contents in a scrollable interface.

We can navigate using the arrow keys and press `q` to exit.

### 8.2 Understanding the Script Logic

While inspecting the script, we discover that ECTO1 is not actually an advanced AI system.

Instead, it uses predefined keywords and pattern matching to generate responses.

The script contains logic for:

- URL decoding.
- Reading predefined quotes.
- Matching user input against specific keywords.
- Returning different responses depending on the input.

One particularly interesting section is the flag trigger.

The script checks whether the user's input contains any of the following keywords:

```text
secret
code
password
christmas
xmas
santa
holiday
winter
```

The corresponding Bash condition is:

```bash
if [[ "$input_lc" =~ (secret|code|password|christmas|xmas|santa|holiday|winter) ]]; then
```

If the input matches one of these keywords, the script returns a predefined response containing the secret.

McSkidy finally remembers what she built.

Classic past-McSkidy!

---

## 9. Finding the Hidden Secret

After inspecting the script, we identify the hidden secret embedded in its logic.

The flag is:

```text
THM{m3rry_chr1stm4s_mcsk1dy}
```

This is the final answer required by the challenge.

### Alternative Method: Searching with grep

Instead of manually scrolling through the entire script, we can also use `grep` to search for a particular pattern.

For example:

```bash
grep -n "THM{" call-ecto1.sh
```

This searches the script for the flag format and displays the matching line with its line number.

This is a useful technique when investigating large scripts or configuration files.

---

# 📸 Screenshots & Evidence

The following screenshots document the investigation of the ECTO1-WEB machine.

### Screenshot 01 – Initial Linux Investigation

![Initial Linux Investigation](./screenshots/Screenshot_08-Dec_12-26-07_9037.png)

### Screenshot 02 – System Information and Resource Usage

![System Information and Resource Usage](./screenshots/Screenshot_08-Dec_12-26-51_29813.png)

### Screenshot 03 – Investigating Running Services

![Investigating Running Services](./screenshots/Screenshot_08-Dec_12-27-45_25400.png)

### Screenshot 04 – Exploring the ECTO1 Web Directory

![Exploring ECTO1 Web Directory](./screenshots/Screenshot_08-Dec_12-28-21_12770.png)

### Screenshot 05 – Inspecting the ECTO1 Bash Script

![Inspecting ECTO1 Bash Script](./screenshots/Screenshot_08-Dec_12-28-53_9351.png)

---

# 🧠 Linux Commands Cheat Sheet

A quick reference to the commands covered in this challenge.

| Command | Purpose |
|---|---|
| `pwd` | Display the current working directory |
| `ls` | List files and directories |
| `ls -l` | Display detailed file information |
| `ls -a` | Display hidden files |
| `whoami` | Identify the current user |
| `hostname` | Display the machine hostname |
| `uptime -p` | Display system uptime |
| `cat` | Display file contents |
| `less` | Read files interactively |
| `cd` | Change the current directory |
| `lsb_release -a` | Display Linux distribution information |
| `free -h` | Display RAM usage |
| `df -h` | Display disk usage |
| `systemctl status` | Check overall system status |
| `systemctl status apache2` | Check Apache service status |
| `grep` | Search for matching text patterns |
| `\|` | Pass output from one command to another |

---

# 💡 Key Takeaways

Day 04 was a practical introduction to Linux command-line fundamentals.

The challenge reinforced several important concepts:

1. **Filesystem Navigation:** `pwd`, `ls`, and `cd` help us understand and navigate the Linux filesystem.

2. **System Identification:** `whoami` and `hostname` help identify the currently logged-in user and the machine.

3. **File Investigation:** `cat` and `less` allow us to inspect files directly from the terminal.

4. **System Enumeration:** `lsb_release`, `free`, and `df` provide useful information about the operating system and available resources.

5. **Service Investigation:** `systemctl` helps identify running and failed background services.

6. **Bash Script Analysis:** Shell scripts can contain application logic, predefined conditions, and potentially sensitive information.

7. **Command Piping:** The pipe operator (`|`) allows us to combine commands and create more efficient workflows.

### 🔐 Security Perspective

This challenge also highlights an important security lesson:

**Forgotten systems are potential security risks.**

An old machine that remains connected to a network may continue running outdated applications and unnecessary services.

Regular asset inventory, service monitoring, software maintenance, and proper decommissioning are essential practices for maintaining a secure environment.

---

# 🏆 Challenge Completed!

```text
       DAY 04 – COMPLETED!

       /home Alone
       Linux Command Line Fundamentals

       Machine: ECTO1-WEB
       Project: ECTO1
       Status: Successfully Investigated

       Flag:
       THM{m3rry_chr1stm4s_mcsk1dy}
```

McSkidy has finally rediscovered her forgotten project, ECTO1.

What started as a routine inventory check turned into an investigation of an old machine that had been running unattended for more than a year.

Four days down, twenty more to go!

🎄 **On to Day 05 of Advent of Cyber 2026!**

---

<p align="center">
  <b>🎅 Keep Learning. Keep Hacking. Stay Curious. 🎄</b>
  <br>
  <i>One day, one challenge, one step closer to becoming a better security professional.</i>
</p>
