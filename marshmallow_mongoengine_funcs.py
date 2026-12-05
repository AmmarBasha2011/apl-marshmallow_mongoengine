"""مولّد تلقائياً — مكتبة marshmallow_mongoengine لـ APL.

مكتبة marshmallow_mongoengine للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية marshmallow_mongoengine، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MARSHMALLOW_MONGOENGINE_FUNCS = {
    "مارشمالو_مونجوينجين_ستشيما_ستشيما_ميتا": "marshmallow_mongoengine.schema.SchemaMeta",
    "مارشمالو_مونجوينجين_ستشيما_ستشيما_ميتا_جلب_ديكلاريد_فيلدس": "marshmallow_mongoengine.schema.SchemaMeta.get_declared_fields",
    "مارشمالو_مونجوينجين_ستشيما_ستشيما_وبتس": "marshmallow_mongoengine.schema.SchemaOpts",
    "مارشمالو_مونجوينجين_ستشيما_موديل_ستشيما": "marshmallow_mongoengine.schema.ModelSchema",
    "مارشمالو_مونجوينجين_ستشيما_موديل_ستشيما_حدّث": "marshmallow_mongoengine.schema.ModelSchema.update",
    "مارشمالو_مونجوينجين_فيلدس_بوينت": "marshmallow_mongoengine.fields.Point",
    "مارشمالو_مونجوينجين_فيلدس_جينيريك_ريفيرينك": "marshmallow_mongoengine.fields.GenericReference",
    "مارشمالو_مونجوينجين_فيلدس_جينيريك_يمبيديد_دوكومينت": "marshmallow_mongoengine.fields.GenericEmbeddedDocument",
    "مارشمالو_مونجوينجين_فيلدس_ريفيرينك": "marshmallow_mongoengine.fields.Reference",
    "مارشمالو_مونجوينجين_فيلدس_سطر_نص": "marshmallow_mongoengine.fields.LineString",
    "مارشمالو_مونجوينجين_فيلدس_سكيب": "marshmallow_mongoengine.fields.Skip",
    "مارشمالو_مونجوينجين_فيلدس_طبّق": "marshmallow_mongoengine.fields.Map",
    "مارشمالو_مونجوينجين_فيلدس_وبجيكت_يد": "marshmallow_mongoengine.fields.ObjectId",
    "مارشمالو_مونجوينجين_كونفيرت_موديل_كونفيرتير": "marshmallow_mongoengine.convert.ModelConverter",
    "مارشمالو_مونجوينجين_كونفيرت_موديل_كونفيرتير_فيلد_فور": "marshmallow_mongoengine.convert.ModelConverter.field_for",
    "مارشمالو_مونجوينجين_كونفيرت_موديل_كونفيرتير_فيلدس_فور_موديل": "marshmallow_mongoengine.convert.ModelConverter.fields_for_model",
    "مارشمالو_مونجوينجين_كونفيرت_موديل_كونفيرتير_كونفيرت_فيلد": "marshmallow_mongoengine.convert.ModelConverter.convert_field",
    "مارشمالو_مونجوينجين_كونفيرسيون_بارامس_الو_لاشيء_بارام": "marshmallow_mongoengine.conversion.params.AllowNoneParam",
    "مارشمالو_مونجوينجين_كونفيرسيون_بارامس_بريسيسيون_بارام": "marshmallow_mongoengine.conversion.params.PrecisionParam",
    "مارشمالو_مونجوينجين_كونفيرسيون_بارامس_تشويك_بارام": "marshmallow_mongoengine.conversion.params.ChoiceParam",
    "مارشمالو_مونجوينجين_كونفيرسيون_بارامس_حجم_بارام": "marshmallow_mongoengine.conversion.params.SizeParam",
    "مارشمالو_مونجوينجين_كونفيرسيون_بارامس_ديسكريبتيون_بارام": "marshmallow_mongoengine.conversion.params.DescriptionParam",
    "مارشمالو_مونجوينجين_كونفيرسيون_بارامس_ريجيكس_بارام": "marshmallow_mongoengine.conversion.params.RegexParam",
    "مارشمالو_مونجوينجين_كونفيرسيون_بارامس_ريكويريد_بارام": "marshmallow_mongoengine.conversion.params.RequiredParam",
    "مارشمالو_مونجوينجين_كونفيرسيون_بارامس_طول_بارام": "marshmallow_mongoengine.conversion.params.LengthParam",
    "مارشمالو_مونجوينجين_كونفيرسيون_بارامس_ميتا_بارام": "marshmallow_mongoengine.conversion.params.MetaParam",
    "مارشمالو_مونجوينجين_كونفيرسيون_بارامس_ميتا_بارام_ابلي": "marshmallow_mongoengine.conversion.params.MetaParam.apply",
    "مارشمالو_مونجوينجين_كونفيرسيون_فيلدس_جلب_فيلد_بويلدير_فور_بيانات_نوع": "marshmallow_mongoengine.conversion.fields.get_field_builder_for_data_type",
    "مارشمالو_مونجوينجين_كونفيرسيون_فيلدس_جينيريك_ريفيرينك_بويلدير": "marshmallow_mongoengine.conversion.fields.GenericReferenceBuilder",
    "مارشمالو_مونجوينجين_كونفيرسيون_فيلدس_جينيريك_ريفيرينك_بويلدير_بويلد_مارشمالو_فيلد": "marshmallow_mongoengine.conversion.fields.GenericReferenceBuilder.build_marshmallow_field",
    "مارشمالو_مونجوينجين_كونفيرسيون_فيلدس_ريجيستير_فيلد": "marshmallow_mongoengine.conversion.fields.register_field",
    "مارشمالو_مونجوينجين_كونفيرسيون_فيلدس_ريجيستير_فيلد_بويلدير": "marshmallow_mongoengine.conversion.fields.register_field_builder",
    "مارشمالو_مونجوينجين_كونفيرسيون_فيلدس_ريفيرينك_بويلدير": "marshmallow_mongoengine.conversion.fields.ReferenceBuilder",
    "مارشمالو_مونجوينجين_كونفيرسيون_فيلدس_طبّق_بويلدير": "marshmallow_mongoengine.conversion.fields.MapBuilder",
    "مارشمالو_مونجوينجين_كونفيرسيون_فيلدس_قائمة_بويلدير": "marshmallow_mongoengine.conversion.fields.ListBuilder",
    "مارشمالو_مونجوينجين_كونفيرسيون_فيلدس_ميتا_فيلد_بويلدير": "marshmallow_mongoengine.conversion.fields.MetaFieldBuilder",
    "مارشمالو_مونجوينجين_كونفيرسيون_فيلدس_ميتا_فيلد_بويلدير_بويلد_مارشمالو_فيلد": "marshmallow_mongoengine.conversion.fields.MetaFieldBuilder.build_marshmallow_field",
    "مارشمالو_مونجوينجين_كونفيرسيون_فيلدس_يمبيديد_دوكومينت_بويلدير": "marshmallow_mongoengine.conversion.fields.EmbeddedDocumentBuilder",
    "مارشمالو_مونجوينجين_يكسيبتيونس_مارشمالو_مونجوينجين_خطأ": "marshmallow_mongoengine.exceptions.MarshmallowMongoengineError",
    "مارشمالو_مونجوينجين_يكسيبتيونس_موديل_كونفيرسيون_خطأ": "marshmallow_mongoengine.exceptions.ModelConversionError",
}

MARSHMALLOW_MONGOENGINE_CONSTS = {
}

IMPORT_MODULES = ['marshmallow_mongoengine', 'marshmallow_mongoengine.conversion.fields', 'marshmallow_mongoengine.conversion.params', 'marshmallow_mongoengine.convert', 'marshmallow_mongoengine.exceptions', 'marshmallow_mongoengine.fields', 'marshmallow_mongoengine.schema']
IMPORT_CHECK = r"(?<![\w.])(?:marshmallow_mongoengine)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MARSHMALLOW_MONGOENGINE_HELP = [
    "# marshmallow_mongoengine - مكتبة marshmallow_mongoengine للغة APL",
]

_MARSHMALLOW_MONGOENGINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _marshmallow_mongoengine_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MARSHMALLOW_MONGOENGINE_CONSTS:
        return MARSHMALLOW_MONGOENGINE_CONSTS[word]
    if word in MARSHMALLOW_MONGOENGINE_FUNCS:
        return MARSHMALLOW_MONGOENGINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MARSHMALLOW_MONGOENGINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MARSHMALLOW_MONGOENGINE_TOKEN.sub(_marshmallow_mongoengine_replace, text)
