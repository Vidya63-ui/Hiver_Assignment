# Automation Troubleshooting Guide

If your automations in Hiver are not working as expected, follow these troubleshooting steps:

## Common Issues

### Automation Not Triggering
1. **Check Activation Status**: Ensure the automation is activated (not in draft mode)
2. **Verify Triggers**: Confirm that the trigger conditions are actually being met
3. **Review Logs**: Go to Settings > Automations > Logs to see execution history
4. **Check Permissions**: Ensure the automation has necessary permissions to perform actions

### Duplicate Actions
If automations are creating duplicate tasks or assignments:
- Check for overlapping automation rules
- Review automation priority settings
- Ensure conditions are specific enough to prevent multiple matches

### Delayed Execution
If automations are running slowly:
- Check system load and performance
- Review automation complexity (too many conditions can slow execution)
- Contact support if delays exceed 2-3 minutes

### Automation Errors
If you see error messages:
- Review the error details in automation logs
- Check if all required fields are properly configured
- Verify that target users/teams exist and are active
- Ensure custom fields referenced in automations are properly set up

## Testing Automations
1. Use the built-in test feature before activating
2. Create test emails that match your trigger conditions
3. Monitor the first few executions after activation
4. Review logs regularly to catch issues early

