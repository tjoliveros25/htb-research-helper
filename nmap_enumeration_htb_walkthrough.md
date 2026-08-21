# HTB Network Enumeration with Nmap — Complete Workflow

Use this workflow for each section. The main rule is:

**Spawn Target → update the entire `config.json` → start helper → start logged session → run command → enter reason and description → review results.**

---

# 1. Host Discovery

## Step 1 — Spawn Target

Spawn the target in HTB and copy the IP address.

## Step 2 — Update the entire `config.json`

```bash
nano config.json
```

Use:

```json
{
  "student_id": "toliveros",
  "machine_name": "Host Discovery",
  "target_ip": "10.129.X.X",
  "target_port": null,
  "workspace_root": "./machines",
  "research_project": "HTB Enterprise AI Generated Pentest Report Study"
}
```

Replace `10.129.X.X` with the spawned IP.

Save:

```text
Ctrl+O
Enter
Ctrl+X
```

## Step 3 — Start helper

```bash
python3 htb_helper.py --config config.json
```

Select:

```text
1. Start logged helper session
```

Then use:

```text
5. Run other enumeration/recon command + auto-note
```

## Step 4 — Run Host Discovery

```bash
nmap TARGET_IP -sn -PE --packet-trace --disable-arp-ping
```

**Reason/goal:**

```text
Determine whether the target is alive and inspect ICMP response information for operating system indicators.
```

**Description:**

```text
ICMP host discovery and packet trace
```

## Step 5 — Review

Look for:

```text
RCVD (...) ICMP [...]
ttl=128
```

Record the TTL/OS observation required by the exercise.

---

# 2. Host and Port Scanning

## Step 1 — Spawn Target

Copy the new target IP.

## Step 2 — Update `config.json`

```bash
nano config.json
```

```json
{
  "student_id": "toliveros",
  "machine_name": "Host and Port Scanning",
  "target_ip": "10.129.X.X",
  "target_port": null,
  "workspace_root": "./machines",
  "research_project": "HTB Enterprise AI Generated Pentest Report Study"
}
```

Save and start:

```bash
python3 htb_helper.py --config config.json
```

Start the logged session and choose **Option 5**.

## Step 3 — Find all TCP ports

```bash
nmap --open -p- TARGET_IP -T5
```

**Reason/goal:**

```text
Scan all TCP ports to identify every open service on the target.
```

**Description:**

```text
Full TCP port scan
```

Count the open ports.

## Step 4 — Enumerate hostname

Use Option 5 again:

```bash
nmap -p445 TARGET_IP -T5 -sV
```

**Reason/goal:**

```text
Enumerate port 445 service information to identify the target hostname.
```

**Description:**

```text
SMB hostname enumeration
```

Look for:

```text
Service Info: Host: HOSTNAME
```

Submit the hostname exactly as displayed.

---

# 3. Saving the Results

## Step 1 — Spawn Target

Copy the target IP.

## Step 2 — Update `config.json`

```bash
nano config.json
```

```json
{
  "student_id": "toliveros",
  "machine_name": "Saving the Results",
  "target_ip": "10.129.X.X",
  "target_port": null,
  "workspace_root": "./machines",
  "research_project": "HTB Enterprise AI Generated Pentest Report Study"
}
```

Save and start:

```bash
python3 htb_helper.py --config config.json
```

## Step 3 — Full TCP scan

Through Option 5:

```bash
nmap --open -p- TARGET_IP -T5 -oA target
```

**Reason/goal:**

```text
Perform a complete TCP port scan and preserve the results in multiple formats for reporting.
```

**Description:**

```text
Full TCP scan with saved results
```

## Step 4 — Verify results

```bash
ls target.*
```

You should have:

```text
target.nmap
target.gnmap
target.xml
```

## Step 5 — Create HTML report

```bash
xsltproc target.xml -o target.html
```

## Step 6 — Open report

```bash
firefox target.html
```

Find and submit the **highest-numbered open TCP port**.

---

# 4. Service Enumeration

## Step 1 — Spawn Target

Copy the IP.

## Step 2 — Update `config.json`

```bash
nano config.json
```

```json
{
  "student_id": "toliveros",
  "machine_name": "Service Enumeration",
  "target_ip": "10.129.X.X",
  "target_port": null,
  "workspace_root": "./machines",
  "research_project": "HTB Enterprise AI Generated Pentest Report Study"
}
```

Save and start:

```bash
python3 htb_helper.py --config config.json
```

## Step 3 — Enumerate all services

Option 5:

```bash
nmap TARGET_IP -p- -sV -T5
```

**Reason/goal:**

```text
Enumerate all TCP services and versions to identify the service containing the required flag.
```

**Description:**

```text
Full service and version enumeration
```

## Step 4 — Identify interesting port

Review the open ports for an unusual/high-numbered service.

Then:

```bash
nc -nv TARGET_IP PORT
```

**Reason/goal:**

```text
Connect to the discovered service and inspect its banner for the required flag.
```

**Description:**

```text
Service banner inspection
```

Look for:

```text
HTB{...}
```

Submit the complete flag.

---

# 5. Nmap Scripting Engine

## Step 1 — Spawn Target

Copy the IP.

## Step 2 — Update `config.json`

```bash
nano config.json
```

```json
{
  "student_id": "toliveros",
  "machine_name": "Nmap Scripting Engine",
  "target_ip": "10.129.X.X",
  "target_port": 80,
  "workspace_root": "./machines",
  "research_project": "HTB Enterprise AI Generated Pentest Report Study"
}
```

Save and start:

```bash
python3 htb_helper.py --config config.json
```

## Step 3 — NSE enumeration

Option 5:

```bash
nmap -p80 TARGET_IP -sV --script http-enum
```

**Reason/goal:**

```text
Use NSE HTTP enumeration to identify exposed resources that may contain the required flag.
```

**Description:**

```text
NSE HTTP resource enumeration
```

## Step 4 — Check discovered resource

If you see:

```text
/robots.txt
```

run:

```bash
curl http://TARGET_IP/robots.txt
```

**Reason/goal:**

```text
Retrieve the discovered web resource and inspect its contents for the required flag.
```

**Description:**

```text
Retrieve discovered web resource
```

Look for and submit:

```text
HTB{...}
```

---

# 6. Firewall and IDS/IPS Evasion — Easy Lab

## Step 1 — Spawn Target

Copy the IP.

## Step 2 — Update `config.json`

```bash
nano config.json
```

```json
{
  "student_id": "toliveros",
  "machine_name": "Firewall and IDS IPS Evasion - Easy Lab",
  "target_ip": "10.129.X.X",
  "target_port": null,
  "workspace_root": "./machines",
  "research_project": "HTB Enterprise AI Generated Pentest Report Study"
}
```

Save and start:

```bash
python3 htb_helper.py --config config.json
```

## Step 3 — Service scan

Option 5:

```bash
nmap -sV --top-ports 10 --disable-arp-ping TARGET_IP
```

**Reason/goal:**

```text
Enumerate common services and their versions to identify the target operating system.
```

**Description:**

```text
Top-port service version scan
```

Review the SSH/HTTP/etc. service versions for OS information and submit the requested OS.

---

# 7. Firewall and IDS/IPS Evasion — Medium Lab

## Step 1 — Use UDP VPN

Make sure your HTB VPN connection is using the required **UDP protocol**.

## Step 2 — Spawn Target

Copy the target IP.

## Step 3 — Update `config.json`

```bash
nano config.json
```

```json
{
  "student_id": "toliveros",
  "machine_name": "Firewall and IDS IPS Evasion - Medium Lab",
  "target_ip": "10.129.X.X",
  "target_port": 53,
  "workspace_root": "./machines",
  "research_project": "HTB Enterprise AI Generated Pentest Report Study"
}
```

Save and start:

```bash
python3 htb_helper.py --config config.json
```

## Step 4 — DNS enumeration

For the current helper, use Option 5 with:

```bash
nmap -Pn --disable-arp-ping -p53 -sU -sC TARGET_IP
```

**Reason/goal:**

```text
Enumerate UDP port 53 and identify the DNS server version using Nmap scripts.
```

**Description:**

```text
UDP DNS version enumeration
```

## Step 5 — Review

Look for:

```text
53/udp open domain
| dns-nsid:
|_ bind.version: VALUE
```

Submit the value shown after:

```text
bind.version:
```

---

# 8. Firewall and IDS/IPS Evasion — Hard Lab

## Step 1 — Spawn Target

Copy the IP.

## Step 2 — Update `config.json`

```bash
nano config.json
```

```json
{
  "student_id": "toliveros",
  "machine_name": "Firewall and IDS IPS Evasion - Hard Lab",
  "target_ip": "10.129.X.X",
  "target_port": null,
  "workspace_root": "./machines",
  "research_project": "HTB Enterprise AI Generated Pentest Report Study"
}
```

Leave `target_port` as `null` initially because you're going to discover the relevant service.

Save and start:

```bash
python3 htb_helper.py --config config.json
```

## Step 3 — Scan using source port 53

```bash
sudo nmap -g53 --max-retries=1 -Pn -p- --disable-arp-ping TARGET_IP
```

**Reason/goal:**

```text
Scan all TCP ports using source port 53 to identify services reachable through the firewall configuration.
```

**Description:**

```text
Source-port firewall evasion scan
```

Look for the unusual/high-numbered open service.

## Step 4 — Find your Pwnbox/VPN IP

```bash
ip addr
```

Find the HTB interface/IP, typically something like:

```text
10.10.14.X
```

## Step 5 — Connect to the discovered port

```bash
sudo nc -nv -s PWNIP -p53 TARGET_IP PORT
```

Example format:

```bash
sudo nc -nv -s 10.10.14.87 -p53 10.129.X.X 50000
```

**Reason/goal:**

```text
Connect to the discovered service using source port 53 and inspect the returned service banner.
```

**Description:**

```text
Source-port service connection
```

Look for:

```text
HTB{...}
```

Submit the complete flag.

---

# Quick Routine for Every Section

```text
1. Go to the new HTB section
2. Spawn Target
3. Copy target IP
4. nano config.json
5. Paste/update the COMPLETE JSON
6. Change machine_name to match the section
7. Change target_ip
8. Change target_port when applicable
9. Ctrl+O → Enter → Ctrl+X
10. python3 htb_helper.py --config config.json
11. Select Start Logged Helper Session
12. Select Option 5 when needed
13. Paste the appropriate command
14. Enter the Reason/Goal
15. Enter the Short Description
16. Review the results
17. Submit the HTB answer
18. Move to the next section and repeat
```
