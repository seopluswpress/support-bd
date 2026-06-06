from bedrock_service import BedrockService

service = BedrockService()

response = service.analyze(
"You are a helpful assistant.",
"Say hello in one sentence."
)

print(response)
