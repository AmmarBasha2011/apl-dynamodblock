Last updated: 2026-12-25

# مكتبة dynamodblock للغة APL

مكتبة dynamodblock للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dynamodblock`.

## التثبيت

```
عمار مكتبة تحميل dynamodblock
```

أو من داخل مشروعك:

```apl
استورد dynamodblock
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dynamodblock`، فلازم تكون متسطبة:

```
pip install dynamodblock
```

## الكلمات اللي بتضيفها

**29 عنصراً عربياً** (الدوال: 29، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_دينامودبلوك_إنشاء_دينامودب_تابل` | `dynamodblock.dynamodblock.create_dynamodb_table` | دالة |
| `مكتبة_دينامودبلوك_دينامو_DB_قفل` | `dynamodblock.dynamodblock.DynamoDBLock` | دالة |
| `مكتبة_دينامودبلوك_دينامو_DB_قفل_أساس_كلاس` | `dynamodblock.dynamodblock.DynamoDBLockBaseClass` | دالة |
| `مكتبة_دينامودبلوك_دينامو_DB_قفل_أساس_كلاس_اكوير` | `dynamodblock.dynamodblock.DynamoDBLockBaseClass.acquire` | دالة |
| `مكتبة_دينامودبلوك_دينامو_DB_قفل_أساس_كلاس_جلب_قفل_معلومات` | `dynamodblock.dynamodblock.DynamoDBLockBaseClass.get_lock_info` | دالة |
| `مكتبة_دينامودبلوك_دينامو_DB_قفل_أساس_كلاس_جلب_كل_لوكس` | `dynamodblock.dynamodblock.DynamoDBLockBaseClass.get_all_locks` | دالة |
| `مكتبة_دينامودبلوك_دينامو_DB_قفل_أساس_كلاس_جلب_كورينت_تيميزون` | `dynamodblock.dynamodblock.DynamoDBLockBaseClass.get_current_timezone` | دالة |
| `مكتبة_دينامودبلوك_دينامو_DB_قفل_أساس_كلاس_جلب_ونير_يد` | `dynamodblock.dynamodblock.DynamoDBLockBaseClass.get_owner_id` | دالة |
| `مكتبة_دينامودبلوك_دينامو_DB_قفل_أساس_كلاس_ريليس` | `dynamodblock.dynamodblock.DynamoDBLockBaseClass.release` | دالة |
| `مكتبة_دينامودبلوك_دينامو_DB_قفل_أساس_كلاس_ريليس_كل_لوكس` | `dynamodblock.dynamodblock.DynamoDBLockBaseClass.release_all_locks` | دالة |
| `مكتبة_دينامودبلوك_دينامو_DB_قفل_أساس_كلاس_ضبط_تيميزون` | `dynamodblock.dynamodblock.DynamoDBLockBaseClass.set_timezone` | دالة |
| `مكتبة_دينامودبلوك_دينامو_DB_قفل_أساس_كلاس_وارموب` | `dynamodblock.dynamodblock.DynamoDBLockBaseClass.warmup` | دالة |
| `مكتبة_دينامودبلوك_دينامو_DB_قفل_استثناء` | `dynamodblock.dynamodblock.DynamoDBLockException` | دالة |
| `مكتبة_دينامودبلوك_دينامو_DB_قفل_اكوير_استثناء` | `dynamodblock.dynamodblock.DynamoDBLockAcquireException` | دالة |
| `مكتبة_دينامودبلوك_دينامو_DB_قفل_اكوير_ريتورن_بروكسي` | `dynamodblock.dynamodblock.DynamoDBLockAcquireReturnProxy` | دالة |
| `مكتبة_دينامودبلوك_دينامو_DB_قفل_بوت_قفل_استثناء` | `dynamodblock.dynamodblock.DynamoDBLockPutLockException` | دالة |
| `مكتبة_دينامودبلوك_دينامو_DB_قفل_تسجيل` | `dynamodblock.dynamodblock.DynamoDBLockLogging` | دالة |
| `مكتبة_دينامودبلوك_دينامو_DB_قفل_تسجيل_ديبوج` | `dynamodblock.dynamodblock.DynamoDBLockLogging.debug` | دالة |
| `مكتبة_دينامودبلوك_دينامو_DB_قفل_تسجيل_معلومات` | `dynamodblock.dynamodblock.DynamoDBLockLogging.info` | دالة |
| `مكتبة_دينامودبلوك_دينامو_DB_قفل_تشيك_قفل_استثناء` | `dynamodblock.dynamodblock.DynamoDBLockCheckLockException` | دالة |
| `مكتبة_دينامودبلوك_دينامو_DB_قفل_جلب_قفل_استثناء` | `dynamodblock.dynamodblock.DynamoDBLockGetLockException` | دالة |
| `مكتبة_دينامودبلوك_دينامو_DB_قفل_ريليس_استثناء` | `dynamodblock.dynamodblock.DynamoDBLockReleaseException` | دالة |
| `مكتبة_دينامودبلوك_دينامو_DB_قفل_مهلة_خطأ` | `dynamodblock.dynamodblock.DynamoDBLockTimeoutError` | دالة |
| `مكتبة_دينامودبلوك_دينامو_DB_قفل_وارم_وب_استثناء` | `dynamodblock.dynamodblock.DynamoDBLockWarmUpException` | دالة |
| `مكتبة_دينامودبلوك_ساف_مهلة_خطأ` | `dynamodblock.dynamodblock.SafeTimeoutError` | دالة |
| `مكتبة_دينامودبلوك_ساف_مهلة_مزخرف` | `dynamodblock.dynamodblock.SafeTimeoutDecorator` | دالة |
| `مكتبة_دينامودبلوك_منقضي_تيمير` | `dynamodblock.dynamodblock.ElapsedTimer` | دالة |
| `مكتبة_دينامودبلوك_منقضي_تيمير_نص` | `dynamodblock.dynamodblock.ElapsedTimer.text` | دالة |
| `مكتبة_دينامودبلوك_منقضي_تيمير_وقت_اس_عشري` | `dynamodblock.dynamodblock.ElapsedTimer.time_as_float` | دالة |
