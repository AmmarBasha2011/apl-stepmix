"""مولّد تلقائياً — مكتبة stepmix لـ APL.

مكتبة stepmix للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية stepmix، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STEPMIX_FUNCS = {
    "ستيبميكس_بوتستراب_بلرت": "stepmix.bootstrap.blrt",
    "ستيبميكس_بوتستراب_بلرت_سويب": "stepmix.bootstrap.blrt_sweep",
    "ستيبميكس_بوتستراب_بوتستراب": "stepmix.bootstrap.bootstrap",
    "ستيبميكس_بوتستراب_جد_بيست_بيرموتاتيون": "stepmix.bootstrap.find_best_permutation",
    "ستيبميكس_بوتستراب_مس": "stepmix.bootstrap.mse",
    "ستيبميكس_داتاسيتس_باك_ميسوريمينتس": "stepmix.datasets.bakk_measurements",
    "ستيبميكس_داتاسيتس_بيانات_باك_ريسبونس": "stepmix.datasets.data_bakk_response",
    "ستيبميكس_داتاسيتس_بيانات_باك_كوفاريات": "stepmix.datasets.data_bakk_covariate",
    "ستيبميكس_داتاسيتس_بيانات_باك_كومبليت": "stepmix.datasets.data_bakk_complete",
    "ستيبميكس_داتاسيتس_بيانات_باك_كومبليكس": "stepmix.datasets.data_bakk_complex",
    "ستيبميكس_داتاسيتس_بيانات_جاوسيان_بيناري": "stepmix.datasets.data_gaussian_binary",
    "ستيبميكس_داتاسيتس_بيانات_جاوسيان_دياج": "stepmix.datasets.data_gaussian_diag",
    "ستيبميكس_داتاسيتس_بيانات_جاوسيان_كاتيجوريكال": "stepmix.datasets.data_gaussian_categorical",
    "ستيبميكس_داتاسيتس_بيانات_جينيراتيون_جاوسيان": "stepmix.datasets.data_generation_gaussian",
    "ستيبميكس_داتاسيتس_عشوائي_نان": "stepmix.datasets.random_nan",
    "ستيبميكس_ستيبميكس_ستيب_ميكس": "stepmix.stepmix.StepMix",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_بريديكت": "stepmix.stepmix.StepMix.predict",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_بريديكت_Y": "stepmix.stepmix.StepMix.predict_Y",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_بريديكت_بروبا": "stepmix.stepmix.StepMix.predict_proba",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_بريديكت_بروبا_Y": "stepmix.stepmix.StepMix.predict_proba_Y",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_بريديكت_بروبا_كلاس": "stepmix.stepmix.StepMix.predict_proba_class",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_بريديكت_كلاس": "stepmix.stepmix.StepMix.predict_class",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_بوتستراب": "stepmix.stepmix.StepMix.bootstrap",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_بوتستراب_إحصاءات": "stepmix.stepmix.StepMix.bootstrap_stats",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_بيرموت_كلاسيس": "stepmix.stepmix.StepMix.permute_classes",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_بيك": "stepmix.stepmix.StepMix.bic",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_جلب_باراميتيرس": "stepmix.stepmix.StepMix.get_parameters",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_جلب_باراميتيرس_دف": "stepmix.stepmix.StepMix.get_parameters_df",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_جلب_سم_دف": "stepmix.stepmix.StepMix.get_sm_df",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_جلب_كو_دف": "stepmix.stepmix.StepMix.get_cw_df",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_جلب_م_دف": "stepmix.stepmix.StepMix.get_mm_df",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_ريبورت": "stepmix.stepmix.StepMix.report",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_ريلاتيف_ينتروبي": "stepmix.stepmix.StepMix.relative_entropy",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_سابيك": "stepmix.stepmix.StepMix.sabic",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_سكور": "stepmix.stepmix.StepMix.score",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_ضبط_باراميتيرس": "stepmix.stepmix.StepMix.set_parameters",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_ضبط_سكور_ريكويست": "stepmix.stepmix.StepMix.set_score_request",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_ضبط_فيت_ريكويست": "stepmix.stepmix.StepMix.set_fit_request",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_عينة": "stepmix.stepmix.StepMix.sample",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_فيت": "stepmix.stepmix.StepMix.fit",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_كلاسيفير": "stepmix.stepmix.StepMixClassifier",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_كلاسيفير_بريديكت": "stepmix.stepmix.StepMixClassifier.predict",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_كلاسيفير_بريديكت_بروبا": "stepmix.stepmix.StepMixClassifier.predict_proba",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_كلاسيفير_ضبط_سكور_ريكويست": "stepmix.stepmix.StepMixClassifier.set_score_request",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_كلاسيفير_ضبط_فيت_ريكويست": "stepmix.stepmix.StepMixClassifier.set_fit_request",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_كيك": "stepmix.stepmix.StepMix.caic",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_م_ستيب_ستروكتورال": "stepmix.stepmix.StepMix.m_step_structural",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_يك": "stepmix.stepmix.StepMix.aic",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_يم": "stepmix.stepmix.StepMix.em",
    "ستيبميكس_ستيبميكس_ستيب_ميكس_ينتروبي": "stepmix.stepmix.StepMix.entropy",
    "ستيبميكس_كوريكتيونس_كومبوت_بتش_ماتريكس": "stepmix.corrections.compute_bch_matrix",
    "ستيبميكس_كوريكتيونس_كومبوت_سجل_يميسيون_بم": "stepmix.corrections.compute_log_emission_pm",
    "ستيبميكس_وتيلس_أقصى_واحد_هوت": "stepmix.utils.max_one_hot",
    "ستيبميكس_وتيلس_برينت_ريبورت": "stepmix.utils.print_report",
    "ستيبميكس_وتيلس_تشيك_بوسيتيف": "stepmix.utils.check_positive",
    "ستيبميكس_وتيلس_تشيك_بيتوين": "stepmix.utils.check_between",
    "ستيبميكس_وتيلس_تشيك_ديسكريبتور": "stepmix.utils.check_descriptor",
    "ستيبميكس_وتيلس_تشيك_ديسكريبتور_نان": "stepmix.utils.check_descriptor_nan",
    "ستيبميكس_وتيلس_تشيك_صحيح": "stepmix.utils.check_int",
    "ستيبميكس_وتيلس_تشيك_كوفاريات": "stepmix.utils.check_covariate",
    "ستيبميكس_وتيلس_تشيك_نوع": "stepmix.utils.check_type",
    "ستيبميكس_وتيلس_تشيك_نونيج": "stepmix.utils.check_nonneg",
    "ستيبميكس_وتيلس_تشيك_يف_نوت": "stepmix.utils.check_if_not",
    "ستيبميكس_وتيلس_تشيك_ين": "stepmix.utils.check_in",
    "ستيبميكس_وتيلس_جلب_ميكسيد_ديسكريبتور": "stepmix.utils.get_mixed_descriptor",
    "ستيبميكس_وتيلس_كوف_نب_إلى_دف": "stepmix.utils.cov_np_to_df",
    "ستيبميكس_وتيلس_مودال": "stepmix.utils.modal",
    "ستيبميكس_وتيلس_يدينتيفي_كويف": "stepmix.utils.identify_coef",
    "ستيبميكس_وتيلس_يكستراكت_كولومن_ناميس": "stepmix.utils.extract_column_names",
    "ستيبميكس_يميسيون_بويلد_يميسيون_بويلد_يميسيون": "stepmix.emission.build_emission.build_emission",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان": "stepmix.emission.gaussian.Gaussian",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_بيرموت_كلاسيس": "stepmix.emission.gaussian.Gaussian.permute_classes",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_تشيك_باراميتيرس": "stepmix.emission.gaussian.Gaussian.check_parameters",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_تيد": "stepmix.emission.gaussian.GaussianTied",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_تيد_برينت_باراميتيرس": "stepmix.emission.gaussian.GaussianTied.print_parameters",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_تيد_جلب_باراميتيرس_دف": "stepmix.emission.gaussian.GaussianTied.get_parameters_df",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_جلب_باراميتيرس": "stepmix.emission.gaussian.Gaussian.get_parameters",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_دياج": "stepmix.emission.gaussian.GaussianDiag",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_دياج_جلب_باراميتيرس_دف": "stepmix.emission.gaussian.GaussianDiag.get_parameters_df",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_دياج_نان": "stepmix.emission.gaussian.GaussianDiagNan",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_سجل_ليكيليهود": "stepmix.emission.gaussian.Gaussian.log_likelihood",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_سفيريكال": "stepmix.emission.gaussian.GaussianSpherical",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_سفيريكال_جلب_باراميتيرس_دف": "stepmix.emission.gaussian.GaussianSpherical.get_parameters_df",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_سفيريكال_نان": "stepmix.emission.gaussian.GaussianSphericalNan",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_ضبط_باراميتيرس": "stepmix.emission.gaussian.Gaussian.set_parameters",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_عينة": "stepmix.emission.gaussian.Gaussian.sample",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_فول": "stepmix.emission.gaussian.GaussianFull",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_فول_برينت_باراميتيرس": "stepmix.emission.gaussian.GaussianFull.print_parameters",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_فول_جلب_باراميتيرس_دف": "stepmix.emission.gaussian.GaussianFull.get_parameters_df",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_م_ستيب": "stepmix.emission.gaussian.Gaussian.m_step",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_نان": "stepmix.emission.gaussian.GaussianNan",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_نان_سجل_ليكيليهود": "stepmix.emission.gaussian.GaussianNan.log_likelihood",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_نان_عينة": "stepmix.emission.gaussian.GaussianNan.sample",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_نان_م_ستيب": "stepmix.emission.gaussian.GaussianNan.m_step",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_ونيت": "stepmix.emission.gaussian.GaussianUnit",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_ونيت_سجل_ليكيليهود": "stepmix.emission.gaussian.GaussianUnit.log_likelihood",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_ونيت_عينة": "stepmix.emission.gaussian.GaussianUnit.sample",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_ونيت_م_ستيب": "stepmix.emission.gaussian.GaussianUnit.m_step",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_ونيت_نان": "stepmix.emission.gaussian.GaussianUnitNan",
    "ستيبميكس_يميسيون_جاوسيان_جاوسيان_ينيتياليز": "stepmix.emission.gaussian.Gaussian.initialize",
    "ستيبميكس_يميسيون_كاتيجوريكال_بيرناولي": "stepmix.emission.categorical.Bernoulli",
    "ستيبميكس_يميسيون_كاتيجوريكال_بيرناولي_بريديكت": "stepmix.emission.categorical.Bernoulli.predict",
    "ستيبميكس_يميسيون_كاتيجوريكال_بيرناولي_بريديكت_بروبا": "stepmix.emission.categorical.Bernoulli.predict_proba",
    "ستيبميكس_يميسيون_كاتيجوريكال_بيرناولي_سجل_ليكيليهود": "stepmix.emission.categorical.Bernoulli.log_likelihood",
    "ستيبميكس_يميسيون_كاتيجوريكال_بيرناولي_عينة": "stepmix.emission.categorical.Bernoulli.sample",
    "ستيبميكس_يميسيون_كاتيجوريكال_بيرناولي_م_ستيب": "stepmix.emission.categorical.Bernoulli.m_step",
    "ستيبميكس_يميسيون_كاتيجوريكال_بيرناولي_نان": "stepmix.emission.categorical.BernoulliNan",
    "ستيبميكس_يميسيون_كاتيجوريكال_بيرناولي_نان_سجل_ليكيليهود": "stepmix.emission.categorical.BernoulliNan.log_likelihood",
    "ستيبميكس_يميسيون_كاتيجوريكال_بيرناولي_نان_م_ستيب": "stepmix.emission.categorical.BernoulliNan.m_step",
    "ستيبميكس_يميسيون_كاتيجوريكال_مولتيناولي": "stepmix.emission.categorical.Multinoulli",
    "ستيبميكس_يميسيون_كاتيجوريكال_مولتيناولي_بريديكت": "stepmix.emission.categorical.Multinoulli.predict",
    "ستيبميكس_يميسيون_كاتيجوريكال_مولتيناولي_بريديكت_بروبا": "stepmix.emission.categorical.Multinoulli.predict_proba",
    "ستيبميكس_يميسيون_كاتيجوريكال_مولتيناولي_جلب_باراميتيرس_دف": "stepmix.emission.categorical.Multinoulli.get_parameters_df",
    "ستيبميكس_يميسيون_كاتيجوريكال_مولتيناولي_جلب_ن_فيتوريس": "stepmix.emission.categorical.Multinoulli.get_n_features",
    "ستيبميكس_يميسيون_كاتيجوريكال_مولتيناولي_سجل_ليكيليهود": "stepmix.emission.categorical.Multinoulli.log_likelihood",
    "ستيبميكس_يميسيون_كاتيجوريكال_مولتيناولي_عينة": "stepmix.emission.categorical.Multinoulli.sample",
    "ستيبميكس_يميسيون_كاتيجوريكال_مولتيناولي_م_ستيب": "stepmix.emission.categorical.Multinoulli.m_step",
    "ستيبميكس_يميسيون_كاتيجوريكال_مولتيناولي_نان": "stepmix.emission.categorical.MultinoulliNan",
    "ستيبميكس_يميسيون_كاتيجوريكال_مولتيناولي_نان_سجل_ليكيليهود": "stepmix.emission.categorical.MultinoulliNan.log_likelihood",
    "ستيبميكس_يميسيون_كاتيجوريكال_مولتيناولي_نان_م_ستيب": "stepmix.emission.categorical.MultinoulliNan.m_step",
    "ستيبميكس_يميسيون_كاتيجوريكال_مولتيناولي_ينكود_فيتوريس": "stepmix.emission.categorical.Multinoulli.encode_features",
    "ستيبميكس_يميسيون_كوفاريات_كوفاريات": "stepmix.emission.covariate.Covariate",
    "ستيبميكس_يميسيون_كوفاريات_كوفاريات_بريديكت": "stepmix.emission.covariate.Covariate.predict",
    "ستيبميكس_يميسيون_كوفاريات_كوفاريات_تشيك_باراميتيرس": "stepmix.emission.covariate.Covariate.check_parameters",
    "ستيبميكس_يميسيون_كوفاريات_كوفاريات_جلب_باراميتيرس_دف": "stepmix.emission.covariate.Covariate.get_parameters_df",
    "ستيبميكس_يميسيون_كوفاريات_كوفاريات_جلب_فول_ماتريكس": "stepmix.emission.covariate.Covariate.get_full_matrix",
    "ستيبميكس_يميسيون_كوفاريات_كوفاريات_سجل_ليكيليهود": "stepmix.emission.covariate.Covariate.log_likelihood",
    "ستيبميكس_يميسيون_كوفاريات_كوفاريات_عينة": "stepmix.emission.covariate.Covariate.sample",
    "ستيبميكس_يميسيون_كوفاريات_كوفاريات_م_ستيب": "stepmix.emission.covariate.Covariate.m_step",
    "ستيبميكس_يميسيون_كوفاريات_كوفاريات_ينيتياليز": "stepmix.emission.covariate.Covariate.initialize",
    "ستيبميكس_يميسيون_نيستيد_نيستيد": "stepmix.emission.nested.Nested",
    "ستيبميكس_يميسيون_نيستيد_نيستيد_برينت_باراميتيرس": "stepmix.emission.nested.Nested.print_parameters",
    "ستيبميكس_يميسيون_نيستيد_نيستيد_بيرموت_كلاسيس": "stepmix.emission.nested.Nested.permute_classes",
    "ستيبميكس_يميسيون_نيستيد_نيستيد_جلب_باراميتيرس": "stepmix.emission.nested.Nested.get_parameters",
    "ستيبميكس_يميسيون_نيستيد_نيستيد_جلب_باراميتيرس_دف": "stepmix.emission.nested.Nested.get_parameters_df",
    "ستيبميكس_يميسيون_نيستيد_نيستيد_سجل_ليكيليهود": "stepmix.emission.nested.Nested.log_likelihood",
    "ستيبميكس_يميسيون_نيستيد_نيستيد_ضبط_باراميتيرس": "stepmix.emission.nested.Nested.set_parameters",
    "ستيبميكس_يميسيون_نيستيد_نيستيد_عينة": "stepmix.emission.nested.Nested.sample",
    "ستيبميكس_يميسيون_نيستيد_نيستيد_م_ستيب": "stepmix.emission.nested.Nested.m_step",
    "ستيبميكس_يميسيون_نيستيد_نيستيد_ينيتياليز": "stepmix.emission.nested.Nested.initialize",
    "ستيبميكس_يميسيون_يميسيون_يميسيون": "stepmix.emission.emission.Emission",
    "ستيبميكس_يميسيون_يميسيون_يميسيون_بريديكت": "stepmix.emission.emission.Emission.predict",
    "ستيبميكس_يميسيون_يميسيون_يميسيون_بريديكت_بروبا": "stepmix.emission.emission.Emission.predict_proba",
    "ستيبميكس_يميسيون_يميسيون_يميسيون_برينت_باراميتيرس": "stepmix.emission.emission.Emission.print_parameters",
    "ستيبميكس_يميسيون_يميسيون_يميسيون_بيرموت_كلاسيس": "stepmix.emission.emission.Emission.permute_classes",
    "ستيبميكس_يميسيون_يميسيون_يميسيون_تشيك_باراميتيرس": "stepmix.emission.emission.Emission.check_parameters",
    "ستيبميكس_يميسيون_يميسيون_يميسيون_جلب_افتراضي_فيتور_ناميس": "stepmix.emission.emission.Emission.get_default_feature_names",
    "ستيبميكس_يميسيون_يميسيون_يميسيون_جلب_باراميتيرس": "stepmix.emission.emission.Emission.get_parameters",
    "ستيبميكس_يميسيون_يميسيون_يميسيون_جلب_باراميتيرس_دف": "stepmix.emission.emission.Emission.get_parameters_df",
    "ستيبميكس_يميسيون_يميسيون_يميسيون_سجل_ليكيليهود": "stepmix.emission.emission.Emission.log_likelihood",
    "ستيبميكس_يميسيون_يميسيون_يميسيون_ضبط_باراميتيرس": "stepmix.emission.emission.Emission.set_parameters",
    "ستيبميكس_يميسيون_يميسيون_يميسيون_عينة": "stepmix.emission.emission.Emission.sample",
    "ستيبميكس_يميسيون_يميسيون_يميسيون_م_ستيب": "stepmix.emission.emission.Emission.m_step",
    "ستيبميكس_يميسيون_يميسيون_يميسيون_ينيتياليز": "stepmix.emission.emission.Emission.initialize",
}

STEPMIX_CONSTS = {
}

IMPORT_MODULES = ['stepmix', 'stepmix.bootstrap', 'stepmix.corrections', 'stepmix.datasets', 'stepmix.emission.build_emission', 'stepmix.emission.categorical', 'stepmix.emission.covariate', 'stepmix.emission.emission', 'stepmix.emission.gaussian', 'stepmix.emission.nested', 'stepmix.stepmix', 'stepmix.utils']
IMPORT_CHECK = r"(?<![\w.])(?:stepmix)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STEPMIX_HELP = [
    "# stepmix - مكتبة stepmix للغة APL",
]

_STEPMIX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _stepmix_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STEPMIX_CONSTS:
        return STEPMIX_CONSTS[word]
    if word in STEPMIX_FUNCS:
        return STEPMIX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STEPMIX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STEPMIX_TOKEN.sub(_stepmix_replace, text)
