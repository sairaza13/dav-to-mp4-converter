# AGENTS.md

## Cursor Cloud specific instructions

This repo is a single, standalone **DAV → MP4 batch converter** CLI for macOS users. The core is one Python script (`dav_to_mp4_converter.py`) that shells out to `ffmpeg`/`ffprobe`. There is no server, web app, database, or build step.

### Services
There are no long-running services. The product is a one-shot CLI invocation.

### Runtime requirements (already present on the VM)
- `python3` (3.7+). The script uses **only the standard library** — there are no pip dependencies, and no `requirements.txt`/`pyproject.toml`.
- `ffmpeg` + `ffprobe` on `PATH` (system packages). These do the actual transcoding/probing. They are already installed in the base image; the converter exits with an error if `ffmpeg` is missing.

### Run / test / lint / build
- Run (keep originals): `python3 dav_to_mp4_converter.py <folder>` or via the wrapper `./batch_convert.sh <folder>`.
- Useful flags: `--dry-run`, `--analyze-only`, `--replace-original [--backup-dir <dir>]`, `--preset {mp4_h264,mp4_h265,mov_prores,mov_h264}`. See `README.md` / `QUICKSTART.md`.
- Build: none (interpreted single-file script).
- Lint: no linter is configured. Closest syntax check: `python3 -m py_compile dav_to_mp4_converter.py`.
- Tests: no automated test suite exists. Smoke-test with `python3 dav_to_mp4_converter.py --help` and an end-to-end conversion (below).

### Non-obvious gotchas
- **`.dav` files are detected by content, not extension.** `ffmpeg`/`ffprobe` probe the file bytes, so the converter happily processes any media file with a `.dav` extension. To create a synthetic test input on Linux (where real DAV samples are unavailable), generate an MP4 and force the muxer, then name it `.dav`:
  ```
  ffmpeg -y -f lavfi -i testsrc=duration=2:size=320x240:rate=15 \
         -f lavfi -i sine=frequency=440:duration=2 \
         -c:v libx264 -c:a aac -pix_fmt yuv420p -f mp4 sample.dav
  ```
  (The `-f mp4` is required because ffmpeg cannot infer an output muxer from the `.dav` extension.)
- The converter writes `conversion.log` and a `.conversion_registry.json` into the **target folder / cwd**; both are git-ignored. The registry causes already-converted files to be skipped on re-runs (use `--no-skip-existing` to override).
- `install.sh` and `quick-action-setup.sh` are **macOS-only** (Homebrew + Automator). Do not run them on the Linux VM; they are not part of the dev loop here.
