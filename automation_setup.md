# أتمتة يومية لتوليد فكرة منتج رقمي للمغاربة

## 📅 الجدولة
- **الجدول الزمني**: كل يوم في الساعة 09:00 صباحًا (حسب توقيت المغرب).
- **التوقيت العالمي (UTC)**: يتم جدولة المهمة في الساعة 08:00 بتوقيت UTC لتطابق التوقيت المحلي.
- **الأداة المستخدمة**: GitHub Actions (مجاني، يعمل 24/7 في السحابة).  
  إذا كان لديك أداة جدولة داخل Aether، يمكنك استبدال هذا الملف بـ `automation_create` مع نفس التوقيت.

## 🛠️ المكونات المنفذة
1. **ملف GitHub Actions**: `.github/workflows/daily-product.yml`  
   - يُنفّذ كل يوم في الساعة 08:00 UTC.
   - يستخدم Python 3.11.
   - يشغل سكريبت `generate_product.py`.
   - يتم رفع الملفات إلى المستودع عبر `git push` باستخدام توكن سري.

2. **سكربت Python**: `generate_product.py`  
   - يولّد منتجًا رقميًا تفاعليًا (حاسبة مصاريف بسيطة) مكتوبًا بالكامل بالعربية/الدارجة.
   - يحتوي على CSS و JavaScript داخليين وRTL.
   - ينشئ ملف HTML باسم `product_idea_YYYY-MM-DD.html`.

3. **صفحة المؤشر**: `index.html`  
   - تعرض قائمة روابط للمنتجات المولّدة يوميًا.
   - يتم تحديثها تلقائيًا في كل تشغيل.

## 📂 الملفات الموجودة
- `.github/workflows/daily-product.yml` – ملف إعداد الجدولة.
- `generate_product.py` – سكريبت توليد المنتج interactivo.
- `automation_setup.md` – توثيق هذه الأتمتة (الحاضر الآن).
- `index.html` – صفحة المؤشر على GitHub Pages.

## 📄 مثال على ملف HTML الناتج
```html
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <title>حاسبة مصاريف بسيطة</title>
    <style>
        body {
            font-family: 'Tahoma', sans-serif;
            direction: rtl;
            text-align: right;
            margin: 20px;
        }
        input, button {
            margin: 5px;
            padding: 5px;
        }
        .list { margin-top: 20px; }
    </style>
</head>
<body>
    <h2>حاسبة مصاريف بسيطة</h2>
    <div>
        <input type="text" id="desc" placeholder="الوصف">
        <input type="number" id="amount" placeholder="المبلغ">
        <button onclick="addItem()">إضافة مصاريف</button>
    </div>
    <button onclick="calculateTotal()">حساب الإجمالي</button>
    <div class="list" id="list"></div>
    <p>الإجمالي: <span id="total">0</span></p>
    <script>
        function addItem() {
            var desc = document.getElementById('desc').value;
            var amount = parseFloat(document.getElementById('amount').value) || 0;
            if (desc && !isNaN(amount)) {
                var div = document.createElement('div');
                div.textContent = desc + ': ' + amount;
                document.getElementById('list').appendChild(div);
                document.getElementById('desc').value = '';
                document.getElementById('amount').value = '';
            }
        }
        function calculateTotal() {
            var items = document.getElementById('list').getElementsByTagName('div');
            var total = 0;
            for (var i = 0; i < items.length; i++) {
                var parts = items[i].textContent.split(': ');
                total += parseFloat(parts[1]) || 0;
            }
            document.getElementById('total').textContent = total;
        }
    </script>
</body>
</html>
```

## ✅ التحقق من التنفيذ
1. تم إنشاء جميع الملفات بنجاح.
2. يمكنك اختبار السكريبت يدويًا عبر تشغيل:
   ```bash
   python generate_product.py
   ```
   سيُنتج ملفًا مثل `product_idea_2026-09-03.html`.

## 📌 ملاحظات مهمة
- **توقيت السحابة**: GitHub Actions يعمل وفق توقيت UTC. لتطابق 09:00 المغرب (UTC+1)، تم جدولة المهمة في 08:00 UTC.
- **الملفات الناتجة**: تُحفظ في جذر المستودع وتُرفع تلقائيًا عبر GitHub Actions.
- **إعدادات GitHub المطلوبة**:
  1.Creating مستودع عام (`daily-digital-products`) إذا لم يكن موجودًا.
  2. تفعيل **GitHub Pages** من إعدادات المستودع:
     - الذهاب إلى `Settings > Pages`.
     - اختيار `Source: Deploy from a branch`.
     - تحديد الفرع `main` والمجلد الجذر `/`.
     - الضغط على `Save`.
     - الرابط العمومي سيكون: `https://matchopitcho145-ctrl.github.io/daily-digital-products/`
  3. إضافة توكن पहुंच (Personal Access Token) للسماح للنشر التلقائي:
     - إنشاء توكن في `GitHub Settings > Developer settings > Personal access tokens > Fine-grained tokens` مع صلاحية `Contents: Read and write` على المستودع.
     - إضافة التوكن كسرّي في المستودع عبر `Settings > Secrets and variables > Actions > New repository secret` باسم `PAT_TOKEN`.
     - سيتم استخدامه في السطر: `git remote set-url origin https://x-access-token:${{ secrets.PAT_TOKEN }}@github.com/...` داخل الـ workflow.

- **التعديل على الأفكار**: يمكنك تعديل محتوى `generate_product.py` لإضافة منتجات تفاعلية أخرى أو تغيير النصوص.

---

> **ملاحظة**: الأتمتة الآن جاهزة للعمل التلقائي. كل يوم في الساعة 09:00 صباحًا (بتوقيت المغرب) سيُولّد منتجًا جديدًا ويخزّن في المستودع وتظهر رابطه على صفحة GitHub Pages.
