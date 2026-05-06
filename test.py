import openai
import pyautogui

inputPrompt = input("Masukan Perintah Baru: ")

client = openai.OpenAI(
    api_key="groq_api_keys",
    base_url="groq url open ai",
)

response = client.responses.create(
    input=inputPrompt,
    model="openai/gpt-oss-20b",
)
# print(response.output_text)

pyautogui.typewrite(response.output_text, 0.20)


# response = openai.responses.create(
#     model="",
#     input="what is apple color?",
#     store=True
# )

# print(response.output_text)

