# Launch prompt (paste this into Claude Code first)

I am Peter, a non-technical product owner. I am moving a long planning chat from Claude Chat into this session. Everything durable is in a zip file, `wards_handoff.zip`, which I downloaded to my Downloads folder. Do these steps in order and report briefly after each:

1. Find `wards_handoff.zip` in `C:\Users\Ben\Downloads` (the Windows user folder is named Ben; I am Peter). Find the local `wards` repository folder (a clone of github.com/PeterLeibrandt/wards). If there is no local clone, clone it. Tell me the full path you are using.
2. Unzip the file into the ROOT of that repository. It adds `CLAUDE.md` and `docs/handoff/`. If a `CLAUDE.md` already exists, show me the difference first and merge, keeping mine.
3. Add `docs/handoff/reference/` to `.gitignore`. It holds departmental files that must not go into a public repository. The rest of `docs/handoff/` may be committed.
4. Run these and show me the output: `git --version`, `node --version`, `python --version`, `psql --version`, `claude --version`. Tell me anything that is missing or too old (need Node 22+, Python 3.11+, PostgreSQL).
5. Commit with the message "Add handoff documents" and push to GitHub (tell me if the push is refused and why).
6. Then read `docs/handoff/PROMPT_00_master_plan.md` and follow it exactly. Do not write application code until I approve the plan you produce.
