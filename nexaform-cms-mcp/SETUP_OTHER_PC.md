# Using `nexaform-cms` MCP in Antigravity on Another PC

## 1. Prerequisites
- **Node.js 18+** (tested on Node v22)
- **Git**

## 2. Clone & Install Dependencies
```powershell
git clone https://github.com/nl56-py/skills-.git
cd skills-\nexaform-cms-mcp
npm install
npm run build
```
*(Note: `dist/` is already pre-built, so `npm install` alone is enough, and `npm run build` rebuilds if you edit `src/`.)*

## 3. Configure Antigravity MCP (`mcp_config.json`)
Open `%USERPROFILE%\.gemini\config\mcp_config.json` (or your Antigravity MCP config file) and add `"nexaform-cms"` under `"mcpServers"`:

```json
{
  "mcpServers": {
    "nexaform-cms": {
      "command": "node",
      "args": ["C:\\path\\to\\skills-\\nexaform-cms-mcp\\dist\\index.js"],
      "env": {
        "SUPABASE_URL": "https://ljjlopuelwbwpwxtzhpa.supabase.co",
        "SUPABASE_SERVICE_ROLE_KEY": "YOUR_SUPABASE_SERVICE_ROLE_KEY"
      }
    }
  }
}
```

Replace:
- `C:\\path\\to\\skills-\\nexaform-cms-mcp\\dist\\index.js` with the actual path where you cloned `skills-`.
- `YOUR_SUPABASE_SERVICE_ROLE_KEY` with your Supabase `service_role` secret key (from Supabase Dashboard → Project Settings → API, or your existing `.env` on the main PC).

## 4. Restart / Reload Antigravity
Restart Antigravity (or reload MCP servers) and `nexaform-cms` tools (`cms_upload_media`, `cms_create_blog`, `cms_create_project`, etc.) will be available!
