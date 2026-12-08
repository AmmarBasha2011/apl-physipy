# مكتبة physipy للغة APL

مكتبة physipy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `physipy`.

## التثبيت

```
عمار مكتبة تحميل physipy
```

أو من داخل مشروعك:

```apl
استورد physipy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `physipy`، فلازم تكون متسطبة:

```
pip install physipy
```

## الكلمات اللي بتضيفها

**106 عنصراً عربياً** (الدوال: 95، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيسيبي_كالكولوس_برينتق` | `physipy.calculus.brentq` | دالة |
| `فيسيبي_كالكولوس_تبلكواد` | `physipy.calculus.tplquad` | دالة |
| `فيسيبي_كالكولوس_ترابز_2` | `physipy.calculus.trapz2` | دالة |
| `فيسيبي_كالكولوس_دبلكواد` | `physipy.calculus.dblquad` | دالة |
| `فيسيبي_كالكولوس_روت` | `physipy.calculus.root` | دالة |
| `فيسيبي_كالكولوس_سولف_يفب` | `physipy.calculus.solve_ivp` | دالة |
| `فيسيبي_كالكولوس_كسفيكتوريز` | `physipy.calculus.xvectorize` | دالة |
| `فيسيبي_كالكولوس_كواد` | `physipy.calculus.quad` | دالة |
| `فيسيبي_كالكولوس_كواد_فيك` | `physipy.calculus.quad_vec` | دالة |
| `فيسيبي_كالكولوس_ندفيكتوريز` | `physipy.calculus.ndvectorize` | دالة |
| `فيسيبي_كوانتيتي_ديمينسيون_بارس_نص_إلى_ديك` | `physipy.quantity.dimension.parse_str_to_dic` | دالة |
| `فيسيبي_كوانتيتي_ديمينسيون_تشيك_باتيرن` | `physipy.quantity.dimension.check_pattern` | دالة |
| `فيسيبي_كوانتيتي_ديمينسيون_ديمينسيون` | `physipy.quantity.dimension.Dimension` | دالة |
| `فيسيبي_كوانتيتي_ديمينسيون_ديمينسيون_خطأ` | `physipy.quantity.dimension.DimensionError` | دالة |
| `فيسيبي_كوانتيتي_ديمينسيون_ديمينسيون_سيونيت_قاموس` | `physipy.quantity.dimension.Dimension.siunit_dict` | دالة |
| `فيسيبي_كوانتيتي_ديمينسيون_ديمينسيون_لاتيكس_SI_ونيت` | `physipy.quantity.dimension.Dimension.latex_SI_unit` | دالة |
| `فيسيبي_كوانتيتي_ديمينسيون_ديمينسيون_نص_SI_ونيت` | `physipy.quantity.dimension.Dimension.str_SI_unit` | دالة |
| `فيسيبي_كوانتيتي_ديمينسيون_كومبوت_نص` | `physipy.quantity.dimension.compute_str` | دالة |
| `فيسيبي_كوانتيتي_ديمينسيون_يكسباند_قاموس_إلى_يكسبر` | `physipy.quantity.dimension.expand_dict_to_expr` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_ديمينسيونيفي` | `physipy.quantity.quantity.dimensionify` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_ريجيستير_بروبيرتي_باكيند` | `physipy.quantity.quantity.register_property_backend` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_فلات_كوانتيتي_مكرر` | `physipy.quantity.quantity.FlatQuantityIterator` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_قدّر` | `physipy.quantity.quantity.quantify` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي` | `physipy.quantity.quantity.Quantity` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_أدنى` | `physipy.quantity.quantity.Quantity.min` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_أقصى` | `physipy.quantity.quantity.Quantity.max` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_إلى` | `physipy.quantity.quantity.Quantity.to` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_ابس` | `physipy.quantity.quantity.Quantity.abs` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_انسخ` | `physipy.quantity.quantity.Quantity.copy` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_بلوت` | `physipy.quantity.quantity.Quantity.plot` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_تشيك_ديم` | `physipy.quantity.quantity.Quantity.check_dim` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_توليست` | `physipy.quantity.quantity.Quantity.tolist` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_راوند` | `physipy.quantity.quantity.Quantity.round` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_رم_ديم_يف_ديمليس` | `physipy.quantity.quantity.Quantity.rm_dim_if_dimless` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_ريشاب` | `physipy.quantity.quantity.Quantity.reshape` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_ستد` | `physipy.quantity.quantity.Quantity.std` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_سطّح` | `physipy.quantity.quantity.Quantity.flatten` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_سكويز` | `physipy.quantity.quantity.Quantity.squeeze` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_ضبط_سيمبول` | `physipy.quantity.quantity.Quantity.set_symbol` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_ضبط_فافونيت` | `physipy.quantity.quantity.Quantity.set_favunit` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_فار` | `physipy.quantity.quantity.Quantity.var` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_كونج` | `physipy.quantity.quantity.Quantity.conj` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_كونجوجات` | `physipy.quantity.quantity.Quantity.conjugate` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_متوسط` | `physipy.quantity.quantity.Quantity.mean` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_مجموع` | `physipy.quantity.quantity.Quantity.sum` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_مكرر` | `physipy.quantity.quantity.QuantityIterator` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_هل_انجل` | `physipy.quantity.quantity.Quantity.is_angle` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_هل_تيمبيراتور` | `physipy.quantity.quantity.Quantity.is_temperature` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_هل_ديمينسيونليس` | `physipy.quantity.quantity.Quantity.is_dimensionless` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_هل_ديمينسيونليس_يكست` | `physipy.quantity.quantity.Quantity.is_dimensionless_ext` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_هل_سورفاك` | `physipy.quantity.quantity.Quantity.is_surface` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_هل_سوليد_انجل` | `physipy.quantity.quantity.Quantity.is_solid_angle` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_هل_طول` | `physipy.quantity.quantity.Quantity.is_length` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_هل_فولوم` | `physipy.quantity.quantity.Quantity.is_volume` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_هل_ماس` | `physipy.quantity.quantity.Quantity.is_mass` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_هل_نان` | `physipy.quantity.quantity.Quantity.is_nan` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_هل_وقت` | `physipy.quantity.quantity.Quantity.is_time` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_يملك_ينتيجير_ديمينسيون_بوير` | `physipy.quantity.quantity.Quantity.has_integer_dimension_power` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_ينتو` | `physipy.quantity.quantity.Quantity.iinto` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_ينتو_2` | `physipy.quantity.quantity.Quantity.into` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_ينتيجرات` | `physipy.quantity.quantity.Quantity.integrate` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_ينفيرس` | `physipy.quantity.quantity.Quantity.inverse` | دالة |
| `فيسيبي_كوانتيتي_كوانتيتي_ماك_كوانتيتي` | `physipy.quantity.quantity.make_quantity` | دالة |
| `فيسيبي_كوانتيتي_وتيلس_أسقط_ديمينسيون` | `physipy.quantity.utils.drop_dimension` | دالة |
| `فيسيبي_كوانتيتي_وتيلس_أضف_باك_ونيت_بارام` | `physipy.quantity.utils.add_back_unit_param` | دالة |
| `فيسيبي_كوانتيتي_وتيلس_اسقاري` | `physipy.quantity.utils.asqarray` | دالة |
| `فيسيبي_كوانتيتي_وتيلس_اسم_يق` | `physipy.quantity.utils.name_eq` | دالة |
| `فيسيبي_كوانتيتي_وتيلس_تشيك_ديمينسيون` | `physipy.quantity.utils.check_dimension` | دالة |
| `فيسيبي_كوانتيتي_وتيلس_ديكورات_ويث_فارياوس_ونيت` | `physipy.quantity.utils.decorate_with_various_unit` | دالة |
| `فيسيبي_كوانتيتي_وتيلس_ديمينسيون_اند_فافونيت` | `physipy.quantity.utils.dimension_and_favunit` | دالة |
| `فيسيبي_كوانتيتي_وتيلس_سترونيت_اري_إلى_كونيت_اري` | `physipy.quantity.utils.strunit_array_to_qunit_array` | دالة |
| `فيسيبي_كوانتيتي_وتيلس_ضبط_فافونيت` | `physipy.quantity.utils.set_favunit` | دالة |
| `فيسيبي_كوانتيتي_وتيلس_فيري_هارد_يكوال` | `physipy.quantity.utils.very_hard_equal` | دالة |
| `فيسيبي_كوانتيتي_وتيلس_قارانج` | `physipy.quantity.utils.qarange` | دالة |
| `فيسيبي_كوانتيتي_وتيلس_كومبوسيد_ديكس` | `physipy.quantity.utils.composed_decs` | دالة |
| `فيسيبي_كوانتيتي_وتيلس_كونفيرت_إلى_ونيت` | `physipy.quantity.utils.convert_to_unit` | دالة |
| `فيسيبي_كوانتيتي_وتيلس_لاتيكس_بارس_يق` | `physipy.quantity.utils.latex_parse_eq` | دالة |
| `فيسيبي_كوانتيتي_وتيلس_لاتيكس_يق` | `physipy.quantity.utils.latex_eq` | دالة |
| `فيسيبي_كوانتيتي_وتيلس_مخزّن_بروبيرتي_ديبيندس_عند` | `physipy.quantity.utils.cached_property_depends_on` | دالة |
| `فيسيبي_كوانتيتي_وتيلس_هارد_فافونيت` | `physipy.quantity.utils.hard_favunit` | دالة |
| `فيسيبي_كوانتيتي_وتيلس_هارد_يكوال` | `physipy.quantity.utils.hard_equal` | دالة |
| `فيسيبي_كوانتيتي_وتيلس_وراب_ويث_ونيت` | `physipy.quantity.utils.wrap_with_unit` | دالة |
| `فيسيبي_كوانتيتي_وتيلس_يسي_فافونيت` | `physipy.quantity.utils.easy_favunit` | دالة |
| `فيسيبي_كوانتيتي_وتيلس_يكسبر_إلى_ق` | `physipy.quantity.utils.expr_to_q` | دالة |
| `فيسيبي_ماث_سقرت` | `physipy.math.sqrt` | دالة |
| `فيسيبي_ماث_كوبيسيجن` | `physipy.math.copysign` | دالة |
| `فيسيبي_ماث_مزخرف_أي_إلى_سام` | `physipy.math.decorator_any_to_same` | دالة |
| `فيسيبي_ماث_مزخرف_أي_منطقي` | `physipy.math.decorator_any_bool` | دالة |
| `فيسيبي_ماث_مزخرف_انجل_ور_ديمليس_إلى_ديمليس` | `physipy.math.decorator_angle_or_dimless_to_dimless` | دالة |
| `فيسيبي_ماث_مزخرف_تو_سام_إلى_ديمليس` | `physipy.math.decorator_two_same_to_dimless` | دالة |
| `فيسيبي_ماث_مزخرف_تو_سام_ين_سام_اوت` | `physipy.math.decorator_two_same_in_same_out` | دالة |
| `فيسيبي_ماث_مزخرف_ديمليس_إلى_ديمليس` | `physipy.math.decorator_dimless_to_dimless` | دالة |
| `فيسيبي_ماث_مزخرف_موت` | `physipy.math.decorator_mute` | دالة |
| `فيسيبي_ماث_مزخرف_نوت_يمبليمينتيد` | `physipy.math.decorator_not_implemented` | دالة |
| `فيسيبي_ماث_مزخرف_واحد_ين_سام_اوت` | `physipy.math.decorator_one_in_same_out` | دالة |
| `فيسيبي_كوانتيتي_ديمينسيون_NO_ديمينسيون_STR` | `physipy.quantity.dimension.NO_DIMENSION_STR` | ثابت |
| `فيسيبي_كوانتيتي_ديمينسيون_ديمينسيون_افتراضي_REPR_LATEX` | `physipy.quantity.dimension.Dimension.DEFAULT_REPR_LATEX` | ثابت |
| `فيسيبي_كوانتيتي_كوانتيتي_EXP_ثريشولد` | `physipy.quantity.quantity.EXP_THRESHOLD` | ثابت |
| `فيسيبي_كوانتيتي_كوانتيتي_LATEX_VALUE_UNIT_سيباراتور` | `physipy.quantity.quantity.LATEX_VALUE_UNIT_SEPARATOR` | ثابت |
| `فيسيبي_كوانتيتي_كوانتيتي_UNIT_بريفيكس` | `physipy.quantity.quantity.UNIT_PREFIX` | ثابت |
| `فيسيبي_كوانتيتي_كوانتيتي_UNIT_سوفيكس` | `physipy.quantity.quantity.UNIT_SUFFIX` | ثابت |
| `فيسيبي_كوانتيتي_كوانتيتي_افتراضي_سيمبول` | `physipy.quantity.quantity.DEFAULT_SYMBOL` | ثابت |
| `فيسيبي_كوانتيتي_كوانتيتي_ديسبلي_ديجيتس` | `physipy.quantity.quantity.DISPLAY_DIGITS` | ثابت |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_EXP_ثريش` | `physipy.quantity.quantity.Quantity.EXP_THRESH` | ثابت |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_LATEX_SEP` | `physipy.quantity.quantity.Quantity.LATEX_SEP` | ثابت |
| `فيسيبي_كوانتيتي_كوانتيتي_كوانتيتي_ديجيتس` | `physipy.quantity.quantity.Quantity.DIGITS` | ثابت |
