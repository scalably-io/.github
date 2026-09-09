# Scalably

We run AI agents in production for clients: SEO, content, marketing operations, and internal tooling. The parts that work anywhere are open here.

## Galleries on scalably.io

- Skills: https://scalably.io/skills/ (22 production-derived Agent Skills, source in [agent-skills](https://github.com/scalably-io/agent-skills))
- MCP servers: nine servers we run in production, published under the `io.scalably` registry namespace: [gsc-mcp](https://github.com/scalably-io/gsc-mcp), [ga4-mcp](https://github.com/scalably-io/ga4-mcp), [google-ads-mcp](https://github.com/scalably-io/google-ads-mcp), [hunter-mcp](https://github.com/scalably-io/hunter-mcp), [klaviyo-mcp](https://github.com/scalably-io/klaviyo-mcp), [figma-mcp](https://github.com/scalably-io/figma-mcp), [dataforseo-mcp](https://github.com/scalably-io/dataforseo-mcp), [scrapling-guard-mcp](https://github.com/scalably-io/scrapling-guard-mcp), [shopify-mcp](https://github.com/scalably-io/shopify-mcp). Templates: [Python](https://github.com/scalably-io/mcp-server-template-python), [TypeScript](https://github.com/scalably-io/mcp-server-template-ts).
- Hooks: [claude-code-ledger-hooks](https://github.com/scalably-io/claude-code-ledger-hooks) today, a full hooks plugin next

Every gallery page has a machine-readable form for agents: append `.md` or `.json` to the page URL, or request it with `Accept: text/markdown`.

## Install in one line

```bash
claude plugin marketplace add scalably-io/agent-skills
claude mcp add gsc -e GOOGLE_APPLICATION_CREDENTIALS=/path/to/service-account.json -- uvx scalably-gsc-mcp
claude mcp add hunter -e HUNTER_API_KEY=... -- npx -y @scalably-io/hunter-mcp
```

Python servers install with `uvx scalably-<server>`, TypeScript servers with `npx -y @scalably-io/<server>`; each README has the exact line for Claude Code, Codex and Claude Desktop.

## How we publish

Each open piece is derived from a server or skill we run in production, stripped of anything platform-specific, tested in a clean install, and versioned. Users bring their own API keys. Nothing here phones home.

Questions: hello@scalably.io. Security reports: see SECURITY.md in any repository.
