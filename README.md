<p align="center">
  <img src="assets/banner.svg" alt="HTB Research Helper: the original command-line evidence helper for the HTB Enterprise AI-Generated Pentest Report Study" width="100%">
</p>

<p align="center">
  <img src="assets/badges/version.svg" alt="Version 3.4.0" height="28">
  <img src="assets/badges/python.svg" alt="Python 3.9+, standard library only" height="28">
  <img src="assets/badges/platform.svg" alt="Parrot and Kali Linux" height="28">
  <img src="assets/badges/type.svg" alt="Interface: the original CLI" height="28">
  <a href="https://github.com/JxDog72/htb-helper-v2"><img src="assets/badges/successor.svg" alt="GUI successor: HTB Helper v2" height="28"></a>
</p>

<p align="center">
  <a href="#which"><b>Which one should I use?</b></a> ·
  <a href="#get-v2"><b>Get HTB Helper 2.0</b></a> ·
  <a href="#setup"><b>Setup</b></a> ·
  <a href="#run"><b>Run</b></a> ·
  <a href="#output"><b>Output</b></a> ·
  <a href="#guides"><b>Guides</b></a> ·
  <a href="QUICKSTART.md"><b>QUICKSTART.md</b></a>
</p>

A standard-library Python CLI that collects and organizes evidence for the **HTB Enterprise AI-Generated Pentest Report Study**: terminal session logs, Nmap output, timestamped notes, evidence entries, screenshots, a pre-submission check, and a ZIP backup.

<a id="which"></a>
> [!TIP]
> **Looking for the newer version?** [**HTB Helper 2.0**](https://github.com/JxDog72/htb-helper-v2), by research teammate [@JxDog72](https://github.com/JxDog72), builds on this tool, with my contributions (the ISL blue theme and usability update). It adds a localhost GUI with Markdown notes, a tools panel, Windows lab support, and encrypted export. New students should start there: see [Get HTB Helper 2.0](#get-v2). This repo stays as the original CLI.

| | **HTB Research Helper** (this repo) | **[HTB Helper 2.0](https://github.com/JxDog72/htb-helper-v2)** |
|---|---|---|
| Interface | Numbered menu in the terminal | Browser GUI on `127.0.0.1`, plus the same menu with `./htb --cli` |
| Lab VMs | Linux (Parrot, Kali) | Linux and Windows |
| Notes | Timestamped `notes.md` from the menu | Markdown editor with live preview and one-click step stamps |
| Report | Not included | Report template, evidence IDs, labelled example |
| Export | ZIP backup | ZIP or encrypted 7z, and restore from an export on a new box |
| Best for | A light, terminal-only workflow | **New students** in the study |

Both write to `machines/<student_id>_<machine_name>/`, and v2 still uses this repo's `htb_helper.py` as its capture engine.

<details open>
<summary><b>What HTB Helper 2.0 looks like</b> (screenshots from a fictional demo lab)</summary>
<br>
<table>
  <tr>
    <td width="50%"><img src="assets/v2/start.png" alt="HTB Helper 2.0 start screen with saved labs"><br><b>Start screen.</b> Pick a saved lab, create one, or continue from an exported ZIP.</td>
    <td width="50%"><img src="assets/v2/notes.png" alt="HTB Helper 2.0 Notes tab with step buttons and preview"><br><b>Notes.</b> Click a step to stamp <code>[HH:MM] [STEP]</code>, with a live Markdown preview.</td>
  </tr>
  <tr>
    <td><img src="assets/v2/status.png" alt="HTB Helper 2.0 Status tab with validation and export"><br><b>Status.</b> Validate, capture milestone screenshots, and export ZIP or 7z.</td>
    <td><img src="assets/v2/help.png" alt="HTB Helper 2.0 Help tab with search and quick links"><br><b>Help.</b> Search, "I need to…" quick links, contents and shortcuts.</td>
  </tr>
</table>
<p align="center"><img src="assets/v2/themes.png" alt="HTB Helper 2.0 themes" width="100%"><br><sub>Seven built-in themes; ISL blue is the default. More in the <a href="https://github.com/JxDog72/htb-helper-v2">HTB Helper 2.0 README</a>.</sub></p>
</details>

<a id="get-v2"></a>
### Get HTB Helper 2.0

<p>
  <a href="https://github.com/JxDog72/htb-helper-v2"><img src="assets/badges/successor.svg" alt="Open HTB Helper 2.0 on GitHub" height="28"></a>
  &nbsp;<a href="https://github.com/JxDog72/htb-helper-v2"><b>Open the repo</b></a> ·
  <a href="https://github.com/JxDog72/htb-helper-v2/archive/refs/heads/main.zip"><b>Download ZIP</b></a> ·
  <a href="https://github.com/JxDog72/htb-helper-v2/blob/main/QUICKSTART.md"><b>Quick start</b></a>
</p>

**Parrot or Kali lab VM**

```bash
git clone https://github.com/JxDog72/htb-helper-v2.git
cd htb-helper-v2
chmod +x install.sh htb
./install.sh
./htb
```

**Windows lab VM**

```powershell
git clone https://github.com/JxDog72/htb-helper-v2.git
cd htb-helper-v2
.\install.ps1
.\htb.cmd
```

The browser opens `http://127.0.0.1:8765/`. Create your lab there and keep the terminal open: it is your logged shell. Students stay on the `main` branch.

---

<a id="setup"></a>
## `$ python3 htb_helper.py --check` · Setup

**Requirements**

- Linux HTB VM (Parrot or Kali) with the HTB Enterprise VPN connected
- Python 3.9+, `nmap`, and `script` (from `util-linux`). All three come preinstalled on Parrot and Kali.
- No pip packages: standard library only

```bash
git clone https://github.com/tjoliveros25/htb-research-helper.git
cd htb-research-helper
cp config.jsonc config.json     # then edit config.json (below) and delete the // comments
python3 htb_helper.py --check   # confirms Python, nmap, script, and your config
```

Fill in `config.json`:

| Field | Required | What it is |
|---|---|---|
| `student_id` | Yes | Your HTB student ID; names the workspace folder |
| `machine_name` | Yes | The exact HTB machine name |
| `target_ip` | Yes | The target's IPv4 or IPv6 address |
| `target_port` | No | One assigned port (1–65535) for "Scan assigned port", or `null` |
| `workspace_root` | No | Where workspaces go (default `./machines`) |
| `research_project` | No | Label saved in `metadata.json` |

<p align="center"><img src="assets/check.svg" alt="Output of htb_helper.py --check and --stats on a demo lab" width="88%"></p>

---

<a id="run"></a>
## `$ python3 htb_helper.py` · Run

```bash
python3 htb_helper.py
```

<p align="center"><img src="assets/menu.svg" alt="The HTB Research Helper main menu on a demo lab" width="88%"></p>

The menu covers the whole session, in the order you'll use it:

| # | Option | What it does |
|---|---|---|
| 1 | Start logged helper session | Wraps your shell in `script` so every command and its output goes to the session log |
| 2 | Run Nmap service/version reconnaissance | `nmap -sV` on the target, output saved to `logs/` |
| 3 | Scan assigned port | Service/version scan of the one port in `target_port` |
| 4 | Run Gobuster enumeration | Directory discovery with output saved to `logs/` |
| 5 | Run other enumeration/recon command + auto-note | Any command; its output is saved and a note is stamped |
| 6 | Add student research note | Timestamped entry in `notes/notes.md` |
| 7 | Record evidence | Next numbered entry (E-001, E-002, …) in `notes/evidence.md` |
| 8 | Capture milestone screenshot | Saves to `screenshots/` and marks the milestone (recon, foothold, vulnerability, privesc, user flag, root flag) |
| 9 | Show recent research notes | The latest entries from `notes.md` |
| 10 | Show collected files | Everything in the workspace |
| 11 | Show research statistics | Counts and which milestones are still missing |
| 12 | Validate research data | Pre-submission check of the folder |
| 13 | Create ZIP backup | One archive of the workspace to copy off the box |
| 14 | Exit | |

Quick checks without the menu:

| Command | What it does |
|---|---|
| `python3 htb_helper.py --check` | Environment check (Python, `script`, `nmap`, screenshot tool, workspace) |
| `python3 htb_helper.py --validate` | Validate the workspace before submission |
| `python3 htb_helper.py --stats` | Research statistics and missing milestones |
| `python3 htb_helper.py --list` | List collected files |
| `python3 htb_helper.py --version` | Show the version |
| `python3 htb_helper.py --config other.json` | Use a different config file |

---

<a id="output"></a>
## `$ tree machines/` · Output

Everything for one machine lands in `machines/<student_id>_<machine_name>/`:

```text
logs/                    session log, Nmap output, saved command output
screenshots/             milestone screenshots
notes/                   notes.md (timestamped notes) · evidence.md (numbered evidence)
metadata.json            student, machine, target, timestamps
research_manifest.json   what was collected and when
```

`machines/` and ZIP backups are in `.gitignore`, so your research data never ends up in git.

---

<a id="guides"></a>
## `$ ls *.md` · Guides

| Guide | For |
|---|---|
| [QUICKSTART.md](QUICKSTART.md) | First-time walkthrough, step by step |
| [nmap_enumeration_htb_walkthrough.md](nmap_enumeration_htb_walkthrough.md) | Nmap workflow for each lab section |
| [pwnbox_to_windows.md](pwnbox_to_windows.md) | Copying your ZIP from Pwnbox to a Windows PC |

---

## Scope

A data-collection aid only. It doesn't exploit anything or decide what to attack. Use it only on HTB Enterprise targets you're authorized to test, follow the research team's instructions, and keep failed attempts: they're study data.

## Related

- [HTB Helper 2.0](https://github.com/JxDog72/htb-helper-v2) by [@JxDog72](https://github.com/JxDog72), with my contributions: the GUI successor, which still uses this repo's `htb_helper.py` as its capture engine

<p align="center"><sub>Made by <a href="https://github.com/tjoliveros25">Tristan James Oliveros</a> · Intelligent Systems Lab, Fayetteville State University</sub></p>
