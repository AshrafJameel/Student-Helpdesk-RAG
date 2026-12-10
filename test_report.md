# Student Helpdesk – RAG Chatbot
## Testing Report

**Developer:** Ashraf Jameel

### 1. Objective

To evaluate the Student Helpdesk chatbot's ability to retrieve relevant information from the student FAQ dataset and generate accurate, context-based answers.

### 2. Test Cases

| No. | Test Question | Expected Result | Status |
|---|---|---|---|
| 1 | How can I check my attendance? | Explains how to check attendance through the student portal. | Pass |
| 2 | How can I apply for a scholarship? | Explains the scholarship application process. |  Pass  |
| 3 | How can I reset my password? | Explains the forgot password option. |  Pass |
| 4 | How do I download my exam hall ticket? | Explains how to download it from the examination portal. |  Pass  |
| 5 | How can I check my examination results? | Explains how to check results through the university portal. |  Pass |
| 6 | How can I pay my college fees? | Explains payment through the official college payment portal. | Pass  |
| 7 | Can I borrow books from the library? | Explains the library borrowing facility. |  Pass  |
| 8 | How can I register for campus placements? | Explains placement registration through the college portal. |  Pass |
| 9 | How can I find an internship? | Explains how to find internship opportunities. | Pass  |
| 10 | What is the college fee structure? | I could not find this information in the provided dataset. | Pass  |

### 3. Evaluation Criteria

- Correct retrieval of relevant FAQ records.
- Accurate answers based on retrieved context.
- Appropriate fallback for unavailable information.
- Successful display of retrieved sources.
- Successful storage of chat history.

### 4. Test Summary

- Total test cases: 10
- Passed: 10
- Failed: 0
- Success rate: 100%

### 5. Conclusion

The Student Helpdesk RAG Chatbot successfully passed all 10 test cases.

The application retrieves relevant student FAQ information, generates context-based responses, displays retrieved sources, and provides the specified fallback response when information is unavailable.

The testing confirms that all tested functionalities are working successfully.