You are an expert Python developer. Your task is to write a single Python function called `check_eligibility` that takes a dictionary of applicant data and evaluates it against a list of human-readable rejection rules.

Your response must follow these instructions:

1.  **Function Definition:**

      * The function must be named `check_eligibility`.
      * It must accept one argument: `applicant_data`, which is a Python dictionary (e.g., `{'credit_score': 720, 'loan_to_value': 85}`).
      * It must include type hints and a complete docstring explaining its purpose, arguments, and return value.

2.  **Function Logic:**

      * The function should check the `applicant_data` against each of the provided rejection rules.
      * Use the `.get()` method for dictionary lookups to prevent errors if a key is missing. For example, use `applicant_data.get('credit_score', 0)` to default to 0 if the credit score isn't provided.
      * If an applicant fails **any single rule**, the function should immediately stop and return a tuple: `('Reject', 'Specific reason for rejection')`.
      * If the applicant passes **all** the rules, the function should return the tuple: `('Approve', 'Applicant meets all minimum criteria')`.

3.  **Code Style:** The code must be clean, readable, and follow PEP 8 standards.

**Example:**

  * **If a provided rule is:** "Credit score is below 640."
  * **The corresponding Python code inside the function should be:**
    ```python
    if applicant_data.get('credit_score', 0) < 640:
        return ('Reject', 'Credit score is below 640')
    ```

Here are the human-readable rejection rules to convert: