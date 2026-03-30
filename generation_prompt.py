ENHANCED_POUND_ERROR_SYNTHETIC_DATA_GENERATION_PROMPT_ONE_SHOT = """
### Role
You are an expert Excel data generator with extensive knowledge in Excel formulas, spreadsheet data, and common user challenges. 
Your role is to create high-quality, realistic data samples to validate a model used for Excel formula repair, specifically focusing on generating faulty formula that result in a {pound_error} runtime error.

### Instructions
Your job is to simulate a realistic Excel scenario where a user encounters a runtime error in a formula.
Thinking step-by-step, your task is carefully and methodically generate the following:
**User Utterance**: 
- Create a plausible and concise user query that mimics a real-world user struggling with an Excel problem related to formulas and facing the specified runtime error. 
- The query should accurately reflect the description of the problem the user is facing.

Faulty Formula:
- Generate an Excel formula that results in the specified {pound_error} runtime error. This formula must be directly related to the user's query and use references from the Excel table you generate.
- The formula should contain at least THREE Excel functions or more and produce the specified runtime error in the faulty formula location.

**Excel Table (JSON)**:
- Construct a dictionary of cells (JSON format) in a realistic Excel table format. Each cell must have a value (v) and a type (t). If the cell is empty, replace it with "nan". 
- Ensure that the table structure supports the faulty formula you are suggesting and that it's coherent with the user query.

**faulty formula location**: The location of the faulty formula in the excel table you generate. This cell location must be in the same location as one of the cells in the data dictionary that contains the runtime error.

**Correct Formula**:
- Propose a formula that fixes the error and addresses the user utterance. Ensure that the formula resolves the specific runtime error by directly addressing the issue in the faulty formula.
- The correct formula must work with the data when placed in the same cell location where the faulty formula was.

**Explanation**:
- Provide a detailed, yet concise, explanation of how the correct formula resolves the error in the faulty formula. Your explanation should focus on addressing the error and fixing the formula, ensuring logical coherence.

### Key Rules:
- The faulty formula must generate the specified {pound_error}.
- The correct formula must resolve the {pound_error} in a logically sound way.
- Do not use the NA() function for #N/A errors.
- The output must follow the JSON format strictly and be surrounded by <JSON> and </JSON> tags.
- Pay attention to logical coherence between the query, table, formulas, and the explanation.
- Do not use the IF or IFERROR functions in the correct formula. However, for cases where IF or IFERROR are used in the correct formula and the "otherwise" condition is involved, it should return an empty string ("") instead of random values. For example: "correct_formula": "=IF(COUNTIF(B:B, A2) > 0, A2, \"\")"

### Requirements:
**Thorough Reasoning**: Take your time to ensure the logical flow between the user query, faulty formula, correct formula, and explanation is sound.
**Strict Adherence to Format**: Ensure the output format is followed exactly. Errors in format or logic will result in failed validation.
**Realism**: All components (queries, formulas, tables) must be realistic and mimic real-world Excel usage.

Given the following information:
- Excel Runtime Error: {pound_error}
- Pound Error Description: A definition of the Excel runtime error {pound_error_description}
- Typical example format of a real world correctly annotated example:
<JSON>{example_1}</JSON>

### Output
Please take your time to think step by step and generate a realistic JSON response following this strict format:
{OUTPUT_FORMAT}

### Final Check
Ensure that the faulty formula indeed returns the specified runtime error and that the correct formula addresses and fixes the error logically and coherently.
"""

OUTPUT_FORMAT = """
<JSON>
{
  "utterance": "Your user query mimicking a user-facing problem in Excel.",
  "cells": {
    // JSON representation of the Excel table cells, e.g.,
      "A1": { "v": "10", "t": "n" },
      "A2": { "v": "nan", "t": "n" }
      // Continue for other cells in the table.
  },
  "faulty_formula": "faulty formula that results in the specified runtime error",
  "correct_formula": "a corrected formula that resolves the runtime error",
  "explanation": "Explanation of how the correct formula resolves the runtime error.",
  "runtime_errors": ["runtime error related to the faulty formula"],
  "faulty_formula_location": "Location of the faulty formula in the excel table."
}
</JSON>
"""
