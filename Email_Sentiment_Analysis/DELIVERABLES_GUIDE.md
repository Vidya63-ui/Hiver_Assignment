# Deliverables Guide

This guide helps you create the required deliverables for your assignment.

## Required Deliverables

1. **Prompt v1 + results + improved prompt v2**
2. **A short 1-page report** explaining:
   - What failed
   - What was improved
   - How to evaluate prompts systematically

## Step-by-Step Process

### Step 1: Document Prompt v1 and Get Initial Results

1. **Run initial tests**:
   ```bash
   python test_sentiment.py data/small_dataset.csv
   ```
   This generates `results/sentiment_results_small_dataset.json`

2. **Document Prompt v1**:
   - Open `PROMPT_VERSIONS.md`
   - The v1 prompt is already documented (it's the current prompt in `models/sentiment_model.py`)
   - Fill in the "Results Summary" section with your initial results

3. **Evaluate Prompt v1**:
   ```bash
   python evaluate_sentiment.py small_dataset
   ```
   This generates `results/manual_evaluations_small_dataset.json` and `results/improvement_suggestions_small_dataset.json`

### Step 2: Identify What Failed

1. **Review evaluation results**:
   - Check `results/manual_evaluations_small_dataset.json` for errors
   - Review `results/improvement_suggestions_small_dataset.json` for patterns

2. **Document failures in `ASSIGNMENT_REPORT.md`**:
   - Fill in the "What Failed" section
   - Include specific examples from your results
   - Note error patterns (e.g., "Feature requests classified as negative")

### Step 3: Create Improved Prompt v2

1. **Update the prompt** in `models/sentiment_model.py`:
   - Edit the prompt in the `predict()` method (around line 47-69)
   - Address the issues identified in Step 2
   - Common improvements:
     - Add more specific examples
     - Clarify edge cases
     - Improve confidence scoring guidelines
     - Better reasoning requirements

2. **Document Prompt v2**:
   - Update `PROMPT_VERSIONS.md` with your improved prompt
   - Document the changes made
   - Explain why each change was made

### Step 4: Test Prompt v2 and Compare

1. **Re-test with v2**:
   ```bash
   python test_sentiment.py data/small_dataset.csv
   ```

2. **Re-evaluate**:
   ```bash
   python evaluate_sentiment.py small_dataset
   ```

3. **Compare results**:
   - Update `PROMPT_VERSIONS.md` with v2 results
   - Fill in the comparison table
   - Calculate improvement metrics

### Step 5: Complete the 1-Page Report

1. **Fill in `ASSIGNMENT_REPORT.md`**:
   - **What Failed**: Use your evaluation results from Step 2
   - **What Was Improved**: Document your v2 changes and results
   - **How to Evaluate Systematically**: The framework is already provided, customize as needed

2. **Keep it to 1 page**:
   - Be concise
   - Focus on key points
   - Use bullet points and tables
   - Include specific numbers/metrics

### Step 6: Generate Summary (Optional)

Run the helper script to generate a summary:
```bash
python generate_deliverables.py small_dataset
```

This creates `DELIVERABLES_SUMMARY_small_dataset.md` with a quick overview.

## Files to Submit

### Required Files:

1. **`PROMPT_VERSIONS.md`**
   - Contains Prompt v1 (documented)
   - Contains Prompt v2 (to be filled after improvements)
   - Results comparison

2. **`ASSIGNMENT_REPORT.md`**
   - 1-page report (fill in the template)
   - What failed
   - What was improved
   - How to evaluate systematically

3. **Result Files** (for reference):
   - `results/sentiment_results_small_dataset.json` (v1 results)
   - `results/manual_evaluations_small_dataset.json` (evaluations)
   - `results/improvement_suggestions_small_dataset.json` (suggestions)
   - `results/sentiment_results_small_dataset.json` (v2 results - after re-testing)

### Optional Files:

- `DELIVERABLES_SUMMARY_small_dataset.md` (generated summary)
- `models/sentiment_model.py` (to show the actual prompt code)

## Quick Checklist

- [ ] Documented Prompt v1 in `PROMPT_VERSIONS.md`
- [ ] Ran initial tests and saved results
- [ ] Evaluated v1 and identified failures
- [ ] Documented failures in `ASSIGNMENT_REPORT.md`
- [ ] Created improved Prompt v2
- [ ] Documented Prompt v2 in `PROMPT_VERSIONS.md`
- [ ] Re-tested v2 and compared results
- [ ] Completed 1-page report in `ASSIGNMENT_REPORT.md`
- [ ] Verified report is concise (1 page)

## Tips

1. **Start with small dataset**: Use `small_dataset.csv` (12 emails) for quick iterations
2. **Be specific**: Include concrete examples in your report
3. **Quantify improvements**: Use numbers (accuracy %, error counts)
4. **Focus on patterns**: Don't just list individual errors, identify patterns
5. **Keep it concise**: The report should be 1 page - be selective about what to include

## Example Workflow Timeline

1. **Day 1**: Run v1 tests, evaluate, document failures
2. **Day 2**: Create v2, test, compare results
3. **Day 3**: Complete report, review, finalize

Good luck with your assignment!

