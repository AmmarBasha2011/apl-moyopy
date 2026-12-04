"""مولّد تلقائياً — مكتبة moyopy لـ APL.

مكتبة moyopy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية moyopy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOYOPY_FUNCS = {
    "مويوبي_اريثميتيك_كريستال_كلاس": "moyopy.ArithmeticCrystalClass",
    "مويوبي_اريثميتيك_كريستال_كلاس_اس_قاموس": "moyopy.ArithmeticCrystalClass.as_dict",
    "مويوبي_اريثميتيك_كريستال_كلاس_سيرياليز_جسون": "moyopy.ArithmeticCrystalClass.serialize_json",
    "مويوبي_بوينت_جمّع": "moyopy.PointGroup",
    "مويوبي_بوينت_جمّع_اس_قاموس": "moyopy.PointGroup.as_dict",
    "مويوبي_بوينت_جمّع_سيرياليز_جسون": "moyopy.PointGroup.serialize_json",
    "مويوبي_ترانسلاتيونينجليتش_سوبجراوب": "moyopy.TranslationengleicheSubgroup",
    "مويوبي_ترانسلاتيونينجليتش_سوبجراوب_كونجوجات": "moyopy.TranslationengleicheSubgroupConjugate",
    "مويوبي_ترانسلاتيونينجليتش_سوبجراوب_كونجوجاسي_كلاس": "moyopy.TranslationengleicheSubgroupConjugacyClass",
    "مويوبي_سباك_جمّع": "moyopy.SpaceGroup",
    "مويوبي_سباك_جمّع_اس_قاموس": "moyopy.SpaceGroup.as_dict",
    "مويوبي_سباك_جمّع_سيرياليز_جسون": "moyopy.SpaceGroup.serialize_json",
    "مويوبي_سباك_جمّع_نوع": "moyopy.SpaceGroupType",
    "مويوبي_سباك_جمّع_نوع_اس_قاموس": "moyopy.SpaceGroupType.as_dict",
    "مويوبي_سباك_جمّع_نوع_سيرياليز_جسون": "moyopy.SpaceGroupType.serialize_json",
    "مويوبي_سيتينج": "moyopy.Setting",
    "مويوبي_سيتينج_اس_قاموس": "moyopy.Setting.as_dict",
    "مويوبي_سيتينج_سبجليب": "moyopy.Setting.spglib",
    "مويوبي_سيتينج_ستاندارد": "moyopy.Setting.standard",
    "مويوبي_سيتينج_سيرياليز_جسون": "moyopy.Setting.serialize_json",
    "مويوبي_سيتينج_هال_رقم": "moyopy.Setting.hall_number",
    "مويوبي_سيل": "moyopy.Cell",
    "مويوبي_سيل_اس_قاموس": "moyopy.Cell.as_dict",
    "مويوبي_سيل_ديسيرياليز_جسون": "moyopy.Cell.deserialize_json",
    "مويوبي_سيل_سيرياليز_جسون": "moyopy.Cell.serialize_json",
    "مويوبي_سيل_فروم_قاموس": "moyopy.Cell.from_dict",
    "مويوبي_سينتيرينج": "moyopy.Centering",
    "مويوبي_سينتيرينج_اس_قاموس": "moyopy.Centering.as_dict",
    "مويوبي_سينتيرينج_سيرياليز_جسون": "moyopy.Centering.serialize_json",
    "مويوبي_كلاسينجليتش_سوبجراوب": "moyopy.KlassengleicheSubgroup",
    "مويوبي_كلاسينجليتش_سوبجراوب_كونجوجات": "moyopy.KlassengleicheSubgroupConjugate",
    "مويوبي_كلاسينجليتش_سوبجراوب_كونجوجاسي_كلاس": "moyopy.KlassengleicheSubgroupConjugacyClass",
    "مويوبي_كولينير_ماجنيتيك_سيل": "moyopy.CollinearMagneticCell",
    "مويوبي_كولينير_ماجنيتيك_سيل_اس_قاموس": "moyopy.CollinearMagneticCell.as_dict",
    "مويوبي_كولينير_ماجنيتيك_سيل_ديسيرياليز_جسون": "moyopy.CollinearMagneticCell.deserialize_json",
    "مويوبي_كولينير_ماجنيتيك_سيل_سيرياليز_جسون": "moyopy.CollinearMagneticCell.serialize_json",
    "مويوبي_كولينير_ماجنيتيك_سيل_فروم_قاموس": "moyopy.CollinearMagneticCell.from_dict",
    "مويوبي_لير_اريثميتيك_كريستال_كلاس": "moyopy.LayerArithmeticCrystalClass",
    "مويوبي_لير_اريثميتيك_كريستال_كلاس_اس_قاموس": "moyopy.LayerArithmeticCrystalClass.as_dict",
    "مويوبي_لير_اريثميتيك_كريستال_كلاس_سيرياليز_جسون": "moyopy.LayerArithmeticCrystalClass.serialize_json",
    "مويوبي_لير_جمّع": "moyopy.LayerGroup",
    "مويوبي_لير_جمّع_اس_قاموس": "moyopy.LayerGroup.as_dict",
    "مويوبي_لير_جمّع_سيرياليز_جسون": "moyopy.LayerGroup.serialize_json",
    "مويوبي_لير_جمّع_نوع": "moyopy.LayerGroupType",
    "مويوبي_لير_جمّع_نوع_اس_قاموس": "moyopy.LayerGroupType.as_dict",
    "مويوبي_لير_جمّع_نوع_سيرياليز_جسون": "moyopy.LayerGroupType.serialize_json",
    "مويوبي_لير_سيتينج": "moyopy.LayerSetting",
    "مويوبي_لير_سيتينج_اس_قاموس": "moyopy.LayerSetting.as_dict",
    "مويوبي_لير_سيتينج_سبجليب": "moyopy.LayerSetting.spglib",
    "مويوبي_لير_سيتينج_ستاندارد": "moyopy.LayerSetting.standard",
    "مويوبي_لير_سيتينج_سيرياليز_جسون": "moyopy.LayerSetting.serialize_json",
    "مويوبي_لير_سيتينج_هال_رقم": "moyopy.LayerSetting.hall_number",
    "مويوبي_لير_سينتيرينج": "moyopy.LayerCentering",
    "مويوبي_لير_سينتيرينج_اس_قاموس": "moyopy.LayerCentering.as_dict",
    "مويوبي_لير_سينتيرينج_سيرياليز_جسون": "moyopy.LayerCentering.serialize_json",
    "مويوبي_لير_هال_سيمبول_ينتري": "moyopy.LayerHallSymbolEntry",
    "مويوبي_لير_هال_سيمبول_ينتري_اس_قاموس": "moyopy.LayerHallSymbolEntry.as_dict",
    "مويوبي_لير_هال_سيمبول_ينتري_سيرياليز_جسون": "moyopy.LayerHallSymbolEntry.serialize_json",
    "مويوبي_ماجنيتيك_سباك_جمّع": "moyopy.MagneticSpaceGroup",
    "مويوبي_ماجنيتيك_سباك_جمّع_اس_قاموس": "moyopy.MagneticSpaceGroup.as_dict",
    "مويوبي_ماجنيتيك_سباك_جمّع_سيرياليز_جسون": "moyopy.MagneticSpaceGroup.serialize_json",
    "مويوبي_ماجنيتيك_سباك_جمّع_نوع": "moyopy.MagneticSpaceGroupType",
    "مويوبي_ماجنيتيك_سباك_جمّع_نوع_اس_قاموس": "moyopy.MagneticSpaceGroupType.as_dict",
    "مويوبي_ماجنيتيك_سباك_جمّع_نوع_سيرياليز_جسون": "moyopy.MagneticSpaceGroupType.serialize_json",
    "مويوبي_ماجنيتيك_وبيراتيونس": "moyopy.MagneticOperations",
    "مويوبي_ماجنيتيك_وبيراتيونس_اس_قاموس": "moyopy.MagneticOperations.as_dict",
    "مويوبي_ماجنيتيك_وبيراتيونس_ديسيرياليز_جسون": "moyopy.MagneticOperations.deserialize_json",
    "مويوبي_ماجنيتيك_وبيراتيونس_سيرياليز_جسون": "moyopy.MagneticOperations.serialize_json",
    "مويوبي_ماجنيتيك_وبيراتيونس_فروم_قاموس": "moyopy.MagneticOperations.from_dict",
    "مويوبي_مويو_داتاسيت": "moyopy.MoyoDataset",
    "مويوبي_مويو_داتاسيت_اس_قاموس": "moyopy.MoyoDataset.as_dict",
    "مويوبي_مويو_داتاسيت_ديسيرياليز_جسون": "moyopy.MoyoDataset.deserialize_json",
    "مويوبي_مويو_داتاسيت_سيرياليز_جسون": "moyopy.MoyoDataset.serialize_json",
    "مويوبي_مويو_داتاسيت_فروم_قاموس": "moyopy.MoyoDataset.from_dict",
    "مويوبي_مويو_داتاسيت_نورماليزير_ويكوف_بوسيتيونس": "moyopy.MoyoDataset.normalizer_wyckoff_positions",
    "مويوبي_مويو_كولينير_ماجنيتيك_داتاسيت": "moyopy.MoyoCollinearMagneticDataset",
    "مويوبي_مويو_كولينير_ماجنيتيك_داتاسيت_اس_قاموس": "moyopy.MoyoCollinearMagneticDataset.as_dict",
    "مويوبي_مويو_كولينير_ماجنيتيك_داتاسيت_ديسيرياليز_جسون": "moyopy.MoyoCollinearMagneticDataset.deserialize_json",
    "مويوبي_مويو_كولينير_ماجنيتيك_داتاسيت_سيرياليز_جسون": "moyopy.MoyoCollinearMagneticDataset.serialize_json",
    "مويوبي_مويو_كولينير_ماجنيتيك_داتاسيت_فروم_قاموس": "moyopy.MoyoCollinearMagneticDataset.from_dict",
    "مويوبي_مويو_لير_داتاسيت": "moyopy.MoyoLayerDataset",
    "مويوبي_مويو_لير_داتاسيت_اس_قاموس": "moyopy.MoyoLayerDataset.as_dict",
    "مويوبي_مويو_لير_داتاسيت_ديسيرياليز_جسون": "moyopy.MoyoLayerDataset.deserialize_json",
    "مويوبي_مويو_لير_داتاسيت_سيرياليز_جسون": "moyopy.MoyoLayerDataset.serialize_json",
    "مويوبي_مويو_لير_داتاسيت_فروم_قاموس": "moyopy.MoyoLayerDataset.from_dict",
    "مويوبي_مويو_نون_كولينير_ماجنيتيك_داتاسيت": "moyopy.MoyoNonCollinearMagneticDataset",
    "مويوبي_مويو_نون_كولينير_ماجنيتيك_داتاسيت_اس_قاموس": "moyopy.MoyoNonCollinearMagneticDataset.as_dict",
    "مويوبي_مويو_نون_كولينير_ماجنيتيك_داتاسيت_ديسيرياليز_جسون": "moyopy.MoyoNonCollinearMagneticDataset.deserialize_json",
    "مويوبي_مويو_نون_كولينير_ماجنيتيك_داتاسيت_سيرياليز_جسون": "moyopy.MoyoNonCollinearMagneticDataset.serialize_json",
    "مويوبي_مويو_نون_كولينير_ماجنيتيك_داتاسيت_فروم_قاموس": "moyopy.MoyoNonCollinearMagneticDataset.from_dict",
    "مويوبي_نورماليزير_ويكوف_بوسيتيونس": "moyopy.NormalizerWyckoffPositions",
    "مويوبي_نون_كولينير_ماجنيتيك_سيل": "moyopy.NonCollinearMagneticCell",
    "مويوبي_نون_كولينير_ماجنيتيك_سيل_اس_قاموس": "moyopy.NonCollinearMagneticCell.as_dict",
    "مويوبي_نون_كولينير_ماجنيتيك_سيل_ديسيرياليز_جسون": "moyopy.NonCollinearMagneticCell.deserialize_json",
    "مويوبي_نون_كولينير_ماجنيتيك_سيل_سيرياليز_جسون": "moyopy.NonCollinearMagneticCell.serialize_json",
    "مويوبي_نون_كولينير_ماجنيتيك_سيل_فروم_قاموس": "moyopy.NonCollinearMagneticCell.from_dict",
    "مويوبي_هال_سيمبول_ينتري": "moyopy.HallSymbolEntry",
    "مويوبي_هال_سيمبول_ينتري_اس_قاموس": "moyopy.HallSymbolEntry.as_dict",
    "مويوبي_هال_سيمبول_ينتري_سيرياليز_جسون": "moyopy.HallSymbolEntry.serialize_json",
    "مويوبي_وبيراتيونس": "moyopy.Operations",
    "مويوبي_وبيراتيونس_اس_قاموس": "moyopy.Operations.as_dict",
    "مويوبي_وبيراتيونس_ديسيرياليز_جسون": "moyopy.Operations.deserialize_json",
    "مويوبي_وبيراتيونس_سيرياليز_جسون": "moyopy.Operations.serialize_json",
    "مويوبي_وبيراتيونس_فروم_قاموس": "moyopy.Operations.from_dict",
    "مويوبي_ونيمودولار_ترانسفورماتيون": "moyopy.UnimodularTransformation",
    "مويوبي_ونيمودولار_ترانسفورماتيون_اس_قاموس": "moyopy.UnimodularTransformation.as_dict",
    "مويوبي_ونيمودولار_ترانسفورماتيون_سيرياليز_جسون": "moyopy.UnimodularTransformation.serialize_json",
    "مويوبي_ويكوف_بوسيتيون": "moyopy.WyckoffPosition",
    "مويوبي_ويكوف_بوسيتيون_اس_قاموس": "moyopy.WyckoffPosition.as_dict",
    "مويوبي_ويكوف_بوسيتيون_سيرياليز_جسون": "moyopy.WyckoffPosition.serialize_json",
    "مويوبي_ينتيرفاك_مويو_ادابتير": "moyopy.interface.MoyoAdapter",
    "مويوبي_ينتيرفاك_مويو_ادابتير_جلب_اتومس": "moyopy.interface.MoyoAdapter.get_atoms",
    "مويوبي_ينتيرفاك_مويو_ادابتير_جلب_ستروكتور": "moyopy.interface.MoyoAdapter.get_structure",
    "مويوبي_ينتيرفاك_مويو_ادابتير_فروم_اتومس": "moyopy.interface.MoyoAdapter.from_atoms",
    "مويوبي_ينتيرفاك_مويو_ادابتير_فروم_بي_وبج": "moyopy.interface.MoyoAdapter.from_py_obj",
    "مويوبي_ينتيرفاك_مويو_ادابتير_فروم_ديسورديريد_ستروكتور": "moyopy.interface.MoyoAdapter.from_disordered_structure",
    "مويوبي_ينتيرفاك_مويو_ادابتير_فروم_ستروكتور": "moyopy.interface.MoyoAdapter.from_structure",
    "مويوبي_ينتيرفاك_مويو_نون_كولينير_ماجنيتيك_ادابتير": "moyopy.interface.MoyoNonCollinearMagneticAdapter",
    "مويوبي_ينتيرفاك_مويو_نون_كولينير_ماجنيتيك_ادابتير_جلب_ستروكتور": "moyopy.interface.MoyoNonCollinearMagneticAdapter.get_structure",
    "مويوبي_ينتيرفاك_مويو_نون_كولينير_ماجنيتيك_ادابتير_فروم_ديسورديريد_ستروكتور": "moyopy.interface.MoyoNonCollinearMagneticAdapter.from_disordered_structure",
    "مويوبي_ينتيرفاك_مويو_نون_كولينير_ماجنيتيك_ادابتير_فروم_ستروكتور": "moyopy.interface.MoyoNonCollinearMagneticAdapter.from_structure",
}

MOYOPY_CONSTS = {
}

IMPORT_MODULES = ['moyopy', 'moyopy.interface']
IMPORT_CHECK = r"(?<![\w.])(?:moyopy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOYOPY_HELP = [
    "# moyopy - مكتبة moyopy للغة APL",
]

_MOYOPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _moyopy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOYOPY_CONSTS:
        return MOYOPY_CONSTS[word]
    if word in MOYOPY_FUNCS:
        return MOYOPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOYOPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOYOPY_TOKEN.sub(_moyopy_replace, text)
