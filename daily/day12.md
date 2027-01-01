Day 12 – Introduction to n8n

1. What is n8n?

n8n is a workflow automation tool. It connects different applications and automates tasks using nodes.

2. Triggers

Triggers start a workflow. Examples:

- Manual Trigger – starts when we click Execute.
- Schedule Trigger – starts at a particular time.
- Webhook Trigger – starts when it receives a request.

3. Nodes

Nodes are individual steps in a workflow. Each node performs a particular task, such as getting data, editing data, or generating AI responses.

4. JSON Items

JSON is a format used to store and transfer data between nodes. It contains information in key-value pairs.

5. Expressions

Expressions help us access and use data from previous nodes.

Example:
"{{ $json.title }}"

This expression gets the title from the JSON data.

6. What I Practised

- Created an n8n workflow.
- Connected different nodes.
- Used an HTTP Request node.
- Used an Edit Fields node.
- Connected an Ollama AI model.
- Generated study notes using an AI workflow.

7. Conclusion

Today I learned how n8n works and how different nodes can be connected to build an AI-powered workflow.