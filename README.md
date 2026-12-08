---
title: Reply Coverage Checker
sdk: docker
app_port: 7860
---
## Introduction
Does a draft reply address everything the homeowner asked? Enter a question and a reply to get a coverage prediction.

## Usage
Choose an example, edit either field, and select **Check reply**. Try the two suitcase drafts in order. Adding the luggage tag changes the prediction from partially answered to fully answered. The paint example shows a mistake. Each result includes the full-answer score and processing time on the current machine. Scores above 0.60 receive the full label. The score is uncalibrated.

To run the app on any computer with Docker, open a terminal in this folder:
```sh
docker build -t reply-coverage .
docker run --rm -p 7860:7860 reply-coverage
```
Open http://localhost:7860. The initial build downloads the pinned MiniLM encoder.

## Documentation
MiniLM represents the question, reply and smaller pieces of each. One classifier scores how the reply covers each request. A second learns to rank complete drafts above incomplete ones. The app averages their scores. The selected model reached 0.791 macro-F1 on 24 synthetic validation drafts, prompting a final test with fresh questions.

| Approach | Macro-F1 on 8 real test items | Practical consideration |
|---|---:|---|
| Khurram Shafique, MPNet + neural classifier | 0.873 | Requires MPNet and a trained network |
| Chaima Zaghouani, TF-IDF + logistic regression | 0.667 | Small CPU model that was easy to reproduce |
| Final MiniLM ranking and clause model | 0.273 | Runs on CPU with local weights and no paid API |

The final model was selected to test draft revisions on synthetic development data. Khurram's entry led the competition. See the [dataset card](DATASET.md), [model card](MODEL.md), and [full leaderboard](results/leaderboard.csv).

The app runs through server.py, local_app.py and reply_predictor.py. The encoder loader is in coverage_model.py. Fitted parameters are in results/. The executed notebook records training, predictions and errors. Original labeled splits and attribution are in data/. Synthetic drafts are in synthetic_coverage.csv and the notebook.

## Contributions
Jayden Farrell hosted the competition, directed model development, tested the demo and evaluated its usefulness. Classmates supplied annotations and competition entries. Chaima Zaghouani's TF-IDF settings informed the first prototype. The final system uses the sentence-transformers MiniLM encoder. ChatGPT/Codex assisted with planning, coding, synthetic cases, analysis and documentation.

## Limitations
The model correctly identified 37 of 40 incomplete replies but only 4 of 20 complete replies in a fresh synthetic evaluation. Some real labels were disputed. On the heater-breaker question, 21 of 23 runs missed the reference label and usable human votes split 2–2. Use this as a classroom prototype. It cannot establish whether a repair is safe or technically correct.
