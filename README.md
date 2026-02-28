# بودريكس AI

يحتوي هذا المستودع على مثالين منفصلين لواجهة **بودريكس AI**:

1. **Node.js/Express**: يقوم بقراءة ملف `bodrix_spec.yaml` ويعرض محتواه ديناميكيًا.
2. **Python/FastAPI**: تطبيق ويب مستقل يتضمن نفس المواصفات ضمن `config.py` وواجهة مبسطة.

## تشغيل نسخة Node.js

```bash
cd /workspaces/bodrixai
npm install
npm start
```

افتح http://localhost:3000 لعرض الواجهة.

## تشغيل نسخة Python (FastAPI)

```bash
cd /workspaces/bodrixai
python -m venv .venv    # أو استخدم بيئتك المفضلة
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

ثم افتح http://localhost:8000.

### ملاحظات إضافية

- مسار `GET /config` يعيد محتوى الـ YAML من `config.py` بصيغة نصية.
- مسار `POST /chat` يتيح إرسال رسالة تجريبية واستلام رد ثابت (يمكن ربطه لاحقًا بمحرك AI).
- الشات والصفحات تجريبية؛ لا يتم تنفيذ أي أوامر نظام أو استدعاء APIs حقيقية.
- يمكن توسيع أي نسخة بربط خدمات AI، نظام توكن، أو قاعدة بيانات.

---

المواصفات الكاملة موجودة في `bodrix_spec.yaml` ويمكن استخدامها كمرجع أو لتحويلها إلى برومبت نظام للنماذج.

