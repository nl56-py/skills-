# How `nexaform-cms` MCP Was Built, How It Works & How to Access It (Local + Web)

## 1. How We Developed the MCP Server
`nexaform-cms-mcp` is a custom **Model Context Protocol (MCP)** server built in **TypeScript** using:
- **`@modelcontextprotocol/sdk`** (`McpServer`, `StdioServerTransport`, `SSEServerTransport`)
- **`@supabase/supabase-js`** (connects directly to NexaForm's Supabase PostgreSQL database and `admin-media` storage bucket)
- **`zod`** (validates every tool input schema so AI agents pass exact types)
- **`dotenv`** (loads environment variables from `.env`)

### Project Structure
```text
nexaform-cms-mcp/
├── src/
│   ├── client.ts          # Supabase client initialization + ADMIN_MEDIA_BUCKET ("admin-media")
│   ├── index.ts           # Local stdio MCP entrypoint (Antigravity / Claude Desktop)
│   ├── remote.ts          # Web/Remote HTTP + SSE MCP entrypoint (Cloud / Multi-PC)
│   └── tools/
│       ├── media.ts       # cms_upload_media, cms_list_media
│       ├── blogs.ts       # cms_list_blogs, cms_get_blog, cms_create_blog, cms_update_blog, cms_delete_blog
│       ├── projects.ts    # cms_list_projects, cms_get_project, cms_create_project, cms_update_project
│       ├── careers.ts     # cms_list_jobs, cms_create_job, cms_list_applications, cms_update_application_status
│       └── leads.ts       # cms_list_contact_submissions, cms_update_contact_status, cms_list_audit_requests, cms_update_audit_status
├── dist/                  # Compiled JavaScript output from `npm run build` (`tsc`)
├── Dockerfile             # Production container for deploying the Web/Remote SSE server
├── package.json
└── .env.example
```

---

## 2. How It Functions Internally

1. **Tool & Resource Registration (`createCmsServer` / `main`):**
   - Registers all 5 domain tool groups (`registerMediaTools`, `registerBlogTools`, `registerProjectTools`, `registerCareerTools`, `registerLeadTools`).
   - Registers a read-only MCP resource `cms://overview` returning the system metadata, bucket name (`admin-media`), and table list (`blog_posts`, `case_studies`, `job_positions`, `job_applications`, `contact_submissions`, `free_audit_requests`).
2. **Database & Storage Access (`src/client.ts`):**
   - Uses `SUPABASE_URL` and `SUPABASE_SERVICE_ROLE_KEY` (with `persistSession: false` and `autoRefreshToken: false`) so server-side MCP calls can read/write CMS tables and upload images to `admin-media` without browser auth.
3. **Two Transport Modes:**
   - **Local Mode (`src/index.ts` → `dist/index.js`):** Uses `StdioServerTransport`. Antigravity spawns `node dist/index.js` as a child process and exchanges JSON-RPC messages over `stdin`/`stdout` (all logs go to `stderr`).
   - **Web / Remote Mode (`src/remote.ts` → `dist/remote.js`):** Starts a Node `http` server on `PORT` (default `3001`) with CORS enabled and three endpoints:
     - `GET /health` (or `/`) — returns server health and configuration status
     - `GET /sse` — opens the Server-Sent Events (SSE) stream for an MCP session
     - `POST /message` — receives JSON-RPC messages for an active session
   - **Optional Auth (`MCP_API_KEY`):** In `src/remote.ts`, if `MCP_API_KEY` is set, requests to `/sse` and `/message` require either `Authorization: Bearer <MCP_API_KEY>` or `?apiKey=<MCP_API_KEY>`.

---

## 3. How to Access It on Another PC

### Option A: Local Stdio Mode (Recommended for Personal/Dev PCs)
1. Clone the repo and install dependencies:
   ```powershell
   git clone https://github.com/nl56-py/skills-.git
   cd skills-\nexaform-cms-mcp
   npm install
   ```
2. Add `"nexaform-cms"` to `%USERPROFILE%\.gemini\config\mcp_config.json`:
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
3. Restart Antigravity.

---

### Option B: Web / Remote SSE Mode (Zero Local Code Needed on Other PCs)
Deploy the server once to any Node/Docker host (Render, Railway, Fly.io, or a VPS), then connect from any PC's Antigravity via URL.

#### Step 1: Deploy the Web MCP Server
- Using **Docker** (included `Dockerfile` builds and runs `node dist/remote.js` on port `3001`), or directly with Node:
  ```bash
  npm install
  npm run build
  npm run start:remote
  ```
- Set these environment variables on your host:
  - `PORT=3001`
  - `SUPABASE_URL=https://ljjlopuelwbwpwxtzhpa.supabase.co`
  - `SUPABASE_SERVICE_ROLE_KEY=YOUR_SUPABASE_SERVICE_ROLE_KEY`
  - `MCP_API_KEY=choose-a-strong-secret-token`

#### Step 2: Connect from Any PC's Antigravity (`mcp_config.json`)
Add this to `%USERPROFILE%\.gemini\config\mcp_config.json` (using `mcp-remote` over HTTPS, no local clone required):
```json
{
  "mcpServers": {
    "nexaform-cms": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote",
        "https://your-mcp-domain.com/sse",
        "--header",
        "Authorization: Bearer YOUR_MCP_API_KEY"
      ],
      "env": {}
    }
  }
}
```
Restart Antigravity and all `nexaform-cms` tools will work over the web from any machine.
