# Go editor extensions

Cursor plugins cannot install VS Code extensions. Copy this into the app at `.vscode/extensions.json` if the user wants it:

```json
{
  "recommendations": ["golang.go"]
}
```

The Go extension uses gopls. Format on save with gofumpt when the editor supports it.

These extensions edit on the host. App commands still run as `AGENTS.md` says.
