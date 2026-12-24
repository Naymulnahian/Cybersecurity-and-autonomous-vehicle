# Original Colab results: aiMotive EU traffic-sign baseline

These are the original saved graphs and CSV files retrieved from the earlier `aimotive-eu-sample` Drive run. They have not been regenerated, retouched, or replaced with results from another experiment. The folder name contains “sample,” but the saved preprocessing settings record `sample: false`.

The run completed 30 epochs. The saved training progress selected the epoch-13 checkpoint using validation. Evaluation used the earlier four-class aiMotive detector without the defense stack. These are not results from retraining the subsequently audited notebooks, and they do not reproduce the complete Dual-FoV paper benchmark.

## Held-out test results

| Metric | Original CSV value, rounded |
|---|---:|
| Precision | 19.99% |
| Recall | 7.89% |
| Mean per-class F1 | 11.01% |
| mAP50 | 13.15% |
| mAP50–95 | 7.13% |

The earlier Colab evaluation log reports 4,989 test images. The original per-class CSV contains 5,477 labeled objects: 160 stop signs, 2,675 give-way signs, 2,624 pedestrian-crossing signs, and 18 speed-limit-30 signs. The speed-limit test support is small.

- [Original overall test metrics](test_metrics_percent.csv)
- [Original per-class test metrics](test_per_class.csv)
- [Original 30-epoch training and validation history](results.csv)
- [Saved training progress and selected checkpoint path](training_progress.json)
- [Original preprocessing settings](preprocessing_settings.json)
- [Source identifiers, original sizes, and downloaded-file SHA-256 values](source_manifest.json)

## Training losses

These curves show the training objectives for box regression, class prediction, and distribution focal loss. Decreasing training loss alone does not establish strong held-out performance or adversarial robustness. Per-epoch validation metrics are in `results.csv`; they are not test-set measurements. Its time counter can restart across resumed sessions.

![Original YOLOv8m training loss graph](training_loss.png)

## Precision–recall curve

The graph summarizes the tradeoff between precision and recall as the confidence threshold changes. Its legend reports AP at IoU 0.5, and the overall value rounds to 0.132. That corresponds to the CSV's 13.15% mAP50, not the stricter mAP50–95 metric.

![Original test precision–recall curve](BoxPR_curve.png)

## F1 versus confidence

This graph shows how the balance between precision and recall changes with the prediction-confidence threshold. A threshold chosen from this graph uses test-set information; choose deployment thresholds on validation data instead.

![Original test F1 confidence curve](BoxF1_curve.png)

## Precision and recall versus confidence

These graphs show the separate precision and recall tradeoffs. Rejecting more predictions can increase precision while reducing the number of signs found.

![Original test precision confidence curve](BoxP_curve.png)

![Original test recall confidence curve](BoxR_curve.png)

## Confusion matrices

The count matrix shows class confusions and unmatched predictions or ground-truth signs. The normalized version makes relative patterns easier to compare. They describe detector errors, not proof of an attack or an attack detector's performance.

![Original test confusion matrix](confusion_matrix.png)

![Original normalized test confusion matrix](confusion_matrix_normalized.png)

## Interpretation and scope

The detector currently misses many signs, and stop and speed-limit-30 signs have zero reported AP. This provides a baseline to diagnose, not evidence that a security defense is effective. Check projected label quality, sign sizes after resizing, background balance, and class support before interpreting future attack-induced failures.

This upload includes result graphs and small run records. It does not include model weights, source road images, or complete per-image prediction records. The saved checkpoint paths identify files retained on Drive. The source manifest records stable Drive links for provenance; access still depends on Drive permissions.
