"""مولّد تلقائياً — مكتبة physipy لـ APL.

مكتبة physipy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية physipy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PHYSIPY_FUNCS = {
    "فيسيبي_كالكولوس_برينتق": "physipy.calculus.brentq",
    "فيسيبي_كالكولوس_تبلكواد": "physipy.calculus.tplquad",
    "فيسيبي_كالكولوس_ترابز_2": "physipy.calculus.trapz2",
    "فيسيبي_كالكولوس_دبلكواد": "physipy.calculus.dblquad",
    "فيسيبي_كالكولوس_روت": "physipy.calculus.root",
    "فيسيبي_كالكولوس_سولف_يفب": "physipy.calculus.solve_ivp",
    "فيسيبي_كالكولوس_كسفيكتوريز": "physipy.calculus.xvectorize",
    "فيسيبي_كالكولوس_كواد": "physipy.calculus.quad",
    "فيسيبي_كالكولوس_كواد_فيك": "physipy.calculus.quad_vec",
    "فيسيبي_كالكولوس_ندفيكتوريز": "physipy.calculus.ndvectorize",
    "فيسيبي_كوانتيتي_ديمينسيون_بارس_نص_إلى_ديك": "physipy.quantity.dimension.parse_str_to_dic",
    "فيسيبي_كوانتيتي_ديمينسيون_تشيك_باتيرن": "physipy.quantity.dimension.check_pattern",
    "فيسيبي_كوانتيتي_ديمينسيون_ديمينسيون": "physipy.quantity.dimension.Dimension",
    "فيسيبي_كوانتيتي_ديمينسيون_ديمينسيون_خطأ": "physipy.quantity.dimension.DimensionError",
    "فيسيبي_كوانتيتي_ديمينسيون_ديمينسيون_سيونيت_قاموس": "physipy.quantity.dimension.Dimension.siunit_dict",
    "فيسيبي_كوانتيتي_ديمينسيون_ديمينسيون_لاتيكس_SI_ونيت": "physipy.quantity.dimension.Dimension.latex_SI_unit",
    "فيسيبي_كوانتيتي_ديمينسيون_ديمينسيون_نص_SI_ونيت": "physipy.quantity.dimension.Dimension.str_SI_unit",
    "فيسيبي_كوانتيتي_ديمينسيون_كومبوت_نص": "physipy.quantity.dimension.compute_str",
    "فيسيبي_كوانتيتي_ديمينسيون_يكسباند_قاموس_إلى_يكسبر": "physipy.quantity.dimension.expand_dict_to_expr",
    "فيسيبي_كوانتيتي_كوانتيتي_ديمينسيونيفي": "physipy.quantity.quantity.dimensionify",
    "فيسيبي_كوانتيتي_كوانتيتي_ريجيستير_بروبيرتي_باكيند": "physipy.quantity.quantity.register_property_backend",
    "فيسيبي_كوانتيتي_كوانتيتي_فلات_كوانتيتي_مكرر": "physipy.quantity.quantity.FlatQuantityIterator",
    "فيسيبي_كوانتيتي_كوانتيتي_قدّر": "physipy.quantity.quantity.quantify",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي": "physipy.quantity.quantity.Quantity",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_أدنى": "physipy.quantity.quantity.Quantity.min",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_أقصى": "physipy.quantity.quantity.Quantity.max",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_إلى": "physipy.quantity.quantity.Quantity.to",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_ابس": "physipy.quantity.quantity.Quantity.abs",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_انسخ": "physipy.quantity.quantity.Quantity.copy",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_بلوت": "physipy.quantity.quantity.Quantity.plot",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_تشيك_ديم": "physipy.quantity.quantity.Quantity.check_dim",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_توليست": "physipy.quantity.quantity.Quantity.tolist",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_راوند": "physipy.quantity.quantity.Quantity.round",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_رم_ديم_يف_ديمليس": "physipy.quantity.quantity.Quantity.rm_dim_if_dimless",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_ريشاب": "physipy.quantity.quantity.Quantity.reshape",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_ستد": "physipy.quantity.quantity.Quantity.std",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_سطّح": "physipy.quantity.quantity.Quantity.flatten",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_سكويز": "physipy.quantity.quantity.Quantity.squeeze",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_ضبط_سيمبول": "physipy.quantity.quantity.Quantity.set_symbol",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_ضبط_فافونيت": "physipy.quantity.quantity.Quantity.set_favunit",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_فار": "physipy.quantity.quantity.Quantity.var",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_كونج": "physipy.quantity.quantity.Quantity.conj",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_كونجوجات": "physipy.quantity.quantity.Quantity.conjugate",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_متوسط": "physipy.quantity.quantity.Quantity.mean",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_مجموع": "physipy.quantity.quantity.Quantity.sum",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_مكرر": "physipy.quantity.quantity.QuantityIterator",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_هل_انجل": "physipy.quantity.quantity.Quantity.is_angle",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_هل_تيمبيراتور": "physipy.quantity.quantity.Quantity.is_temperature",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_هل_ديمينسيونليس": "physipy.quantity.quantity.Quantity.is_dimensionless",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_هل_ديمينسيونليس_يكست": "physipy.quantity.quantity.Quantity.is_dimensionless_ext",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_هل_سورفاك": "physipy.quantity.quantity.Quantity.is_surface",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_هل_سوليد_انجل": "physipy.quantity.quantity.Quantity.is_solid_angle",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_هل_طول": "physipy.quantity.quantity.Quantity.is_length",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_هل_فولوم": "physipy.quantity.quantity.Quantity.is_volume",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_هل_ماس": "physipy.quantity.quantity.Quantity.is_mass",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_هل_نان": "physipy.quantity.quantity.Quantity.is_nan",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_هل_وقت": "physipy.quantity.quantity.Quantity.is_time",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_يملك_ينتيجير_ديمينسيون_بوير": "physipy.quantity.quantity.Quantity.has_integer_dimension_power",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_ينتو": "physipy.quantity.quantity.Quantity.iinto",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_ينتو_2": "physipy.quantity.quantity.Quantity.into",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_ينتيجرات": "physipy.quantity.quantity.Quantity.integrate",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_ينفيرس": "physipy.quantity.quantity.Quantity.inverse",
    "فيسيبي_كوانتيتي_كوانتيتي_ماك_كوانتيتي": "physipy.quantity.quantity.make_quantity",
    "فيسيبي_كوانتيتي_وتيلس_أسقط_ديمينسيون": "physipy.quantity.utils.drop_dimension",
    "فيسيبي_كوانتيتي_وتيلس_أضف_باك_ونيت_بارام": "physipy.quantity.utils.add_back_unit_param",
    "فيسيبي_كوانتيتي_وتيلس_اسقاري": "physipy.quantity.utils.asqarray",
    "فيسيبي_كوانتيتي_وتيلس_اسم_يق": "physipy.quantity.utils.name_eq",
    "فيسيبي_كوانتيتي_وتيلس_تشيك_ديمينسيون": "physipy.quantity.utils.check_dimension",
    "فيسيبي_كوانتيتي_وتيلس_ديكورات_ويث_فارياوس_ونيت": "physipy.quantity.utils.decorate_with_various_unit",
    "فيسيبي_كوانتيتي_وتيلس_ديمينسيون_اند_فافونيت": "physipy.quantity.utils.dimension_and_favunit",
    "فيسيبي_كوانتيتي_وتيلس_سترونيت_اري_إلى_كونيت_اري": "physipy.quantity.utils.strunit_array_to_qunit_array",
    "فيسيبي_كوانتيتي_وتيلس_ضبط_فافونيت": "physipy.quantity.utils.set_favunit",
    "فيسيبي_كوانتيتي_وتيلس_فيري_هارد_يكوال": "physipy.quantity.utils.very_hard_equal",
    "فيسيبي_كوانتيتي_وتيلس_قارانج": "physipy.quantity.utils.qarange",
    "فيسيبي_كوانتيتي_وتيلس_كومبوسيد_ديكس": "physipy.quantity.utils.composed_decs",
    "فيسيبي_كوانتيتي_وتيلس_كونفيرت_إلى_ونيت": "physipy.quantity.utils.convert_to_unit",
    "فيسيبي_كوانتيتي_وتيلس_لاتيكس_بارس_يق": "physipy.quantity.utils.latex_parse_eq",
    "فيسيبي_كوانتيتي_وتيلس_لاتيكس_يق": "physipy.quantity.utils.latex_eq",
    "فيسيبي_كوانتيتي_وتيلس_مخزّن_بروبيرتي_ديبيندس_عند": "physipy.quantity.utils.cached_property_depends_on",
    "فيسيبي_كوانتيتي_وتيلس_هارد_فافونيت": "physipy.quantity.utils.hard_favunit",
    "فيسيبي_كوانتيتي_وتيلس_هارد_يكوال": "physipy.quantity.utils.hard_equal",
    "فيسيبي_كوانتيتي_وتيلس_وراب_ويث_ونيت": "physipy.quantity.utils.wrap_with_unit",
    "فيسيبي_كوانتيتي_وتيلس_يسي_فافونيت": "physipy.quantity.utils.easy_favunit",
    "فيسيبي_كوانتيتي_وتيلس_يكسبر_إلى_ق": "physipy.quantity.utils.expr_to_q",
    "فيسيبي_ماث_سقرت": "physipy.math.sqrt",
    "فيسيبي_ماث_كوبيسيجن": "physipy.math.copysign",
    "فيسيبي_ماث_مزخرف_أي_إلى_سام": "physipy.math.decorator_any_to_same",
    "فيسيبي_ماث_مزخرف_أي_منطقي": "physipy.math.decorator_any_bool",
    "فيسيبي_ماث_مزخرف_انجل_ور_ديمليس_إلى_ديمليس": "physipy.math.decorator_angle_or_dimless_to_dimless",
    "فيسيبي_ماث_مزخرف_تو_سام_إلى_ديمليس": "physipy.math.decorator_two_same_to_dimless",
    "فيسيبي_ماث_مزخرف_تو_سام_ين_سام_اوت": "physipy.math.decorator_two_same_in_same_out",
    "فيسيبي_ماث_مزخرف_ديمليس_إلى_ديمليس": "physipy.math.decorator_dimless_to_dimless",
    "فيسيبي_ماث_مزخرف_موت": "physipy.math.decorator_mute",
    "فيسيبي_ماث_مزخرف_نوت_يمبليمينتيد": "physipy.math.decorator_not_implemented",
    "فيسيبي_ماث_مزخرف_واحد_ين_سام_اوت": "physipy.math.decorator_one_in_same_out",
}

PHYSIPY_CONSTS = {
    "فيسيبي_كوانتيتي_ديمينسيون_NO_ديمينسيون_STR": "physipy.quantity.dimension.NO_DIMENSION_STR",
    "فيسيبي_كوانتيتي_ديمينسيون_ديمينسيون_افتراضي_REPR_LATEX": "physipy.quantity.dimension.Dimension.DEFAULT_REPR_LATEX",
    "فيسيبي_كوانتيتي_كوانتيتي_EXP_ثريشولد": "physipy.quantity.quantity.EXP_THRESHOLD",
    "فيسيبي_كوانتيتي_كوانتيتي_LATEX_VALUE_UNIT_سيباراتور": "physipy.quantity.quantity.LATEX_VALUE_UNIT_SEPARATOR",
    "فيسيبي_كوانتيتي_كوانتيتي_UNIT_بريفيكس": "physipy.quantity.quantity.UNIT_PREFIX",
    "فيسيبي_كوانتيتي_كوانتيتي_UNIT_سوفيكس": "physipy.quantity.quantity.UNIT_SUFFIX",
    "فيسيبي_كوانتيتي_كوانتيتي_افتراضي_سيمبول": "physipy.quantity.quantity.DEFAULT_SYMBOL",
    "فيسيبي_كوانتيتي_كوانتيتي_ديسبلي_ديجيتس": "physipy.quantity.quantity.DISPLAY_DIGITS",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_EXP_ثريش": "physipy.quantity.quantity.Quantity.EXP_THRESH",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_LATEX_SEP": "physipy.quantity.quantity.Quantity.LATEX_SEP",
    "فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_ديجيتس": "physipy.quantity.quantity.Quantity.DIGITS",
}

IMPORT_MODULES = ['physipy', 'physipy.calculus', 'physipy.math', 'physipy.quantity.dimension', 'physipy.quantity.quantity', 'physipy.quantity.utils']
IMPORT_CHECK = r"(?<![\w.])(?:physipy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PHYSIPY_HELP = [
    "# physipy - مكتبة physipy للغة APL",
]

_PHYSIPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _physipy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PHYSIPY_CONSTS:
        return PHYSIPY_CONSTS[word]
    if word in PHYSIPY_FUNCS:
        return PHYSIPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PHYSIPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PHYSIPY_TOKEN.sub(_physipy_replace, text)
