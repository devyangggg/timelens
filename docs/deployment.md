# Live demonstration deployment

- **Live demo:** https://enb-compression-minerals-reasoning.trycloudflare.com
- **GitHub Pages:** https://devyangggg.github.io/timelens/
- **Local fallback:** http://localhost:3001

The demo runs the production Next.js build on this Mac, with a Cloudflare Quick Tunnel providing public HTTPS. This is a temporary demonstration deployment, not permanent hosting. Keep this Mac awake, online, and the server/tunnel processes running through the evaluation. If the tunnel restarts it issues a new URL; update this document and `index.html` before sharing again.

The server uses a separate `MVP/prisma/demo-evaluation.db` SQLite database. All visitors share that demonstration data. Do not enter private information. Reset demo restores the seeded fixture.

## Restart

```bash
cd MVP
cp -n .env.example .env
npm ci
DATABASE_URL=file:./demo-evaluation.db npm run setup
npm run build
DATABASE_URL=file:./demo-evaluation.db npm start -- --port 3001
```

In another terminal, install/run Cloudflare's `cloudflared`, then:

```bash
cloudflared tunnel --url http://localhost:3001
```

Setup resets the demo data. Use it only for the demonstration database. Use `caffeinate -i` in another terminal to prevent idle sleep while presenting. If the public tunnel is unavailable, the full app remains usable at the local fallback URL.

For permanent independent hosting, run this Node.js app on a host with a persistent disk for SQLite. GitHub Pages hosts only the deliverables website. Vercel's local saved login was invalid during preparation; its ephemeral filesystem also requires a database change for durable SQLite storage.
