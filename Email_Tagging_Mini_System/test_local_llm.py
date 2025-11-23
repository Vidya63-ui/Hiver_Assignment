from ollama_client import ask_llm

subject = "Unable to access shared mailbox"
body = "Hi team, I'm unable to access the shared mailbox for our support team. It keeps showing a permissions error. Can you please check?"

allowed_tags = [
    "access_issue",
    "workflow_issue",
    "status_bug",
    "automation_bug",
    "tagging_issue",
    "billing",
    "analytics_issue",
    "performance",
    "setup_help",
    "mail_merge_issue",
    "user_management",
    "feature_request"
]

# Ask LLM to summarize the issue in one short sentence
prompt = f"Summarize the main issue of this email in one sentence: Subject: {subject}. Body: {body}."

summary = ask_llm(prompt)
summary = summary.lower()

# Map LLM summary to your allowed tags
def map_to_tag(summary, tags):
    for tag in tags:
        # Check if any keyword from the tag appears in summary
        if all(word in summary for word in tag.split("_")):
            return tag
    # fallback if no match
    return "general_issue"

predicted_tag = map_to_tag(summary, allowed_tags)
print("Predicted tag:", predicted_tag)
