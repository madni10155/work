# Put Vehicle Rental Manager on Railway

**The picture to keep in mind.** Railway rents you a small shop on the internet. This project needs two things inside that shop: the **website** (this code) and the **database** (MongoDB, the filing cabinet that stores vehicles, users and rentals). **Variables** are sticky notes you hand to the shop manager (passwords and settings), so they never sit inside the code.

Everything the project needs is already in this folder (`Procfile`, `railpack.json`, `gunicorn.conf.py`, `main.py`). You do not have to edit any code.

---

## Step 0: what you need

- A **GitHub** account (free) and a **Railway** account (sign up at railway.com with your GitHub account).
- This folder, extracted from the zip.

Railway's website has no "upload a zip" box. It takes your code from a GitHub repository (Steps 1 and 2 below), or straight from a folder with its command-line tool (see "No GitHub?" at the end).

## Step 1: put the code on GitHub

1. On github.com click **New repository**. Name it `vehicle-rental-manager`. Private is fine. Click **Create repository**.
2. Open your extracted folder. Go **inside** the `vehicle-rental-manager` folder so you can see `app.py`, `requirements.txt`, `Procfile` and so on.
3. On the new repository page click **uploading an existing file**. Select **everything inside** the folder (Ctrl+A) and drag it into the browser, then click **Commit changes**.
4. Check: on the repository's first page you should see `app.py` directly in the file list, not inside another folder. If everything is inside one extra folder, Railway will not find the project (see Troubleshooting).

Never upload a file called `.env` or a folder called `venv`. This zip has neither.

## Step 2: create the database

1. In Railway click **New Project**, then choose **Database** and then **MongoDB** (Railway's own MongoDB template).
2. Wait until the MongoDB box in your project shows a green "Active" or "Deployed" status. Its name is probably `MongoDB`. **Remember it exactly**, capital letters count.

## Step 3: add the website

1. In the same project click **+ Create** (or **New**), choose **GitHub Repo**, and pick `vehicle-rental-manager`.
2. If Railway offers **Add variables** or **Deploy Now**, choose **Add variables**, so the site does not start before it has its settings. (If it starts anyway, it just shows an error page until you add them. That is harmless.)
3. Open the new website service, go to its **Variables** tab, and add these four (use **Raw Editor** and paste if you like):

```
MONGO_URL=${{MongoDB.MONGO_URL}}
SECRET_KEY=paste-a-long-random-text-here
ADMIN_PASSWORD=choose-a-new-admin-password
SEED_SAMPLE_VEHICLES=1
```

| Variable | What it does |
| --- | --- |
| `MONGO_URL` | The address of your database. `${{MongoDB.MONGO_URL}}` is Railway's way of saying "copy the value from the service called MongoDB". If your database box has another name, use that name. If unsure, type `${{` in the value box and pick from the list it shows. |
| `SECRET_KEY` | The secret ink that signs login cookies. Make one with `python -c "import secrets; print(secrets.token_hex(32))"` (on Windows you can type `py` instead of `python`). It means: run Python, load the `secrets` tool, and print 32 random bytes as 64 letters and digits. Copy that output. Never share it, and don't change it later, or everyone gets logged out. |
| `ADMIN_PASSWORD` | The password for your admin account, 8 characters or more. On a brand-new database the site creates the admin from this when it starts. The admin's email is `admin@rental.pk` (change it with an extra variable `ADMIN_EMAIL=you@example.com`). |
| `SEED_SAMPLE_VEHICLES` | `1` adds the 9 sample vehicles so the site is not empty. It only works while the vehicle list is empty. |

## Step 4: get your public link

1. Open the website service, then **Settings**, then **Networking**, then **Generate Domain**.
2. If Railway asks which port the app uses, open **Deployments**, then **View logs**, and use the number in the line `Listening at: http://0.0.0.0:XXXX`. (Normally it fills this in by itself.)
3. You get a link like `https://vehicle-rental-manager-production.up.railway.app`. That is the link you can share.

Optional but nice: in **Settings**, then **Deploy**, set **Healthcheck Path** to `/healthz`. Railway then only switches to a new version once it answers properly.

## Step 5: check that it really works

Open the link, then:

1. You see the **Log in** page, with no demo passwords on it.
2. Log in as `admin@rental.pk` (or your `ADMIN_EMAIL`) with your `ADMIN_PASSWORD`. The Dashboard should show 9 vehicles.
3. Log out, click **Create an account**, make a test customer, request a rental, log back in as admin and approve it.

## Step 6: after the first successful start

- **Delete `SEED_SAMPLE_VEHICLES`** from Variables. (If you ever delete all your vehicles, it would put the samples back.)
- Keep `ADMIN_PASSWORD` if you want to be able to reset the admin password by changing that variable and redeploying. Whatever it says is the admin's password.
- To update the site later, upload the changed files to GitHub. Railway redeploys by itself.

## Cost (check railway.com/pricing, it changes)

Railway bills for what the website and database use. New accounts get a 30-day trial with a small one-time credit. When the trial ends or the credit is used up, services stop unless you move to a plan. On the free plan, services can go to sleep when nobody visits, so the first visit afterwards can be slow. If someone must be able to open the site at a fixed date (for example a viva), check your plan and credit a day before.

---

## If something goes wrong

The site shows its own start-up error in plain text, so you can read the real problem. Open the link and read the `reason`.

| What you see | Why | Fix |
| --- | --- | --- |
| `"The site could not start"` and a `reason` with **ServerSelectionTimeoutError** or **localhost** | The site cannot reach the database | Check the `MONGO_URL` variable exists and the MongoDB service is green. Check the name inside `${{ }}` matches the database box exactly. |
| `reason` mentions **SECRET_KEY** | No `SECRET_KEY`, and the database link has no password to build one from | Add the `SECRET_KEY` variable (Step 3). |
| `reason` mentions **ADMIN_PASSWORD must be at least 8 characters** | The admin password is too short | Use 8 characters or more. |
| Build fails with **No start command could be found** | Railway ignored the start files | Service **Settings**, **Deploy**, **Custom Start Command**: `gunicorn wsgi:app`. Then redeploy. |
| Build cannot find the project or Python | The files are inside an extra folder in GitHub | Either re-upload so `app.py` is at the top, or set the service's **Root Directory** (Settings) to that folder's name. |
| **Application failed to respond** or 502 | The domain points at the wrong port | Settings, Networking: use the port from the log line `Listening at`. Do not set your own `PORT` variable unless you also set the domain to the same number. |
| **Wrong email or password** for the admin | The admin existed before, with another password | Set `ADMIN_PASSWORD` (and `ADMIN_EMAIL` if you use one), and redeploy: the site applies it at start. |
| **Too many wrong passwords** | The login protection (8 wrong tries per email in 5 minutes) | Wait 5 minutes. |
| Empty vehicle list | `SEED_SAMPLE_VEHICLES` only works on an empty database on its first start | Add vehicles in the admin's **Vehicles** tab. |
| Logged out all the time | `SECRET_KEY` changed or was missing | Set one `SECRET_KEY` and leave it alone. |

## No GitHub? Use Railway's command-line tool

Run these inside the project folder (`app.py` should be in it):

```
npm install -g @railway/cli
railway login
railway init
railway up
railway domain
```

`npm install -g @railway/cli` installs Railway's tool on your computer (it needs Node.js). `railway login` opens a browser to sign in. `railway init` creates a new project. `railway up` packs the current folder, uploads it and builds it (files in `.gitignore` are skipped). `railway domain` creates the public link, because `up` never makes a site public by itself. You still add the database (Step 2) and the variables (Step 3) in the Railway website.

## Using MongoDB Atlas instead of Railway's database

Skip Step 2. In Step 3 use `MONGO_URI` with your Atlas connection string instead of `MONGO_URL`. In Atlas, under *Network Access*, allow `0.0.0.0/0`, because Railway's address changes.

---

## What is different in this version (compared with the zip you sent)

**Added for Railway**
- `Procfile`, `railpack.json`, `gunicorn.conf.py`, `main.py`: four ways of telling Railway how to start the site, so it still starts if one is ignored. (Railway's `railway.json` is deprecated and not read by new services, so it is not used.)
- The site recognises Railway (secure cookies, correct visitor address behind Railway's proxy) and reads `MONGO_URL` as well as `MONGO_URI`.
- On a brand-new database, `ADMIN_PASSWORD` creates the admin, and `SEED_SAMPLE_VEHICLES=1` adds the sample vehicles.
- Start-up waits for a slow database (4 tries) instead of failing at once.
- If `SECRET_KEY` is forgotten on Railway, a stable key is derived from the database password, so the site still starts (a warning appears in the logs).

**Fixed from the code review**
- `python app.py` no longer runs in debug mode (`FLASK_DEBUG=1` turns it on locally, and it is never on when hosted).
- Demo passwords are shown on the login page only when the site is opened on `localhost`.
- Login protection: 8 wrong passwords per visitor and email (40 per visitor overall) in 5 minutes gives a 429 reply.
- Wrong data types (numbers or objects where text belongs) now give a 400 reply instead of a 500 crash. Requests over 64 KB are refused.
- Dashboard "Available now" no longer subtracts a vehicle twice.
- An old pending request whose dates are already over can no longer be approved.
- Approving, rejecting, cancelling and returning only change a rental if it is still in the expected state, and approving re-checks for a clash after saving, so two admins clicking together cannot double-book a vehicle.
- Revenue is added up inside the database instead of loading every record into Python.
- Removed the references to a `sharding/README.md` file that did not exist, and set the minimum Python version to 3.11 (the tests need it).

**Not changed:** the 2-shard setup in `sharding/` works only on your own computer with Docker. Railway's MongoDB is a single server, and the app works the same either way.
