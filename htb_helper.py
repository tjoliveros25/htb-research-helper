#!/usr/bin/env python3

"""
HTB Enterprise Research Study Helper

Purpose:
    Help students consistently collect and organize research data during
    an authorized HTB Enterprise engagement.

Features:
    - JSON configuration
    - Workspace creation
    - Environment/preflight checks
    - Target IP and port validation
    - Automatic session.log/session2.log/session3.log handling
    - Timestamped Nmap output
    - Assigned-port Nmap scanning
    - Generic command output capture
    - Timestamped categorized research notes
    - Evidence tracking
    - ACTUAL screenshot capture
    - File inventory
    - Research statistics
    - Submission validation
    - ZIP archive creation
    - Metadata generation

Important:
    This tool is intended for authorized HTB Enterprise research only.
    It does not automate exploitation or privilege escalation.
"""

from pathlib import Path
from datetime import datetime
import argparse
import ipaddress
import json
import re
import shlex
import shutil
import subprocess
import sys


APP_NAME = "HTB Enterprise Research Study Helper"
APP_VERSION = "2.2.0"


# ============================================================
# GENERAL UTILITIES
# ============================================================

def timestamp():
    """Return local time as HH:MM."""
    return datetime.now().strftime("%H:%M")


def timestamp_seconds():
    """Return local timestamp suitable for filenames."""
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def human_timestamp():
    """Return readable local date/time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def safe_filename(value):
    """
    Convert a user-provided description into a filesystem-safe filename.
    """
    value = value.strip().lower()
    value = re.sub(r"[^a-zA-Z0-9._-]+", "_", value)
    value = re.sub(r"_+", "_", value)
    return value.strip("._-")


def command_exists(command):
    """Check whether a command exists in PATH."""
    return shutil.which(command) is not None


def pause():
    """Pause before returning to the menu."""
    input("\nPress Enter to continue...")


# ============================================================
# CONFIGURATION
# ============================================================

def load_config(config_path):
    """Load configuration from JSON."""

    path = Path(config_path)

    if not path.exists():
        print(f"[-] Configuration file not found: {path}")
        sys.exit(1)

    try:
        with path.open("r", encoding="utf-8") as f:
            config = json.load(f)

    except json.JSONDecodeError as exc:
        print(f"[-] Invalid JSON configuration: {exc}")
        sys.exit(1)

    return config


def validate_config(config):
    """Validate required configuration fields."""

    required = [
        "student_id",
        "machine_name",
        "target_ip"
    ]

    for key in required:

        if key not in config:
            print(f"[-] Missing configuration field: {key}")
            return False

    student_id = str(
        config["student_id"]
    ).strip()

    machine_name = str(
        config["machine_name"]
    ).strip()

    target_ip = str(
        config["target_ip"]
    ).strip()

    if not student_id:
        print("[-] student_id cannot be empty.")
        return False

    if not machine_name:
        print("[-] machine_name cannot be empty.")
        return False

    try:
        ipaddress.ip_address(target_ip)

    except ValueError:
        print(
            f"[-] Invalid target IP address: {target_ip}"
        )
        return False

    target_port = config.get("target_port")

    if target_port not in (None, "", 0):

        try:
            port = int(target_port)

            if not 1 <= port <= 65535:
                print(
                    "[-] target_port must be between "
                    "1 and 65535."
                )
                return False

        except (TypeError, ValueError):
            print("[-] target_port must be an integer.")
            return False

    return True


def workspace_from_config(config):
    """Return the machine workspace path."""

    root = Path(
        config.get(
            "workspace_root",
            "./machines"
        )
    ).expanduser()

    student_id = safe_filename(
        str(config["student_id"])
    )

    machine_name = safe_filename(
        str(config["machine_name"])
    )

    workspace_name = (
        f"{student_id}_{machine_name}"
    )

    return root / workspace_name


# ============================================================
# WORKSPACE
# ============================================================

def setup_workspace(config):
    """Create the research workspace."""

    workspace = workspace_from_config(config)

    folders = [
        workspace / "logs",
        workspace / "screenshots",
        workspace / "notes"
    ]

    for folder in folders:
        folder.mkdir(
            parents=True,
            exist_ok=True
        )

    notes_file = (
        workspace /
        "notes" /
        "notes.md"
    )

    if not notes_file.exists():

        notes_file.write_text(
            "# HTB Enterprise Research Notes\n\n"
            f"Student ID: {config['student_id']}\n"
            f"Machine: {config['machine_name']}\n"
            f"Target: {config['target_ip']}\n"
            f"Assigned Port: "
            f"{config.get('target_port') or 'None'}\n"
            f"Started: {human_timestamp()}\n\n"
            "## Notes\n\n",
            encoding="utf-8"
        )

    evidence_file = (
        workspace /
        "notes" /
        "evidence.md"
    )

    if not evidence_file.exists():

        evidence_file.write_text(
            "# HTB Evidence Log\n\n"
            "Use this file to associate important "
            "findings with the original evidence files.\n\n",
            encoding="utf-8"
        )

    metadata_file = (
        workspace /
        "metadata.json"
    )

    if not metadata_file.exists():

        metadata = {
            "helper_version": APP_VERSION,
            "student_id": config["student_id"],
            "machine_name": config["machine_name"],
            "target_ip": config["target_ip"],
            "assigned_port": config.get("target_port"),
            "workspace_created": human_timestamp(),
            "research_project": config.get(
                "research_project",
                "HTB Enterprise AI Generated "
                "Pentest Report Study"
            )
        }

        metadata_file.write_text(
            json.dumps(
                metadata,
                indent=4
            ),
            encoding="utf-8"
        )

    print("\n[+] Workspace ready")
    print(f"    {workspace}/")
    print("    ├── logs/")
    print("    ├── screenshots/")
    print("    ├── notes/")
    print("    │   ├── notes.md")
    print("    │   └── evidence.md")
    print("    └── metadata.json")

    return workspace


# ============================================================
# PREFLIGHT
# ============================================================

def preflight_check(workspace):
    """Check whether the environment is ready."""

    print("\n" + "=" * 60)
    print("HTB RESEARCH ENVIRONMENT CHECK")
    print("=" * 60)

    all_good = True

    checks = [
        ("Python", sys.executable),
        ("script", shutil.which("script")),
        ("nmap", shutil.which("nmap")),
    ]

    # Screenshot utilities
    screenshot_tools = [
        "gnome-screenshot",
        "scrot",
        "import"
    ]

    screenshot_found = any(
        command_exists(tool)
        for tool in screenshot_tools
    )

    for name, result in checks:

        if result:
            print(
                f"[PASS] {name:<15}"
            )

        else:
            print(
                f"[FAIL] {name:<15}"
            )

            all_good = False

    if screenshot_found:
        print(
            "[PASS] Screenshot utility"
        )

    else:
        print(
            "[WARN] Screenshot utility"
        )

        print(
            "       Install gnome-screenshot, "
            "scrot, or ImageMagick."
        )

    for folder_name in [
        "logs",
        "screenshots",
        "notes"
    ]:

        folder = workspace / folder_name

        if folder.exists() and folder.is_dir():

            print(
                f"[PASS] {folder_name + '/':<15}"
            )

        else:

            print(
                f"[FAIL] {folder_name + '/':<15}"
            )

            all_good = False

    try:

        test_file = (
            workspace /
            ".write_test"
        )

        test_file.write_text(
            "test",
            encoding="utf-8"
        )

        test_file.unlink()

        print(
            f"[PASS] {'Writable workspace':<15}"
        )

    except OSError:

        print(
            f"[FAIL] {'Writable workspace':<15}"
        )

        all_good = False

    print()

    if all_good:

        print(
            "[+] Environment appears ready."
        )

    else:

        print(
            "[-] One or more checks failed."
        )

        print(
            "[-] Fix the issues before beginning "
            "the engagement."
        )

    return all_good


# ============================================================
# SESSION LOGGING
# ============================================================

def get_next_session_log(workspace):
    """
    Return the next available session log.

    First:
        session.log

    Then:
        session2.log
        session3.log
        ...
    """

    logs = workspace / "logs"

    first = logs / "session.log"

    if not first.exists():
        return first

    number = 2

    while True:

        candidate = (
            logs /
            f"session{number}.log"
        )

        if not candidate.exists():
            return candidate

        number += 1


def start_session_logging(workspace):
    """Start the Linux script logging command."""

    if not command_exists("script"):

        print(
            "[-] 'script' command was not found."
        )

        print(
            "[-] Install it before starting "
            "session logging."
        )

        return

    log_file = get_next_session_log(
        workspace
    )

    print("\n" + "=" * 60)
    print("STARTING HTB SESSION LOGGING")
    print("=" * 60)

    print("\nLog file:")
    print(f"    {log_file}")

    print(
        "\nEverything typed in the logging session "
        "will be captured."
    )

    print(
        "\nConfirm logging is active by running:"
    )

    print("    whoami")

    print(
        "\nWhen finished with this session, type:"
    )

    print("    exit")

    print(
        "\n[*] Starting logging session...\n"
    )

    try:

        subprocess.run(
            [
                "script",
                "-f",
                str(log_file)
            ],
            check=False
        )

    except KeyboardInterrupt:

        print(
            "\n[!] Logging session interrupted."
        )

    print(
        "\n[+] Logging session ended."
    )


# ============================================================
# NMAP
# ============================================================

def run_nmap(
    workspace,
    target,
    port=None
):
    """
    Run an Nmap service/version scan.

    If `port` is provided, scan only that port.
    Otherwise, run a full service/version scan.
    """

    if not command_exists("nmap"):

        print(
            "[-] Nmap was not found."
        )

        return

    if port is not None:

        try:

            port = int(port)

            if not 1 <= port <= 65535:

                print(
                    "[-] Invalid port."
                )

                return

        except (
            TypeError,
            ValueError
        ):

            print(
                "[-] Invalid port."
            )

            return

    logs = workspace / "logs"

    if port:

        output_name = (
            logs /
            f"nmap_port_{port}_{timestamp_seconds()}"
        )

        label = (
            f"Nmap assigned port {port}"
        )

    else:

        output_name = (
            logs /
            f"nmap_scan_{timestamp_seconds()}"
        )

        label = (
            "Nmap service/version scan"
        )

    print("\n" + "=" * 60)

    if port:
        print("TARGETED PORT SCAN")
    else:
        print(
            "NMAP SERVICE/VERSION SCAN"
        )

    print("=" * 60)

    print(
        f"\nTarget: {target}"
    )

    if port:
        print(
            f"Port: {port}"
        )

    print(
        f"Output prefix: {output_name}"
    )

    command = [
        "nmap",
        "-sV"
    ]

    if port:

        command += [
            "-p",
            str(port)
        ]

    command += [
        "-oA",
        str(output_name),
        target
    ]

    save_command_record(
        workspace,
        command,
        label
    )

    print(
        "\n[*] Running Nmap...\n"
    )

    try:

        result = subprocess.run(
            command,
            check=False
        )

        print(
            f"\n[+] Nmap finished with exit code "
            f"{result.returncode}."
        )

    except KeyboardInterrupt:

        print(
            "\n[!] Nmap interrupted."
        )

    except OSError as exc:

        print(
            f"[-] Could not execute Nmap: {exc}"
        )


# ============================================================
# GENERIC COMMAND CAPTURE
# ============================================================

def save_command_record(
    workspace,
    command,
    description
):
    """
    Save the exact command and metadata
    to commands.log.
    """

    command_log = (
        workspace /
        "logs" /
        "commands.log"
    )

    if isinstance(command, list):

        command_text = shlex.join(
            command
        )

    else:

        command_text = str(command)

    with command_log.open(
        "a",
        encoding="utf-8"
    ) as f:

        f.write(
            f"\n[{human_timestamp()}]\n"
            f"Description: {description}\n"
            f"Command: {command_text}\n"
        )


def run_custom_command(workspace):
    """
    Run a user-supplied command and preserve
    stdout/stderr.
    """

    print("\n" + "=" * 60)
    print("RUN COMMAND AND SAVE OUTPUT")
    print("=" * 60)

    print(
        "\nEnter the command exactly as you would run it."
    )

    print("Example:")
    print("    whoami")

    command_text = input(
        "\nCommand: "
    ).strip()

    if not command_text:

        print(
            "[-] Command cannot be empty."
        )

        return

    try:

        command = shlex.split(
            command_text
        )

    except ValueError as exc:

        print(
            f"[-] Could not parse command: {exc}"
        )

        return

    if not command:

        print(
            "[-] Command cannot be empty."
        )

        return

    description = input(
        "Description: "
    ).strip()

    if not description:

        description = "Custom command"

    logs = workspace / "logs"

    output_file = (
        logs /
        f"command_{timestamp_seconds()}.txt"
    )

    save_command_record(
        workspace,
        command,
        description
    )

    print(
        "\n[*] Output will be saved to:"
    )

    print(
        f"    {output_file}"
    )

    try:

        with output_file.open(
            "w",
            encoding="utf-8",
            errors="replace"
        ) as f:

            f.write(
                f"HTB Research Command Output\n"
                f"Time: {human_timestamp()}\n"
                f"Description: {description}\n"
                f"Command: {command_text}\n"
                f"{'=' * 60}\n\n"
            )

            result = subprocess.run(
                command,
                stdout=f,
                stderr=subprocess.STDOUT,
                text=True,
                check=False
            )

            f.write(
                f"\n\n{'=' * 60}\n"
                f"Exit code: {result.returncode}\n"
            )

        print(
            f"\n[+] Command finished with exit code "
            f"{result.returncode}."
        )

    except FileNotFoundError:

        print(
            f"[-] Command not found: {command[0]}"
        )

    except PermissionError:

        print(
            "[-] Permission denied."
        )

    except KeyboardInterrupt:

        print(
            "\n[!] Command interrupted."
        )

    except OSError as exc:

        print(
            f"[-] Could not execute command: {exc}"
        )


# ============================================================
# NOTES
# ============================================================

def add_note(workspace):
    """Add a categorized timestamped research note."""

    notes_file = (
        workspace /
        "notes" /
        "notes.md"
    )

    categories = {
        "1": "RECON",
        "2": "FINDING",
        "3": "DEAD END",
        "4": "FOOTHOLD",
        "5": "PRIVESC",
        "6": "FLAG",
        "7": "OTHER"
    }

    print("\n" + "=" * 60)
    print("ADD RESEARCH NOTE")
    print("=" * 60)

    print("\nNote type:")
    print("1. Recon")
    print("2. Finding")
    print("3. Dead End")
    print("4. Foothold")
    print("5. Privilege Escalation")
    print("6. Flag")
    print("7. Other")

    choice = input(
        "\nSelect type: "
    ).strip()

    category = categories.get(
        choice
    )

    if not category:

        print(
            "[-] Invalid note type."
        )

        return

    print("\nEnter your note.")

    print(
        "Include what you tried, why you tried it, "
        "and what happened."
    )

    print(
        "Failed attempts are important research data."
    )

    note = input(
        "\n> "
    ).strip()

    if not note:

        print(
            "[-] Empty note. Nothing saved."
        )

        return

    with notes_file.open(
        "a",
        encoding="utf-8"
    ) as f:

        f.write(
            f"[{timestamp()}] "
            f"[{category}] "
            f"{note}\n"
        )

    print(
        "[+] Note saved."
    )


# ============================================================
# EVIDENCE
# ============================================================

def get_next_evidence_id(
    evidence_file
):
    """Determine the next evidence ID."""

    if not evidence_file.exists():
        return 1

    highest = 0

    try:

        content = evidence_file.read_text(
            encoding="utf-8"
        )

        matches = re.findall(
            r"## E-(\d+)",
            content
        )

        for match in matches:

            highest = max(
                highest,
                int(match)
            )

    except OSError:
        pass

    return highest + 1


def record_evidence(workspace):
    """Record an evidence item."""

    evidence_file = (
        workspace /
        "notes" /
        "evidence.md"
    )

    evidence_id = get_next_evidence_id(
        evidence_file
    )

    print("\n" + "=" * 60)
    print(
        f"RECORD EVIDENCE E-{evidence_id:03d}"
    )
    print("=" * 60)

    phase = input(
        "\nPhase/category: "
    ).strip()

    description = input(
        "Description: "
    ).strip()

    source = input(
        "Source file (relative to workspace): "
    ).strip()

    if (
        not phase
        or not description
        or not source
    ):

        print(
            "[-] All fields are required."
        )

        return

    workspace_resolved = (
        workspace.resolve()
    )

    source_path = (
        workspace /
        source
    ).resolve()

    try:

        source_path.relative_to(
            workspace_resolved
        )

    except ValueError:

        print(
            "[-] Source path must stay inside "
            "the workspace."
        )

        return

    if source_path.exists():

        source_status = "Verified"

    else:

        source_status = (
            "WARNING: file does not "
            "currently exist"
        )

    with evidence_file.open(
        "a",
        encoding="utf-8"
    ) as f:

        f.write(
            f"## E-{evidence_id:03d}\n"
            f"- Time: {human_timestamp()}\n"
            f"- Phase: {phase}\n"
            f"- Description: {description}\n"
            f"- Source: {source}\n"
            f"- Source status: {source_status}\n\n"
        )

    print(
        f"[+] Evidence E-{evidence_id:03d} recorded."
    )


# ============================================================
# SCREENSHOT
# ============================================================

def find_screenshot_command():
    """
    Find an installed screenshot utility.

    Supported utilities:

        gnome-screenshot
        scrot
        ImageMagick import
    """

    screenshot_commands = [
        "gnome-screenshot",
        "scrot",
        "import"
    ]

    for command in screenshot_commands:

        if command_exists(command):

            return command

    return None


def record_screenshot(workspace):
    """
    Capture an actual screenshot and save it as a PNG
    in the workspace screenshots directory.
    """

    screenshots = (
        workspace /
        "screenshots"
    )

    print("\n" + "=" * 60)
    print("CAPTURE SCREENSHOT")
    print("=" * 60)

    # Make sure the screenshots directory exists.
    screenshots.mkdir(
        parents=True,
        exist_ok=True
    )

    screenshot_command = (
        find_screenshot_command()
    )

    if not screenshot_command:

        print(
            "\n[-] No supported screenshot "
            "utility was found."
        )

        print(
            "\nInstall one of the following:"
        )

        print(
            "    sudo apt install gnome-screenshot"
        )

        print(
            "    sudo apt install scrot"
        )

        print(
            "    sudo apt install imagemagick"
        )

        return

    print(
        f"\n[+] Screenshot utility: "
        f"{screenshot_command}"
    )

    description = input(
        "\nScreenshot description: "
    ).strip()

    description = safe_filename(
        description
    )

    if not description:

        print(
            "[-] Description cannot be empty."
        )

        return

    filename = (
        f"{timestamp_seconds()}_"
        f"{description}.png"
    )

    path = screenshots / filename

    print(
        "\n[*] Screenshot will be saved to:"
    )

    print(
        f"    {path}"
    )

    print(
        "\n[*] Capturing screenshot..."
    )

    try:

        if screenshot_command == "gnome-screenshot":

            result = subprocess.run(
                [
                    "gnome-screenshot",
                    "-f",
                    str(path)
                ],
                check=False
            )

        elif screenshot_command == "scrot":

            result = subprocess.run(
                [
                    "scrot",
                    str(path)
                ],
                check=False
            )

        elif screenshot_command == "import":

            result = subprocess.run(
                [
                    "import",
                    "-window",
                    "root",
                    str(path)
                ],
                check=False
            )

        else:

            print(
                "[-] Unsupported screenshot utility."
            )

            return

        if result.returncode != 0:

            print(
                f"[-] Screenshot command failed "
                f"with exit code "
                f"{result.returncode}."
            )

            if path.exists():

                try:
                    path.unlink()

                except OSError:
                    pass

            return

        # Verify that the screenshot actually exists.
        if not path.exists():

            print(
                "[-] Screenshot command completed,"
            )

            print(
                "    but no screenshot file "
                "was created."
            )

            return

        # Verify that the file isn't empty.
        try:

            file_size = path.stat().st_size

        except OSError as exc:

            print(
                f"[-] Could not verify screenshot: "
                f"{exc}"
            )

            return

        if file_size == 0:

            print(
                "[-] Screenshot file was created "
                "but is empty."
            )

            try:
                path.unlink()

            except OSError:
                pass

            return

        print(
            "\n[+] Screenshot captured successfully!"
        )

        print(
            f"    File: {path}"
        )

        print(
            f"    Size: {file_size:,} bytes"
        )

        # Automatically record the screenshot
        # in commands.log.
        save_command_record(
            workspace,
            [
                screenshot_command,
                str(path)
            ],
            "Screenshot capture"
        )

    except FileNotFoundError:

        print(
            f"[-] Screenshot utility "
            f"'{screenshot_command}' "
            "could not be executed."
        )

    except PermissionError:

        print(
            "[-] Permission denied while "
            "creating screenshot."
        )

    except KeyboardInterrupt:

        print(
            "\n[!] Screenshot capture interrupted."
        )

    except OSError as exc:

        print(
            f"[-] Could not capture screenshot: "
            f"{exc}"
        )


# ============================================================
# FILE INVENTORY
# ============================================================

def list_files(workspace):
    """Display all collected files."""

    print("\n" + "=" * 60)
    print("COLLECTED FILES")
    print("=" * 60)

    files = [
        path
        for path in workspace.rglob("*")
        if path.is_file()
    ]

    if not files:

        print(
            "\nNo files found."
        )

        return

    total_size = 0

    for path in sorted(files):

        try:

            size = path.stat().st_size

            total_size += size

            relative = path.relative_to(
                workspace
            )

            print(
                f"{relative} "
                f"({size:,} bytes)"
            )

        except OSError:

            print(
                f"{path.relative_to(workspace)} "
                "(unable to read size)"
            )

    print(
        "\n" + "-" * 60
    )

    print(
        f"Files: {len(files)}"
    )

    print(
        f"Total size: {total_size:,} bytes"
    )


# ============================================================
# STATISTICS
# ============================================================

def research_statistics(workspace):
    """Display research collection statistics."""

    logs = workspace / "logs"
    screenshots = workspace / "screenshots"
    notes = workspace / "notes"

    session_logs = list(
        logs.glob("session*.log")
    )

    nmap_files = list(
        logs.glob("nmap_*")
    )

    command_files = list(
        logs.glob("command_*.txt")
    )

    screenshot_files = list(
        screenshots.glob("*.png")
    )

    notes_file = (
        notes /
        "notes.md"
    )

    evidence_file = (
        notes /
        "evidence.md"
    )

    note_count = 0
    evidence_count = 0

    if notes_file.exists():

        try:

            content = notes_file.read_text(
                encoding="utf-8"
            )

            note_count = len(
                re.findall(
                    r"^\[\d{2}:\d{2}\]",
                    content,
                    flags=re.MULTILINE
                )
            )

        except OSError:
            pass

    if evidence_file.exists():

        try:

            content = evidence_file.read_text(
                encoding="utf-8"
            )

            evidence_count = len(
                re.findall(
                    r"^## E-\d+",
                    content,
                    flags=re.MULTILINE
                )
            )

        except OSError:
            pass

    print("\n" + "=" * 60)
    print("RESEARCH STATISTICS")
    print("=" * 60)

    print(
        f"\nSession logs:       "
        f"{len(session_logs)}"
    )

    print(
        f"Nmap files:         "
        f"{len(nmap_files)}"
    )

    print(
        f"Command outputs:    "
        f"{len(command_files)}"
    )

    print(
        f"Notes:              "
        f"{note_count}"
    )

    print(
        f"Evidence entries:   "
        f"{evidence_count}"
    )

    print(
        f"Screenshots:        "
        f"{len(screenshot_files)}"
    )


# ============================================================
# VALIDATION
# ============================================================

def validate_submission(workspace):
    """Check whether the research folder appears complete."""

    print("\n" + "=" * 60)
    print("RESEARCH DATA VALIDATION")
    print("=" * 60)

    warnings = []
    failures = []

    required_dirs = [
        "logs",
        "screenshots",
        "notes"
    ]

    for directory in required_dirs:

        path = workspace / directory

        if (
            path.exists()
            and path.is_dir()
        ):

            print(
                f"[PASS] {directory}/ exists"
            )

        else:

            print(
                f"[FAIL] {directory}/ missing"
            )

            failures.append(
                f"Missing directory: "
                f"{directory}"
            )

    required_files = [
        workspace /
        "notes" /
        "notes.md",

        workspace /
        "notes" /
        "evidence.md",

        workspace /
        "metadata.json"
    ]

    for path in required_files:

        if path.exists():

            print(
                f"[PASS] "
                f"{path.relative_to(workspace)} "
                f"exists"
            )

        else:

            print(
                f"[FAIL] "
                f"{path.relative_to(workspace)} "
                f"missing"
            )

            failures.append(
                f"Missing file: "
                f"{path.relative_to(workspace)}"
            )

    session_logs = list(
        (
            workspace /
            "logs"
        ).glob("session*.log")
    )

    if session_logs:

        print(
            f"[PASS] {len(session_logs)} "
            f"session log(s) found"
        )

    else:

        print(
            "[WARN] No session logs found"
        )

        warnings.append(
            "No session logs found."
        )

    nmap_files = list(
        (
            workspace /
            "logs"
        ).glob("nmap_*")
    )

    if nmap_files:

        print(
            f"[PASS] {len(nmap_files)} "
            f"Nmap output file(s) found"
        )

    else:

        print(
            "[WARN] No Nmap output found"
        )

        warnings.append(
            "No Nmap output found."
        )

    screenshot_files = list(
        (
            workspace /
            "screenshots"
        ).glob("*.png")
    )

    zero_byte_screenshots = []

    for screenshot in screenshot_files:

        try:

            if screenshot.stat().st_size == 0:

                zero_byte_screenshots.append(
                    screenshot
                )

        except OSError:
            pass

    if screenshot_files:

        print(
            f"[PASS] {len(screenshot_files)} "
            f"screenshot(s) found"
        )

    else:

        print(
            "[WARN] No screenshots found"
        )

        warnings.append(
            "No screenshots found."
        )

    if zero_byte_screenshots:

        print(
            f"[WARN] "
            f"{len(zero_byte_screenshots)} "
            "zero-byte screenshot(s)"
        )

        warnings.append(
            "Zero-byte screenshot files detected."
        )

    if failures:

        print(
            "\n[-] Validation FAILED."
        )

        print(
            "\nFailures:"
        )

        for failure in failures:

            print(
                f"    - {failure}"
            )

    elif warnings:

        print(
            "\n[!] Validation completed "
            "with warnings."
        )

        print(
            "\nWarnings:"
        )

        for warning in warnings:

            print(
                f"    - {warning}"
            )

    else:

        print(
            "\n[+] Validation passed "
            "without warnings."
        )

    return not failures


# ============================================================
# ZIP
# ============================================================

def create_zip(workspace):
    """Create a timestamped ZIP archive beside the workspace."""

    print("\n" + "=" * 60)
    print("CREATING ZIP BACKUP")
    print("=" * 60)

    parent = workspace.parent

    archive_base = (
        parent /
        f"{workspace.name}_"
        f"{timestamp_seconds()}"
    )

    try:

        archive = shutil.make_archive(
            str(archive_base),
            "zip",
            root_dir=workspace.parent,
            base_dir=workspace.name
        )

        print(
            "\n[+] Archive created:"
        )

        print(
            f"    {archive}"
        )

    except OSError as exc:

        print(
            f"[-] Could not create archive: "
            f"{exc}"
        )


# ============================================================
# MENU
# ============================================================

def display_header(
    config,
    workspace
):
    """Display the main application header."""

    print("\n" + "=" * 60)
    print(
        f" {APP_NAME}"
    )
    print("=" * 60)

    print(
        f"Version:  {APP_VERSION}"
    )

    print(
        f"Student:  {config['student_id']}"
    )

    print(
        f"Machine:  {config['machine_name']}"
    )

    print(
        f"Target:   {config['target_ip']}"
    )

    print(
        f"Port:     "
        f"{config.get('target_port') or 'None'}"
    )

    print(
        f"Workspace: {workspace}"
    )


def display_menu():
    """Display menu options."""

    print("\n" + "=" * 60)
    print("HTB RESEARCH MENU")
    print("=" * 60)

    print(
        "1. Start session logging"
    )

    print(
        "2. Run Nmap service/version scan"
    )

    print(
        "3. Scan assigned port"
    )

    print(
        "4. Run command and save output"
    )

    print(
        "5. Add research note"
    )

    print(
        "6. Record evidence"
    )

    print(
        "7. Capture screenshot"
    )

    print(
        "8. Show collected files"
    )

    print(
        "9. Show research statistics"
    )

    print(
        "10. Validate research folder"
    )

    print(
        "11. Create ZIP backup"
    )

    print(
        "12. Exit"
    )


# ============================================================
# MAIN APPLICATION
# ============================================================

def interactive_mode(
    config,
    workspace
):
    """Run the interactive menu."""

    while True:

        display_header(
            config,
            workspace
        )

        display_menu()

        choice = input(
            "\nSelect an option: "
        ).strip()

        if choice == "1":

            start_session_logging(
                workspace
            )

        elif choice == "2":

            run_nmap(
                workspace,
                config["target_ip"]
            )

        elif choice == "3":

            port = config.get(
                "target_port"
            )

            if not port:

                print(
                    "\n[-] No assigned target "
                    "port is configured."
                )

            else:

                run_nmap(
                    workspace,
                    config["target_ip"],
                    port=port
                )

        elif choice == "4":

            run_custom_command(
                workspace
            )

        elif choice == "5":

            add_note(
                workspace
            )

        elif choice == "6":

            record_evidence(
                workspace
            )

        elif choice == "7":

            record_screenshot(
                workspace
            )

        elif choice == "8":

            list_files(
                workspace
            )

        elif choice == "9":

            research_statistics(
                workspace
            )

        elif choice == "10":

            validate_submission(
                workspace
            )

        elif choice == "11":

            create_zip(
                workspace
            )

        elif choice == "12":

            print(
                "\n[+] Exiting."
            )

            print(
                "[+] Keep a backup of your research data."
            )

            break

        else:

            print(
                "\n[-] Invalid option."
            )

        pause()


# ============================================================
# COMMAND LINE INTERFACE
# ============================================================

def parse_arguments():
    """Parse command-line arguments."""

    parser = argparse.ArgumentParser(
        description=APP_NAME
    )

    parser.add_argument(
        "--config",
        default="config.json",
        help="Path to JSON configuration file."
    )

    parser.add_argument(
        "--check",
        action="store_true",
        help="Run environment checks and exit."
    )

    parser.add_argument(
        "--validate",
        action="store_true",
        help="Validate the research workspace and exit."
    )

    parser.add_argument(
        "--stats",
        action="store_true",
        help="Display research statistics and exit."
    )

    parser.add_argument(
        "--list",
        action="store_true",
        help="List collected files and exit."
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {APP_VERSION}"
    )

    return parser.parse_args()


def main():
    """Program entry point."""

    args = parse_arguments()

    print("=" * 60)
    print(APP_NAME)
    print("=" * 60)

    config = load_config(
        args.config
    )

    if not validate_config(
        config
    ):

        sys.exit(1)

    workspace = setup_workspace(
        config
    )

    if args.check:

        preflight_check(
            workspace
        )

        return

    if args.validate:

        validate_submission(
            workspace
        )

        return

    if args.stats:

        research_statistics(
            workspace
        )

        return

    if args.list:

        list_files(
            workspace
        )

        return

    try:

        interactive_mode(
            config,
            workspace
        )

    except KeyboardInterrupt:

        print(
            "\n\n[+] Exiting."
        )

        print(
            "[+] Keep a backup of your research data."
        )

        sys.exit(0)


if __name__ == "__main__":
    main()