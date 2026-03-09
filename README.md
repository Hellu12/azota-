# AZOTA AI BOT v3.0 — Web App
**Cre by Thien Vu**

## Cau truc
```
azota-source/
├── app.py              # Flask backend (goi Groq API)
├── requirements.txt    # Thu vien Python
├── Procfile            # Deploy Railway/Render
├── templates/
│   └── index.html      # Giao dien web
└── README.md
```

---

## DEPLOY MIEN PHI (5 phut)

### Option 1: Railway (khuyen dung)
1. Vao **railway.app** → dang nhap GitHub
2. New Project → Deploy from GitHub repo
3. Upload folder nay len GitHub truoc
4. Railway tu dong detect Python va deploy
5. Nhan domain mien phi: `ten.railway.app`

### Option 2: Render
1. Vao **render.com** → New Web Service
2. Ket noi GitHub repo
3. Build Command: `pip install -r requirements.txt`
4. Start Command: `gunicorn app:app`
5. Nhan domain: `ten.onrender.com`

### Option 3: Vercel (can chinh them)
1. Cai Vercel CLI: `npm i -g vercel`
2. Chay `vercel` trong thu muc nay
3. Follow huong dan

---

## CHAY LOCAL (test truoc)
```bash
pip install -r requirements.txt
python app.py
# Mo: http://localhost:5000
```

---

## HUONG DAN SU DUNG
1. Mo web tren may tinh hoac dien thoai
2. Nhan **[API Key]** → lay key mien phi tai console.groq.com
3. Nhan **[Dang nhap]** → nhap tai khoan Azota
4. Dan link bai kiem tra → nhan **[Tu lam bai]**
   HOAC: Nhan **[Chi giai AI]** → dan de bai → AI giai
5. Xem dap an, copy, luu file

---
*Key API duoc luu tren trinh duyet nguoi dung, khong qua server.*
