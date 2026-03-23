# UzBox — Railway Deploy Qo'llanmasi

## Tezkor qadamlar

```
GitHub repo → Railway project → 2 service (backend + frontend) → env vars → deploy
```

---

## 1-qadam: Repository tayyorlash

```bash
# .gitignore tekshiruvi — .env fayllar commit bo'lmasin
echo ".env" >> .gitignore
echo ".env.*" >> .gitignore
echo "!.env.*.example" >> .gitignore
echo "db.sqlite3" >> .gitignore

git add .
git commit -m "chore: railway deploy tayyorlash"
git push origin main
```

---

## 2-qadam: Railway project yaratish

1. [railway.app](https://railway.app) ga kiring → **New Project**
2. **Deploy from GitHub repo** → reponi tanlang

---

## 3-qadam: Backend service sozlash

Railway project ichida:

1. **New Service** → GitHub repo → Root directory: `backend`
2. **Variables** tabiga o'ting va quyidagilarni qo'shing:

| Key | Value |
|-----|-------|
| `DJANGO_SETTINGS_MODULE` | `config.settings.production` |
| `SECRET_KEY` | `python -c "import secrets; print(secrets.token_hex(32))"` natijasi |
| `DEBUG` | `False` |
| `ALLOWED_HOSTS` | `yourbackend.up.railway.app` |
| `FRONTEND_URL` | `https://yourfrontend.up.railway.app` |
| `CORS_ALLOWED_ORIGINS` | `https://yourfrontend.up.railway.app` |

### PostgreSQL qo'shish (Railway plugin)
**+ New** → **Database** → **PostgreSQL**  
`DATABASE_URL` avtomatik inject qilinadi: `${{Postgres.DATABASE_URL}}`

### Redis qo'shish (Railway plugin)
**+ New** → **Database** → **Redis**  
`REDIS_URL` avtomatik inject qilinadi: `${{Redis.REDIS_URL}}`

### Qolgan env vars
`.env.railway.example` faylidagi barcha qiymatlarni to'ldiring.

---

## 4-qadam: Frontend service sozlash

1. **New Service** → GitHub repo → Root directory: `frontend`
2. **Variables** tabiga:

| Key | Value |
|-----|-------|
| `NEXT_PUBLIC_API_URL` | `https://yourbackend.up.railway.app/api` |

> **Muhim:** Backend deploy tugagandan keyin uning Railway URL ni olib frontend `NEXT_PUBLIC_API_URL` ga qo'shing.

---

## 5-qadam: Superuser yaratish

Backend deploy bo'lgandan keyin Railway shell:

```bash
# Railway dashboard > backend service > "Railway Shell" yoki:
railway run --service=backend python manage.py createsuperuser
```

Yoki Railway CLI orqali:
```bash
npm install -g @railway/cli
railway login
railway link  # loyihani tanlang
railway run python manage.py createsuperuser
```

---

## 6-qadam: Demo ma'lumotlar yuklash (ixtiyoriy)

```bash
railway run python manage.py loaddata fixtures/demo_data.json
```

---

## Celery worker (ixtiyoriy, email uchun kerak)

Railway da Celery worker alohida service sifatida:

1. **New Service** → GitHub repo → Root directory: `backend`
2. **Settings** → **Start Command** ni o'zgartiring:
   ```
   celery -A config.celery worker --loglevel=warning --concurrency=2
   ```
3. Backend bilan bir xil env vars (DATABASE_URL, REDIS_URL, SECRET_KEY)

> Railway bepul planda celery worker uchun alohida $5/oy service kerak.  
> Tejamoq uchun: `EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend` qoldiring — emaillar consoleda ko'rinadi.

---

## Custom domain ulash

1. Railway service → **Settings** → **Networking** → **Custom Domain**
2. DNS provider da CNAME record qo'shing:
   - Backend: `api.uzbox.uz` → `yourbackend.up.railway.app`
   - Frontend: `uzbox.uz` → `yourfrontend.up.railway.app`
3. `ALLOWED_HOSTS` va `CORS_ALLOWED_ORIGINS` env varslarini yangilang

---

## Monitoring va loglar

```bash
# Railway CLI orqali loglar
railway logs --service=backend
railway logs --service=frontend

# DB ga ulanish
railway connect --service=postgresql
```

---

## Muammolar va yechimlar

### `collectstatic` build da fail qilsa
→ `DATABASE_URL` va `SECRET_KEY` env vars Railway da to'g'ri o'rnatilganmi tekshiring.

### `CORS` xatosi (frontend API chaqirishda)
→ `CORS_ALLOWED_ORIGINS` ga frontend Railway URL ni qo'shing.

### Celery task ishlamasa
→ `REDIS_URL` env var to'g'ri inject qilinganmi tekshiring.

### 502 Bad Gateway
→ Railway `railway.toml` dagi `healthcheckPath` mavjud endpointga ishora qilayotganini tekshiring.

---

## Deployment tekshiruvi (checklist)

- [ ] `SECRET_KEY` o'zgartirilgan (50+ belgi)
- [ ] `DEBUG=False`
- [ ] `ALLOWED_HOSTS` to'g'ri (Railway URL + custom domain)
- [ ] `DATABASE_URL` PostgreSQL plugin dan inject qilingan
- [ ] `REDIS_URL` Redis plugin dan inject qilingan
- [ ] `CORS_ALLOWED_ORIGINS` frontend URL ni o'z ichiga olgan
- [ ] `NEXT_PUBLIC_API_URL` frontend service da to'g'ri
- [ ] Superuser yaratilgan
- [ ] `https://yourbackend.up.railway.app/api/products/` 200 qaytaradi
- [ ] `https://yourfrontend.up.railway.app` ochiladi
- [ ] Admin panel: `https://yourbackend.up.railway.app/uzb-secure-admin/`
