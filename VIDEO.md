# Demo video plan (Cortensor Hackathon #5, 1-5 minutes)

Target length about 3 minutes. Screen recording only. Either Emil speaks the lines below himself, or the video uses
on-screen captions with no voice. No generated voice.

## Before recording (5 minutes)

1. Start LM Studio and load `qwen/qwen3-4b` with a 16k context. Its server must be running on port 1234.
2. Open a terminal in `active/cortensor-5/release-pin-agent` and set the environment:
   `set LMSTUDIO_API_KEY=lm-studio` and `set OPENMINION_HOME=%CD%\demo`.
3. Optional: `set GITHUB_TOKEN=...` (your own token; type it off-camera).
4. Make the font big enough to read: terminal at 16 pt or more, 1920x1080 screen.
5. Do one dry run of `demo.cmd` so the first run is not the recorded one.

## Shots

| Time | Screen | Line (spoken or caption) |
|---|---|---|
| 0:00-0:20 | README top, then the architecture block | "Release Pin Checker: before you ship, does every build path verify the binaries it downloads? An OpenMinion agent on a local 4B model answers that." |
| 0:20-0:50 | `demo.cmd` run 1: `gonka-ai/gonka` at `aa3c763` | "First, a real commit of the Gonka chain. The scan finds the release assets of the wasmvm fork and every place the build downloads them." |
| 0:50-1:20 | Report `reports/gonka-aa3c763ab814.md`: verdict FAIL, the table, the unchecked Makefile lines | "Verdict FAIL: four Makefile downloads have no checksum check. The verdict and the tables come from code, so the model cannot get the facts wrong." |
| 1:20-1:40 | The "Suggested fixes" section | "The model writes only the fixes: pin the SHA-256 and check it after every download." |
| 1:40-2:20 | `demo.cmd` run 2: the fix branch, then `reports/gonka-bugfix_libwa.md`, verdict PASS | "Second, the fix branch I proposed upstream in gonka-ai/gonka#2291. Same agent: PASS." |
| 2:20-2:50 | README "What we learned", item 1, and the GitHub page of openminion/openminion#797 | "Building it, we found a session bug in OpenMinion: a timeout during a tool call breaks the session. We reported it with a repro; a maintainer confirmed it and a fix is under review." |
| 2:50-3:05 | Repo page | "Code, repro and reports are in the repo. Thanks." |

## After recording

- Trim dead time while the model thinks. Keep at least one uncut wait so judges see it runs live.
- Upload to YouTube as Unlisted and put the link in the DoraHacks BUIDL.
