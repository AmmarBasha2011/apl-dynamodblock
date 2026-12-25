"""مولّد تلقائياً — مكتبة dynamodblock لـ APL.

مكتبة dynamodblock للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dynamodblock، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DYNAMODBLOCK_FUNCS = {
    "مكتبة_دينامودبلوك_إنشاء_دينامودب_تابل": "dynamodblock.dynamodblock.create_dynamodb_table",
    "مكتبة_دينامودبلوك_دينامو_DB_قفل": "dynamodblock.dynamodblock.DynamoDBLock",
    "مكتبة_دينامودبلوك_دينامو_DB_قفل_أساس_كلاس": "dynamodblock.dynamodblock.DynamoDBLockBaseClass",
    "مكتبة_دينامودبلوك_دينامو_DB_قفل_أساس_كلاس_اكوير": "dynamodblock.dynamodblock.DynamoDBLockBaseClass.acquire",
    "مكتبة_دينامودبلوك_دينامو_DB_قفل_أساس_كلاس_جلب_قفل_معلومات": "dynamodblock.dynamodblock.DynamoDBLockBaseClass.get_lock_info",
    "مكتبة_دينامودبلوك_دينامو_DB_قفل_أساس_كلاس_جلب_كل_لوكس": "dynamodblock.dynamodblock.DynamoDBLockBaseClass.get_all_locks",
    "مكتبة_دينامودبلوك_دينامو_DB_قفل_أساس_كلاس_جلب_كورينت_تيميزون": "dynamodblock.dynamodblock.DynamoDBLockBaseClass.get_current_timezone",
    "مكتبة_دينامودبلوك_دينامو_DB_قفل_أساس_كلاس_جلب_ونير_يد": "dynamodblock.dynamodblock.DynamoDBLockBaseClass.get_owner_id",
    "مكتبة_دينامودبلوك_دينامو_DB_قفل_أساس_كلاس_ريليس": "dynamodblock.dynamodblock.DynamoDBLockBaseClass.release",
    "مكتبة_دينامودبلوك_دينامو_DB_قفل_أساس_كلاس_ريليس_كل_لوكس": "dynamodblock.dynamodblock.DynamoDBLockBaseClass.release_all_locks",
    "مكتبة_دينامودبلوك_دينامو_DB_قفل_أساس_كلاس_ضبط_تيميزون": "dynamodblock.dynamodblock.DynamoDBLockBaseClass.set_timezone",
    "مكتبة_دينامودبلوك_دينامو_DB_قفل_أساس_كلاس_وارموب": "dynamodblock.dynamodblock.DynamoDBLockBaseClass.warmup",
    "مكتبة_دينامودبلوك_دينامو_DB_قفل_استثناء": "dynamodblock.dynamodblock.DynamoDBLockException",
    "مكتبة_دينامودبلوك_دينامو_DB_قفل_اكوير_استثناء": "dynamodblock.dynamodblock.DynamoDBLockAcquireException",
    "مكتبة_دينامودبلوك_دينامو_DB_قفل_اكوير_ريتورن_بروكسي": "dynamodblock.dynamodblock.DynamoDBLockAcquireReturnProxy",
    "مكتبة_دينامودبلوك_دينامو_DB_قفل_بوت_قفل_استثناء": "dynamodblock.dynamodblock.DynamoDBLockPutLockException",
    "مكتبة_دينامودبلوك_دينامو_DB_قفل_تسجيل": "dynamodblock.dynamodblock.DynamoDBLockLogging",
    "مكتبة_دينامودبلوك_دينامو_DB_قفل_تسجيل_ديبوج": "dynamodblock.dynamodblock.DynamoDBLockLogging.debug",
    "مكتبة_دينامودبلوك_دينامو_DB_قفل_تسجيل_معلومات": "dynamodblock.dynamodblock.DynamoDBLockLogging.info",
    "مكتبة_دينامودبلوك_دينامو_DB_قفل_تشيك_قفل_استثناء": "dynamodblock.dynamodblock.DynamoDBLockCheckLockException",
    "مكتبة_دينامودبلوك_دينامو_DB_قفل_جلب_قفل_استثناء": "dynamodblock.dynamodblock.DynamoDBLockGetLockException",
    "مكتبة_دينامودبلوك_دينامو_DB_قفل_ريليس_استثناء": "dynamodblock.dynamodblock.DynamoDBLockReleaseException",
    "مكتبة_دينامودبلوك_دينامو_DB_قفل_مهلة_خطأ": "dynamodblock.dynamodblock.DynamoDBLockTimeoutError",
    "مكتبة_دينامودبلوك_دينامو_DB_قفل_وارم_وب_استثناء": "dynamodblock.dynamodblock.DynamoDBLockWarmUpException",
    "مكتبة_دينامودبلوك_ساف_مهلة_خطأ": "dynamodblock.dynamodblock.SafeTimeoutError",
    "مكتبة_دينامودبلوك_ساف_مهلة_مزخرف": "dynamodblock.dynamodblock.SafeTimeoutDecorator",
    "مكتبة_دينامودبلوك_منقضي_تيمير": "dynamodblock.dynamodblock.ElapsedTimer",
    "مكتبة_دينامودبلوك_منقضي_تيمير_نص": "dynamodblock.dynamodblock.ElapsedTimer.text",
    "مكتبة_دينامودبلوك_منقضي_تيمير_وقت_اس_عشري": "dynamodblock.dynamodblock.ElapsedTimer.time_as_float",
}

DYNAMODBLOCK_CONSTS = {
}

IMPORT_MODULES = ['dynamodblock', 'dynamodblock.dynamodblock']
IMPORT_CHECK = r"(?<![\w.])(?:dynamodblock)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DYNAMODBLOCK_HELP = [
    "# dynamodblock - مكتبة dynamodblock للغة APL",
]

_DYNAMODBLOCK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dynamodblock_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DYNAMODBLOCK_CONSTS:
        return DYNAMODBLOCK_CONSTS[word]
    if word in DYNAMODBLOCK_FUNCS:
        return DYNAMODBLOCK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DYNAMODBLOCK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DYNAMODBLOCK_TOKEN.sub(_dynamodblock_replace, text)
