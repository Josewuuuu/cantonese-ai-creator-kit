---
name: archive-backup
description: Back up creator files so they survive a dead drive or a mistaken delete — 3-2-1 copies, keep/let-go list, dated naming, checksum manifest verified before anything is deleted.
---

# Archive Backup (free, open source)

Use this skill when organising or backing up scripts, narration,
subtitles, covers and final exports. Skills here are free — use,
adapt and share. 免費開源，隨便用。

## Inputs

- The folder(s) holding work that cannot be recreated.
- Where the second copy lives (external drive or cloud).
- What may be deleted, and who decides.

## Workflow

1. **Inventory.** List what exists per project: script, narration
   master, subtitles, cover, final export. Name gaps before copying.
2. **Keep / let go.** Keep irreplaceables; drop render caches,
   duplicate exports and re-downloadable stock from the backup set.
3. **Copy 3-2-1.** Three copies, two kinds of storage, one copy
   elsewhere. Two folders on one drive counts as one copy.
4. **Manifest.** `python3 tools/backup_manifest.py create <folder>
   -o manifest.json` records size and SHA-256 for every file.
5. **Verify.** Copy the manifest with the backup, then
   `python3 tools/backup_manifest.py verify manifest.json --root
   <backup-folder>`; fix every MISSING or CHANGED line before
   trusting the copy.
6. **Delete last.** Only after verification, and never the same day:
   move to a to-delete folder, empty it monthly.

## Failure handling

- Verify fails: the backup is not a backup yet. Re-copy the named
  files and verify again; do not delete the source meanwhile.
- No second storage available: say so plainly and stop at the
  inventory + manifest step instead of pretending one copy is safe.
- Never delete on an ambiguous instruction; when in doubt, keep it
  and ask.
