# JUNAYED GLORY

JUNAYED GLORY web application. Developer credit: **JUNAYED SIDDEK**.

## Project contents

- `app.py` — application entry point
- `templates/` — website pages
- `assets/` — logos and image assets
- `requirements.txt` — Python dependencies
- `Dockerfile`, `railway.json`, `nixpacks.toml`, `Procfile` — deployment configuration

## Run locally

Python 3.11 is recommended.

```bash
python -m venv .venv
```

Activate the virtual environment, then install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Set the admin password before launching. On Windows PowerShell:

```powershell
$env:ADMIN_PASSWORD="YOUR_LONG_PRIVATE_PASSWORD"
python app.py
```

On Linux/macOS:

```bash
export ADMIN_PASSWORD="YOUR_LONG_PRIVATE_PASSWORD"
python app.py
```

The application listens on `0.0.0.0` and uses the `PORT` environment variable (default: `20002`).

## Push this project to GitHub

1. Extract the ZIP file.
2. Open the extracted `JUNAYED-GLORY` folder.
3. Create a new **empty** repository on GitHub (do not add a README or `.gitignore` there).
4. On the repository page, choose **Add file → Upload files**.
5. Open the extracted folder on your computer and select all files and folders *inside* it. Upload them to the repository root; do not upload only the outer folder.
6. Commit the upload.

The repository root should directly contain `app.py`, `requirements.txt`, `Dockerfile`, `railway.json`, `templates/`, and `assets/`.

## Deploy on Railway

1. In Railway, create a new project and choose **Deploy from GitHub repo**.
2. Select this repository. Railway will detect the included `Dockerfile`.
3. Open the service's **Variables** tab and add `ADMIN_PASSWORD` with a strong private password.
4. Deploy and open the generated public domain.

`PORT` is supplied by Railway automatically. Do not hard-code a public port.

## Important security and storage notes

- Never publish real passwords, API keys, account credentials, tokens, or private `.env` files.
- The application currently has a fallback admin password in `app.py`. Before making a public deployment, replace that fallback with a strong private value or update the application to require the `ADMIN_PASSWORD` environment variable. Setting the Railway variable alone overrides the fallback.
- Runtime JSON files are intentionally excluded from Git. They are created by the application and may not survive redeploys or instance replacement on hosts with ephemeral storage. Configure persistent storage or a database before relying on long-term user, coupon, and credit records.
- Username-only user login is not suitable for a public production service without additional authentication and abuse protections.

## Credits

Website owner / developer: **JUNAYED SIDDEK**.
