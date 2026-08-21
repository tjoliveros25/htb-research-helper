# Pwnbox → Windows File Transfer

## 1. On Pwnbox — Find the Credentials File

Run:

```bash
find ~ -type f -iname "*credentials*" 2>/dev/null
```

### What to look for

You want a path similar to:

```text
/home/toliveros/credentials.txt
```

or:

```text
/home/toliveros/my_data/credentials.txt
```

Copy the **full path**.

---

## 2. Read the Credentials File

Run:

```bash
cat /full/path/to/credentials.txt
```

Example:

```bash
cat /home/toliveros/credentials.txt
```

### What to look for

Look for information such as:

```text
Username: toliveros
Password: ********
```

You mainly need the **username** for the `scp` command.

---

## 3. Confirm Your Pwnbox Username

Run:

```bash
whoami
```

### What to look for

Example:

```text
toliveros
```

Save this value as:

```text
USERNAME = toliveros
```

---

## 4. Find Your ZIP File

Run:

```bash
find ~ -type f -name "*.zip" 2>/dev/null
```

### What to look for

You want the ZIP containing your research/session data.

Example:

```text
/home/toliveros/my_data/machines/toli_network_enumeration_20260820_231146.zip
```

Copy the **entire path**, including `.zip`.

Save it as:

```text
ZIP PATH = /home/toliveros/my_data/machines/toli_network_enumeration_20260820_231146.zip
```

---

## 5. Find the Pwnbox IP Address

Run:

```bash
ip addr | grep inet
```

### What to look for

You may see several addresses:

```text
inet 127.0.0.1/8
inet 10.10.14.25/23
inet 209.50.63.4/24
```

Do **not** use:

```text
127.0.0.1
```

That is localhost.

You need the IP address Windows can reach for the SSH connection.

Your final value might look like:

```text
PWNBOX_IP = 209.50.63.4
```

If you're unsure which one works, test it from Windows using the next step.

---

# Windows PowerShell

## 6. Test the Connection

Open PowerShell on Windows.

Run:

```powershell
Test-NetConnection PWNBOX_IP -Port 22
```

Example:

```powershell
Test-NetConnection 209.50.63.4 -Port 22
```

### What to look for

You want:

```text
TcpTestSucceeded : True
```

If you see:

```text
TcpTestSucceeded : False
```

the IP is not reachable on SSH port 22, so try the other appropriate Pwnbox IP.

---

## 7. Download the ZIP to Windows

Use:

```powershell
scp USERNAME@PWNBOX_IP:/full/path/to/file.zip "$HOME\Downloads\"
```

Example:

```powershell
scp toliveros@209.50.63.4:/home/toliveros/my_data/machines/toli_network_enumeration_20260820_231146.zip "$HOME\Downloads\"
```

### What happens next

You may get:

```text
The authenticity of host ... can't be established.
Are you sure you want to continue connecting (yes/no/[fingerprint])?
```

Enter:

```text
yes
```

Then enter the Pwnbox password when prompted.

The password normally will **not appear on screen while you type it**. That is normal.

---

## 8. Verify the ZIP Downloaded

Run:

```powershell
Get-Item "$HOME\Downloads\file.zip"
```

Example:

```powershell
Get-Item "$HOME\Downloads\toli_network_enumeration_20260820_231146.zip"
```

### What to look for

You should see information similar to:

```text
Mode       LastWriteTime       Length Name
----       -------------       ------ ----
-a----     ...                 ...    toli_network_enumeration_20260820_231146.zip
```

If the file appears there, the transfer was successful.

---

# Information You Need Before Running SCP

Before switching to Windows, make sure you have these **three values**:

```text
USERNAME:
toliveros

PWNBOX_IP:
209.50.63.4

ZIP_PATH:
/home/toliveros/my_data/machines/example.zip
```

Then construct:

```powershell
scp USERNAME@PWNBOX_IP:ZIP_PATH "$HOME\Downloads\"
```

Which becomes:

```powershell
scp toliveros@209.50.63.4:/home/toliveros/my_data/machines/example.zip "$HOME\Downloads\"
```

---

# Fast Version

### Pwnbox

```bash
# Username
whoami

# Find ZIP
find ~ -type f -name "*.zip" 2>/dev/null

# Find IPs
ip addr | grep inet

# Find credentials if needed
find ~ -type f -iname "*credentials*" 2>/dev/null
```

Write down:

```text
USERNAME
PWNBOX_IP
FULL ZIP PATH
```

### Windows PowerShell

```powershell
# Test SSH
Test-NetConnection PWNBOX_IP -Port 22

# Transfer ZIP
scp USERNAME@PWNBOX_IP:/full/path/to/file.zip "$HOME\Downloads\"

# Verify
Get-Item "$HOME\Downloads\file.zip"
```

## Success Checklist

* [ ] `whoami` gives your Pwnbox username
* [ ] `find` gives the complete ZIP path
* [ ] You identify the reachable Pwnbox IP
* [ ] `Test-NetConnection` shows `TcpTestSucceeded : True`
* [ ] `scp` completes without an error
* [ ] `Get-Item` shows the ZIP in Windows Downloads
