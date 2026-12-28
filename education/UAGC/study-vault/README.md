# Cybersecurity Notes

A public, version-controlled study vault for cybersecurity coursework and professional development. Start with [CYB 201](courses/cyb-201/README.md). Notes are plain Markdown and require no plugins to read on GitHub or in VS Code.

| Section | What goes there |
| --- | --- |
| [Courses](courses/README.md) | Syllabi summaries in your own words, weekly notes, and course references |
| [Practical labs](labs/README.md) | Authorized lab write-ups and sanitized observations |
| [Cheat sheets](cheat-sheets/README.md) | One-page topic references |
| [Exam prep](exam-prep/README.md) | Objective trackers, original practice, and review logs |
| [Tools and commands](tools-and-commands/README.md) | Commands with purpose, output, and scope |
| [Resources](resources/README.md) | Official docs and reading lists |
| [Templates](templates/README.md) | Reusable course, lab, cheat sheet, exam, and tool notes |

## Windows setup

1. Sign in to GitHub Desktop with your GitHub account if you plan to push changes.
2. Select **File → Clone repository → URL**, paste the repository URL, and choose a local folder such as `C:\GitHub\Cybersecurity-Notes`.
3. In VS Code, use **File → Open Folder** and select the cloned folder. In Obsidian, use **Open folder as vault** and select the same folder, not its parent.
4. In GitHub Desktop, review changes before committing, then select **Push origin**. Pull before editing on another device.

Use relative Markdown links rather than wikilinks, e.g. `[CYB 201](courses/cyb-201/README.md)`. Obsidian is configured to generate relative Markdown links and use the built-in Templates feature. No community plugins or cloud sync are required.

## Naming and growth

- Folder names and note filenames: lowercase kebab-case, e.g. `week-02-risk-assessment.md`. Use two-digit week numbers, ISO dates (`YYYY-MM-DD`) when useful, and an uppercase `README.md` in each section.
- Future courses: copy the CYB 201 layout into `courses/<course-id>/`. Future certifications: add `exam-prep/<certification>/`, for example `exam-prep/security-plus/`.
- Keep small, intentional commits, such as `notes(cyb-201): summarize assessment scope`. Link related notes rather than duplicating them.

## Keep sensitive material off GitHub

This repository is public. Treat every commit as publicly readable.

Use only systems you own or are explicitly authorized to assess. Keep raw captures, logs, screenshots, exports, credentials, personal data, and restricted school or work material out of Git. If appropriate, store local-only files in `private-local/`; an ignored folder is not encryption. Commit only sanitized notes or approved assets. Before each commit, inspect the diff and check filenames. `.gitignore` is a backstop for untracked files, not a secret detector. If a credential is committed, revoke or rotate it immediately and address Git history separately.
