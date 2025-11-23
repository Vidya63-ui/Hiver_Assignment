# Sentiment Analysis Prompt Evaluation Report

**Assignment**: Evaluating LLM Prompts for Sentiment Analysis in Hiver Analytics and Automations

---

## Executive Summary

This report evaluates a sentiment analysis prompt for customer support emails, focusing on consistency and debuggability. The evaluation tested the prompt on [12/60] customer support emails, identified key failure modes, implemented improvements, and established a systematic evaluation framework.

---

## What Failed (Prompt v1 Issues)

### 1. **Inconsistent Sentiment Classification**
- **Issue**: [Describe specific inconsistencies observed]
  - Example: [Provide concrete example from results]
- **Impact**: [Explain why this matters for Hiver's use case]

### 2. **Edge Case Misclassification**
- **Issue**: [Describe edge cases that were misclassified]
  - Example: [Feature requests classified as negative instead of neutral]
  - Example: [Polite complaints classified as neutral instead of negative]
- **Impact**: [Explain business impact]

### 3. **Confidence Score Calibration**
- **Issue**: [Describe confidence scoring problems]
  - Example: [High confidence on incorrect predictions]
  - Example: [Low confidence on clear-cut cases]
- **Impact**: [Explain why this affects trust in the system]

### 4. **Reasoning Quality**
- **Issue**: [Describe problems with reasoning explanations]
  - Example: [Vague or unhelpful reasoning]
  - Example: [Reasoning doesn't match the sentiment]
- **Impact**: [Explain why this hurts debuggability]

### 5. **Specific Error Patterns**
- **Pattern 1**: [Describe error pattern, e.g., "Feature requests → Negative"]
  - Frequency: [X out of Y cases]
- **Pattern 2**: [Describe another pattern]
  - Frequency: [X out of Y cases]

**Overall Accuracy (v1)**: [X]% ([Y] correct out of [Z] total)

---

## What Was Improved (Prompt v2 Changes)

### 1. **Enhanced Sentiment Criteria**
- **Change**: [Describe specific improvement]
  - Before: [Brief description]
  - After: [Brief description]
- **Result**: [Quantify improvement if possible]

### 2. **Better Edge Case Handling**
- **Change**: [Describe how edge cases are now handled]
  - Example: [How feature requests are now classified]
- **Result**: [Show improvement in accuracy for edge cases]

### 3. **Improved Confidence Guidelines**
- **Change**: [Describe confidence scoring improvements]
- **Result**: [Show better calibration]

### 4. **Clearer Reasoning Requirements**
- **Change**: [Describe reasoning improvements]
- **Result**: [Show improvement in reasoning quality]

### 5. **Specific Examples Added**
- **Change**: [Describe examples added to prompt]
- **Result**: [Show reduction in specific error types]

**Overall Accuracy (v2)**: [X]% ([Y] correct out of [Z] total)
**Improvement**: [+X%] increase in accuracy

---

## How to Evaluate Prompts Systematically

### 1. **Structured Testing Framework**

#### Phase 1: Initial Testing
- Run prompt on representative dataset (small_dataset: 12 emails)
- Capture all outputs: sentiment, confidence, reasoning
- Save results for comparison: `results/sentiment_results_{dataset}.json`

#### Phase 2: Manual Evaluation
- Review each prediction individually
- Mark correct/incorrect with ground truth
- Document specific failure modes
- Save evaluations: `results/manual_evaluations_{dataset}.json`

#### Phase 3: Pattern Analysis
- Identify common error patterns
- Categorize failures by type (e.g., edge cases, confidence issues)
- Generate improvement suggestions: `results/improvement_suggestions_{dataset}.json`

### 2. **Key Metrics to Track**

| Metric | Purpose | Target |
|--------|---------|--------|
| **Overall Accuracy** | General performance | >80% |
| **Per-Sentiment Accuracy** | Category-specific performance | >75% each |
| **Confidence Calibration** | Trustworthiness of scores | High confidence = high accuracy |
| **Consistency** | Same input → same output | 100% |
| **Reasoning Quality** | Debuggability | Clear, accurate explanations |

### 3. **Evaluation Checklist**

- [ ] **Coverage**: Test on diverse email types (complaints, requests, bugs, etc.)
- [ ] **Edge Cases**: Include ambiguous cases (polite complaints, frustrated requests)
- [ ] **Consistency**: Run same email multiple times to check consistency
- [ ] **Confidence**: Verify high-confidence predictions are correct
- [ ] **Reasoning**: Ensure reasoning explains the sentiment choice
- [ ] **Error Analysis**: Categorize all errors by type
- [ ] **Baseline Comparison**: Compare v1 vs v2 on same dataset

### 4. **Systematic Improvement Process**

1. **Identify**: Use evaluation results to find failure patterns
2. **Hypothesize**: Determine root cause (e.g., unclear criteria, missing examples)
3. **Modify**: Update prompt with specific improvements
4. **Test**: Re-run on same dataset to measure improvement
5. **Validate**: Test on larger dataset to ensure generalization
6. **Document**: Record changes and results for future reference

### 5. **Tools and Scripts**

- `test_sentiment.py`: Automated testing on datasets
- `evaluate_sentiment.py`: Manual evaluation interface
- `analyze_results.py`: Statistical analysis and reporting
- Result files: JSON format for easy comparison and tracking

### 6. **Best Practices**

- **Start Small**: Begin with small dataset for quick iterations
- **Document Everything**: Save all results and evaluations
- **Compare Systematically**: Use same dataset for v1 vs v2 comparison
- **Focus on Patterns**: Don't just fix individual errors, address patterns
- **Measure Impact**: Quantify improvements, not just describe them
- **Test Generalization**: Validate on larger, diverse dataset

---

## Conclusion

The systematic evaluation process revealed [X] key failure modes in the initial prompt, leading to [Y] specific improvements that increased accuracy by [Z]%. The established framework provides a repeatable process for evaluating and improving LLM prompts for sentiment analysis in production systems.

**Key Takeaway**: [One sentence summarizing the most important lesson learned]

---

## Appendix: Files and Results

- Prompt v1: `models/sentiment_model.py` (initial version)
- Prompt v2: `models/sentiment_model.py` (improved version)
- Results v1: `results/sentiment_results_{dataset}.json`
- Results v2: `results/sentiment_results_{dataset}.json`
- Evaluations: `results/manual_evaluations_{dataset}.json`
- Suggestions: `results/improvement_suggestions_{dataset}.json`

