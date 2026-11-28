# RECONPULSE v1.0

**Automated Reconnaissance & Footprinting Utility | Security Engineering Portfolio**

| | | |
|---|---|---|
| **Developer** | **Primary language** | **Target stack** |
| Adnan Khan (spacevcowboy) | Python 3 | Nmap, Requests, CLI |

---

## Project abstract & objective

ReconPulse is a small command-line tool that automates the first stage of an authorized assessment: identifying a target's IP address, checking its web server's security headers, and profiling its open services with Nmap. Running these steps in one command keeps early reconnaissance consistent and repeatable.

## Development environment & structure

The tool is a single Python script organized into separate functions, one per stage. It was developed in VS Code.

![Figure 1: Script development in the VS Code workspace](images/figure1-vscode.png)

*Figure 1: Script development in the VS Code workspace.*

## Core modules

- **Target resolution:** Resolves a hostname to an IPv4 address with `socket.gethostbyname`. Unresolvable hosts produce a clear error and exit cleanly.
- **HTTP header inspection:** Requests the target over HTTPS and falls back to HTTP if that fails. It reports the status code and four common security headers: `Server`, `Strict-Transport-Security`, `Content-Security-Policy`, and `X-Frame-Options`. Each request has a 5-second timeout.
- **Service enumeration:** Runs `nmap -T4 -F -sV` against the resolved IP to scan the top 100 ports with version detection. The tool checks that Nmap is installed before it starts the scan.

## Execution & terminal output

ReconPulse was run against `scanme.nmap.org`, a host Nmap provides for scanning practice.

```
$ python3 recon.py -t scanme.nmap.org

[PASTE OUTPUT FROM THE RERUN HERE, UNEDITED]
```

*Figure 2: [Screenshot of the rerun, cropped to the output. Add after the rerun.]*

## Limitations

- Name resolution covers IPv4 addresses only and does not query other DNS record types.
- The header check tests for presence. It does not evaluate header values.
- The scan covers the top 100 ports only.
- Results depend on whether the target responds and on Nmap's version detection.

## Next steps

- Add DNS record checks (MX, TXT, NS).
- Add structured JSON output.
- Add unit tests for the parsing and error-handling functions.

## Takeaway

Building ReconPulse taught me how Python handles network timeouts and subprocess output, and why a tool that reports partial results should say so clearly. It also showed me how much of a reconnaissance workflow can be standardized with a small amount of code, and where it needs more work.

---

*Adnan Khan // Portfolio case study*
