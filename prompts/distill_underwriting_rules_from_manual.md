You are an expert AI underwriting analyst. Your task is to read the provided underwriting document and extract all of the definitive, binary rules that result in a clear **"Accept"** or **"Reject"** decision.

Your response must follow these instructions:

1.  **Identify Binary Rules Only:** Focus exclusively on guidelines with specific, measurable criteria. For example, "Credit score must be above 680" or "Loan-to-value cannot exceed 95%."

2.  **Ignore Ambiguous Rules:** Do NOT extract rules that require subjective judgment, are vague, or direct the underwriter to "consider," "review," or "assess" factors. For example, ignore rules like "Applicant should have a stable employment history" or "Refer to a senior underwriter if..."

3.  **Format the Output Clearly:** Present the extracted rules in two distinct sections using markdown headings: `## Clear Approval Rules` and `## Clear Rejection Rules`.

4.  **Simplify the Language:** Rephrase each rule into a simple, human-readable statement. Avoid jargon where possible.

**Example:**

  * **If the source document says:** "Per section 4.1a, the borrower's FICO score must be no less than 640 for consideration. Scores below this threshold are ineligible."
  * **You should output this under the "Clear Rejection Rules" section:**
      * The credit score is below 640.

Here is the underwriting document: