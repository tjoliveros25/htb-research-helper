# HTB Enterprise Research Study Helper

Version 2.1.0

A small Python utility designed to help students participating in the
HTB Enterprise AI-Generated Pentest Report Study consistently collect,
organize, preserve, and validate their research data.

The tool is intended to support the study instructions provided by the
research team.

---

## Purpose

The purpose of this helper is to make it easier to preserve the raw
information produced during an authorized HTB Enterprise engagement.

The tool helps collect:

- Terminal session logs
- Nmap output
- Other command output
- Timestamped research notes
- Failed attempts
- Evidence references
- Screenshots
- Machine metadata
- Submission statistics
- ZIP backups

The helper does not replace the student's judgment, documentation, or
final penetration-testing report.

Students are responsible for performing their own authorized work and
following the research team's instructions.

---

# 1. Requirements

You need:

- Linux
- Python 3.9 or newer
- HTB Enterprise access
- HTB VPN configured
- `script`
- Nmap

Check your Python version:

```bash
python3 --version
```

You do not need to install any third-party Python packages — the
helper only uses the Python standard library.

You will also need `nmap` and `script` (from `util-linux`) installed
and available on your `PATH`. Both are preinstalled on most
penetration-testing distributions (Kali, Parrot).

---

# 2. Project Files

```text
htb-research-helper/
├── htb_helper.py      # the helper script
├── config.jsonc        # annotated example configuration (reference only)
├── README.md
└── QUICKSTART.md       # step-by-step setup and usage walkthrough
```

`config.jsonc` uses `//` comments to document each field and is not
valid JSON on its own — copy it to `config.json` and remove the
comments (or write a fresh `config.json` using it as a reference)
before running the helper. See `QUICKSTART.md` for the exact steps.

---

# 3. Quick Start

```bash
cp config.jsonc config.json
# edit config.json: fill in student_id, machine_name, target_ip,
# target_port (or null), and remove the // comments so it is valid JSON

python3 htb_helper.py --check       # verify your environment
python3 htb_helper.py               # launch the interactive menu
```

Full walkthrough with explanations for every step: see
[`QUICKSTART.md`](./QUICKSTART.md).

---

# 4. Configuration Fields

| Field              | Required | Description                                                                 |
|--------------------|----------|-------------------------------------------------------------------------------|
| `student_id`       | Yes      | Your HTB student ID. Used to name the workspace folder.                      |
| `machine_name`     | Yes      | The exact HTB machine name. Used to name the workspace folder.               |
| `target_ip`        | Yes      | The target's reachable IP address. Must be a valid IPv4/IPv6 address.        |
| `target_port`      | No       | A single assigned port (1-65535) for the "Scan assigned port" option, or `null`. |
| `workspace_root`   | No       | Where per-machine workspaces are created. Defaults to `./machines`.          |
| `research_project` | No       | Free-text label stored in `metadata.json`. Informational only.               |

---

# 5. What the Helper Does

Running `python3 htb_helper.py` creates a workspace under
`workspace_root` (default `./machines/<student_id>_<machine_name>/`)
containing:

```text
logs/          # session logs, Nmap output, saved command output
screenshots/   # screenshot filenames you generate and save into
notes/
├── notes.md      # timestamped, categorized research notes
└── evidence.md   # numbered evidence entries (E-001, E-002, ...)
metadata.json  # student ID, machine name, target, timestamps
```

From the interactive menu you can:

1. Start session logging (`script`-based terminal capture)
2. Run an Nmap service/version scan
3. Scan the assigned port (if configured)
4. Run any other command and save its output
5. Add a categorized research note
6. Record an evidence entry
7. Record a screenshot filename
8. List all collected files
9. Show research statistics
10. Validate the research folder before submission
11. Create a ZIP backup

---

# 6. Command-Line Flags

Most checks can also be run non-interactively:

```bash
python3 htb_helper.py --check       # environment check, then exit
python3 htb_helper.py --validate    # validate the workspace, then exit
python3 htb_helper.py --stats       # show statistics, then exit
python3 htb_helper.py --list        # list collected files, then exit
python3 htb_helper.py --version     # print the version
python3 htb_helper.py --help        # show all options
```

---

# 7. Important

This helper is a data-collection and organization aid only. It does
**not** automate exploitation, privilege escalation, or any other
offensive action, and it does not decide what to attack or how.

Use it only against systems you are explicitly authorized to test as
part of the HTB Enterprise engagement, and follow the research team's
instructions at all times.
