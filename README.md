[README.md](https://github.com/user-attachments/files/36810785/README.md)
<div dir="rtl">

# سرور مرکزی سیستم عامل تحت وب هوشمند

تسک ۲۲ پروژه‌ی نهایی: سرور مرکزی و مسیرهای ارتباطی آن.

## امکانات
- بررسی سالم بودن سرور
- ساخت کاربر و ورود با توکن یک‌ساعته
- شکل یکسان برای پاسخ‌ها و خطاها
- جای آماده برای ماژول‌های فایل، دستیار هوشمند و فضای ابری

## نصب و اجرا (اوبونتو، پایتون ۳٫۱۰ یا بالاتر)

</div>

```bash
git clone https://github.com/fatemeganjkhanlou/webos_backend
cd webos_backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
echo "SECRET_KEY=$(openssl rand -hex 32)" > .env
fastapi dev app/main.py
```

<div dir="rtl">

صفحه‌ی آزمایش مسیرها:

</div>

```
http://127.0.0.1:8000/docs
```

<div dir="rtl">

## اجرای تست‌ها

</div>

```bash
python -m pytest -v
```

<div dir="rtl">

## مستندات
- [معماری و مستندات فنی](docs/ARCHITECTURE.md)
- [مسیرهای سرور](docs/API.md)

</div>
