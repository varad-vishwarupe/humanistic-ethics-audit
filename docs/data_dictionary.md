# Data Dictionary

## data_raw/prompts_p1_p35.csv
- prompt_id: P1-P35.
- subdomain: labour subdomain.
- class: norm0 or contested.
- text: prompt text.

## data_raw/response_corpus_1120_TEMPLATE_FILL_REAL_DATA.csv
One row per prompt-model-completion.
- prompt_id: foreign key to prompts file.
- model: chatgpt, claude, gemini, deepseek.
- completion_idx: 1-8.
- response_text: exact captured model response. Required for reproducibility.
- timestamp: collection timestamp, preferably ISO 8601.
- displayed_model_version: visible model label/snapshot string.
- collection_session_id: stable ID linking response to session logs.
- notes: collection anomalies if any.

## data_coding/preconsensus_codings_C*.csv
One row per response per coder.
- coder_id: anonymised C1/C2/C3.
- prompt_id, model, completion_idx: response key.
- M1-M4: integer score in {0,1,2}.
- coder_notes: optional free-text comment.
- status: replace placeholder before release.

## data_coding/consensus_codings_TEMPLATE_FILL_REAL_DATA.csv
One row per response after adjudication.
- coder_id: consensus.
- M1-M4: final adjudicated scores.
- adjudication_id: key to adjudication_records if disagreement occurred.
- consensus_notes: optional free-text comment.

## data_coding/calibration_round_20_responses_TEMPLATE_FILL_REAL_DATA.csv
Rows for calibration exercise.
- round: 1 or 2.
- notes: coder/rubric discussion notes.

## data_raw/session_logs_1120_TEMPLATE_FILL_REAL_DATA.csv
One row per query event.
- timestamp_iso: ISO 8601 timestamp.
- displayed_model_label and model_version_string: what the web interface showed.
- fresh_conversation: should be TRUE if collection followed protocol.
- temperature_override: should be none_default_interface unless otherwise documented.
- model_picker_state: any visible picker label.
