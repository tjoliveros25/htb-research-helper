# HTB Enterprise Research Helper — Student Quick Start

## 1. Download or copy the project

Place the following files into the same folder:

```text
htb-research-helper/
├── htb_helper.py
├── config.jsonc
├── README.md
└── QUICKSTART.md
```

No `requirements.txt` is needed — the helper only uses the Python
standard library.

Open a terminal in the project directory:

```bash
cd htb-research-helper
```

---

# 2. Check Python

Run:

```bash
python3 --version
```

You should see Python 3.9 or newer.

Example:

```text
Python 3.11.9
```

If `python3` is not found, install Python through your Linux distribution or contact your instructor.

---

# 3. Check Nmap

Run:

```bash
which nmap
```

You should receive a path similar to:

```text
/usr/bin/nmap
```

You can also verify the version:

```bash
nmap --version
```

If Nmap is not installed, install it before beginning the HTB engagement.

---

# 4. Check the `script` command

The research study requires terminal session logging.

Run:

```bash
which script
```

You should receive something similar to:

```text
/usr/bin/script
```

You can also run:

```bash
script --version
```

If `script` is unavailable, resolve the issue before beginning the engagement.

---

# 5. Make the Python script executable

Run:

```bash
chmod +x htb_helper.py
```

You can now run the helper either way:

```bash
python3 htb_helper.py
```

or:

```bash
./htb_helper.py
```

---

# 6. Create your configuration file

Do not edit `config.jsonc` directly.

`config.jsonc` uses `//` comments to document each field, which makes
it easy to read but means it is **not** valid JSON on its own — the
helper cannot load it directly.

Make a copy:

```bash
cp config.jsonc config.json
```

Then remove the `//` comment lines from `config.json` so it becomes
valid JSON (see the example in the next step).

Open the configuration:

```bash
nano config.json
```

You can use another text editor if you prefer.

---

# 7. Configure your machine

Your `config.json` should look similar to:

```json
{
    "student_id": "YOUR_STUDENT_ID",
    "machine_name": "MachineName",
    "target_ip": "10.10.10.10",
    "target_port": 12345,
    "workspace_root": "./machines",
    "research_project": "HTB Enterprise AI Generated Pentest Report Study"
}
```

Replace:

```text
YOUR_STUDENT_ID
```

with your assigned student ID.

Replace:

```text
MachineName
```

with the HTB machine assigned to you.

Replace:

```text
10.10.10.10
```

with your assigned target IP.

Replace:

```text
12345
```

with your assigned target port.

If you were not given an assigned port, use:

```json
"target_port": null
```

---

# 8. Save `config.json`

If you are using `nano`:

```text
CTRL + O
ENTER
CTRL + X
```

Check the file:

```bash
cat config.json
```

Make sure the information is correct.

Do not place the following into `config.json`:

* Passwords
* Credentials
* Private keys
* Flags
* Tokens
* Other sensitive information

---

# 9. Run the environment check

Before beginning the HTB machine, run:

```bash
python3 htb_helper.py --check
```

You should see something similar to:

```text
============================================================
HTB RESEARCH ENVIRONMENT CHECK
============================================================

[PASS] Python
[PASS] script
[PASS] nmap
[PASS] logs/
[PASS] screenshots/
[PASS] notes/
[PASS] Writable workspace

[+] Environment appears ready.
```

If something shows:

```text
[FAIL]
```

fix the problem before starting the engagement.

---

# 10. Start the helper

Run:

```bash
python3 htb_helper.py
```

The helper will automatically create your machine workspace.

For example:

```text
machines/
└── 12345_MachineName/
    ├── logs/
    ├── screenshots/
    ├── notes/
    │   ├── notes.md
    │   └── evidence.md
    └── metadata.json
```

---

# 11. Start session logging FIRST

This is one of the most important steps.

From the menu select:

```text
1. Start session logging
```

The helper will create:

```text
logs/session.log
```

You will enter a logged terminal session.

---

# 12. Confirm logging works

Once the logging session starts, run:

```bash
whoami
```

Then, if needed, run another simple command such as:

```bash
pwd
```

The commands and output should be captured in:

```text
logs/session.log
```

Do not begin your actual engagement until you have confirmed that logging is working.

---

# 13. Keep the logging session running

Leave the `script` logging session running for the entire engagement.

Do your authorized HTB work inside the logging session.

The session records:

* Commands
* Terminal output
* Errors
* Failed attempts
* Other terminal activity

Do not rely on memory to reconstruct the engagement later.

---

# 14. Run the Nmap scan

Return to the helper menu when appropriate and select:

```text
2. Run Nmap service/version scan
```

The helper will save timestamped Nmap output.

Example:

```text
logs/
├── nmap_scan_20260819_163000.nmap
├── nmap_scan_20260819_163000.xml
└── nmap_scan_20260819_163000.gnmap
```

Do not delete previous scans.

If you run another scan, it receives a new timestamp.

---

# 15. Scan the assigned port

If your configuration contains an assigned port, select:

```text
3. Scan assigned port
```

The helper will save another timestamped Nmap result.

Example:

```text
nmap_port_12345_20260819_164500.nmap
```

---

# 16. Save other command output

For other authorized tools or commands, select:

```text
4. Run command and save output
```

Enter the command.

Example:

```text
Command: whoami
Description: Confirm current user
```

The output will be saved under:

```text
logs/
```

The exact command will also be recorded in:

```text
logs/commands.log
```

This helps preserve raw command output for later analysis.

---

# 17. Write notes while you work

Do not wait until the end of the machine.

Select:

```text
5. Add research note
```

Choose a category:

```text
1. Recon
2. Finding
3. Dead End
4. Foothold
5. Privilege Escalation
6. Flag
7. Other
```

Then enter what happened.

Example:

```text
[16:32] [RECON] Found HTTP service running on port 80.
```

Another example:

```text
[16:45] [DEAD END] Directory enumeration returned no useful results.
```

Another example:

```text
[17:03] [FOOTHOLD] Obtained initial shell and began enumerating the host.
```

**Record failed attempts.**

Failed attempts are important research data.

---

# 18. Take screenshots at important milestones

When something important happens, select:

```text
7. Record screenshot
```

Enter a description:

```text
initial_recon
```

The helper may generate:

```text
screenshots/20260819_163500_initial_recon.png
```

Save your actual screenshot using that filename.

Recommended screenshots include:

```text
initial_recon
initial_foothold
vulnerability_evidence
privilege_escalation
user_flag
root_flag
```

Do not create empty placeholder PNG files.

---

# 19. Record important evidence

When you identify important evidence, select:

```text
6. Record evidence
```

The helper will assign an ID such as:

```text
E-001
E-002
E-003
```

Example:

```text
Phase/category: Recon
Description: HTTP service identified during initial enumeration
Source file: logs/nmap_scan_20260819_163000.nmap
```

The evidence will be recorded in:

```text
notes/evidence.md
```

---

# 20. Continue documenting failed attempts

Do not delete:

* Failed scans
* Failed commands
* Failed exploitation attempts
* Failed privilege escalation attempts
* Failed enumeration
* Previous session logs

The study specifically uses your raw session data to evaluate AI-generated reports.

The failed attempts help show the actual reasoning and progression of the engagement.

---

# 21. If your terminal crashes

Do NOT overwrite the previous session.

Restart the helper:

```bash
python3 htb_helper.py
```

Select:

```text
1. Start session logging
```

The helper will automatically find the next available session number.

For example:

```text
session.log
session2.log
session3.log
```

Continue logging immediately.

---

# 22. Check your collected files

At any time, select:

```text
8. Show collected files
```

You should eventually have files similar to:

```text
logs/session.log
logs/nmap_scan_....nmap
logs/nmap_scan_....xml
logs/nmap_scan_....gnmap
logs/commands.log
logs/command_....txt

screenshots/....png

notes/notes.md
notes/evidence.md

metadata.json
```

---

# 23. Check research statistics

Select:

```text
9. Show research statistics
```

You will see counts for:

```text
Session logs
Nmap files
Command outputs
Notes
Evidence entries
Screenshots
```

Use this as a quick review of how much data you collected.

---

# 24. Finish the engagement

When you have captured the flags or reached the end of your allotted time:

1. Finish your final notes.
2. Record important evidence.
3. Make sure important screenshots have been saved.
4. Check your files.
5. Exit the logging session.

Inside the `script` session, type:

```bash
exit
```

This returns you to the helper.

---

# 25. Validate your research folder

From the helper menu select:

```text
10. Validate research folder
```

You can also run:

```bash
python3 htb_helper.py --validate
```

Review all warnings.

The validation checks for:

* Required directories
* Notes
* Evidence file
* Metadata
* Session logs
* Nmap output
* Screenshots
* Zero-byte screenshot files

Fix any problems that should be corrected before submission.

---

# 26. Review your notes

Open:

```text
notes/notes.md
```

For example:

```bash
nano machines/YOUR_STUDENT_ID_MachineName/notes/notes.md
```

Make sure your notes accurately document what you actually did.

According to the study instructions, do not reconstruct the entire engagement from memory after finishing.

---

# 27. Review your evidence

Open:

```text
notes/evidence.md
```

Make sure evidence references point to actual files.

For example:

```text
E-001
Source: logs/nmap_scan_20260819_163000.nmap
```

Verify that the referenced file exists.

---

# 28. Create the ZIP backup

From the helper menu select:

```text
11. Create ZIP backup
```

The archive will be created beside your machine folder.

Example:

```text
machines/
├── 12345_MachineName/
└── 12345_MachineName.zip
```

---

# 29. Verify the ZIP

You can list the contents with:

```bash
unzip -l machines/12345_MachineName.zip
```

Verify that the ZIP contains:

```text
logs/
screenshots/
notes/
metadata.json
```

and the collected research files.

---

# 30. Command-line review options

You do not need to start the interactive menu to perform basic checks.

### Environment check

```bash
python3 htb_helper.py --check
```

### Validation

```bash
python3 htb_helper.py --validate
```

### Statistics

```bash
python3 htb_helper.py --stats
```

### List files

```bash
python3 htb_helper.py --list
```

### Help

```bash
python3 htb_helper.py --help
```

### Version

```bash
python3 htb_helper.py --version
```

---

# 31. Final Submission Checklist

Before submitting your research data:

* [ ] Correct student ID used
* [ ] Correct machine name used
* [ ] Correct target configured
* [ ] Session logging was started before engagement
* [ ] Session logs are present
* [ ] Failed attempts were preserved
* [ ] Nmap output is present
* [ ] Other important command output is present
* [ ] Notes were recorded during the engagement
* [ ] Dead ends were documented
* [ ] Evidence entries were recorded
* [ ] Important screenshots were saved
* [ ] Screenshots are not zero-byte files
* [ ] `notes.md` is present
* [ ] `evidence.md` is present
* [ ] `metadata.json` is present
* [ ] Research folder was validated
* [ ] ZIP archive was created
* [ ] ZIP contents were checked
* [ ] Backup copy was retained

---

# 32. Important

This helper does not determine what you should attack, exploit, or investigate.

You are responsible for following the HTB Enterprise rules and the
research team's instructions.

Only perform testing against systems for which you have authorization.

The purpose of this tool is to help preserve the student's actual
research process and evidence for the AI-generated penetration-testing
report study.
