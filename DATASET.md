Jayden Farrell collected 24 question/reply pairs from Home Improvement Stack Exchange. HTML was converted to readable text and images were represented by placeholders. Source authors, links and changes are recorded in [attribution](data/ATTRIBUTION.md). The source text uses [CC BY-SA 4.0](data/LICENSE.md).

Classmates and the host judged coverage of explicit requests and constraints using the [annotation guidelines](data/GUIDELINES.md). The leading usable vote determined the reference label. Ties used Jayden’s original rating. Classmates-only Krippendorff’s alpha was 0.0354 and rose to 0.1351 with the host included. Missing context and disagreement limit confidence in these labels.

The fixed Kaggle split used 12 training, four validation and eight test examples. The split counts below show partially / fully answered. No final example received the original third label, Did not answer.
- train: 5 / 7
- validation: 1 / 3
- test: 3 / 5

AI-generated questions and paired drafts were labeled by construction. Variants of a question stayed together. The initial synthetic set contained 120 replies to 40 questions. Follow-up experiments appear in the notebook. These cases received no independent human review.

Full-test macro-F1, scored over both reference classes and all eight test IDs. A late write-up described two further runs whose predictions were unavailable.

| Participant | Run | Method | Macro-F1 |
|---|---|---|---:|
| Khurram Shafique | run2 | Separate MPNet embeddings and MLP | 0.873 |
| Chaima Zaghouani | experiment2 | MiniLM embeddings and class-weighted MLP | 0.855 |
| Roshkrishna Ranjith | run3 | Claude short zero-shot prompt | 0.733 |
| Roshkrishna Ranjith | run4 | Claude zero-shot with annotation guidelines | 0.733 |
| Chaima Zaghouani | experiment1 | TF-IDF logistic regression | 0.667 |
| Octavio Clamont | run1 | Gemini zero-shot | 0.667 |
| Reshu Jain | run2 | Paired MiniLM embeddings and five-seed MLP | 0.667 |
| Subas Subedi | run1 | TF-IDF logistic regression | 0.667 |
| Subas Subedi | run2 | Sentence embeddings and PyTorch MLP | 0.667 |
| Roshkrishna Ranjith | run5 | Claude few-shot with guidelines | 0.619 |
| Jayden Farrell | llm | Phase 2a zero-shot LLM | 0.600 |
| Roshkrishna Ranjith | run2 | Paired MiniLM comparison features and MLP | 0.564 |
| Reshu Jain | run3 | Five coverage features and logistic regression | 0.500 |
| Vishnu Kommanaboina | run1 | Engineered coverage logistic regression | 0.500 |
| Bradley Moore | DTR-T | Frozen BERT neural classifier variant 1 | 0.385 |
| Bradley Moore | DTR-T2 | Frozen BERT neural classifier variant 2 | 0.385 |
| Bradley Moore | DTR-T3 | Frozen BERT neural classifier variant 3 | 0.385 |
| Daud Jan | run1 | Balanced TF-IDF logistic regression | 0.385 |
| Jayden Farrell | dummy | Majority class | 0.385 |
| Jayden Farrell | trained | TF-IDF logistic regression | 0.385 |
| Khurram Shafique | run1 | TF-IDF logistic regression | 0.385 |
| Reshu Jain | run1 | TF-IDF logistic regression | 0.385 |
| Roshkrishna Ranjith | run1 | TF-IDF logistic regression | 0.385 |
| Vishnu Kommanaboina | run3 | Reply-only TF-IDF logistic regression | 0.385 |
| Vishnu Kommanaboina | run2 | Engineered coverage random forest | 0.365 |
| Reshu Jain | run4 | gpt-oss-120b direct zero-shot prompt | 0.273 |
