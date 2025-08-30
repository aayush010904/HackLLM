import requests
import time

url = "http://10.216.245.66:8000/api/summarize"
headers = {

    "Content-Type": "application/json"
}

qa_text = """
Q: What is the grace period for premium payment under the National Parivar Mediclaim Plus Policy?
A: The grace period is 30 days from the due date of premium payment.

Q: What is the waiting period for pre-existing diseases (PED) to be covered?
A: The waiting period for PED is 4 years.

Q: Does this policy cover maternity expenses, and what are the conditions?
A: Yes, maternity expenses are covered after a waiting period of 2 years, subject to policy terms.
"""

payload = {
    "qa_text": qa_text
}

start_time = time.time()
response = requests.post(url, headers=headers, json=payload)
end_time = time.time()

total_time = end_time - start_time

print("Test: Direct QA Text (Question-Answer Pair)")
if response.status_code == 200:
    summary = response.json().get("summary", "")
    print("Summary Response:\n")
    print(summary)
    print(f"Total Latency: {total_time:.2f} seconds")
else:
    print(f"Error {response.status_code}:")
    print(response.text)