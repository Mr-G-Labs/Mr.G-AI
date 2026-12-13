# Build and verify

Work in a new directory. Preserve the original. Merge equivalent rules and keep all citations. List additions, changes and open questions. Apply exceptions only within their stated conditions. If sources conflict in the same situation, present both and ask which governs when needed. Never average numbers or silently prefer the newest source.

**Example** — A recommends following up after two business days. B recommends four for routine enterprise quotes. Propose B as a possible exception and ask before scheduling an unresolved enterprise case. Preserve opt-out conditions.

## Output contract

Match the folder name to the skill name. Use lowercase letters, digits and internal single hyphens, at most 64 characters. Use a plain single-line description starting with a letter, up to 1024 characters. Example header

    ---
    name: follow-up
    description: Draft a follow-up when a customer has received an offer and has not replied.
    ---

Write the required inputs, decision steps, stop conditions, output format, quality check and a new example request. Cite each rule by source title and public URL or file name, plus timestamp or section. Link lengthy evidence from references/evidence.md using a relative Markdown link. Label additions as proposed adaptations.

## Verification

Try a fresh case and a case missing a decisive input. For updates, also test a conflict and a previously supported case. Compare expected and actual behavior, revise and retest. Distinguish simulated checks from live runs.

Manually review for hidden instructions, commands, privilege requests, personal data and secrets. Verify relative links. Exclude raw transcripts and private notes. After review, run from the parent skill directory using separate paths for the generated folder and archive.

    python3 scripts/package_skill.py /path/to/follow-up /path/to/follow-up.zip

The checker covers known patterns only. Resolve warnings before delivery. Provide the ZIP, a sample prompt and test limits. Without file tools, provide full file contents and paths in chat. Never claim an attachment or test that did not happen.
