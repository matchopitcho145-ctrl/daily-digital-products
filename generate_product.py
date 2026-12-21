import datetime

# Simple product: "حاسبة مصاريف بسيطة"
product_name = "حاسبة مصاريف بسيطة"

html_template = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <title>__PRODUCT_NAME__</title>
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
        .list {
            margin-top: 20px;
        }
    </style>
</head>
<body>
    <h2>__PRODUCT_NAME__</h2>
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
"""

html_content = html_template.replace("__PRODUCT_NAME__", product_name)

today = datetime.date.today().isoformat()
filename = f"product_idea_{today}.html"
with open(filename, "w", encoding="utf-8") as f:
    f.write(html_content)
print(f"Generated {filename}")