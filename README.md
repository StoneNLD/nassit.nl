# nassit.nl — Flask rebuild

Terminal-geïnspireerde eenpagina-portfolio, gebouwd met Flask + Jinja2.
Geen database, geen CMS — alle content staat als data bovenaan `app.py`.

## Structuur

```
nassit-flask/
├── app.py                 # routes + content (bewerk hier je tekst/certificeringen)
├── requirements.txt
├── templates/
│   └── index.html         # pagina-structuur
└── static/
    ├── css/style.css      # styling
    └── js/main.js         # typing-effect in de hero
```

## Content aanpassen

Open `app.py`. Bovenin staan `PROFILE`, `EXPERIENCE`, `SIDEPROJECTS`,
`CERTIFICATIONS` en `CONTACT` als gewone Python dicts/lijsten. Nieuwe
werkervaring toevoegen is
bijvoorbeeld:

```python
EXPERIENCE.append({
    "org": "Nieuwe Klant",
    "desc": "Wat je daar gedaan hebt.",
})
```

Geen HTML-kennis nodig voor tekstwijzigingen.

## Lokaal draaien

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Ga naar `http://127.0.0.1:5000`.

## Zelf hosten (bijv. op een TransIP VPS)

Je huidige TransIP-pakket is waarschijnlijk shared WordPress-hosting zonder
Python-ondersteuning — daarvoor heb je een **VPS** nodig (TransIP heeft die
ook, bv. een "BladeVPS"). Kort stappenplan op Ubuntu:

1. **Server klaarzetten**
   ```bash
   sudo apt update && sudo apt install -y python3-venv nginx
   ```

2. **Code naar de server** (bv. via `scp` of git clone) naar `/opt/nassit`.

3. **Virtualenv + gunicorn**
   ```bash
   cd /opt/nassit
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

4. **Systemd-service** (`/etc/systemd/system/nassit.service`):
   ```ini
   [Unit]
   Description=nassit.nl (Flask/gunicorn)
   After=network.target

   [Service]
   User=www-data
   WorkingDirectory=/opt/nassit
   ExecStart=/opt/nassit/venv/bin/gunicorn -w 2 -b 127.0.0.1:8000 app:app
   Restart=always

   [Install]
   WantedBy=multi-user.target
   ```
   ```bash
   sudo systemctl enable --now nassit
   ```

5. **Nginx als reverse proxy** (`/etc/nginx/sites-available/nassit`):
   ```nginx
   server {
       listen 80;
       server_name nassit.nl www.nassit.nl;

       location /static/ {
           alias /opt/nassit/static/;
       }

       location / {
           proxy_pass http://127.0.0.1:8000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
       }
   }
   ```
   ```bash
   sudo ln -s /etc/nginx/sites-available/nassit /etc/nginx/sites-enabled/
   sudo nginx -t && sudo systemctl reload nginx
   ```

6. **HTTPS**: `sudo apt install certbot python3-certbot-nginx && sudo certbot --nginx -d nassit.nl -d www.nassit.nl`

7. **DNS**: wijs het A-record van `nassit.nl` bij TransIP naar het IP van je VPS.

## Alternatief zonder VPS-beheer

Als je liever niet zelf systemd/nginx wilt onderhouden: dit project draait
ook zonder aanpassingen op Render, Railway of Fly.io (allemaal hebben een
gratis of goedkope laag en detecteren `requirements.txt` automatisch).
