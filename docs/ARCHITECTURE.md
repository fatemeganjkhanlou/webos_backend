<div dir="rtl">

# معماری و مستندات فنی

رابط کاربری درخواست را به سرور مرکزی می‌فرستد. سرور ورودی را بررسی می‌کند، در صورت نیاز توکن را می‌سنجد، با پایگاه داده کار می‌کند و پاسخ می‌دهد.

## ابزارها
- چارچوب سرور: `FastAPI`
- پایگاه داده: `SQLite` با کتابخانه‌ی `SQLAlchemy`
- توکن ورود: `PyJWT`
- تست: `pytest`

## ساختار پوشه‌ها

</div>

```
app/main.py            start point, CORS, routers
app/models.py          database tables
app/core/config.py     settings
app/core/database.py   database connection
app/core/security.py   password hashing and tokens
app/core/errors.py     error handlers
app/core/responses.py  response format
app/api/               one router file per module
tests/                 automated tests
```

<div dir="rtl">

## امنیت
- رمزها با `scrypt` و مقدار تصادفی درهم‌سازی می‌شوند.
- توکن با کلید مخفی امضا می‌شود و یک ساعت اعتبار دارد.
- کلید مخفی و پایگاه داده در گیت‌هاب ثبت نمی‌شوند.
- هیچ مسیری دستور سیستمی لینوکس اجرا نمی‌کند.

## محدودیت‌های نسخه‌ی فعلی
- ساخت کاربر برای همه باز است.
- نقش مدیر وجود ندارد و هر کاربر واردشده فهرست کاربران را می‌بیند.
- تعداد تلاش برای ورود محدود نشده است.
- ماژول‌های فایل، دستیار و ابر هنوز پیاده‌سازی نشده‌اند.

</div>
