# Supervised learning demonstration

- Input: `HRV_data_release/HRV_data/dataset_final.csv`
- Source SHA-256: `60454988ea9e35c440990c135352a4855cccd5487a31b49a33085fdbde543392`
- Records: **402**
- Evaluation: randomized target-quantile-stratified regression and class-stratified classification, 5 folds
- Models: fixed defaults, except fixed class_weight=balanced for LR/RF/SVM classifiers; no HPO
- Predictive transformations are learned only within training folds
- Metrics summarized as held-out fold mean ± SD; OOF error summaries retained separately

## Regression (non-HRV → HRV)

target             model  n_oof     mae  mae_fold_std    rmse  rmse_fold_std      r2  r2_fold_std  mae_pooled_oof  rmse_pooled_oof  r2_pooled_oof
  SDNN             Dummy    402 61.7509        1.5207 78.1761         3.5695 -0.0004       0.0006         61.7464          78.2320        -0.0001
  SDNN Linear Regression    402 59.7530        2.3438 74.5002         3.6319  0.0900       0.0634         59.7575          74.5743         0.0912
  SDNN     Random Forest    402 60.9418        2.9849 77.7455         6.2842  0.0100       0.1024         60.9374          77.9385         0.0074
  SDNN               SVM    402 61.2221        1.5372 77.4157         3.5320  0.0190       0.0074         61.2181          77.4717         0.0192
  SDNN               KNN    402 61.5719        3.3572 77.3513         5.2308  0.0182       0.1064         61.5855          77.5033         0.0184
 RMSSD             Dummy    402  5.4391        0.3384  7.5914         1.4041 -0.0026       0.0020          5.4380           7.6895        -0.0009
 RMSSD Linear Regression    402  5.3964        0.3087  7.5952         1.3679 -0.0053       0.0322          5.3956           7.6883        -0.0006
 RMSSD     Random Forest    402  5.8655        0.4225  8.1171         1.2357 -0.1600       0.1116          5.8645           8.1878        -0.1348
 RMSSD               SVM    402  5.4186        0.3680  7.6288         1.4401 -0.0116       0.0226          5.4174           7.7316        -0.0119
 RMSSD               KNN    402  6.0615        0.2030  8.2856         1.0842 -0.2166       0.1343          6.0613           8.3383        -0.1769

## Classification (HRV → physiological categories)

        task               model  n_oof  positive_n  positive_pct  positive_predicted_n  balanced_accuracy  balanced_accuracy_fold_std  f1_positive  f1_positive_fold_std  roc_auc  roc_auc_fold_std  average_precision  average_precision_fold_std  balanced_accuracy_pooled_oof  f1_positive_pooled_oof
     Obesity               Dummy    402         150       37.3134                     0             0.5000                      0.0000       0.0000                0.0000   0.5000            0.0000             0.3731                      0.0025                        0.5000                  0.0000
     Obesity Logistic Regression    402         150       37.3134                   196             0.4779                      0.0338       0.3962                0.0493   0.4946            0.0337             0.4160                      0.0556                        0.4780                  0.3988
     Obesity       Random Forest    402         150       37.3134                    84             0.4718                      0.0390       0.2177                0.0700   0.4458            0.0366             0.3661                      0.0255                        0.4716                  0.2222
     Obesity                 SVM    402         150       37.3134                   157             0.4704                      0.0463       0.3445                0.0567   0.4497            0.0352             0.4027                      0.0430                        0.4703                  0.3453
     Obesity                 KNN    402         150       37.3134                   107             0.4526                      0.0445       0.2388                0.0774   0.4579            0.0488             0.3655                      0.0228                        0.4525                  0.2412
Elevated SBP               Dummy    402         104       25.8706                     0             0.5000                      0.0000       0.0000                0.0000   0.5000            0.0000             0.2587                      0.0051                        0.5000                  0.0000
Elevated SBP Logistic Regression    402         104       25.8706                   188             0.4699                      0.0333       0.3004                0.0385   0.4827            0.0574             0.3216                      0.0758                        0.4699                  0.3014
Elevated SBP       Random Forest    402         104       25.8706                    30             0.5338                      0.0111       0.1929                0.0331   0.5368            0.0670             0.3289                      0.0633                        0.5340                  0.1940
Elevated SBP                 SVM    402         104       25.8706                   171             0.4782                      0.0362       0.2903                0.0702   0.4948            0.0444             0.3116                      0.0505                        0.4790                  0.2982
Elevated SBP                 KNN    402         104       25.8706                    35             0.5127                      0.0354       0.1551                0.0831   0.4934            0.0330             0.2824                      0.0197                        0.5126                  0.1583
Elevated DBP               Dummy    402          48       11.9403                     0             0.5000                      0.0000       0.0000                0.0000   0.5000            0.0000             0.1194                      0.0063                        0.5000                  0.0000
Elevated DBP Logistic Regression    402          48       11.9403                   187             0.5700                      0.0746       0.2338                0.0500   0.5946            0.1454             0.2061                      0.1119                        0.5671                  0.2383
Elevated DBP       Random Forest    402          48       11.9403                     6             0.5269                      0.0284       0.1067                0.0983   0.5279            0.1256             0.2277                      0.0772                        0.5270                  0.1111
Elevated DBP                 SVM    402          48       11.9403                   140             0.5405                      0.0674       0.2145                0.0586   0.5566            0.0816             0.2139                      0.0728                        0.5388                  0.2128
Elevated DBP                 KNN    402          48       11.9403                     8             0.5241                      0.0297       0.1041                0.0965   0.4796            0.0940             0.1758                      0.0552                        0.5242                  0.1071

## Notes

- Target quantiles are used only to assign regression folds, never as predictors.
- ROC-AUC and average precision are evaluated and averaged across individual folds; no pooled-score ROC/AP.
- Dummy is unweighted. Logistic Regression, Random Forest and SVM receive training-derived balanced class weights.
- All five tasks are reported, even if they do not outperform the baseline.
- No HPO, oversampling, creation of artificial source records, or source-record exclusions.