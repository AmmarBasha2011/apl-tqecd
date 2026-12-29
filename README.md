Last updated: 2026-12-07

# مكتبة tqecd للغة APL

مكتبة tqecd للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tqecd`.

## التثبيت

```
عمار مكتبة تحميل tqecd
```

أو من داخل مشروعك:

```apl
استورد tqecd
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tqecd`، فلازم تكون متسطبة:

```
pip install tqecd
```

## الكلمات اللي بتضيفها

**126 عنصراً عربياً** (الدوال: 126، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تقيكد_باولي_باولي_ضرب` | `tqecd.pauli.pauli_product` | دالة |
| `تقيكد_باولي_باولي_ليتيرال_إلى_بولس` | `tqecd.pauli.pauli_literal_to_bools` | دالة |
| `تقيكد_باولي_باولي_نص` | `tqecd.pauli.PauliString` | دالة |
| `تقيكد_باولي_باولي_نص_إلى_ستيم_باولي_نص` | `tqecd.pauli.PauliString.to_stim_pauli_string` | دالة |
| `تقيكد_باولي_باولي_نص_إلى_صحيح` | `tqecd.pauli.PauliString.to_int` | دالة |
| `تقيكد_باولي_باولي_نص_اطوِ_حسب` | `tqecd.pauli.PauliString.collapse_by` | دالة |
| `تقيكد_باولي_باولي_نص_انتيكوموتيس` | `tqecd.pauli.PauliString.anticommutes` | دالة |
| `تقيكد_باولي_باولي_نص_بعد` | `tqecd.pauli.PauliString.after` | دالة |
| `تقيكد_باولي_باولي_نص_فروم_ستيم_باولي_نص` | `tqecd.pauli.PauliString.from_stim_pauli_string` | دالة |
| `تقيكد_باولي_باولي_نص_كوموتيس` | `tqecd.pauli.PauliString.commutes` | دالة |
| `تقيكد_باولي_باولي_نص_وفيرلابس` | `tqecd.pauli.PauliString.overlaps` | دالة |
| `تقيكد_باولي_باولي_نص_يحتوي` | `tqecd.pauli.PauliString.contains` | دالة |
| `تقيكد_باولي_تيست_تيست_باولي_ضرب` | `tqecd.pauli_test.test_pauli_product` | دالة |
| `تقيكد_باولي_تيست_تيست_باولي_ليتيرالس_إلى_منطقي` | `tqecd.pauli_test.test_pauli_literals_to_bool` | دالة |
| `تقيكد_باولي_تيست_تيست_باولي_نص_اطوِ_حسب` | `tqecd.pauli_test.test_pauli_string_collapse_by` | دالة |
| `تقيكد_باولي_تيست_تيست_باولي_نص_انسخ_هل_يدينتيتي` | `tqecd.pauli_test.test_pauli_string_copy_is_identity` | دالة |
| `تقيكد_باولي_تيست_تيست_باولي_نص_كوبيت` | `tqecd.pauli_test.test_pauli_string_qubit` | دالة |
| `تقيكد_باولي_تيست_تيست_باولي_نص_كوموتاتيون` | `tqecd.pauli_test.test_pauli_string_commutation` | دالة |
| `تقيكد_باولي_تيست_تيست_باولي_نص_كونستروكتيون` | `tqecd.pauli_test.test_pauli_string_construction` | دالة |
| `تقيكد_باولي_تيست_تيست_باولي_نص_مول` | `tqecd.pauli_test.test_pauli_string_mul` | دالة |
| `تقيكد_باولي_تيست_تيست_باولي_نص_وبيراتيونس_طابق_ستيم` | `tqecd.pauli_test.test_pauli_string_operations_match_stim` | دالة |
| `تقيكد_باولي_تيست_تيست_باولي_نص_ويغت` | `tqecd.pauli_test.test_pauli_string_weight` | دالة |
| `تقيكد_باولي_تيست_تيست_باولي_نص_يحتوي_ريكويريس_ماتشينج_تيرمس` | `tqecd.pauli_test.test_pauli_string_contains_requires_matching_terms` | دالة |
| `تقيكد_باولي_تيست_تيست_باولي_نص_ينتيجير_ينكودينج` | `tqecd.pauli_test.test_pauli_string_integer_encoding` | دالة |
| `تقيكد_باولي_تيست_تيست_باولي_نص_ينتيروب_ويث_ستيم` | `tqecd.pauli_test.test_pauli_string_interop_with_stim` | دالة |
| `تقيكد_باولي_تيست_تيست_باولي_نص_ينديكسينج` | `tqecd.pauli_test.test_pauli_string_indexing` | دالة |
| `تقيكد_باونداري_باونداري_ستابيليزير` | `tqecd.boundary.BoundaryStabilizer` | دالة |
| `تقيكد_باونداري_باونداري_ستابيليزير_كورديناتيس` | `tqecd.boundary.BoundaryStabilizer.coordinates` | دالة |
| `تقيكد_باونداري_باونداري_ستابيليزير_ميرج` | `tqecd.boundary.BoundaryStabilizer.merge` | دالة |
| `تقيكد_باونداري_باونداري_ستابيليزير_هل_تريفيال` | `tqecd.boundary.BoundaryStabilizer.is_trivial` | دالة |
| `تقيكد_باونداري_باونداري_ستابيليزير_ويث_ميسوريمينت_وفسيت` | `tqecd.boundary.BoundaryStabilizer.with_measurement_offset` | دالة |
| `تقيكد_باونداري_تيست_تيست_باونداري_ستابيليزير_كولابسينج_وبيراتيونس` | `tqecd.boundary_test.test_boundary_stabilizer_collapsing_operations` | دالة |
| `تقيكد_باونداري_تيست_تيست_باونداري_ستابيليزير_كونستروكتيون` | `tqecd.boundary_test.test_boundary_stabilizer_construction` | دالة |
| `تقيكد_باونداري_تيست_تيست_بريكومبوتيد_كولابسينج_باولي_ماسكس_طابق_ريجولار_مسار` | `tqecd.boundary_test.test_precomputed_collapsing_pauli_masks_match_regular_path` | دالة |
| `تقيكد_باونداري_تيست_تيست_بعد_اند_قبل_اطوِ` | `tqecd.boundary_test.test_after_and_before_collapse` | دالة |
| `تقيكد_باونداري_تيست_تيست_كورديناتيس` | `tqecd.boundary_test.test_coordinates` | دالة |
| `تقيكد_باونداري_تيست_تيست_كورديناتيس_ريسيس_خطأ_يف_ينفاليد_كوبيت_مابينج` | `tqecd.boundary_test.test_coordinates_raises_error_if_invalid_qubit_mapping` | دالة |
| `تقيكد_باونداري_تيست_تيست_مانهاتان_ديستانك` | `tqecd.boundary_test.test_manhattan_distance` | دالة |
| `تقيكد_باونداري_تيست_تيست_ميرج` | `tqecd.boundary_test.test_merge` | دالة |
| `تقيكد_باونداري_تيست_تيست_ويث_ميسوريمينت_وفسيت` | `tqecd.boundary_test.test_with_measurement_offset` | دالة |
| `تقيكد_باونداري_تيست_تيست_يملك_انتي_كوموتينج_وبيراتيونس` | `tqecd.boundary_test.test_has_anti_commuting_operations` | دالة |
| `تقيكد_باونداري_مانهاتان_ديستانك` | `tqecd.boundary.manhattan_distance` | دالة |
| `تقيكد_بريديكاتيس_دويس_نوت_يحتوي_بوث_ريسيت_اند_ميسوريمينت` | `tqecd.predicates.does_not_contain_both_reset_and_measurement` | دالة |
| `تقيكد_بريديكاتيس_دويس_نوت_يحتوي_كومبينيد_جاتيس` | `tqecd.predicates.does_not_contain_combined_gates` | دالة |
| `تقيكد_بريديكاتيس_هل_فاليد_ينبوت_سيركويت` | `tqecd.predicates.is_valid_input_circuit` | دالة |
| `تقيكد_طابق_طابق_باونداري_ستابيليزيرس` | `tqecd.match.match_boundary_stabilizers` | دالة |
| `تقيكد_طابق_طابق_ديتيكتورس_فروم_فلوس_شالو` | `tqecd.match.match_detectors_from_flows_shallow` | دالة |
| `تقيكد_طابق_طابق_ديتيكتورس_ويثين_فراجمينت` | `tqecd.match.match_detectors_within_fragment` | دالة |
| `تقيكد_طابق_ماتشيد_ديتيكتور` | `tqecd.match.MatchedDetector` | دالة |
| `تقيكد_طابق_ماتشيد_ديتيكتور_إلى_ينستروكتيون` | `tqecd.match.MatchedDetector.to_instruction` | دالة |
| `تقيكد_طابق_ماتشيد_ديتيكتور_ويث_وقت_كوردينات` | `tqecd.match.MatchedDetector.with_time_coordinate` | دالة |
| `تقيكد_فراجمينت_تيست_تيست_جلب_تابليو` | `tqecd.fragment_test.test_get_tableau` | دالة |
| `تقيكد_فراجمينت_تيست_تيست_فراجمينت_لوب_كريتيون` | `tqecd.fragment_test.test_fragment_loop_creation` | دالة |
| `تقيكد_فراجمينت_تيست_تيست_فراجمينت_لوب_ويث_ريبيتيتيون` | `tqecd.fragment_test.test_fragment_loop_with_repetition` | دالة |
| `تقيكد_فراجمينت_تيست_تيست_فراجمينت_ميسوريمينتس_اند_ريسيتس` | `tqecd.fragment_test.test_fragment_measurements_and_resets` | دالة |
| `تقيكد_فراجمينت_تيست_تيست_قسّم_ستيم_سيركويت_ينتو_فراجمينتس_خطأ_قبل_كرر` | `tqecd.fragment_test.test_split_stim_circuit_into_fragments_error_before_repeat` | دالة |
| `تقيكد_فراجمينت_تيست_تيست_قسّم_ستيم_سيركويت_ينتو_فراجمينتس_سيمبل` | `tqecd.fragment_test.test_split_stim_circuit_into_fragments_simple` | دالة |
| `تقيكد_فراجمينت_تيست_تيست_قسّم_ستيم_سيركويت_ينتو_فراجمينتس_قيك_ريبيتيتيون_كود` | `tqecd.fragment_test.test_split_stim_circuit_into_fragments_qec_repetition_code` | دالة |
| `تقيكد_فراجمينت_تيست_تيست_قسّم_ستيم_سيركويت_ينتو_فراجمينتس_كرر_بلوك` | `tqecd.fragment_test.test_split_stim_circuit_into_fragments_repeat_block` | دالة |
| `تقيكد_فراجمينت_تيست_تيست_كريتيون` | `tqecd.fragment_test.test_creation` | دالة |
| `تقيكد_فراجمينت_تيست_تيست_ميسوريمينت_كوبيتس` | `tqecd.fragment_test.test_measurement_qubits` | دالة |
| `تقيكد_فراجمينت_فراجمينت` | `tqecd.fragment.Fragment` | دالة |
| `تقيكد_فراجمينت_فراجمينت_جلب_تابليو` | `tqecd.fragment.Fragment.get_tableau` | دالة |
| `تقيكد_فراجمينت_فراجمينت_لوب` | `tqecd.fragment.FragmentLoop` | دالة |
| `تقيكد_فراجمينت_فراجمينت_لوب_ويث_ريبيتيتيونس` | `tqecd.fragment.FragmentLoop.with_repetitions` | دالة |
| `تقيكد_فراجمينت_قسّم_ستيم_سيركويت_ينتو_فراجمينتس` | `tqecd.fragment.split_stim_circuit_into_fragments` | دالة |
| `تقيكد_فلو_بويلد_فلوس_فروم_فراجمينتس` | `tqecd.flow.build_flows_from_fragments` | دالة |
| `تقيكد_فلو_تيست_تيست_ريبيتيد_ميسوريمينتس_كيب_أول_وفسيت_اند_وردير` | `tqecd.flow_test.test_repeated_measurements_keep_first_offset_and_order` | دالة |
| `تقيكد_فلو_تيست_تيست_سينجل_كوبيت_باولي_ماسكس` | `tqecd.flow_test.test_single_qubit_pauli_masks` | دالة |
| `تقيكد_فلو_تيست_تيست_كوبينج_فلوس_كريتيس_ينديبيندينت_فلو_ليستس` | `tqecd.flow_test.test_copying_flows_creates_independent_flow_lists` | دالة |
| `تقيكد_فلو_فراجمينت_فلوس` | `tqecd.flow.FragmentFlows` | دالة |
| `تقيكد_فلو_فراجمينت_فلوس_احذف_ديستروكتيون` | `tqecd.flow.FragmentFlows.remove_destruction` | دالة |
| `تقيكد_فلو_فراجمينت_فلوس_احذف_ديستروكتيونس` | `tqecd.flow.FragmentFlows.remove_destructions` | دالة |
| `تقيكد_فلو_فراجمينت_فلوس_احذف_كريتيون` | `tqecd.flow.FragmentFlows.remove_creation` | دالة |
| `تقيكد_فلو_فراجمينت_فلوس_احذف_كريتيونس` | `tqecd.flow.FragmentFlows.remove_creations` | دالة |
| `تقيكد_فلو_فراجمينت_فلوس_تري_ميرج_انتيكوموتينج_فلوس` | `tqecd.flow.FragmentFlows.try_merge_anticommuting_flows` | دالة |
| `تقيكد_فلو_فراجمينت_فلوس_ويثاوت_تريفيال_فلوس` | `tqecd.flow.FragmentFlows.without_trivial_flows` | دالة |
| `تقيكد_فلو_فراجمينت_لوب_فلوس` | `tqecd.flow.FragmentLoopFlows` | دالة |
| `تقيكد_فلو_فراجمينت_لوب_فلوس_احذف_ديستروكتيون` | `tqecd.flow.FragmentLoopFlows.remove_destruction` | دالة |
| `تقيكد_فلو_فراجمينت_لوب_فلوس_احذف_ديستروكتيونس` | `tqecd.flow.FragmentLoopFlows.remove_destructions` | دالة |
| `تقيكد_فلو_فراجمينت_لوب_فلوس_احذف_كريتيون` | `tqecd.flow.FragmentLoopFlows.remove_creation` | دالة |
| `تقيكد_فلو_فراجمينت_لوب_فلوس_احذف_كريتيونس` | `tqecd.flow.FragmentLoopFlows.remove_creations` | دالة |
| `تقيكد_فلو_فراجمينت_لوب_فلوس_تري_ميرج_انتيكوموتينج_فلوس` | `tqecd.flow.FragmentLoopFlows.try_merge_anticommuting_flows` | دالة |
| `تقيكد_كوفير_تيست_تيست_كوموتينج_طابق` | `tqecd.cover_test.test_commuting_match` | دالة |
| `تقيكد_كوفير_تيست_تيست_يكساكت_طابق` | `tqecd.cover_test.test_exact_match` | دالة |
| `تقيكد_كوفير_جد_كوموتينج_كوفير_عند_تارجيت_كوبيتس` | `tqecd.cover.find_commuting_cover_on_target_qubits` | دالة |
| `تقيكد_كوفير_جد_يكساكت_كوفير` | `tqecd.cover.find_exact_cover` | دالة |
| `تقيكد_كونستروكتيون_انوتات_ديتيكتورس_اوتوماتيكالي` | `tqecd.construction.annotate_detectors_automatically` | دالة |
| `تقيكد_كونستروكتيون_كومبيل_فراجمينتس_إلى_سيركويت` | `tqecd.construction.compile_fragments_to_circuit` | دالة |
| `تقيكد_كونستروكتيون_كومبيل_فراجمينتس_إلى_سيركويت_ويث_ديتيكتورس` | `tqecd.construction.compile_fragments_to_circuit_with_detectors` | دالة |
| `تقيكد_ميسوريمينت_تيست_تيست_جلب_ريلاتيف_ميسوريمينت_فهرس` | `tqecd.measurement_test.test_get_relative_measurement_index` | دالة |
| `تقيكد_ميسوريمينت_تيست_تيست_وفسيت_حسب` | `tqecd.measurement_test.test_offset_by` | دالة |
| `تقيكد_ميسوريمينت_تيست_تيست_ينيتياليساتيون` | `tqecd.measurement_test.test_initialisation` | دالة |
| `تقيكد_ميسوريمينت_جلب_ريلاتيف_ميسوريمينت_فهرس` | `tqecd.measurement.get_relative_measurement_index` | دالة |
| `تقيكد_ميسوريمينت_ريلاتيف_ميسوريمينت_لوكاتيون` | `tqecd.measurement.RelativeMeasurementLocation` | دالة |
| `تقيكد_ميسوريمينت_ريلاتيف_ميسوريمينت_لوكاتيون_وفسيت_حسب` | `tqecd.measurement.RelativeMeasurementLocation.offset_by` | دالة |
| `تقيكد_وتيلس_احذف_انوتاتيونس` | `tqecd.utils.remove_annotations` | دالة |
| `تقيكد_وتيلس_احذف_دوبليكات_ديتيكتورس` | `tqecd.utils.remove_duplicate_detectors` | دالة |
| `تقيكد_وتيلس_اطوِ_باولي_سترينجس_عند_مومينت` | `tqecd.utils.collapse_pauli_strings_at_moment` | دالة |
| `تقيكد_وتيلس_باولي_نص_متوسط_كوردس` | `tqecd.utils.pauli_string_mean_coords` | دالة |
| `تقيكد_وتيلس_بوش_كل_ديتيكتورس_إلى_ث_نهاية` | `tqecd.utils.push_all_detectors_to_the_end` | دالة |
| `تقيكد_وتيلس_تكرار_ستيم_سيركويت_حسب_مومينتس` | `tqecd.utils.iter_stim_circuit_by_moments` | دالة |
| `تقيكد_وتيلس_تيست_تيست_اطوِ_باولي_سترينجس_عند_مومينت_فيرتوال_ينستروكتيون` | `tqecd.utils_test.test_collapse_pauli_strings_at_moment_virtual_instruction` | دالة |
| `تقيكد_وتيلس_تيست_تيست_اطوِ_باولي_سترينجس_عند_مومينت_كل_باسيس` | `tqecd.utils_test.test_collapse_pauli_strings_at_moment_all_basis` | دالة |
| `تقيكد_وتيلس_تيست_تيست_تكرار_حسب_مومينت_سينجل_تيك` | `tqecd.utils_test.test_iter_by_moment_single_tick` | دالة |
| `تقيكد_وتيلس_تيست_تيست_تكرار_حسب_مومينت_سينجل_قيك_راوند` | `tqecd.utils_test.test_iter_by_moment_single_qec_round` | دالة |
| `تقيكد_وتيلس_تيست_تيست_تكرار_حسب_مومينت_كرر_بلوك` | `tqecd.utils_test.test_iter_by_moment_repeat_block` | دالة |
| `تقيكد_وتيلس_تيست_تيست_تكرار_حسب_مومينت_يمبتي` | `tqecd.utils_test.test_iter_by_moment_empty` | دالة |
| `تقيكد_وتيلس_ديتيكتور_إلى_تارجيتس_صف` | `tqecd.utils.detector_to_targets_tuple` | دالة |
| `تقيكد_وتيلس_هل_انوتاتيون` | `tqecd.utils.is_annotation` | دالة |
| `تقيكد_وتيلس_هل_ريسيت` | `tqecd.utils.is_reset` | دالة |
| `تقيكد_وتيلس_هل_فيرتوال_مومينت` | `tqecd.utils.is_virtual_moment` | دالة |
| `تقيكد_وتيلس_هل_فيرتوال_ينستروكتيون` | `tqecd.utils.is_virtual_instruction` | دالة |
| `تقيكد_وتيلس_هل_كولابسينج_ينستروكتيون` | `tqecd.utils.is_collapsing_instruction` | دالة |
| `تقيكد_وتيلس_هل_كومبينيد_ميسوريمينت_ريسيت` | `tqecd.utils.is_combined_measurement_reset` | دالة |
| `تقيكد_وتيلس_هل_ميسوريمينت` | `tqecd.utils.is_measurement` | دالة |
| `تقيكد_وتيلس_هل_نويسي_جات` | `tqecd.utils.is_noisy_gate` | دالة |
| `تقيكد_وتيلس_يملك_ريسيت` | `tqecd.utils.has_reset` | دالة |
| `تقيكد_وتيلس_يملك_سيركويت_كرر_بلوك` | `tqecd.utils.has_circuit_repeat_block` | دالة |
| `تقيكد_وتيلس_يملك_فقط_ريسيت_ور_هل_فيرتوال` | `tqecd.utils.has_only_reset_or_is_virtual` | دالة |
| `تقيكد_وتيلس_يملك_فقط_ميسوريمينت_ور_هل_فيرتوال` | `tqecd.utils.has_only_measurement_or_is_virtual` | دالة |
| `تقيكد_وتيلس_يملك_كومبوتاتيون_ينستروكتيون` | `tqecd.utils.has_computation_instruction` | دالة |
| `تقيكد_وتيلس_يملك_كومبينيد_ميسوريمينت_ريسيت` | `tqecd.utils.has_combined_measurement_reset` | دالة |
| `تقيكد_وتيلس_يملك_ميسوريمينت` | `tqecd.utils.has_measurement` | دالة |
| `تقيكد_يكسيبتيونس_TQECD_استثناء` | `tqecd.exceptions.TQECDException` | دالة |
| `تقيكد_يكسيبتيونس_TQECD_وارنينج` | `tqecd.exceptions.TQECDWarning` | دالة |
