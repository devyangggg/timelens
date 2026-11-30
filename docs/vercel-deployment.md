# Vercel deployment setup

Production URL: https://timelens-ai.vercel.app

Project: `sybau11/timelens-ai`. Connected Neon database: `neon-coquelicot-school`. The application explicitly uses Asia/Kolkata (IST), independently of the server timezone.

## Application settings

- Deploy the `MVP/` directory as the Vercel project root.
- Framework: Next.js.
- Build command: `npm run build:vercel` (configured in `MVP/vercel.json`).
- Required production environment variable: `DATABASE_URL`, pointing to a persistent PostgreSQL database.

`prisma/schema.prisma` remains the SQLite schema for local use. `prisma/schema.postgres.prisma` contains the same models with the PostgreSQL provider for Vercel. Keep the model definitions in both files synchronized. The Vercel build generates Prisma Client from the PostgreSQL schema. Local `npm run prisma:generate` regenerates the SQLite client.

## Database initialization (already completed)

1. Authenticate to Vercel and link/create the project from `MVP/`.
2. Provision a free PostgreSQL database through the Vercel Marketplace and connect it to the project. Confirm the production `DATABASE_URL` variable is available.
3. From a network that can reach Neon on port 5432, with the database URL supplied securely in the environment, run `npm run db:deploy` to create the tables, then generate the PostgreSQL Prisma Client and seed the new database with `npm run db:seed`.
4. Deploy to production and execute `DEMO_URL=<production URL> node scripts/smoke-demo.mjs` from `MVP/`.
5. Record the verified production URL in the submission website and deployment instructions.

The seed command resets all tasks and history; use it only on the new demonstration database. Builds do not reset or alter database contents. Credentials, local database files and `.vercel/` project metadata are excluded from Git or upload.

The cloud database and local SQLite database hold separate data. The application remains a shared single-user demonstration; all visitors to one deployment see that deployment's data.

Initial table creation and demo seeding ran once on Vercel because the local network could not reach Neon on port 5432. The final deployment uses the normal build command, which does not push the schema or reset the data.

Verification: 12/12 tests passed with the test host timezone set to UTC. Production smoke checks passed in IST and UTC browser timezones with no browser errors. A task persisted across a second production deployment. The smoke checks restored the seeded demonstration state.
