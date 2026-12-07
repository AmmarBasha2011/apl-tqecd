"""مولّد تلقائياً — مكتبة tqecd لـ APL.

مكتبة tqecd للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tqecd، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TQECD_FUNCS = {
    "تقيكد_باولي_باولي_ضرب": "tqecd.pauli.pauli_product",
    "تقيكد_باولي_باولي_ليتيرال_إلى_بولس": "tqecd.pauli.pauli_literal_to_bools",
    "تقيكد_باولي_باولي_نص": "tqecd.pauli.PauliString",
    "تقيكد_باولي_باولي_نص_إلى_ستيم_باولي_نص": "tqecd.pauli.PauliString.to_stim_pauli_string",
    "تقيكد_باولي_باولي_نص_إلى_صحيح": "tqecd.pauli.PauliString.to_int",
    "تقيكد_باولي_باولي_نص_اطوِ_حسب": "tqecd.pauli.PauliString.collapse_by",
    "تقيكد_باولي_باولي_نص_انتيكوموتيس": "tqecd.pauli.PauliString.anticommutes",
    "تقيكد_باولي_باولي_نص_بعد": "tqecd.pauli.PauliString.after",
    "تقيكد_باولي_باولي_نص_فروم_ستيم_باولي_نص": "tqecd.pauli.PauliString.from_stim_pauli_string",
    "تقيكد_باولي_باولي_نص_كوموتيس": "tqecd.pauli.PauliString.commutes",
    "تقيكد_باولي_باولي_نص_وفيرلابس": "tqecd.pauli.PauliString.overlaps",
    "تقيكد_باولي_باولي_نص_يحتوي": "tqecd.pauli.PauliString.contains",
    "تقيكد_باولي_تيست_تيست_باولي_ضرب": "tqecd.pauli_test.test_pauli_product",
    "تقيكد_باولي_تيست_تيست_باولي_ليتيرالس_إلى_منطقي": "tqecd.pauli_test.test_pauli_literals_to_bool",
    "تقيكد_باولي_تيست_تيست_باولي_نص_اطوِ_حسب": "tqecd.pauli_test.test_pauli_string_collapse_by",
    "تقيكد_باولي_تيست_تيست_باولي_نص_انسخ_هل_يدينتيتي": "tqecd.pauli_test.test_pauli_string_copy_is_identity",
    "تقيكد_باولي_تيست_تيست_باولي_نص_كوبيت": "tqecd.pauli_test.test_pauli_string_qubit",
    "تقيكد_باولي_تيست_تيست_باولي_نص_كوموتاتيون": "tqecd.pauli_test.test_pauli_string_commutation",
    "تقيكد_باولي_تيست_تيست_باولي_نص_كونستروكتيون": "tqecd.pauli_test.test_pauli_string_construction",
    "تقيكد_باولي_تيست_تيست_باولي_نص_مول": "tqecd.pauli_test.test_pauli_string_mul",
    "تقيكد_باولي_تيست_تيست_باولي_نص_وبيراتيونس_طابق_ستيم": "tqecd.pauli_test.test_pauli_string_operations_match_stim",
    "تقيكد_باولي_تيست_تيست_باولي_نص_ويغت": "tqecd.pauli_test.test_pauli_string_weight",
    "تقيكد_باولي_تيست_تيست_باولي_نص_يحتوي_ريكويريس_ماتشينج_تيرمس": "tqecd.pauli_test.test_pauli_string_contains_requires_matching_terms",
    "تقيكد_باولي_تيست_تيست_باولي_نص_ينتيجير_ينكودينج": "tqecd.pauli_test.test_pauli_string_integer_encoding",
    "تقيكد_باولي_تيست_تيست_باولي_نص_ينتيروب_ويث_ستيم": "tqecd.pauli_test.test_pauli_string_interop_with_stim",
    "تقيكد_باولي_تيست_تيست_باولي_نص_ينديكسينج": "tqecd.pauli_test.test_pauli_string_indexing",
    "تقيكد_باونداري_باونداري_ستابيليزير": "tqecd.boundary.BoundaryStabilizer",
    "تقيكد_باونداري_باونداري_ستابيليزير_كورديناتيس": "tqecd.boundary.BoundaryStabilizer.coordinates",
    "تقيكد_باونداري_باونداري_ستابيليزير_ميرج": "tqecd.boundary.BoundaryStabilizer.merge",
    "تقيكد_باونداري_باونداري_ستابيليزير_هل_تريفيال": "tqecd.boundary.BoundaryStabilizer.is_trivial",
    "تقيكد_باونداري_باونداري_ستابيليزير_ويث_ميسوريمينت_وفسيت": "tqecd.boundary.BoundaryStabilizer.with_measurement_offset",
    "تقيكد_باونداري_تيست_تيست_باونداري_ستابيليزير_كولابسينج_وبيراتيونس": "tqecd.boundary_test.test_boundary_stabilizer_collapsing_operations",
    "تقيكد_باونداري_تيست_تيست_باونداري_ستابيليزير_كونستروكتيون": "tqecd.boundary_test.test_boundary_stabilizer_construction",
    "تقيكد_باونداري_تيست_تيست_بريكومبوتيد_كولابسينج_باولي_ماسكس_طابق_ريجولار_مسار": "tqecd.boundary_test.test_precomputed_collapsing_pauli_masks_match_regular_path",
    "تقيكد_باونداري_تيست_تيست_بعد_اند_قبل_اطوِ": "tqecd.boundary_test.test_after_and_before_collapse",
    "تقيكد_باونداري_تيست_تيست_كورديناتيس": "tqecd.boundary_test.test_coordinates",
    "تقيكد_باونداري_تيست_تيست_كورديناتيس_ريسيس_خطأ_يف_ينفاليد_كوبيت_مابينج": "tqecd.boundary_test.test_coordinates_raises_error_if_invalid_qubit_mapping",
    "تقيكد_باونداري_تيست_تيست_مانهاتان_ديستانك": "tqecd.boundary_test.test_manhattan_distance",
    "تقيكد_باونداري_تيست_تيست_ميرج": "tqecd.boundary_test.test_merge",
    "تقيكد_باونداري_تيست_تيست_ويث_ميسوريمينت_وفسيت": "tqecd.boundary_test.test_with_measurement_offset",
    "تقيكد_باونداري_تيست_تيست_يملك_انتي_كوموتينج_وبيراتيونس": "tqecd.boundary_test.test_has_anti_commuting_operations",
    "تقيكد_باونداري_مانهاتان_ديستانك": "tqecd.boundary.manhattan_distance",
    "تقيكد_بريديكاتيس_دويس_نوت_يحتوي_بوث_ريسيت_اند_ميسوريمينت": "tqecd.predicates.does_not_contain_both_reset_and_measurement",
    "تقيكد_بريديكاتيس_دويس_نوت_يحتوي_كومبينيد_جاتيس": "tqecd.predicates.does_not_contain_combined_gates",
    "تقيكد_بريديكاتيس_هل_فاليد_ينبوت_سيركويت": "tqecd.predicates.is_valid_input_circuit",
    "تقيكد_طابق_طابق_باونداري_ستابيليزيرس": "tqecd.match.match_boundary_stabilizers",
    "تقيكد_طابق_طابق_ديتيكتورس_فروم_فلوس_شالو": "tqecd.match.match_detectors_from_flows_shallow",
    "تقيكد_طابق_طابق_ديتيكتورس_ويثين_فراجمينت": "tqecd.match.match_detectors_within_fragment",
    "تقيكد_طابق_ماتشيد_ديتيكتور": "tqecd.match.MatchedDetector",
    "تقيكد_طابق_ماتشيد_ديتيكتور_إلى_ينستروكتيون": "tqecd.match.MatchedDetector.to_instruction",
    "تقيكد_طابق_ماتشيد_ديتيكتور_ويث_وقت_كوردينات": "tqecd.match.MatchedDetector.with_time_coordinate",
    "تقيكد_فراجمينت_تيست_تيست_جلب_تابليو": "tqecd.fragment_test.test_get_tableau",
    "تقيكد_فراجمينت_تيست_تيست_فراجمينت_لوب_كريتيون": "tqecd.fragment_test.test_fragment_loop_creation",
    "تقيكد_فراجمينت_تيست_تيست_فراجمينت_لوب_ويث_ريبيتيتيون": "tqecd.fragment_test.test_fragment_loop_with_repetition",
    "تقيكد_فراجمينت_تيست_تيست_فراجمينت_ميسوريمينتس_اند_ريسيتس": "tqecd.fragment_test.test_fragment_measurements_and_resets",
    "تقيكد_فراجمينت_تيست_تيست_قسّم_ستيم_سيركويت_ينتو_فراجمينتس_خطأ_قبل_كرر": "tqecd.fragment_test.test_split_stim_circuit_into_fragments_error_before_repeat",
    "تقيكد_فراجمينت_تيست_تيست_قسّم_ستيم_سيركويت_ينتو_فراجمينتس_سيمبل": "tqecd.fragment_test.test_split_stim_circuit_into_fragments_simple",
    "تقيكد_فراجمينت_تيست_تيست_قسّم_ستيم_سيركويت_ينتو_فراجمينتس_قيك_ريبيتيتيون_كود": "tqecd.fragment_test.test_split_stim_circuit_into_fragments_qec_repetition_code",
    "تقيكد_فراجمينت_تيست_تيست_قسّم_ستيم_سيركويت_ينتو_فراجمينتس_كرر_بلوك": "tqecd.fragment_test.test_split_stim_circuit_into_fragments_repeat_block",
    "تقيكد_فراجمينت_تيست_تيست_كريتيون": "tqecd.fragment_test.test_creation",
    "تقيكد_فراجمينت_تيست_تيست_ميسوريمينت_كوبيتس": "tqecd.fragment_test.test_measurement_qubits",
    "تقيكد_فراجمينت_فراجمينت": "tqecd.fragment.Fragment",
    "تقيكد_فراجمينت_فراجمينت_جلب_تابليو": "tqecd.fragment.Fragment.get_tableau",
    "تقيكد_فراجمينت_فراجمينت_لوب": "tqecd.fragment.FragmentLoop",
    "تقيكد_فراجمينت_فراجمينت_لوب_ويث_ريبيتيتيونس": "tqecd.fragment.FragmentLoop.with_repetitions",
    "تقيكد_فراجمينت_قسّم_ستيم_سيركويت_ينتو_فراجمينتس": "tqecd.fragment.split_stim_circuit_into_fragments",
    "تقيكد_فلو_بويلد_فلوس_فروم_فراجمينتس": "tqecd.flow.build_flows_from_fragments",
    "تقيكد_فلو_تيست_تيست_ريبيتيد_ميسوريمينتس_كيب_أول_وفسيت_اند_وردير": "tqecd.flow_test.test_repeated_measurements_keep_first_offset_and_order",
    "تقيكد_فلو_تيست_تيست_سينجل_كوبيت_باولي_ماسكس": "tqecd.flow_test.test_single_qubit_pauli_masks",
    "تقيكد_فلو_تيست_تيست_كوبينج_فلوس_كريتيس_ينديبيندينت_فلو_ليستس": "tqecd.flow_test.test_copying_flows_creates_independent_flow_lists",
    "تقيكد_فلو_فراجمينت_فلوس": "tqecd.flow.FragmentFlows",
    "تقيكد_فلو_فراجمينت_فلوس_احذف_ديستروكتيون": "tqecd.flow.FragmentFlows.remove_destruction",
    "تقيكد_فلو_فراجمينت_فلوس_احذف_ديستروكتيونس": "tqecd.flow.FragmentFlows.remove_destructions",
    "تقيكد_فلو_فراجمينت_فلوس_احذف_كريتيون": "tqecd.flow.FragmentFlows.remove_creation",
    "تقيكد_فلو_فراجمينت_فلوس_احذف_كريتيونس": "tqecd.flow.FragmentFlows.remove_creations",
    "تقيكد_فلو_فراجمينت_فلوس_تري_ميرج_انتيكوموتينج_فلوس": "tqecd.flow.FragmentFlows.try_merge_anticommuting_flows",
    "تقيكد_فلو_فراجمينت_فلوس_ويثاوت_تريفيال_فلوس": "tqecd.flow.FragmentFlows.without_trivial_flows",
    "تقيكد_فلو_فراجمينت_لوب_فلوس": "tqecd.flow.FragmentLoopFlows",
    "تقيكد_فلو_فراجمينت_لوب_فلوس_احذف_ديستروكتيون": "tqecd.flow.FragmentLoopFlows.remove_destruction",
    "تقيكد_فلو_فراجمينت_لوب_فلوس_احذف_ديستروكتيونس": "tqecd.flow.FragmentLoopFlows.remove_destructions",
    "تقيكد_فلو_فراجمينت_لوب_فلوس_احذف_كريتيون": "tqecd.flow.FragmentLoopFlows.remove_creation",
    "تقيكد_فلو_فراجمينت_لوب_فلوس_احذف_كريتيونس": "tqecd.flow.FragmentLoopFlows.remove_creations",
    "تقيكد_فلو_فراجمينت_لوب_فلوس_تري_ميرج_انتيكوموتينج_فلوس": "tqecd.flow.FragmentLoopFlows.try_merge_anticommuting_flows",
    "تقيكد_كوفير_تيست_تيست_كوموتينج_طابق": "tqecd.cover_test.test_commuting_match",
    "تقيكد_كوفير_تيست_تيست_يكساكت_طابق": "tqecd.cover_test.test_exact_match",
    "تقيكد_كوفير_جد_كوموتينج_كوفير_عند_تارجيت_كوبيتس": "tqecd.cover.find_commuting_cover_on_target_qubits",
    "تقيكد_كوفير_جد_يكساكت_كوفير": "tqecd.cover.find_exact_cover",
    "تقيكد_كونستروكتيون_انوتات_ديتيكتورس_اوتوماتيكالي": "tqecd.construction.annotate_detectors_automatically",
    "تقيكد_كونستروكتيون_كومبيل_فراجمينتس_إلى_سيركويت": "tqecd.construction.compile_fragments_to_circuit",
    "تقيكد_كونستروكتيون_كومبيل_فراجمينتس_إلى_سيركويت_ويث_ديتيكتورس": "tqecd.construction.compile_fragments_to_circuit_with_detectors",
    "تقيكد_ميسوريمينت_تيست_تيست_جلب_ريلاتيف_ميسوريمينت_فهرس": "tqecd.measurement_test.test_get_relative_measurement_index",
    "تقيكد_ميسوريمينت_تيست_تيست_وفسيت_حسب": "tqecd.measurement_test.test_offset_by",
    "تقيكد_ميسوريمينت_تيست_تيست_ينيتياليساتيون": "tqecd.measurement_test.test_initialisation",
    "تقيكد_ميسوريمينت_جلب_ريلاتيف_ميسوريمينت_فهرس": "tqecd.measurement.get_relative_measurement_index",
    "تقيكد_ميسوريمينت_ريلاتيف_ميسوريمينت_لوكاتيون": "tqecd.measurement.RelativeMeasurementLocation",
    "تقيكد_ميسوريمينت_ريلاتيف_ميسوريمينت_لوكاتيون_وفسيت_حسب": "tqecd.measurement.RelativeMeasurementLocation.offset_by",
    "تقيكد_وتيلس_احذف_انوتاتيونس": "tqecd.utils.remove_annotations",
    "تقيكد_وتيلس_احذف_دوبليكات_ديتيكتورس": "tqecd.utils.remove_duplicate_detectors",
    "تقيكد_وتيلس_اطوِ_باولي_سترينجس_عند_مومينت": "tqecd.utils.collapse_pauli_strings_at_moment",
    "تقيكد_وتيلس_باولي_نص_متوسط_كوردس": "tqecd.utils.pauli_string_mean_coords",
    "تقيكد_وتيلس_بوش_كل_ديتيكتورس_إلى_ث_نهاية": "tqecd.utils.push_all_detectors_to_the_end",
    "تقيكد_وتيلس_تكرار_ستيم_سيركويت_حسب_مومينتس": "tqecd.utils.iter_stim_circuit_by_moments",
    "تقيكد_وتيلس_تيست_تيست_اطوِ_باولي_سترينجس_عند_مومينت_فيرتوال_ينستروكتيون": "tqecd.utils_test.test_collapse_pauli_strings_at_moment_virtual_instruction",
    "تقيكد_وتيلس_تيست_تيست_اطوِ_باولي_سترينجس_عند_مومينت_كل_باسيس": "tqecd.utils_test.test_collapse_pauli_strings_at_moment_all_basis",
    "تقيكد_وتيلس_تيست_تيست_تكرار_حسب_مومينت_سينجل_تيك": "tqecd.utils_test.test_iter_by_moment_single_tick",
    "تقيكد_وتيلس_تيست_تيست_تكرار_حسب_مومينت_سينجل_قيك_راوند": "tqecd.utils_test.test_iter_by_moment_single_qec_round",
    "تقيكد_وتيلس_تيست_تيست_تكرار_حسب_مومينت_كرر_بلوك": "tqecd.utils_test.test_iter_by_moment_repeat_block",
    "تقيكد_وتيلس_تيست_تيست_تكرار_حسب_مومينت_يمبتي": "tqecd.utils_test.test_iter_by_moment_empty",
    "تقيكد_وتيلس_ديتيكتور_إلى_تارجيتس_صف": "tqecd.utils.detector_to_targets_tuple",
    "تقيكد_وتيلس_هل_انوتاتيون": "tqecd.utils.is_annotation",
    "تقيكد_وتيلس_هل_ريسيت": "tqecd.utils.is_reset",
    "تقيكد_وتيلس_هل_فيرتوال_مومينت": "tqecd.utils.is_virtual_moment",
    "تقيكد_وتيلس_هل_فيرتوال_ينستروكتيون": "tqecd.utils.is_virtual_instruction",
    "تقيكد_وتيلس_هل_كولابسينج_ينستروكتيون": "tqecd.utils.is_collapsing_instruction",
    "تقيكد_وتيلس_هل_كومبينيد_ميسوريمينت_ريسيت": "tqecd.utils.is_combined_measurement_reset",
    "تقيكد_وتيلس_هل_ميسوريمينت": "tqecd.utils.is_measurement",
    "تقيكد_وتيلس_هل_نويسي_جات": "tqecd.utils.is_noisy_gate",
    "تقيكد_وتيلس_يملك_ريسيت": "tqecd.utils.has_reset",
    "تقيكد_وتيلس_يملك_سيركويت_كرر_بلوك": "tqecd.utils.has_circuit_repeat_block",
    "تقيكد_وتيلس_يملك_فقط_ريسيت_ور_هل_فيرتوال": "tqecd.utils.has_only_reset_or_is_virtual",
    "تقيكد_وتيلس_يملك_فقط_ميسوريمينت_ور_هل_فيرتوال": "tqecd.utils.has_only_measurement_or_is_virtual",
    "تقيكد_وتيلس_يملك_كومبوتاتيون_ينستروكتيون": "tqecd.utils.has_computation_instruction",
    "تقيكد_وتيلس_يملك_كومبينيد_ميسوريمينت_ريسيت": "tqecd.utils.has_combined_measurement_reset",
    "تقيكد_وتيلس_يملك_ميسوريمينت": "tqecd.utils.has_measurement",
    "تقيكد_يكسيبتيونس_TQECD_استثناء": "tqecd.exceptions.TQECDException",
    "تقيكد_يكسيبتيونس_TQECD_وارنينج": "tqecd.exceptions.TQECDWarning",
}

TQECD_CONSTS = {
}

IMPORT_MODULES = ['tqecd', 'tqecd.boundary', 'tqecd.boundary_test', 'tqecd.construction', 'tqecd.cover', 'tqecd.cover_test', 'tqecd.exceptions', 'tqecd.flow', 'tqecd.flow_test', 'tqecd.fragment', 'tqecd.fragment_test', 'tqecd.match', 'tqecd.measurement', 'tqecd.measurement_test', 'tqecd.pauli', 'tqecd.pauli_test', 'tqecd.predicates', 'tqecd.utils', 'tqecd.utils_test']
IMPORT_CHECK = r"(?<![\w.])(?:tqecd)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TQECD_HELP = [
    "# tqecd - مكتبة tqecd للغة APL",
]

_TQECD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tqecd_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TQECD_CONSTS:
        return TQECD_CONSTS[word]
    if word in TQECD_FUNCS:
        return TQECD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TQECD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TQECD_TOKEN.sub(_tqecd_replace, text)
