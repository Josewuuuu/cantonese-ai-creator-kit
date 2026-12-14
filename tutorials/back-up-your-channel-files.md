# Back Up Your Channel Files｜頻道檔案點備份先唔會唔見

Free tutorial. A small channel is a folder of irreplaceable files:
scripts, narration, subtitles, covers, final exports. One dead drive
or one mistaken delete and a published video can never be re-cut.
免費教學：細頻道其實係一堆冇得補嘅檔——劇本、旁白、字幕、封面、
成片。死一隻碟，或者刪錯一次，條片就永遠剪唔返。

## The 3-2-1 rule, creator-sized

- **3 copies** of anything you cannot recreate: script, voice take,
  subtitle file, cover source, final export.
- **2 kinds of storage**: your computer plus an external drive, or
  computer plus cloud. Two folders on the same drive is one copy.
- **1 copy elsewhere**: cloud, or a drive that does not live next to
  the computer. Fire, theft and a spilled drink take both otherwise.

## What to keep, what to let go

Keep: final export, subtitles (.srt), script, cover image, narration
master, and the project file if it is small. Let go: render caches,
duplicate exports at three resolutions, stock footage you can
re-download. Backing up everything means backing up nothing on time.

## Name files so future-you can find them

`2026-12-13_book17_final-1080p.mp4` beats `final2_REAL.mp4`.
Date, project, version, in that order, sorts itself. Keep one folder
per video with the same five filenames inside every time.

## Prove the backup, do not trust it

A backup you have never opened is a hope, not a backup. Once a month,
open three random files from the second copy. Better: keep a checksum
manifest and verify it — `python3 tools/backup_manifest.py verify
manifest.json` tells you exactly which file changed or vanished.

## Before you delete anything

Delete only after the second copy is verified, never on the same day
you made it. Move to a "to-delete" folder first and empty it monthly.
Most creator data loss is a confident delete, not a dead drive.
