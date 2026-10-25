# SafeExit

A responsive travel safety website resembling the requested reference at https://kaushiki-d-nayak.github.io/safe_exit/. The supplied public HTML, CSS and planning interactions were adapted, and the missing live safety feature was implemented with a persistent backend.

## Features

- Trip overview and private, database-backed trip creation and deletion, with destination, travel dates, accommodation, notes and trusted contact.
- Message warning checks using local text rules. Messages are not uploaded; this is guidance, not a sender authentication or link-scanning service.
- Custom Plan B cards for transport problems, closures, late check-ins and unfamiliar locations, with selectable text to copy.
- Discreet help phrases, next steps and personalised meeting-point details.
- Consent-based live location sharing with expiring private contact links, link replacement, check-in deadlines, SOS, acknowledgements, resolved alerts and optional browser notifications.
- Optional OpenStreetMap view and emergency telephone links.
- Full source download in the website header and footer.

## Technologies

Static HTML, CSS and browser JavaScript; TypeScript Netlify Functions; Netlify Database (Postgres); Drizzle ORM and generated SQL migrations. No frontend build step is needed.

## Run locally

Download and extract `safeexit-codebase.zip`, then open the extracted `safeexit` folder in VS Code. Install Node.js 22.13 or newer (Node.js 24 LTS recommended). In the VS Code terminal, run:

```sh
npm install -g netlify-cli@27.14.2
npm ci
npm run db:local
npm run dev:local
```

Open http://localhost:8889. No Netlify login, linked project, Docker installation or database credentials are needed for this local workflow. The initial package installation requires internet access. Keep the terminal running while using the website; stop it with Ctrl+C.

`db:local` asks the Netlify CLI to initialize the local database using the included migrations. Run it before the first start and again after adding generated migrations, with the dev server stopped. `dev:local` runs the frontend and serverless API together in offline mode, with a local Postgres-compatible PGlite database. Local database files persist in `.netlify/db/`, so trips survive server restarts. Do not delete that folder if you want to retain local data. Keep using the same browser and `localhost:8889`, because trip ownership also depends on its private browser cookie.

The local database starts empty and is separate from the deployed database. The archive includes the schema and migrations, not private live-site records. Do not set `NETLIFY_DB_URL` for this workflow: an explicit connection override can redirect database commands to a different database. Do not copy hosted database credentials into the project.

To check the local database, run `npm run db:status`. To verify persistence manually, create a trip, refresh the page, then stop and restart `npm run dev:local` and check it again in the same browser. Location sharing works on localhost with browser permission. A localhost contact link only works on the same computer; use the deployed HTTPS site to share a link with someone on another device.

Opening `public/index.html` directly, VS Code Live Server and GitHub Pages only serve static files; they cannot run this application's database API. Use the commands above for full functionality.

## Push to GitHub and deploy

Create an empty GitHub repository. From the extracted `safeexit` folder, run these commands, replacing the placeholder remote with your repository URL:

```sh
git init
git add .
git commit -m "Add SafeExit website"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

The included `.gitignore` excludes dependencies, local database files, Netlify session metadata and environment files. Commit the application code, lockfile, schema and all migration files. GitHub stores the code; it does not run the backend.

In Netlify, import that GitHub repository as a project, leave the build command empty and set the publish directory to `public`. The included configuration identifies the serverless functions. Netlify provisions the managed database and applies the migrations during deployment. The deployed database and your local database have separate data. Future pushes to the connected branch trigger deployments.

For connected development instead of offline mode, install dependencies, run `netlify login`, use `netlify link` to select your own project, initialize the local tables with `npm run db:local`, then run `npm run dev`. Do not link to a project you do not own.

The deployment publishes `public/`, bundles `netlify/functions/` and applies migrations from `netlify/database/migrations/`. Database credentials are supplied by the platform; no credentials are included in the source.

After editing the schema, create a migration with `npm run db:generate -- --name describe_your_change`. Deployment applies migrations; do not manually apply schema changes against the managed database.

## Privacy and operational details

Trips belong to an anonymous browser workspace, identified by an HttpOnly, SameSite cookie. They persist in Postgres. Clearing cookies or changing browsers loses access; there is no account system or cross-device trip sync.

A safety link grants its holder access to the latest precise location and alert acknowledgement. Tokens use cryptographic randomness and only their hashes are stored. The link token is in the URL fragment to keep it out of normal URL access logs. Only the latest point is stored, not a route history. Revoking/replacing links is immediate. Ending sharing deletes the session, location and alerts. Expired sessions are inaccessible and are removed during API requests or hourly cleanup on published deployments.

Location requires HTTPS (or localhost), permission and an active page. Browser/phone backgrounding can pause updates. Location writes are limited to once every ten seconds; dashboards refresh every five seconds. Missed check-ins are materialised when a dashboard polls after the deadline. SOS and missed check-ins are dashboard alerts, not SMS, email, push while closed, or emergency dispatch. Notifications require browser support and permission and work while the contact dashboard is open. In immediate danger in India, call 112.

Message checks, Plan B output and help phrases are processed in the browser and are not persisted. Trips are saved on the server; sensitive passwords, payment credentials or passport numbers should not be entered.

## Source archive

Download `/safeexit-codebase.zip` from the running site. Regenerate it after changes with `npm run source` (Python 3 required). It includes the frontend, server functions, schema, migrations, lockfile, documentation and packaging script, excluding dependencies, local Netlify state, credentials and the ZIP itself.

## Verification

Source files, API integration and generated migrations were reviewed. Local build, test and server commands were not run in the creation environment; the deployment pipeline performs build validation. Browser location, permissions and notifications need a real browser on the deployed HTTPS site.
