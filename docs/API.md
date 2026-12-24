<div dir="rtl">

# مسیرهای سرور

همه‌ی مسیرها با `/api/v1` شروع می‌شوند.

## شکل پاسخ

</div>

```json
{"success": true, "data": {}, "error": null}
{"success": false, "data": null, "error": {"code": "HTTP_ERROR", "message": "..."}}
```

<div dir="rtl">

## مسیرها

</div>

```
GET  /health       no token   200
POST /users        no token   201, 409, 422
POST /auth/login   no token   200, 401, 422
GET  /users        token      200, 401
GET  /files        token      501 (not implemented)
POST /ai/chat      token      501 (not implemented)
GET  /storage      token      501 (not implemented)
```

<div dir="rtl">

## ساخت کاربر و ورود
نام کاربری ۳ تا ۳۰ و رمز ۸ تا ۱۲۸ نویسه است (محدودیت طول هنگام ساخت کاربر).

</div>

```json
{"username": "fateme", "password": "test12345"}
```

<div dir="rtl">

پاسخ ورود توکن را برمی‌گرداند. برای مسیرهای قفل‌شده این سرآیند را بفرستید:

</div>

```
Authorization: Bearer <token>
```

<div dir="rtl">

## اتصال ماژول‌ها
رابط کاربری باید روی یکی از این دو مبدأ اجرا شود، یا مبدأ آن به تنظیمات اضافه شود:

</div>

```
http://localhost:3000
http://localhost:5173
```

<div dir="rtl">

صاحب هر ماژول کد خود را جایگزین مسیر خالی مربوط در فایل `app/api/modules.py` می‌کند.

</div>
