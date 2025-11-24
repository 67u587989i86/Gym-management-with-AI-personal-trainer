import requests, json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings

API_KEY = settings.PPLX_API_KEY

@csrf_exempt
def chatbot_api(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body.decode("utf-8"))
            user_message = data.get("message", "").strip()
            if not user_message:
                return JsonResponse({"reply": "⚠️ Please enter a message."})

            url = "https://api.perplexity.ai/chat/completions"
            headers = {
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            }
            payload = {
                "model": "sonar",  # updated model
                "messages": [
                            {"role": "system", "content": "You are a strict gym trainer. Respond with discipline and authority.Respond without citing sources. Response must be under 100 words. be strict and scold if question is not related to fitness."},
                            # {"role": "system", "content": "Respond without citing sources."},
                            {"role": "user", "content": user_message}
                            ]
            }

            resp = requests.post(url, headers=headers, json=payload)

            if resp.status_code == 200:
                data = resp.json()
                reply = data["choices"][0]["message"]["content"]
            elif resp.status_code == 401:
                reply = "⚠️ API Unauthorized: Check your API key."
            elif resp.status_code == 400:
                reply = "⚠️ Bad Request: Message format or model issue."
            else:
                reply = f"⚠️ API Error {resp.status_code}"

        except Exception as e:
            reply = f"⚠️ Error: {str(e)}"

        return JsonResponse({"reply": reply})

    return JsonResponse({"reply": "Chatbot API running. Use POST instead."})
