# Partner Name Tracking

Log every contact rename in the chatter (Name: old -> new) using standard field tracking.

Odoo 17.0 Community · technical name `partner_name_tracking` · license LGPL-3

## What it does

When a contact's name is changed, Odoo 17 keeps no trace of the old name. This module switches on
Odoo's standard field tracking for `res.partner.name`, so every rename made through Odoo (form, import,
other modules, XML-RPC) adds a line *Name: old -> new* to the contact's chatter, with the user and the date.

The module is deliberately tiny: it is one line of Python (`name = fields.Char(tracking=True)`) plus tests.
It exists so you do not have to carry that line in a bigger custom module.

## Features

- Old and new name of every rename, in the contact chatter, with author and date.
- Uses `mail.tracking.value`, so renames are searchable and reportable like any tracked field.
- Creating a contact logs no rename; writing the same name again logs nothing.

## Screenshots

![Rename shown in the contact chatter](partner_name_tracking/static/description/screenshot_1.png)

## Installation

1. Copy the `partner_name_tracking` folder into your addons path.
2. Update the apps list and install **Partner Name Tracking**.

## Configuration

Nothing to configure.

## Usage

Open a contact, change its name and save. The chatter shows the change. Earlier renames (made before
installation) are not recovered.

## Dependencies

`mail`, `contacts` (Odoo Community).

## Known limitations

- Renames written directly in the database (SQL) bypass the ORM and are not logged.
- Only the name field is tracked; other fields are unchanged.
- Very small module: if you already have a custom partner module, you can copy the one line into it instead.

## License

LGPL-3. See the `LICENSE` file or <https://www.gnu.org/licenses/lgpl-3.0.html>.

## Contributing

Issues and pull requests are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) first.

## Author

Mohamed Ali Abohsan - <https://github.com/DevMohamedAli>

---

<div dir="rtl">

# تتبع تغيير اسم جهة الاتصال

## ماذا تفعل

عند تغيير اسم جهة اتصال لا يحتفظ Odoo 17 بالاسم القديم. تفعّل هذه الوحدة التتبع القياسي في Odoo
للحقل `res.partner.name`، فكل تغيير للاسم يتم عبر Odoo (النموذج، الاستيراد، وحدات أخرى، XML-RPC) يضيف سطراً
*الاسم: القديم -> الجديد* في سجل المحادثة لجهة الاتصال، مع المستخدم والتاريخ.

الوحدة صغيرة جداً عن قصد: سطر Python واحد (`name = fields.Char(tracking=True)`) مع اختبارات.

## المزايا

- الاسم القديم والجديد لكل تغيير، في سجل المحادثة، مع الكاتب والتاريخ.
- تستخدم `mail.tracking.value`، فيمكن البحث في التغييرات وعمل تقارير عنها مثل أي حقل متتبَّع.
- إنشاء جهة اتصال لا يسجل تغييراً، وكتابة نفس الاسم لا تسجل شيئاً.

## صور الشاشة

![تغيير الاسم في سجل المحادثة](partner_name_tracking/static/description/screenshot_1.png)

## التثبيت

1. انسخ مجلد `partner_name_tracking` إلى مسار الإضافات.
2. حدّث قائمة التطبيقات وثبّت **Partner Name Tracking**.

## الإعداد

لا يوجد ما يُضبط.

## الاستخدام

افتح جهة اتصال وغيّر اسمها واحفظ، فيظهر التغيير في سجل المحادثة. التغييرات التي حدثت قبل التثبيت لا تُسترجع.

## المتطلبات

`mail` و`contacts` (من Odoo Community).

## حدود معروفة

- التغييرات المكتوبة مباشرة في قاعدة البيانات (SQL) لا تمر عبر ORM ولا تُسجل.
- يُتتبع حقل الاسم فقط.
- وحدة صغيرة جداً: إذا كانت لديك وحدة مخصصة لجهات الاتصال يمكنك نسخ السطر إليها بدلاً منها.

## الترخيص

LGPL-3.

## المساهمة

نرحب بالبلاغات وطلبات الدمج. اقرأ [CONTRIBUTING.md](CONTRIBUTING.md) أولاً.

## المؤلف

محمد علي أبوحصان - <https://github.com/DevMohamedAli>

</div>

---

<sub>Icon based on [Lucide](https://lucide.dev) (ISC licence). Odoo is a trademark of Odoo S.A.; this module is not affiliated with Odoo S.A.</sub>
