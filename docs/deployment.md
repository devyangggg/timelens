# Live demonstration deployment

- **Live demo:** https://timelens-ai.vercel.app
- **GitHub Pages:** https://devyangggg.github.io/timelens/
- **Vercel project:** sybau11/timelens-ai
- **Persistent database:** Neon PostgreSQL, `neon-coquelicot-school`

The application runs on Vercel and stores tasks and completion history in Neon PostgreSQL. It works independently of the development Mac. The previous temporary Cloudflare tunnel is no longer the submission link. All application times use IST (Asia/Kolkata).

All visitors share the same demonstration data. Reset demo restores the seeded fixture for everyone. The local SQLite database is separate from the cloud database.

## Redeploy

From `MVP/`, authenticate/link to the existing Vercel project and run `vercel deploy --prod`. `vercel.json` runs `npm run build:vercel`, which generates Prisma Client from the PostgreSQL schema and builds Next.js. Normal builds preserve database contents. DATABASE_URL is configured in Vercel. The application explicitly uses IST.

See [Vercel setup](vercel-deployment.md) for database setup details. Credentials are excluded from Git and deployment uploads.

## Local fallback

```bash
cd MVP
cp -n .env.example .env
npm ci
DATABASE_URL=file:./demo-evaluation.db npm run setup
npm run build
DATABASE_URL=file:./demo-evaluation.db npm start -- --port 3001
```

Open http://localhost:3001. Setup resets the local demonstration database. It does not modify the cloud database.
