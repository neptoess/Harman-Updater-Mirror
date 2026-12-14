# Harman Legacy Updater Mirror (DigiTech & Lexicon)

A complete local mirror and preservation archive of the legacy firmware payloads, companion utilities, and XML update manifest used by **Harman NetUpdater**, **JamManager**, and **JamManagerXT**.

## Why This Exists

During the Harman International era, both **DigiTech** and **Lexicon** shared a unified update backend:

1. Legacy desktop utilities query `http://digitech.com` on startup to discover available firmware versions.
2. That XML manifest points to `http://lexiconpro.com...` to download the actual firmware binaries and installers.

After Harman sold DigiTech to Cor-Tek in 2022 and `digitech.com` was rebuilt, the `/updater/common/config/UpdateTargets.xml` endpoint went offline—causing legacy updaters to fail or hang when checking for updates. This repository preserves the XML manifest alongside the mirrored payloads and provides a lightweight local HTTP server so existing hardware owners can still update and manage their devices.

## Supported Hardware Families

- **JamMan Loopers (`Protocol="Greenglass"`):** JamMan Solo, JamMan Stereo, JamMan Delay, JamMan Solo XT
- **RP & Floor Multi-Effects:** RP150, RP155, RP250, RP255, RP350, RP355, RP360, RP500, RP1000, BP355, GNX3000, iPB-10
- **Rack Processors:** DigiTech GSP1101, Lexicon MX200, MX300, MX400
- **Vocal & Band Creators:** Vocalist Live FX, Live Harmony, TRIO
- **Companion Software:** JamManager, Nexus, Live Librarian

---

## How to Use This Local Mirror

### Step 1: Download the Full Payload Archive

Because Git repositories restrict large binary files, download the complete `firmware.zip` release archive from the **Releases** page (or Internet Archive [mirror](https://archive.org/details/harman-updater-mirror) ) and extract it.

### Step 2: Point `digitech.com` and `lexiconpro.com` to Localhost

Add the following entries to your system `hosts` file:

- **Windows:** `C:\Windows\System32\drivers\etc\hosts` (edit as Administrator)
- **macOS / Linux:** `/etc/hosts` (edit with `sudo`)

```text
127.0.0.1 digitech.com https://digitech.com
127.0.0.1 lexiconpro.com https://lexiconpro.com
```

### Step 3: Start the Local Mirror Server

Open a terminal in the root folder of the extracted archive and run `serve.py` with elevated privileges (required to bind to port 80):

- **Windows (Administrator PowerShell / Command Prompt):**
  ```powershell
  python serve.py
  ```
- **macOS / Linux:**
  ```bash
  sudo python3 serve.py
  ```

_(Note for Windows users: If port 80 is already reserved by IIS / `http.sys`, check what is holding it via `netstat -ano | findstr :80` or temporarily stop WAS with `net stop was /y`.)_

### Step 4: Launch Your Updater Utility

1. Connect your pedal via USB (for **JamMan** pedals, make sure the selector is on an **empty loop slot** before connecting).
2. Open **JamManagerXT**, **JamManager**, or **Harman NetUpdater**.
3. The software will fetch `UpdateTargets.xml` and any required firmware payloads directly from your local mirror.
4. Once finished, remember to remove or comment out the `hosts` file entries so you can browse the live `digitech.com` and `lexiconpro.com` websites normally.
