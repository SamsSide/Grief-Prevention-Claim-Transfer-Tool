# Grief Prevention Claim Transfer

A Python utility to transfer [GriefPrevention](https://github.com/TechFortress/GriefPrevention) plugin claims from one Minecraft player to another by replacing UUIDs across all claim data files.

## How It Works

GriefPrevention stores claim ownership in flat files inside a `ClaimData` (or `Claim Data`) folder on the server. Each file contains the owning player's UUID. This script:

1. Scans every file in your `ClaimData` folder.
2. Replaces the **original UUID** with the **replacement UUID** in any file that contains it.
3. **Deletes** all files that do not contain the original UUID — leaving only the transferred claims behind for easy re-upload.

## Requirements

- Python 3.7+
- No external dependencies

## Setup

1. On your Minecraft server, locate the GriefPrevention data folder (usually `plugins/GriefPrevention/`).
2. Copy the `ClaimData` (or `Claim Data`) folder to the same directory as `gpClaimTransfer.py`.

```
gpClaimTransfer.py
ClaimData/
    0.json
    1.json
    ...
```

## Usage

Run the script from your terminal:

```bash
python gpClaimTransfer.py
```

You will be prompted for two values:

| Prompt | Description |
|---|---|
| **Original UUID** | The UUID of the player whose claims you are transferring *from* |
| **Replacement UUID** | The UUID of the player who will receive the claims |

Example:

```
Enter the original UUID: 069a79f4-44e9-4726-a5be-fca90e38aaf5
Enter the replacement UUID: 853c80ef-3c37-49fd-aa49-938b674adae6
```

After the script finishes, only the modified claim files will remain. Upload the cleaned `ClaimData` folder back to your server's GriefPrevention plugin directory.

## Finding a Player's UUID

You can look up any Java Edition player's UUID at [mcuuid.net](https://mcuuid.net/) or [namemc.com](https://namemc.com/).

## Notes

- Always back up your `ClaimData` folder before running this script.
- The script only processes the local copy of `ClaimData` — it does not connect to or modify your server directly.
- Sub-claims (child claims) are included automatically since they also reference the owner's UUID.
