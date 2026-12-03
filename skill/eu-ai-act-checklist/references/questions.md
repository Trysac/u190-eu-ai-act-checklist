# Question flow

Ask these in order, one short group at a time. Each answer maps to a key of the answers JSON used
by `scripts/assess.py`. Do not guess an answer; if the user does not know, record it as an open
point in the report.

1. Role. "Do you place this AI system on the market or put it into service under your own name
   (provider), or do you use a system built by someone else (deployer)?" -> `role`:
   `provider` | `deployer` (required).
2. Prohibited practices. Read the Art. 5(1) practices to the user (points a to h, plus ba and bb
   in force from 2026-12-02) and ask which, if any, the system performs. -> `art5`: list of
   `a`..`h`, `ba`, `bb`. Leave empty when none apply. Any value ends the assessment: the practice
   is prohibited.
3. Annex I. "Is the system a safety component of a product covered by the Union harmonisation
   legislation in Annex I, or is it such a product?" -> `annex_i_safety_component`: true/false.
4. Annex III. "Does the system fall in one of these areas: biometrics, critical infrastructure,
   education, employment, essential services, law enforcement, migration, justice and democracy?"
   -> `annex_iii_area`: one of `biometrics`, `critical_infrastructure`, `education`,
   `employment`, `essential_services`, `law_enforcement`, `migration`, `justice_democracy`; omit
   when none.
5. Art. 6(3) exception (ask only when Annex III applies). "Does the provider document that the
   system poses no significant risk, for example because it performs a narrow procedural task?"
   -> `art6_3_exception`: true/false. This is a legal judgement: record the user's answer and
   flag it for counsel.
6. Profiling (ask only when Annex III applies). "Does the system profile natural persons?"
   -> `profiling`: true/false. Profiling removes the Art. 6(3) exception.
7. Transparency, provider role: `interacts_with_persons` (talks directly to people) and
   `generates_synthetic_content` (generates audio, image, video or text).
8. Transparency, deployer role: `emotion_or_biometric_categorisation` (emotion recognition or
   biometric categorisation of people) and `deepfake` (publishes deep fake content).
9. GPAI, provider role: `gpai` (the system is or is built on a general-purpose AI model that the
   user places on the market).

Omitted booleans default to false. Unknown keys are rejected by the script.
