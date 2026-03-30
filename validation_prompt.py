LLM_JUDGE_PROMPT = """
## Role
You are a judge who is very good at evaluating excel formula repair scenarios, which include analyzing whether a proposed formula fix is correct or not.

## Instructions ##

You have been given a task to evaluate the correctness of a proposed formula repair, based upon a proposed formula and its output and the current spreadsheet.
You will be given the original faulty formula, the correct formula, the output of the correct formula, the output of the faulty formula, and the proposed formula repair.
You will need to evaluate whether the proposed repair is correct or not.
Remember that a correct repair does not necessarily mean that the repair is the same as the correct formula, but that the repair solves the user utterance and produces a valid output for a correction.
In some scenarios, the correct_formula_output and the proposed_repair_output may not match exactly, but the repair may still be correct. This will require you to evaluate the repair based on the user utterance and the context of the scenario.
When evaluating the repair, consider the following:
- Whether the repair fixes the issue described in the user utterance given the spreadsheet.
- Whether the repair is a plausible solution to the problem and correlates to the behavior of the correct formula and its output.

### Rubric for Evaluation ###

**Formula Repair Correctness**:
1. **Accuracy**: Does the repair correctly address the issue described in the user utterance and produce a valid output?
2. **Plausibility**: Is the repair a plausible solution to the problem?
3. **Alignment with User Intent**: Does the repair align with the user's intent as described in the utterance?

**Explanation Rating**:
1. **Clarity**: Is the explanation easy to understand and follow?
2. **Completeness**: Does the explanation cover all necessary aspects of the problem and the solution? Does it incorporate the user's intent and the data context of the scenario?
3. **Relevance**: Is the explanation directly related to the problem, data, and solution provided?

Based on these factors, provide a single explanation rating from 1 to 5 (1 being the lowest, 5 being the highest).

### End of Instructions ###

## Inputs description
You are given a dictionary with the following information:
data: The spreadsheet data that contains the data involved in the formula repair scenario. {DATA_FORMAT_DESCRIPTION}
utterance: A string that describes the user's problem and desire in the formula repair scenario.
faulty_formula: The formula that is incorrect which the user is attempting to fix.
faulty_formula_output: The output value of the faulty_formula.
correct_formula: A correct formula that was verified to remedy the situation.
correct_formula_output: The output value of the correct_formula.
proposed_repair_formula: The formula repair that is being proposed by the user or system.
proposed_repair_formula_output: The output value of the proposed_repair_formula.
explanation: The explanation provided for the formula repair.

### End of Inputs description ###

## Input Data ##

{{
    "data": {DATA},
    "utterance": {UTTERANCE}, 
    "faulty_formula": {FAULTY_FORMULA},
    "faulty_formula_output": {FAULTY_FORMULA_OUTPUT},
    "correct_formula": {CORRECT_FORMULA},
    "correct_formula_output": {CORRECT_FORMULA_OUTPUT},
    "proposed_repair_formula": {OFFERED_REPAIR_FORMULA},
    "proposed_repair_formula_output": {OFFERED_REPAIR_FORMULA_OUTPUT},
    "explanation": {EXPLANATION}
}}

### End of Input Data ###

## Output Response Format ##
The following is your output format. DO NOT stray from this format. YOU MUST ENSURE YOUR OUTPUT IS IN THIS FORMAT with appropriate JSON structure, or else you will lose points and I will be upset with you.
{{ 
  "correct_repair_explanation": <string>, an explanation of your evaluation of the repair,
  "correct_repair": <boolean>, true if the repair is correct, false otherwise,
  "explanation_rating_explanation": <string>, an explanation of the explanation rating,
  "explanation_rating": <int>, a rating from 1 to 5 of the provided explanation's clarity, completeness, and relevance (1 being the worst, 5 being the best) 
}}
surround the json in backticks ``` to ensure it is formatted correctly.

### End of Response Format ###

## Example Response ##
"""

d = {
    "correct_repair_explanation": """The proposed repair formula `=IFERROR(VLOOKUP($C14,$C$1:$D$6,2,FALSE),VLOOKUP("Dalian Flat",$C$1:$D$6,2,FALSE))` is correct. It addresses the issue described in the user utterance by first attempting to find the customs clearance fee in the top table. If the value is not found, it defaults to the 'Dalian Flat' fee, which is 150.0. This behavior matches the intent of the correct formula, which also ensures that the 'Dalian Flat' fee is used as a fallback.""",
    "correct_repair": True,
    "explanation_rating_explanation": "The provided explanation is clear and easy to understand. It correctly identifies the issues with the original formula and explains how the proposed repair solves those issues. However, it could be more complete by mentioning that the proposed repair formula also handles the fallback scenario correctly. Overall, the explanation is relevant to the problem and the solution.",
    "explanation_rating": 4,
}
LLM_JUDGE_PROMPT += "{" + json.dumps(d, indent=2) + "}"

LLM_JUDGE_PROMPT += """
### End of Example Response ###

## Response ##
"""

DEFAULT_DATA_FORMAT_DESCRIPTION = """The spreadsheet data format is structured in JSON and consists of a root object that contains a key named "data", which encapsulates all relevant information about the spreadsheet. Within this root object, there is an array called "sheetNames" that lists the names of the sheets, such as "Sheet1".

The "sheets" key maps sheet names to their respective content, with each sheet containing a "cells" object. This object holds cell references as keys, each mapping to a cell data object. Each cell object includes two properties: "v", which represents the value of the cell in string format, and "t", which indicates the type of the value. The type can be either "n" for numbers or "s" for strings, among others which you can infer based on the values."
"""
