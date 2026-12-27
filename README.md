# IF — Agents, System Prompts & Active Skills Backup

Sanitized, deduplicated backup of live LobeHub agents, system prompts, and actively used skills (device IDs, user IDs, emails, and credentials omitted).

## Layout

- `prompts/` — One Markdown system prompt per role (shared across `-agy` / `-codex` pairs)
- `agents/` — One sanitized config JSON per role (`variants` holds `-agy` / `-codex` runtime differences)
- `skills/` — Actively used skills only

## Roles (14)

- `data-analyst` (agy: antigravity/deepseek-flash, codex: codex/gpt-6.1-terra) — [config](agents/data-analyst.json) · [prompt](prompts/data-analyst.md)
- `deep-researcher` (agy: antigravity/deepseek-flash, codex: codex/gpt-6.1-terra) — [config](agents/deep-researcher.json) · [prompt](prompts/deep-researcher.md)
- `explore` (agy: antigravity/deepseek-flash, codex: codex/gpt-6-luna) — [config](agents/explore.json) · [prompt](prompts/explore.md)
- `general-purpose` (agy: antigravity/deepseek-flash, codex: codex/gpt-6-luna) — [config](agents/general-purpose.json) · [prompt](prompts/general-purpose.md)
- `human-writer` (antigravity/deepseek-flash) — [config](agents/human-writer.json) · [prompt](prompts/human-writer.md)
- `if` (antigravity/deepseek-flash) — [config](agents/if.json) · [prompt](prompts/if.md)
- `lobe-ai` (antigravity/gemini-4-hydrogen) — [config](agents/lobe-ai.json) · [prompt](prompts/lobe-ai.md)
- `plan` (agy: antigravity/deepseek-flash, codex: codex/gpt-6.2-sol) — [config](agents/plan.json) · [prompt](prompts/plan.md)
- `powerlifting-coach` (agy: antigravity/deepseek-flash, codex: codex/gpt-6-luna) — [config](agents/powerlifting-coach.json) · [prompt](prompts/powerlifting-coach.md)
- `proofreader` (agy: antigravity/deepseek-flash, codex: codex/gpt-6-luna) — [config](agents/proofreader.json) · [prompt](prompts/proofreader.md)
- `security-review` (agy: antigravity/deepseek-flash, codex: codex/gpt-6.2-sol) — [config](agents/security-review.json) · [prompt](prompts/security-review.md)
- `simplify` (agy: antigravity/deepseek-flash, codex: codex/gpt-6.2-sol) — [config](agents/simplify.json) · [prompt](prompts/simplify.md)
- `structured-extractor` (agy: antigravity/deepseek-flash, codex: codex/gpt-6-luna) — [config](agents/structured-extractor.json) · [prompt](prompts/structured-extractor.md)
- `web-reader` (agy: antigravity/deepseek-flash, codex: codex/gpt-6-luna) — [config](agents/web-reader.json) · [prompt](prompts/web-reader.md)

## Skills (26)

- `docs-drift-editor`
- `docx`
- `domain-modeling`
- `expo-animation`
- `expo-data-fetching`
- `expo-design-system`
- `expo-dev-client`
- `expo-native-ui`
- `expo-router`
- `expo-ui`
- `golang-code-style`
- `golang-pro`
- `grill-me`
- `grill-with-docs`
- `grilling`
- `match-my-writing-style`
- `pdf`
- `powerlifting-math`
- `powerlifting-stats`
- `pptx`
- `python-pro`
- `react-specialist`
- `rust-best-practices`
- `rust-engineer`
- `typescript-pro`
- `xlsx`
