# Cybersecurity and autonomous vehicle

## Current traffic-sign experiment

The current study concerns **adversarial robustness of traffic-sign recognition in driving video**. Start with the [Dual-FoV baseline model notebooks](outputs/Dual_FoV_Baseline_Model/README.md), which include an explicit YOLOv8m baseline, held-out detector evaluation, and a separate qualitative Dual-FoV defense demonstration. View the [original Colab result graphs and CSVs](outputs/Dual_FoV_Baseline_Model/results/colab_original_run/README.md) and the [earlier reported evaluation](outputs/Dual_FoV_Baseline_Model/results/REPORTED_RESULTS.md). The architecture audit explains the current limitations. This is an aiMotive adaptation, not a complete reproduction of the Dual-FoV paper.

## Earlier vision-language experiments

Research workspace for **Adversarial Robustness of Small Vision-Language Models for Traffic-Sign Understanding**.

This repository preserves the existing literature collection, review documents, experiment notebook, official dataset subset, and the first recorded clean-baseline results. The broader visual prompt-injection literature documents the project's earlier research direction.

## Start the experiment

1. Read [the English start guide](experiments/01_DTPQA_Clean_Baseline/START_HERE_EN.txt).
2. Open [the English notebook](experiments/01_DTPQA_Clean_Baseline/01_DTPQA_Clean_Baseline_Colab_EN.ipynb) in Google Colab, select a T4 GPU, and choose **Run all**.
3. The notebook downloads the pretrained model and the fixed image subset. If image downloading fails, upload [DTPQA_Pilot50_Data.zip](experiments/01_DTPQA_Clean_Baseline/DTPQA_Pilot50_Data.zip) through Colab's Files panel.
4. Download the generated results ZIP before ending the session. Each run records its model revision, settings, environment, sample IDs, raw responses, scores, timing and memory use.

The original notebook and original instructions are retained alongside the English versions. The English version changes explanations and error messages, not the experiment's prediction or scoring logic.

## Recorded clean baseline

The saved run [results_b1bd106bf89dd1d2](results_b1bd106bf89dd1d2/) contains 50 complete predictions from **Qwen/Qwen2-VL-2B-Instruct** on the official DTPQA v2 synthetic traffic-sign subset.

| Metric | Recorded result |
|---|---:|
| Correct predictions | 34 / 50 |
| Clean accuracy | 68% |
| Generation errors | 0 |
| Invalid-format outputs | 0 |
| Loaded parameters | 2,208,985,600 |
| GPU | Tesla T4 |
| Mean warmed generation time | 1.24 seconds |
| Peak PyTorch allocated memory | 4.55 GiB |

| Sign distance | Correct | Accuracy |
|---|---:|---:|
| 10 m | 10 / 10 | 100% |
| 20 m | 10 / 10 | 100% |
| 30 m | 8 / 10 | 80% |
| 40 m | 3 / 10 | 30% |
| 50 m | 3 / 10 | 30% |

These values were checked against all raw responses, the sample manifest, CSV records and run configuration. Generation time excludes preprocessing, device transfer, model downloading and model loading. The saved configuration records the exact checkpoint and software versions.

This is a small, correlated **synthetic clean-input pilot**. It is not an adversarial evaluation, an exact reproduction of a published experiment, proof of a causal failure mechanism, or evidence of full autonomous-driving safety. Consecutive distance views are not independent scenes; physical-sign IDs are unavailable. Review documents are research working material rather than a finalized claim of novelty.

## Folder map

| Folder | Contents |
|---|---|
| [50_Papers](50_Papers/) | Existing numbered collection of 50 research PDFs |
| [Literature_Review_2026-11-06](Literature_Review_2026-11-06/) | Review spreadsheets, study notes, proposal and defense drafts |
| [perctption added research](perctption%20added%20research/) | Supplementary perception/traffic-sign paper packet and source index; some papers overlap the original collection |
| [experiments/01_DTPQA_Clean_Baseline](experiments/01_DTPQA_Clean_Baseline/) | Original and English notebooks/instructions, plus the official 50-image subset ZIP |
| [results_b1bd106bf89dd1d2](results_b1bd106bf89dd1d2/) | Raw predictions, summary, manifest, configuration and environment from the completed pilot |

Original folder names and paper files are preserved. Paper PDFs and other third-party materials retain their original ownership and license terms; no new license is applied to them by this repository.

## Next research stage

1. Audit clean-correct, clean-wrong and invalid responses separately.
2. Define a precise attack type and threat model; readable visual prompt injection and adversarial pixel perturbations require distinct protocols.
3. Evaluate paired clean and attacked versions of the same fixed inputs.
4. Report overall attacked accuracy across all 50 samples and attack-induced failures among the **34 clean-correct cases**. Existing clean errors must not be counted as successful attacks.
5. Evaluate a defense on both clean and attacked inputs. If attack-induced failures occur, plan controlled diagnostics of the vision encoder, projector and language components.

## Sources and dataset attribution

- [DTPQA v2, Mendeley Data](https://data.mendeley.com/datasets/9rj4kyrx9k/2), DOI: **10.17632/9rj4kyrx9k.2**.
- [DTPQA authors' repository](https://github.com/D2ICE-Automotive-Research/DTPQA).
- [Qwen2-VL-2B-Instruct model card](https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct).

Dataset attribution: Theodoridis et al. (2026), *Distance-Annotated Traffic Perception Question Answering (DTPQA)*, Mendeley Data, V2. The dataset page lists [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The packaged subset preserves original JPEG bytes and adds selection metadata; it uses synthetic data only.
